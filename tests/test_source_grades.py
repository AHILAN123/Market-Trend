"""The four source grades mean what CONTRIBUTING.md says they mean."""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OBS = pd.read_csv(ROOT / "data/processed/observations_long.csv", dtype=str, keep_default_na=False, low_memory=False)
REG = pd.read_csv(ROOT / "research/source_registry/source_registry.csv", dtype=str, keep_default_na=False)


def test_figures_seen_only_in_search_results_are_grade_d():
    text = OBS[["source_org", "source_title", "notes"]].agg(" ".join, axis=1)
    hit = OBS[text.str.contains(r"snippet|search[- ](?:summar|extract|result|excerpt|coverage)|via search", flags=re.I) & (OBS["source_grade"] != "D")]
    assert hit.empty, hit[["series_id", "period", "source_grade"]].to_string()


def test_grade_a_sources_are_official_or_the_company_itself():
    bad = REG[(REG["grade"] == "A") & ~REG["source_type"].str.startswith(("official", "company", "no URL"))]
    assert bad.empty, bad[["source_id", "organisation", "url", "source_type"]].to_string()


def test_recruiters_own_estimates_are_never_above_c():
    own = OBS["series_id"].str.contains(r"^(?:fresher_sector_xpheno|sector_freshers_xpheno|xpheno_|XPHENO_|HAN_|TL_(?:GCC|IT)_FRESHERS|fresher_eng_teamlease|gcc_\w*_?quess|HC_GCC_|BFSI_GCC_0[1-4])")
    bad = OBS[own & OBS["source_grade"].isin(["A", "B"])]
    assert bad.empty, bad[["series_id", "period", "source_grade"]].to_string()
