"""Tests for the open-dataset release package (dataset_release/).

Built by analysis/python/build_dataset_release.py (last step of run_all.py).
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
REL = ROOT / "dataset_release"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis" / "python"))
from common import CUTOFF, CUTOFF_TEXT  # noqa: E402

EXPECTED = [
    "observations", "india_it_employment_annual", "fresher_hiring_estimates", "graduate_supply_annual",
    "fresher_salary_real", "macro_global_annual", "macro_india_annual", "event_impact_matrix",
    "global_india_transmission_matrix", "scenarios_2027", "forecast_backtesting",
    "firm_fresher_forecast", "company_plans_vs_actual", "cs_graduate_supply_forecast", "iit_placements",
    "jobs_per_100_graduates", "questions_answered", "bets_2027", "source_registry",
    "data_dictionary", "contradictory_evidence_register", "excluded_series",
]
DATA_TABLES = ["observations", "india_it_employment_annual", "fresher_hiring_estimates", "graduate_supply_annual",
               "fresher_salary_real", "macro_global_annual", "macro_india_annual"]
VALUE_COLS = ["value", "value_num", "value_low", "value_high", "nominal_lpa", "p50"]
EXCLUDED_URL = re.compile(r"github\.com/hiring-lab|stockanalysis\.com/(?:stocks|quote)/.*/employees|NASDAQCOM", re.I)
EMOJI = re.compile("[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F900-\U0001F9FF\U00002B50\U00002705\uFE0F]")


@pytest.fixture(scope="module")
def tables():
    return {n: pd.read_csv(REL / f"{n}.csv") for n in EXPECTED}


def test_expected_files_and_nothing_else():
    names = {p.name for p in REL.iterdir() if p.is_file()}
    expected = {f"{n}.csv" for n in EXPECTED} | {"README.md", "CHECKSUMS.sha256", "USING_THIS_DATA.md"}
    assert expected <= names, f"missing: {expected - names}"
    # no raw API caches, JSON dumps or stray files
    assert names <= expected | {".gitattributes"}, f"unexpected files: {names - expected}"
    assert not any(p.is_dir() for p in REL.iterdir()), "release must be flat (no raw/cache folders)"


@pytest.mark.parametrize("name", EXPECTED)
def test_provenance_columns(tables, name):
    df = tables[name]
    assert len(df) > 0
    for col in ("source_url", "source_grade", "status"):
        assert col in df.columns, f"{name}: missing {col}"
    assert df["source_grade"].isin(list("ABCD")).all(), f"{name}: grade outside A-D"
    assert df["status"].isin(["observed", "estimated", "projected"]).all(), f"{name}: invalid status"
    vc = [c for c in VALUE_COLS if c in df.columns]
    has_value = df[vc].notna().any(axis=1) if vc else pd.Series(True, index=df.index)
    empty = df["source_url"].isna() | (df["source_url"].astype(str).str.strip() == "")
    assert not (empty & has_value).any(), f"{name}: {(empty & has_value).sum()} rows with a value but no source_url"


def test_no_observed_after_cutoff(tables):
    obs = tables["observations"]
    start = pd.to_datetime(obs["period_start"], errors="coerce")
    assert not ((obs["status"] == "observed") & (start > CUTOFF)).any()
    starts = dict(zip(obs["obs_id"].astype(str), start))
    for name in DATA_TABLES[1:]:
        df = tables[name]
        if "obs_id" not in df:
            continue
        st = df["obs_id"].astype(str).map(starts)
        assert not ((df["status"] == "observed") & (st > CUTOFF)).any(), name
    fh = tables["fresher_hiring_estimates"]
    fy_start = pd.to_datetime((fh["fiscal_year"].astype(int) - 1).astype(str) + "-04-01")
    assert not ((fh["status"] == "observed") & (fy_start > CUTOFF)).any()
    assert (tables["scenarios_2027"]["status"] == "projected").all()


def test_excluded_series_not_in_data_tables(tables):
    for name in DATA_TABLES:
        url = tables[name]["source_url"].fillna("").astype(str)
        assert not url.str.contains(EXCLUDED_URL).any(), f"{name} still contains an excluded bulk series"
    assert "NVDA_CEO" not in set(tables["observations"]["series_id"])
    for sid in ("US_INDEED_SWDEV_IDX", "FRED_NASDAQCOM_AVG", "headcount_infosys"):
        assert sid in set(tables["excluded_series"]["series_id"]), sid


def test_excluded_series_pointer_rows(tables):
    ex = tables["excluded_series"]
    for col in ("series_id", "source_url", "reason", "exclusion_rule", "n_points_excluded", "how_to_obtain"):
        assert col in ex.columns
        assert ex[col].notna().all(), col
    assert ex["source_url"].str.startswith("http").all()


def test_no_bulk_restricted_platform_series(tables):
    for name in DATA_TABLES:
        df = tables[name]
        if "platform" not in df:
            continue
        r = df[df["platform"].astype("string").fillna("") != ""]
        assert (r.groupby("source_url").size() <= 20).all(), f"{name}: a restricted platform table exceeds 20 rows"
    assert (tables["observations"]["access_class"].isin(
        ["open_statistics", "cited_public_source", "restricted_platform_summary", "project_derived"])).all()


def test_reconciliation_rows_present(tables):
    fh = tables["fresher_hiring_estimates"]
    assert ((fh["value"] == 600000) & (fh["fiscal_year"] == 2022)).any()
    bu = fh[fh["estimator"].str.contains("Bottom-up") & (fh["fiscal_year"] == 2025)]
    assert len(bu) == 1 and bu["value_low"].iloc[0] == bu["value_high"].iloc[0] == 85529  # six firms, from company figures
    gcc = tables["india_it_employment_annual"]
    gcc = gcc[gcc["indicator"] == "gcc_employees"]
    assert gcc["basis"].str.contains("do not add").all()
    assert len(tables["contradictory_evidence_register"]) >= 17


def test_checksums_match():
    lines = (REL / "CHECKSUMS.sha256").read_text().strip().splitlines()
    listed = {}
    for line in lines:
        digest, fname = line.split("  ", 1)
        listed[fname] = digest
    files = {p.name for p in REL.iterdir() if p.is_file() and p.name != "CHECKSUMS.sha256"}
    assert set(listed) == files
    for fname, digest in listed.items():
        assert hashlib.sha256((REL / fname).read_bytes()).hexdigest() == digest, fname


def test_dataset_card():
    text = (REL / "README.md").read_text(encoding="utf-8")
    assert text.startswith("# Market-Trend")  # GitHub would show a settings block as a long table
    for n in EXPECTED:
        assert f"| `{n}.csv` |" in text, n
    for heading in ("## Summary", "## What is unique", "## Files", "## Grading scheme", "## Status labels",
                    "## Forecast caveats", "## Known limitations", "## Third-party terms", "## Citation",
                    "## How to load"):
        assert heading in text, heading
    assert "@misc{" in text and "Ahilan Bhattacharya" in text and "https://github.com/AHILAN123/Market-Trend" in text


def test_huggingface_copy(tmp_path):
    sys.path.insert(0, str(ROOT / "scripts"))
    import huggingface_folder
    out = huggingface_folder.build("someone/market-trend-india", tmp_path / "hf")
    text = (out / "README.md").read_text(encoding="utf-8")
    assert text.startswith("---\n")
    front, body = text.split("---\n", 2)[1:]
    assert "license: cc-by-4.0" in front and "- en" in front and "pretty_name:" in front
    assert "size_categories:" in front and "tags:" in front and front.count("default: true") == 1
    for n in EXPECTED:
        assert f"config_name: {n}\n" in front and f"path: {n}.csv" in front, n
    assert body.startswith("# Market-Trend") and 'load_dataset("someone/market-trend-india", "observations"' in body
    for line in (out / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
        digest, fname = line.split("  ", 1)
        assert hashlib.sha256((out / fname).read_bytes()).hexdigest() == digest, fname
    with pytest.raises(SystemExit):
        huggingface_folder.build("<user>/market-trend-india", tmp_path / "hf2")


@pytest.mark.parametrize("fname", ["README.md", "USING_THIS_DATA.md"])
def test_no_emojis(fname):
    assert not EMOJI.search((REL / fname).read_text(encoding="utf-8")), f"emoji found in {fname}"


def test_unverified_claim_is_not_published(tables):
    r = tables["source_registry"]
    for name, t in tables.items():
        if name in ("contradictory_evidence_register", "excluded_series", "event_impact_matrix", "global_india_transmission_matrix"):
            continue  # these tables discuss it as unverified
        text = pd.Series([" ".join(map(str, r)) for r in t.itertuples(index=False)])
        assert not (text.str.contains("nvidia", case=False) & text.str.contains("resign", case=False)).any(), name
    bad = r[r["source_url"].str.contains("ceotransit")]
    assert (bad["source_grade"] == "D").all() and not bad["in_release"].astype(str).eq("True").any()


def test_registry_counts_match_the_released_observations(tables):
    o, r = tables["observations"], tables["source_registry"]
    n = r.set_index("source_url")["status_mix"].fillna("").map(lambda s: sum(int(x.split(":")[1]) for x in s.split(";") if x))
    real = o.groupby("source_url").size()
    assert (n.reindex(real.index) == real).all()


def test_events_are_not_published_without_evidence(tables):
    e = tables["event_impact_matrix"]
    assert (e.loc[e["event_id"].str.startswith("GE"), "affected_occupations"].fillna("") != "").all()


def test_card_says_in_plain_words_what_the_data_is(tables):
    card = (REL / "README.md").read_text(encoding="utf-8")
    assert "## What this dataset is, in plain words" in card
    part = card.split("**What is inside**")[1].split("**What is not inside**")[0]
    counts = [int(x.replace(",", "")) for x in re.findall(r"\| ([\d,]+) \|$", part, flags=re.M)]
    assert len(counts) == 13 and sum(counts) == len(tables["observations"])
    guide = (REL / "USING_THIS_DATA.md").read_text(encoding="utf-8")
    assert f"It lists {len(tables['contradictory_evidence_register'])}" in guide
    assert f"Nothing dated after {CUTOFF_TEXT} is labelled observed" in guide


def test_iit_table_matches_the_long_table(tables):
    iit, o = tables["iit_placements"], tables["observations"]
    assert iit["institute"].nunique() == 24 and not iit.duplicated(["institute", "academic_year"]).any()  # 23 and their total
    assert (iit["students_placed"] <= iit["students_registered"]).all()
    total = iit[iit["institute"] == "All 23 IITs"].set_index("academic_year")
    published = o[o["series_id"] == "iit_all23_placed_pct"].set_index("period")["value_num"]
    assert total["placed_pct"].to_dict() == published.to_dict()
    each = iit[iit["institute"] != "All 23 IITs"].groupby("academic_year")[["students_registered", "students_placed"]].sum()
    assert (each.loc[total.index] == total[["students_registered", "students_placed"]]).all().all()


def test_own_work_is_labelled_as_such(tables):
    """Our answers and predictions must not look like evidence."""
    q, bets, jobs = tables["questions_answered"], tables["bets_2027"], tables["jobs_per_100_graduates"]
    assert len(q) == len(pd.read_csv(ROOT / "Questions" / "questions.csv")) and "asked_as" not in q.columns
    assert (q["source_grade"] == "C").all() and (q["status"] == "estimated").all()
    assert (bets["source_grade"] == "D").all() and (bets["status"] == "projected").all()
    assert not (jobs["status"] == "observed").any()


def test_every_example_in_the_guide_runs(tmp_path, monkeypatch):
    blocks = re.findall(r"```python\n(.*?)```", (REL / "USING_THIS_DATA.md").read_text(encoding="utf-8"), re.S)
    assert len(blocks) == 6
    for f in REL.glob("*.csv"):
        (tmp_path / f.name).symlink_to(f)
    monkeypatch.chdir(tmp_path)  # the examples write files, so run them away from the release
    for code in blocks:
        exec(compile(code, "USING_THIS_DATA.md", "exec"), {})  # noqa: S102 - our own hand-written examples
    assert (tmp_path / "youth_unemployment_india_vs_world.png").is_file()
