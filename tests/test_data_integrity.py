"""Data-integrity tests for the Market-Trend quantitative layer.

Run after the pipeline:  .venv/bin/python -m pytest -q tests/
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis" / "python"))
from common import (event_start, parse_period, CONFIDENCE_LEVELS, CUTOFF, NOTES_DATA, RAW, SCHEMA, VALID_GRADES, VALID_STATUS,  # noqa: E402
                    load_long, route_raw)

P = ROOT / "data" / "processed"
F = ROOT / "data" / "forecasts"
E = ROOT / "evaluations"


@pytest.fixture(scope="module")
def long():
    return load_long()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- raw layer
def test_every_source_csv_has_identical_raw_copy():
    for src in NOTES_DATA.glob("*.csv"):
        dest = RAW / route_raw(src.name) / src.name
        assert dest.exists(), f"missing raw copy of {src.name}"
        assert sha(dest) == sha(src), f"raw copy of {src.name} differs from source (re-run build_datasets.py)"


def test_raw_manifest_present():
    m = pd.read_csv(RAW / "MANIFEST.csv")
    assert {"file", "raw_path", "sha256"} <= set(m.columns)


# ---------------------------------------------------------------- long table
def test_schema(long):
    for c in SCHEMA + ["obs_id", "status_source", "value_num", "period_start", "period_end", "year_key", "qa_flags"]:
        assert c in long.columns, c


def test_no_duplicate_keys(long):
    assert long["obs_id"].is_unique
    key = ["series_id", "series_name", "geography", "period", "value", "unit", "source_url"]
    assert not long.duplicated(key).any()


def test_files_sharing_a_series_agree(long):
    """Two source files may extend the same series, but must not give different values for the same period."""
    d = long[long["value_num"].notna()]
    g = d.groupby(["series_id", "geography", "period"]).agg(
        files=("source_file", "nunique"), values=("value_num", "nunique"), units=("unit", "nunique"))
    bad = g[(g["files"] > 1) & ((g["values"] > 1) | (g["units"] > 1))]
    assert bad.empty, f"files disagree on:\n{bad.to_string()}"


def test_status_and_grade_vocabulary(long):
    assert set(long["status"]) <= VALID_STATUS
    assert set(long["source_grade"]) <= VALID_GRADES


def test_no_observed_values_after_cutoff(long):
    obs = long[long["status"] == "observed"]
    start = pd.to_datetime(obs["period_start"].replace("", np.nan))
    bad = obs[start > CUTOFF]
    assert bad.empty, bad[["series_id", "period", "value"]].to_string()


def test_every_row_has_source_and_access_date(long):
    has_src = (long["source_url"] != "") | (long["source_org"] != "")
    assert has_src.all()
    assert (long["access_date"] != "").all()


def test_ranges_not_averaged(long):
    rng = long[long["value_low"].notna()]
    assert rng["value_num"].isna().all()
    assert (rng["value_high"].isna() | (rng["value_high"] >= rng["value_low"])).all()


# ---------------------------------------------------------------- panels
def test_panel_rows_trace_to_raw_observations(long):
    """Non-derived panel rows must point at a real observation (no interpolated years)."""
    ids = set(long["obs_id"])
    for name in ["india_it_employment_annual.csv", "macro_global_annual.csv", "macro_india_annual.csv"]:
        p = pd.read_csv(P / name)
        nd = p[~p["derived"].astype(str).str.lower().eq("true")]
        assert nd["obs_id"].isin(ids).all(), name


def test_gcc_flagged_not_additive():
    p = pd.read_csv(P / "india_it_employment_annual.csv")
    g = p[p["indicator"] == "gcc_employees"]
    assert len(g) and g["basis"].str.contains("do not add").all()


def test_fresher_estimates_kept_side_by_side():
    f = pd.read_csv(P / "fresher_hiring_estimates.csv")
    est = set(f["estimator"])
    assert any("Xpheno" in e for e in est) and any("Bottom-up" in e for e in est) and any("HAN" in e for e in est)
    q = f[f["estimator"].str.contains("Quess")]
    assert q["comparability_note"].str.contains("UNVERIFIED").all()


def test_salary_panel_uses_only_existing_anchor_years():
    s = pd.read_csv(P / "fresher_salary_real.csv")
    assert s["year"].nunique() <= 8  # sparse anchors only, never an annual interpolated series


# ---------------------------------------------------------------- matrices and registry
def test_event_matrices():
    imp = pd.read_csv(P / "event_impact_matrix.csv", keep_default_na=False)
    req = ["event_id", "event", "date", "country_or_region", "event_category", "global_mechanism", "indian_mechanism",
           "affected_sectors", "affected_occupations", "positive_effects", "negative_effects", "observed_employment_impact",
           "estimated_impact", "evidence", "evidence_quality", "confidence", "short_term_impact", "long_term_impact",
           "alternative_explanations"]
    assert all(c in imp.columns for c in req)
    assert set(imp["confidence"]) <= set(CONFIDENCE_LEVELS)
    assert (imp["evidence"].str.len() > 0).all()
    assert imp["event_id"].is_unique
    tr = pd.read_csv(P / "global_india_transmission_matrix.csv", keep_default_na=False)
    req = ["event_id", "global_event", "country_or_region_of_origin", "event_period", "international_economic_mechanism",
           "international_sectors_affected", "multinational_response", "indian_sectors_affected", "indian_policy_response",
           "indian_corporate_response", "employment_mechanism", "undergraduate_cs_relevance", "positive_effects",
           "negative_effects", "evidence", "confidence", "alternative_explanations"]
    assert all(c in tr.columns for c in req)
    assert set(tr["confidence"]) <= set(CONFIDENCE_LEVELS)


def test_source_registry_covers_every_url(long):
    reg = pd.read_csv(ROOT / "research" / "source_registry" / "source_registry.csv")
    assert reg["url"].is_unique and reg["source_id"].is_unique
    urls = set(long.loc[long["source_url"] != "", "source_url"])
    assert urls <= set(reg["url"])


def test_data_dictionary_one_row_per_series(long):
    dd = pd.read_csv(ROOT / "data" / "metadata" / "data_dictionary.csv")
    assert dd["variable"].is_unique
    assert set(long["series_id"]) == set(dd["variable"])


# ---------------------------------------------------------------- forecasts
def test_forecasts_labelled_projected():
    sc = pd.read_csv(F / "scenarios_2027.csv")
    assert (sc["status"] == "projected").all()
    st = pd.read_csv(F / "statistical_forecasts.csv")
    assert (st["status"] == "projected").all()


def test_forecast_periods_are_in_the_future():
    st = pd.read_csv(F / "statistical_forecasts.csv")
    yrs = st["period"].str[2:6].astype(int)
    assert (yrs >= 2026).all()
    sc = pd.read_csv(F / "scenarios_2027.csv")
    assert sc["period"].str.contains("2026|2027|2028").all()


def test_scenario_quantiles_ordered():
    sc = pd.read_csv(F / "scenarios_2027.csv")
    assert (sc["p5"] <= sc["p10"] + 1e-9).all() and (sc["p10"] <= sc["p50"] + 1e-9).all()
    assert (sc["p50"] <= sc["p90"] + 1e-9).all() and (sc["p90"] <= sc["p95"] + 1e-9).all()
    assert set(sc["confidence"]) <= set(CONFIDENCE_LEVELS)


def test_backtests_sane():
    bt = pd.read_csv(F / "forecast_backtesting.csv")
    assert {"MAE", "RMSE", "MAPE_pct", "bias", "coverage_80", "model", "horizon"} <= set(bt.columns)
    assert bt["coverage_80"].between(0, 1).all()
    assert (bt["MAE"] >= 0).all() and (bt["RMSE"] >= bt["MAE"] - 1e-9).all()
    assert "naive" in set(bt["model"])
    assert (E / "model_quality" / "forecast_backtesting.csv").exists()


# ---------------------------------------------------------------- evaluations and charts
def test_evaluation_artifacts_exist():
    for f in ["research_quality/research_quality_scorecard.md", "source_quality/source_coverage_matrix.csv",
              "data_quality/data_quality_report.md", "model_quality/model_evaluation_report.md",
              "research_limitations.md", "unresolved_questions.md", "contradictory_evidence_register.csv"]:
        assert (E / f).exists(), f


def test_contradiction_register_covers_required_topics():
    c = pd.read_csv(E / "contradictory_evidence_register.csv")
    text = " ".join(c.astype(str).agg(" ".join, axis=1)).lower()
    for kw in ["600,000", "nasscom fy25", "bfsi", "semiconductor", "h-1b", "fiscal", "1.25 lakh crore", "quess", "wheebox", "nvidia"]:
        assert kw in text, kw
    nv = c[c["topic"].str.contains("Nvidia")]
    assert nv["status"].str.contains("SINGLE-SOURCE").all()


def test_scorecard_chart_matches_scores():
    s = pd.read_csv(E / "research_quality" / "scorecard_scores.csv")
    md = (E / "research_quality" / "research_quality_scorecard.md").read_text()
    assert f"{s['score_1_to_5'].mean():.2f} / 5" in md


def test_required_charts_exist():
    for f in ["evals/research_quality_scorecard.png", "evals/source_grade_mix.png", "evals/forecast_backtest_vs_baseline.png",
              "evals/confidence_by_finding.png", "summary/readme_dashboard.png", "forecasts/scenarios_2027_overview.png"]:
        assert (ROOT / "visualizations" / f).exists(), f
        assert (ROOT / "visualizations" / f.replace(".png", ".svg")).exists(), f


def test_no_chart_loses_text_at_its_edge():
    """A long label can run off a picture without any error, so look at the outermost pixels of every chart."""
    from PIL import Image  # comes with matplotlib, which draws the charts
    charts = sorted((ROOT / "visualizations").rglob("*.png"))
    assert len(charts) >= 45
    cut = []
    for p in charts:
        pic = Image.open(p).convert("RGB")
        w, h = pic.size
        for side, box in dict(left=(0, 0, 3, h), right=(w - 3, 0, w, h), top=(0, 0, w, 3), bottom=(0, h - 3, w, h)).items():
            strip = np.asarray(pic.crop(box)).astype(int)
            if (np.abs(strip - np.asarray(pic.getpixel((0, 0)))).sum(axis=2) > 60).any():
                cut.append(f"{p.relative_to(ROOT)}: {side}")
    assert not cut, cut


# ---------------------------------------------------------------- firm-level forecast
def test_firm_forecast_adds_up():
    f = pd.read_csv(F / "firm_fresher_forecast.csv")
    sc = pd.read_csv(F / "scenarios_2027.csv")
    sc = sc[sc["indicator"].str.contains("bottom-up") & (sc["period"] == "FY2027")].set_index("scenario")
    assert (f["status"] == "projected").all() and (f["fy27_p50"] >= f["fy27_joined_so_far"]).all()
    # All firms share one draw, so each percentile of the total is the sum of the firms' percentiles.
    for s, g in f.groupby("scenario"):
        assert g["firm"].is_unique
        for a, b in (("fy27_p10", "p10"), ("fy27_p50", "p50"), ("fy27_p90", "p90")):
            assert np.isclose(g[a].sum(), sc.loc[s, b], rtol=0.001)
    assert sc.loc["conservative", "p50"] < sc.loc["base", "p50"] < sc.loc["optimistic", "p50"]


def test_supply_forecast_continues_the_official_series():
    s = pd.read_csv(F / "cs_graduate_supply_forecast.csv")
    obs, proj = s[s["status"] == "observed"], s[s["status"] == "projected"]
    assert obs["year_ending"].max() + 1 == proj["year_ending"].min() and s["year_ending"].is_unique
    assert ((proj["low"] <= proj["graduates"]) & (proj["graduates"] <= proj["high"])).all()


def test_every_event_has_a_source_and_a_checked_date():
    e = pd.read_csv(P / "event_impact_matrix.csv")
    assert e["event_id"].is_unique
    assert e["source_url"].fillna("").str.startswith("http").all(), e.loc[~e["source_url"].fillna("").str.startswith("http"), "event_id"].tolist()
    assert not e[["date", "evidence"]].apply(lambda c: c.astype(str).str.contains("NOT VERIFIED", case=False)).any().any()


def test_raw_copies_have_an_original():
    originals = {p.name for p in NOTES_DATA.glob("*.csv")}
    copies = {p.name for d in ("global", "india") for p in (RAW / d).glob("*.csv")}
    assert copies == originals


def test_event_dates_are_read_correctly():
    for text, want in {"2022-11-30 onward (contemporary)": "2022-11-30", "2008-09 to 2009-12 (before)": "2008-09-01",
                       "2010-2013 (historical)": "2010-01-01", "2026-03 onward": "2026-03-01", "FY2019 to FY2026": "2018-04-01"}.items():
        assert event_start(text) == pd.Timestamp(want), text


def test_company_year_end_in_brackets():
    acn, infy = parse_period("FY2026 (Aug-2026)"), parse_period("FY2026 (Dec-2025)")
    assert str(acn["period_start"])[:10] == "2025-09-01" and str(acn["period_end"])[:10] == "2026-08-31" and acn["annual_label"] == ""
    assert str(infy["period_end"])[:10] == "2026-03-31" and infy["annual_label"] == "FY2026"


def test_annual_panels_hold_each_figure_once():
    for name in ("macro_india_annual", "macro_global_annual", "india_it_employment_annual"):
        p = pd.read_csv(P / f"{name}.csv")
        assert p["panel_year"].notna().all(), name
        key = [c for c in ("indicator", "geography", "basis", "panel_year") if c in p.columns]
        assert not p.duplicated(key + ["value"]).any(), p[p.duplicated(key + ["value"], keep=False)][key].to_string()


def test_upper_bound_is_not_a_point_estimate():
    f = pd.read_csv(P / "fresher_hiring_estimates.csv")
    assert f.loc[f["measure"].str.contains("up to"), "value"].isna().all()


def test_fresher_totals_agree_between_tables():
    f, firms = pd.read_csv(P / "fresher_hiring_estimates.csv"), pd.read_csv(F / "firm_fresher_forecast.csv")
    total = f[(f["fiscal_year"] == 2026) & f["estimator"].str.startswith("Bottom-up")]["value_low"].iloc[0]
    assert total == firms.drop_duplicates("firm")["fy26_joined"].sum()


def test_every_source_is_counted(long):
    r = pd.read_csv(ROOT / "research" / "source_registry" / "source_registry.csv")
    assert r["n_observations"].sum() >= len(long)
    assert not r["topic"].str.contains(r"\.csv").any()
