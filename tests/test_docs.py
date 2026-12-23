"""Docs must not drift from the repo: internal links work, and the counts quoted in the README match the data."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import warnings
from pathlib import Path
from urllib.parse import unquote

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "analysis" / "python"), str(ROOT / "scripts")]  # the build scripts these tests check
DOCS = [p for p in ROOT.rglob("*.md")
        if not {".venv", ".git", "archive", "node_modules", "cache_india_world"} & set(p.relative_to(ROOT).parts)]
LINK = re.compile(r"\]\(([^()\s]+(?:\([^()]*\)[^()\s]*)*)\)")
HTML_LINK = re.compile(r'<(?:a|img|source)\b[^>]*?\b(?:href|src|srcset)="([^"]+)"')


def links(doc: Path) -> list[str]:
    text = doc.read_text(encoding="utf-8")
    return LINK.findall(text) + HTML_LINK.findall(text)


@pytest.mark.parametrize("doc", DOCS, ids=lambda p: str(p.relative_to(ROOT)))
def test_internal_links_exist(doc):
    missing = []
    for target in links(doc):
        if re.match(r"(https?:|mailto:|#)", target):
            continue
        if not (doc.parent / unquote(target.split("#")[0])).exists():
            missing.append(target)
    assert not missing, missing


def anchors(doc: Path) -> set[str]:
    """Places on a page that a link can point to: headings, the way GitHub names them, and ids written by hand."""
    text = re.sub(r"(?ms)^```.*?^```", "", doc.read_text(encoding="utf-8"))
    found = set(re.findall(r'<a (?:id|name)="([^"]+)"', text))
    seen: dict[str, int] = {}
    for h in re.findall(r"(?m)^#{1,6} +(.+?) *#* *$", text):
        h = re.sub(r"<[^>]+>|[`*]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h))
        slug = re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        found.add(f"{slug}-{n}" if n else slug)
    return found


@pytest.mark.parametrize("doc", DOCS, ids=lambda p: str(p.relative_to(ROOT)))
def test_links_to_a_heading_land_on_one(doc):
    missing = []
    for target in links(doc):
        path, _, anchor = unquote(target).partition("#")
        page = doc.parent / path if path else doc
        if anchor and not re.match(r"(https?:|mailto:)", target) and page.suffix == ".md" and anchor not in anchors(page):
            missing.append(target)
    assert not missing, missing


def test_readme_counts_match_the_data():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    points, sources = (int(x.replace(",", "")) for x in re.search(r"Based on ([\d,]+) data points from ([\d,]+) sources", text).groups())
    assert points == len(pd.read_csv(ROOT / "data/processed/observations_long.csv", low_memory=False))
    assert sources == len(pd.read_csv(ROOT / "research/source_registry/source_registry.csv"))
    score = pd.read_csv(ROOT / "evaluations/research_quality/scorecard_scores.csv")["score_1_to_5"].mean()
    conflicts = len(pd.read_csv(ROOT / "evaluations/contradictory_evidence_register.csv"))
    questions = len(pd.read_csv(ROOT / "Questions/questions.csv"))
    assert f"[{questions} questions people ask online]" in text and f"{questions} real questions" in text
    assert f"{len(pd.read_csv(ROOT / 'visualizations/chart_index.csv'))} charts as PNG" in text
    assert f"**{len(pd.read_csv(ROOT / 'dataset_release/observations.csv', low_memory=False)):,} published numbers" in text
    for name in ("README.md", "blog.md"):
        t = (ROOT / name).read_text(encoding="utf-8")
        assert f"{score:.1f} out of 5" in t, (name, round(score, 1))
        assert re.search(rf"\b{conflicts}\b (conflicts|such cases)", t), (name, conflicts)


def test_readme_badges_tell_the_truth():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    badges = {left: (right, unquote(url)) for left, right, url in re.findall(r"!\[([\w ]+): ([^\]]+)\]\(https://img\.shields\.io/badge/([^)?]+)", text)}
    for left, (right, url) in badges.items():
        assert url.rsplit("-", 1)[0].replace("_", " ") == f"{left}-{right}", f"the picture and the words differ: {left}"
    registry = pd.read_csv(ROOT / "research/source_registry/source_registry.csv")
    pyproject, ci = (ROOT / "pyproject.toml").read_text(encoding="utf-8"), (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    python = re.search(r'requires-python = ">=([\d.]+)"', pyproject)[1]
    assert f'python-version: ["{python}"' in ci, "the oldest supported Python must be tested"
    from common import CUTOFF
    assert {left: right for left, (right, _) in badges.items()} == {
        "code license": "MIT", "data license": "CC BY 4.0", "python": f"{python}+", "sources": f"{len(registry):,}",
        "data points": f"{len(pd.read_csv(ROOT / 'data/processed/observations_long.csv', low_memory=False)):,}",
        "questions answered": str(len(pd.read_csv(ROOT / "Questions/questions.csv"))),
        "data up to": f"{pd.Timestamp(CUTOFF):%d %b %Y}"}
    assert f"{registry['grade'].isin(['A', 'B']).sum()} of our {len(registry):,} sources are graded A or B" in text
    assert f"version      = {{{(ROOT / 'VERSION').read_text(encoding='utf-8').strip()}}}" in text


def test_licences_are_the_official_texts():
    """GitHub names a licence only when its file is the official text. Notes about what it covers belong in the README."""
    words = lambda name: " ".join((ROOT / name).read_text(encoding="utf-8").split())
    sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
    assert sha(re.sub(r"Copyright \(c\) .*? (?=Permission is hereby)", "", words("LICENSE"))) == "7c9b48b52decb9837c70f608678129e1ac79e056829c8d1e82e8cdd8aed562f8", "MIT"
    assert sha(words("LICENSE-DATA.txt")) == "1f5a529dc95849305307f0d6861169d8cae9e99807e4abcec68ef9ad19235652", "CC BY 4.0"


def test_what_others_expect_matches_the_data():
    obs = pd.read_csv(ROOT / "data/processed/observations_long.csv", low_memory=False)
    v = lambda sid, period: float(obs.loc[(obs["series_id"] == sid) & (obs["period"] == period), "value"].iloc[0])
    low, high = (round((v(f"ET_IT_FRESHERS_{x}", "FY27") / v("ET_IT_FRESHERS", "FY26") - 1) * 100) for x in ("LOW", "HIGH"))
    han = round((v("HAN_ITBPM_FRESHERS", "FY27") / v("HAN_ITBPM_FRESHERS", "FY26") - 1) * 100)
    ads = {m: v("US_INDEED_SWDEV_IDX", m) for m in ("2022-02", "2022-11")}
    fall = round((1 - ads["2022-11"] / ads["2022-02"]) * 100)
    for name in ("README.md", "explanation.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert f"{low} to {high}% more freshers" in text and re.search(rf"\b{fall}% (lower|from their peak)", text), name
    assert f"up to {han}% more" in (ROOT / "README.md").read_text(encoding="utf-8")


def test_notebook_runs_on_this_copy_of_the_data(capsys):
    import matplotlib
    matplotlib.use("Agg")
    cells = json.loads((ROOT / "notebooks/start_here.ipynb").read_text(encoding="utf-8"))["cells"]
    code = "\n\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
    public = "https://raw.githubusercontent.com/AHILAN123/Market-Trend/main/dataset_release/"
    assert code.count(public) == 1
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        exec(compile(code.replace(public, (ROOT / "dataset_release").as_posix() + "/"), "start_here.ipynb", "exec"), {})  # noqa: S102 - our own notebook
    assert "less." in capsys.readouterr().out


def test_every_row_with_a_source_column_is_cited():
    """In any table that has a Source column, every row must link to something."""
    bad = []
    for name in ("README.md", "explanation.md", "blog.md", "docs/TIMELINE_AND_BREAKS.md", "docs/COVERAGE_50_QUESTIONS.md"):
        col, cited = None, False
        for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not line.startswith("|"):
                col = None
            elif col is None:
                col = next((i for i, c in enumerate(cells) if c in ("Source", "Sources")), -1)
                cited = cited or col >= 0
            elif col >= 0 and not set(line) <= set("|-: ") and "](" not in cells[col] and cells[col] not in ("n/a",):
                bad.append((name, line[:90]))
        assert cited, f"{name} has no table with a Source column"
    assert not bad, bad


def test_timeline_page_matches_the_event_table():
    text = (ROOT / "docs/TIMELINE_AND_BREAKS.md").read_text(encoding="utf-8")
    n = len(pd.read_csv(ROOT / "data/processed/event_impact_matrix.csv"))
    assert f"{n} events" in text


def test_readme_forecast_matches_the_model():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    s = pd.read_csv(ROOT / "data/forecasts/scenarios_2027.csv")
    s = s[(s["indicator"].str.contains("bottom-up")) & (s["period"] == "FY2027")].set_index("scenario")["p50"]
    row = next(l for l in text.splitlines() if l.startswith("| Freshers hired by the six largest"))
    assert [int(x.replace(",", "")) for x in re.findall(r"\d+,\d{3}", row)][:3] == [round(s[k] / 1000) * 1000 for k in ("conservative", "base", "optimistic")]
    # The release notes repeat four rows of that table.
    plain = lambda t: [c.strip().replace("*", "") for c in t.strip("|").split("|")][:4]
    readme = {plain(l)[0]: plain(l)[1:] for l in text.splitlines() if l.startswith("| ")}
    notes = [plain(l) for l in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").splitlines() if re.match(r"\| .*(FY27|2027) \|", l)]
    assert len(notes) == 4 and all(readme[n[0]] == n[1:] for n in notes), notes


def test_questions_page_is_built_from_checked_answers():
    import build_questions as b
    q = pd.read_csv(b.FOLDER / "questions.csv", dtype=str, keep_default_na=False)
    assert b.problems(q) == []
    built = b.pages(q)
    for name, text in built.items():
        assert (b.FOLDER / name).read_text(encoding="utf-8") == text, f"{name} is out of date: run analysis/python/build_questions.py"
    assert {p.name for p in b.FOLDER.glob("*.md")} == {*built, "how_collected.md"}, "a page with no topic, or a topic with no page"
    how = (b.FOLDER / "how_collected.md").read_text(encoding="utf-8")
    assert how == b.refresh(how, q)
    for column in ("answer", "our_take"):
        wrong = q.copy()
        wrong.loc[wrong["evidence_file"].ne("").idxmax(), column] = "Exactly 987,654,321 freshers were hired."
        assert len(b.problems(wrong)) == 1, f"an invented number in {column} must be caught"


def test_blog_numbers_match_the_data():
    import build_blog as b
    text = (ROOT / "blog.md").read_text(encoding="utf-8")
    assert b.problems(text) == []
    for right, wrong in (("**83 thousand**", "**38 thousand**"), ("33,380", "33,390"), ("[19]", "[29]"), ("(explanation.md)", "(explanations.md)")):
        assert b.problems(text.replace(right, wrong)), f"a mistake was not caught: {wrong}"


def test_files_named_on_the_main_pages_exist():
    """A path in backticks must lead somewhere. Research notes and logs are left out: they record old folder names."""
    top = {p.name for p in ROOT.iterdir()} - {"dist"}
    missing = [f"{d.relative_to(ROOT)}: {name}" for d in DOCS if d.relative_to(ROOT).parts[0] not in ("research", "logs")
               for name in re.findall(r"`([\w.\-/]+/[\w.\-]*)`", d.read_text(encoding="utf-8"))
               if name.split("/")[0] in top and not (ROOT / name).exists()]
    assert not missing, missing


JARGON = re.compile(r"\b(BFSI|DPDP|ER&D|OSAT|L1|SDE|DPI|MSSP|AMISP|PLI|RMG|DC|MES|IIoT|lateral|experience-weighted|headcount|intake)\b")


@pytest.mark.parametrize("page", sorted((ROOT / "sectors").glob("*/README.md")), ids=lambda p: p.parent.name)
def test_sector_pages_open_in_plain_words(page):
    """The box at the top must agree with the index, use only numbers from its page, and avoid jargon."""
    from build_tool_data import numbers, rating_level
    text = page.read_text(encoding="utf-8")
    box = re.match(r"# .+\n\n> \*\*In plain words\.\*\* (.+)\n>\n> \*\*Can a fresher get in\?\*\* (.+)\n>\n> \*\*Our view\.\*\* (.+)\n\n", text)
    assert box, "the page must start with the three-part box"
    assert not JARGON.search(" ".join(box.groups())), JARGON.search(" ".join(box.groups()))
    assert len(" ".join(box.groups()).split()) <= 100
    missing = numbers(" ".join(box.groups())) - numbers(text[box.end():])
    assert not missing, f"not on the page below: {missing}"
    index = (ROOT / "sectors" / "README.md").read_text(encoding="utf-8")
    row = next(l for l in index.splitlines() if f"({page.parent.name}/README.md)" in l)
    assert rating_level(box.group(2)) == rating_level(row.split("|")[2].strip())
    assert not JARGON.search(row), JARGON.search(row)


def test_student_tool_uses_plain_words():
    """Nothing a student reads in the tool may use the trade's own terms."""
    hard = re.compile(JARGON.pattern + r"|\b(bimodal|nominal|median|P10|P90|run-rate|annualised|YoY|capex|bottom-up|analyst judgement|repo file|tier-1/2)\b", re.I)

    def words(x, key=""):
        if isinstance(x, dict):
            for k, v in x.items():
                yield from words(v, k)
        elif isinstance(x, list):
            for v in x:
                yield from words(v, key)
        elif isinstance(x, str) and key not in ("id", "key", "url", "repo", "repo_url", "also", "blob", "generator", "cpi_status"):
            yield x
    data = json.loads((ROOT / "tool" / "tool_data.json").read_text(encoding="utf-8"))
    page = re.sub(r"(?s)<(script|style).*?</\1>|<[^>]+>", " ", (ROOT / "tool" / "template.html").read_text(encoding="utf-8"))
    # An abbreviation in brackets after the plain words is fine: "the privacy law (DPDP)".
    found = [t[:120] for t in [*words(data), page] if hard.search(re.sub(r"\([A-Z&]+\)", "", t))]
    assert not found, found


def test_thinking_page_is_labelled_and_adds_up():
    page = (ROOT / "thinking.md").read_text(encoding="utf-8")
    assert "This page is opinion" in page[:200]
    bets = pd.read_csv(ROOT / "data/forecasts/bets_2027.csv")
    assert bets["chance_pct"].between(1, 99).all() and bets["check_with"].notna().all()
    table = re.search(r"<!-- bets:start -->\n(.*?)\n<!-- bets:end -->", page, re.S).group(1).split("\n")[2:]
    assert table == [f"| {b.id} | {b.prediction} | {b.chance_pct}% | {b.check_with} | {b.check_when} |" for b in bets.itertuples()]
    jobs = pd.read_csv(ROOT / "data/processed/jobs_per_100_graduates.csv").set_index("fiscal_year")
    per100 = jobs["jobs_per_100_graduates"]
    grads = pd.read_csv(ROOT / "data/forecasts/cs_graduate_supply_forecast.csv").set_index("year_ending")["graduates"][2027]
    hired = jobs["freshers_hired_top4"]["FY2027"]
    as_fy25 = per100["FY2025"] / 100 * grads
    scen = pd.read_csv(ROOT / "data/forecasts/scenarios_2027.csv")
    it = scen[scen["indicator"].str.contains("Xpheno") & (scen["period"] == "FY2027") & (scen["scenario"] == "base")]["p50"].iloc[0]
    for text in (f"{per100['FY2022']:.0f} freshers for every 100", f"In FY26 it was {per100['FY2026']:.0f}", f"about {per100['FY2027']:.0f} in FY27",
                 f"about {hired / grads * 100:.0f} jobs per 100", f"{as_fy25 / 1e5:.2f} lakh freshers from the class of 2027",
                 f"{(as_fy25 / hired - 1) * 100:.0f}% more than we expect", f"about {round(it, -3):,.0f} ([forecast]",
                 f"{round(it, -3) + 150000:,.0f} jobs for about {grads:,.0f} people, or {(round(it, -3) + 150000) / grads * 100:.0f} in every 100"):
        assert text in page, text
