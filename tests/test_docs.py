"""Docs must not drift from the repo: internal links work, and the counts quoted in the README match the data."""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = [p for p in ROOT.rglob("*.md")
        if not {".venv", ".git", "archive", "node_modules", "cache_india_world"} & set(p.relative_to(ROOT).parts)]
LINK = re.compile(r"\]\(([^()\s]+(?:\([^()]*\)[^()\s]*)*)\)")


@pytest.mark.parametrize("doc", DOCS, ids=lambda p: str(p.relative_to(ROOT)))
def test_internal_links_exist(doc):
    missing = []
    for target in LINK.findall(doc.read_text(encoding="utf-8")):
        if re.match(r"(https?:|mailto:|#)", target):
            continue
        if not (doc.parent / unquote(target.split("#")[0])).exists():
            missing.append(target)
    assert not missing, missing


def test_readme_counts_match_the_data():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    points, sources = (int(x.replace(",", "")) for x in re.search(r"Based on ([\d,]+) data points from ([\d,]+) sources", text).groups())
    assert points == len(pd.read_csv(ROOT / "data/processed/observations_long.csv", low_memory=False))
    assert sources == len(pd.read_csv(ROOT / "research/source_registry/source_registry.csv"))
    score = pd.read_csv(ROOT / "evaluations/research_quality/scorecard_scores.csv")["score_1_to_5"].mean()
    conflicts = len(pd.read_csv(ROOT / "evaluations/contradictory_evidence_register.csv"))
    for name in ("README.md", "blog.md"):
        t = (ROOT / name).read_text(encoding="utf-8")
        assert f"{score:.1f} out of 5" in t, (name, round(score, 1))
        assert re.search(rf"\b{conflicts}\b (conflicts|such cases)", t), (name, conflicts)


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


def test_questions_page_is_built_from_checked_answers():
    import sys
    sys.path.insert(0, str(ROOT / "analysis" / "python"))
    import build_questions as b
    q = pd.read_csv(b.FOLDER / "questions.csv", dtype=str, keep_default_na=False)
    assert b.problems(q) == []
    assert (b.FOLDER / "README.md").read_text(encoding="utf-8") == b.page(q)
    wrong = q[q["evidence_file"] != ""].head(1).assign(answer="Exactly 987,654,321 freshers were hired.")
    assert b.problems(wrong), "an invented number must be caught"


def test_blog_numbers_match_the_data():
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_blog as b
    text = (ROOT / "blog.md").read_text(encoding="utf-8")
    assert b.problems(text) == []
    for right, wrong in (("**83 thousand**", "**38 thousand**"), ("33,380", "33,390"), ("[19]", "[29]"), ("(explanation.md)", "(explanations.md)")):
        assert b.problems(text.replace(right, wrong)), f"a mistake was not caught: {wrong}"
