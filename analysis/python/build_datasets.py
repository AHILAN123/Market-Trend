#!/usr/bin/env python3
"""Build the processed data layer from the raw collected observations.

Steps
1. Sync raw: copy every CSV in data/raw/collection into data/raw/{global,india}
   (the collection copies are never modified). New files, such as
   international_comparisons.csv, are picked up automatically on every run.
2. Load all observation-schema CSVs from data/raw, validate the schema, normalise
   periods into sortable keys, convert values strictly (ranges are kept as
   low/high, never averaged), drop exact duplicates and flag QA issues.
   Output: data/processed/observations_long.csv
3. Build curated panels (tidy, one row per observation with provenance):
   india_it_employment_annual, fresher_hiring_estimates, graduate_supply_annual,
   fresher_salary_real, macro_global_annual, macro_india_annual.
4. Write logs/data_collection_log.md describing every transformation.

Rules: no interpolation, no merging of incompatible definitions, competing
estimates kept side by side, derived values labelled as derived.
"""
from __future__ import annotations

import hashlib
import shutil
import sys
from collections import Counter

import numpy as np
import pandas as pd

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from common import (CUTOFF, LOGS, NON_OBSERVATION_FILES, NOTES_DATA, PROCESSED, RAW, RAW_GLOBAL,
                    RAW_INDIA, SCHEMA, SUBSET_FILES, TODAY_STR, VALID_GRADES, VALID_STATUS,
                    decide_ay_series, md_table, parse_period, parse_range, route_raw, to_number,
                    write_csv)

LOG: list[str] = []


def log(msg: str = ""):
    LOG.append(msg)


def sha256(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# 1. Raw sync
# ---------------------------------------------------------------------------
def sync_raw() -> pd.DataFrame:
    RAW_GLOBAL.mkdir(parents=True, exist_ok=True)
    RAW_INDIA.mkdir(parents=True, exist_ok=True)
    rows = []
    for src in sorted(NOTES_DATA.glob("*.csv")):
        dest_dir = RAW_GLOBAL if route_raw(src.name) == "global" else RAW_INDIA
        dest = dest_dir / src.name
        action = "unchanged"
        if not dest.exists() or sha256(dest) != sha256(src):
            action = "copied" if not dest.exists() else "updated"
            shutil.copy2(src, dest)
        n = sum(1 for _ in open(dest, encoding="utf-8")) - 1
        rows.append(dict(file=src.name, raw_path=str(dest.relative_to(RAW.parent.parent)),
                         source_path=str(src.relative_to(RAW.parent.parent)), route=dest_dir.name,
                         rows=n, bytes=dest.stat().st_size, sha256=sha256(dest), action=action,
                         synced_on=TODAY_STR))
    # A file removed from collection/ must also disappear from the raw copies, or its data would still be loaded.
    kept = {r["raw_path"] for r in rows}
    for d in (RAW_GLOBAL, RAW_INDIA):
        for old in d.glob("*.csv"):
            if str(old.relative_to(RAW.parent.parent)) not in kept:
                old.unlink()
                log(f"- Removed `{old.name}` from the raw copies: it is no longer in `data/raw/collection/`.")
    # Machine-pulled API caches (FRED csv, World Bank WDI json) kept as raw downloads.
    api_map = {"fred": RAW_GLOBAL / "api_cache" / "fred", "worldbank_wdi": RAW_INDIA / "api_cache" / "worldbank_wdi"}
    for sub, dest_dir in api_map.items():
        sdir = NOTES_DATA / "raw" / sub
        if not sdir.exists():
            continue
        dest_dir.mkdir(parents=True, exist_ok=True)
        for src in sorted(sdir.iterdir()):
            if src.name.startswith("."):
                continue
            dest = dest_dir / src.name
            action = "unchanged"
            if not dest.exists() or sha256(dest) != sha256(src):
                action = "copied" if not dest.exists() else "updated"
                shutil.copy2(src, dest)
            rows.append(dict(file=src.name, raw_path=str(dest.relative_to(RAW.parent.parent)),
                             source_path=str(src.relative_to(RAW.parent.parent)), route=dest_dir.parent.parent.name,
                             rows=np.nan, bytes=dest.stat().st_size, sha256=sha256(dest), action=action,
                             synced_on=TODAY_STR))
    man = pd.DataFrame(rows)
    write_csv(man, RAW / "MANIFEST.csv")
    log("## 1. Raw data sync")
    log("")
    log("Source folder (read-only): `data/raw/collection/`. "
        "Every CSV there is copied byte-for-byte into `data/raw/global/` or `data/raw/india/`; "
        "API caches go to `data/raw/*/api_cache/`. A SHA-256 manifest is written to `data/raw/MANIFEST.csv`. "
        "Files are re-copied only when their hash changes, so a re-run picks up new or edited files "
        "(e.g. `international_comparisons.csv`).")
    log("")
    log(md_table(man[man["rows"].notna()][["file", "route", "rows", "action"]]))
    log("")
    return man


# ---------------------------------------------------------------------------
# 2. Long observation table
# ---------------------------------------------------------------------------
def load_raw_observations() -> pd.DataFrame:
    frames = []
    log("## 2. Loading and validating observation files")
    log("")
    for d in (RAW_GLOBAL, RAW_INDIA):
        for f in sorted(d.glob("*.csv")):
            if f.name in NON_OBSERVATION_FILES:
                log(f"- `{f.name}`: not an observation table (event/policy register); used for the event matrices.")
                continue
            df = pd.read_csv(f, dtype=str, keep_default_na=False)
            missing = [c for c in SCHEMA if c not in df.columns]
            if missing:
                log(f"- `{f.name}`: SKIPPED, schema mismatch (missing {missing}).")
                continue
            extra = [c for c in df.columns if c not in SCHEMA]
            df = df[SCHEMA].copy()
            for c in SCHEMA:
                df[c] = df[c].astype(str).str.strip()
            df["source_file"] = f.name
            df["raw_path"] = str(f.relative_to(RAW.parent.parent))
            df["_is_subset"] = f.name in SUBSET_FILES
            frames.append(df)
            log(f"- `{f.name}`: {len(df)} rows loaded" + (f" (extra columns ignored: {extra})" if extra else ""))
    log("")
    return pd.concat(frames, ignore_index=True)


def normalise(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["status"] = df["status"].str.lower()
    df["source_grade"] = df["source_grade"].str.upper()
    bad_status = df[~df["status"].isin(VALID_STATUS)]
    bad_grade = df[~df["source_grade"].isin(VALID_GRADES)]
    log("## 3. Normalisation")
    log("")
    log(f"- Status values outside {{observed, estimated, projected}}: {len(bad_status)}.")
    log(f"- Grade values outside {{A, B, C, D}}: {len(bad_grade)}.")
    # Values: strict numeric conversion; ranges kept as low/high
    df["value_num"] = df["value"].map(to_number)
    lows, highs = zip(*df["value"].map(parse_range))
    df["value_low"] = lows
    df["value_high"] = highs
    df.loc[df["value_num"].notna(), ["value_low", "value_high"]] = np.nan
    # Periods: decide per series whether 'YYYY-YY' tokens are split years or months
    ay = {sid: decide_ay_series(g["period"].tolist()) for sid, g in df.groupby("series_id")}
    parsed = [parse_period(p, ay.get(s, True)) for p, s in zip(df["period"], df["series_id"])]
    pdf = pd.DataFrame(parsed, index=df.index)
    df = pd.concat([df, pdf], axis=1)
    n_month = int((df["period_type"] == "month").sum())
    n_ay = int((df["period_type"] == "academic_year").sum())
    log(f"- Period parsing: 'YYYY-YY' tokens read as split (academic/fiscal) years when every such token in the "
        f"series has second part = first+1; otherwise as calendar months. Result: {n_ay} academic/split-year rows, "
        f"{n_month} month rows.")
    log("- Indian fiscal years (FYyyyy, FYyy, FYyyyy-yy) map to Apr(yyyy-1)-Mar(yyyy); quarters Qn FYyy to the matching "
        "Indian FY quarter unless an explicit month range in parentheses overrides it (e.g. Accenture's Sep-Aug year).")
    log("- `year_key` = decimal year of period end; it is a sort key only, not a value.")
    pt = df["period_type"].value_counts().rename_axis("period_type").reset_index(name="rows")
    log("")
    log(md_table(pt))
    log("")
    pf = df.loc[df["parse_flag"] != "", "parse_flag"].value_counts().rename_axis("parse_flag").reset_index(name="rows")
    log("Rows whose period is approximate, a range or unparsed (kept, flagged in `parse_flag`; never forced into an annual key):")
    log("")
    log(md_table(pf))
    log("")
    return df


def dedupe(df: pd.DataFrame) -> pd.DataFrame:
    key = ["series_id", "series_name", "geography", "period", "value", "unit", "source_url"]
    df = df.sort_values(["_is_subset"], kind="stable")  # prefer the full file over its hand-entered subset
    dup = df.duplicated(key, keep="first")
    removed = df[dup]
    log("## 4. De-duplication")
    log("")
    log(f"- Exact duplicates on ({', '.join(key)}) removed: {len(removed)}.")
    if len(removed):
        c = removed.groupby("source_file").size().rename_axis("file").reset_index(name="rows_removed")
        log("")
        log(md_table(c))
        log("")
        log("  These are the hand-entered rows that `build_global_macro_finance.py` already merges into "
            "`global_macro_finance.csv`; the merged copy is kept.")
    df = df[~dup].copy()
    # Same series/geography/period/name but different values = genuine conflicts -> flag, keep both.
    k2 = ["series_id", "series_name", "geography", "period"]
    conflict = df.duplicated(k2, keep=False)
    df["conflict_group"] = ""
    df.loc[conflict, "conflict_group"] = df.loc[conflict, k2].astype(str).agg("|".join, axis=1).map(
        lambda s: hashlib.sha1(s.encode()).hexdigest()[:8])
    log(f"- Rows sharing series/name/geography/period but differing in value or source (kept, flagged "
        f"`conflict_group`): {int(conflict.sum())}.")
    log("- Cross-file restatements of the same fact under different series IDs (e.g. `TCS_HC` in the 2026 outlook "
        "file and `headcount_tcs` in the IT/GCC file) are NOT merged in the long table; the curated panels "
        "choose one canonical series and say which.")
    log("")
    return df


def qa_flags(df: pd.DataFrame) -> pd.DataFrame:
    flags = []
    for _, r in df.iterrows():
        f = []
        ps = pd.to_datetime(r["period_start"]) if r["period_start"] else None
        if r["status"] == "observed" and ps is not None and ps > CUTOFF:
            f.append("future_dated_observed_event" if pd.isna(r["value_num"]) else "FUTURE_DATED_OBSERVED_VALUE")
        if r["value"] == "":
            f.append("gap_row_no_value")
        elif pd.isna(r["value_num"]):
            f.append("range_value" if pd.notna(r["value_low"]) else "nonnumeric_value")
        if r["source_grade"] == "D":
            f.append("grade_D_not_for_major_conclusions")
        if r["parse_flag"] == "unparsed":
            f.append("unparsed_period")
        note = r["notes"].lower()
        if any(w in note for w in ["unverified", "not verified", "not independently verified", "search snippet",
                                   "via search", "suspect"]):
            f.append("verification_caveat_in_notes")
        flags.append(";".join(f))
    df["qa_flags"] = flags
    # Scheduled policy parameters dated after the cut-off cannot be 'observed'. The source
    # status is preserved in status_source; the working status becomes 'projected'.
    df["status_source"] = df["status"]
    fut_mask = df["qa_flags"].str.contains("future_dated", case=False)
    df.loc[fut_mask, "status"] = "projected"
    df.loc[fut_mask, "qa_flags"] = df.loc[fut_mask, "qa_flags"] + ";status_reclassified_scheduled_after_cutoff"
    c = Counter(x for s in flags for x in s.split(";") if x)
    log("## 5. QA flags (rows are kept; flags travel with them)")
    log("")
    log(md_table(pd.DataFrame(sorted(c.items()), columns=["flag", "rows"])))
    log("")
    fut = df[df["qa_flags"].str.contains("future_dated", case=False)]
    if len(fut):
        log("Future-dated rows marked `observed` in the source (they describe a scheduled policy parameter or legal "
            "date, not a measured value). Their working `status` is set to `projected`; the source label is kept in "
            "`status_source`:")
        log("")
        log(md_table(fut[["series_id", "period", "value", "status_source", "status", "source_file"]]))
        log("")
    return df


def build_long() -> pd.DataFrame:
    df = load_raw_observations()
    df = normalise(df)
    df = dedupe(df)
    df = qa_flags(df)
    key = df[["source_file", "series_id", "series_name", "geography", "period", "value", "unit", "source_url"]].astype(str)
    df["obs_id"] = key.agg("|".join, axis=1).map(lambda s: hashlib.sha1(s.encode()).hexdigest()[:12])
    cols = (["obs_id", "source_file", "raw_path"] + SCHEMA + ["status_source"] +
            ["value_num", "value_low", "value_high", "period_type", "period_start", "period_end", "year_key",
             "annual_label", "parse_flag", "conflict_group", "qa_flags"])
    df = df[cols].sort_values(["source_file", "series_id", "year_key", "period"], kind="stable").reset_index(drop=True)
    write_csv(df, PROCESSED / "observations_long.csv")
    log(f"**Output:** `data/processed/observations_long.csv`: {len(df)} rows, {df['series_id'].nunique()} series, "
        f"{df['source_url'].nunique()} distinct source URLs, from {df['source_file'].nunique()} files.")
    log("")
    return df


# ---------------------------------------------------------------------------
# 3. Curated panels
# ---------------------------------------------------------------------------
PANEL_COLS = ["panel_year", "fiscal_year", "calendar_year", "period", "indicator", "value", "value_low", "value_high",
              "unit", "status", "source_grade", "source_org", "source_url", "basis", "derived", "note", "obs_id"]


def _rows(df, sid, period_types=None, **filt):
    s = df[df["series_id"] == sid]
    if period_types:
        s = s[s["period_type"].isin(period_types)]
    for k, v in filt.items():
        s = s[s[k] == v]
    return s.sort_values("year_key")


def _fy(r):
    lab = r["annual_label"]
    return int(lab[2:]) if isinstance(lab, str) and lab.startswith("FY") else np.nan


def _cy(r):
    lab = r["annual_label"]
    return int(lab[2:]) if isinstance(lab, str) and lab.startswith("CY") else np.nan


def _panel_row(r, indicator, basis="", derived=False, note=None, value=None, unit=None):
    fy, cy = _fy(r), _cy(r)
    return dict(panel_year=fy if not np.isnan(fy) else cy, fiscal_year=fy, calendar_year=cy, period=r["period"],
                indicator=indicator, value=r["value_num"] if value is None else value,
                value_low=r["value_low"], value_high=r["value_high"], unit=unit or r["unit"], status=r["status"],
                source_grade=r["source_grade"], source_org=r["source_org"], source_url=r["source_url"], basis=basis,
                derived=derived, note=r["notes"] if note is None else note, obs_id=r["obs_id"])


def one_row_per_fact(p: pd.DataFrame) -> pd.DataFrame:
    """Two files can state the same yearly figure. Keep the best-graded copy, so sums and averages stay right.

    Rows that differ in value or in basis (for example first-published and revised revenue) are all kept.
    """
    key = [c for c in ("indicator", "geography", "basis", "panel_year", "value") if c in p.columns]
    first = p.sort_values("source_grade", kind="stable").drop_duplicates(key, keep="first").index
    return p.loc[sorted(first)]


def panel_it_employment(df) -> pd.DataFrame:
    out = []
    for _, r in _rows(df, "nasscom_employment", ["fiscal_year"]).iterrows():
        if pd.isna(r["value_num"]):
            continue
        fy = _fy(r)
        basis = "restated base incl. GCCs (SR2025 onward)" if fy >= 2025 else "original NASSCOM series (pre-GCC restatement)"
        out.append(_panel_row(r, "nasscom_direct_employment", basis, unit="million persons"))
    for _, r in _rows(df, "nasscom_net_additions", ["fiscal_year"]).iterrows():
        out.append(_panel_row(r, "nasscom_net_additions", "as reported by NASSCOM per year (not a difference of levels)"))
    for _, r in _rows(df, "nasscom_revenue", ["fiscal_year"]).iterrows():
        basis = "revised in SR2026" if "revised" in r["period"] else "as first published"
        out.append(_panel_row(r, "nasscom_revenue", basis))
    for sid, ind in [("nasscom_exports", "nasscom_export_revenue"), ("nasscom_domestic", "nasscom_domestic_revenue")]:
        for _, r in _rows(df, sid, ["fiscal_year"]).iterrows():
            out.append(_panel_row(r, ind, "IBEF chart reads for FY19-FY22 (mapping inferred)" if "chart" in r["notes"] else ""))
    # Company headcounts (annual, period-end). Quarterly points stay in the long table.
    comp = {"headcount_tcs": "TCS", "headcount_infosys": "Infosys", "headcount_wipro": "Wipro",
            "headcount_hcltech": "HCLTech", "headcount_techm": "Tech Mahindra", "headcount_ltimindtree": "LTIMindtree",
            "headcount_cognizant": "Cognizant"}
    levels = {}
    for sid, name in comp.items():
        s = _rows(df, sid, ["fiscal_year", "calendar_year"])
        s = s[s["value_num"].notna() & (s["annual_label"] != "")]
        for _, r in s.iterrows():
            basis = "calendar year (Dec), not Indian FY" if sid == "headcount_cognizant" else "31 March, global company headcount"
            if sid == "headcount_techm":
                basis += "; DEFINITION WARNING (likely excludes BPO; not comparable with Q2FY27 total)"
            if sid == "headcount_wipro" and r["source_grade"] == "C":
                basis += "; rounded 'approximately' values"
            if sid == "headcount_ltimindtree" and _fy(r) == 2022:
                basis += "; LTI only, pre-merger"
            out.append(_panel_row(r, f"headcount_{name}", basis))
            levels.setdefault(name, {})[r["annual_label"]] = (r["value_num"], r["status"], r["source_grade"], basis)
    # Derived company net additions: difference of consecutive annual levels only (no gap bridging)
    for name, lv in levels.items():
        if name in ("Tech Mahindra",):
            continue
        labs = sorted(lv)
        for a, b in zip(labs, labs[1:]):
            ya, yb = int(a[2:]), int(b[2:])
            if yb - ya != 1:
                continue
            if name == "LTIMindtree" and ya == 2022:
                continue  # merger break
            va, vb = lv[a][0], lv[b][0]
            st = "estimated"  # a difference of two levels is a derived estimate, never a direct observation
            grade = max(lv[a][2], lv[b][2])
            out.append(dict(panel_year=yb, fiscal_year=yb if b.startswith("FY") else np.nan,
                            calendar_year=yb if b.startswith("CY") else np.nan, period=b,
                            indicator=f"net_additions_{name}", value=vb - va, value_low=np.nan, value_high=np.nan,
                            unit="persons", status=st, source_grade=grade, source_org="derived", source_url="",
                            basis=lv[b][3], derived=True,
                            note=f"Derived: level {b} minus level {a} (consecutive years only, no gap bridging)"
                            + ("; levels rounded to ~10,000 so the difference carries +/-10,000 rounding error" if "rounded" in lv[a][3] else ""),
                            obs_id=""))
    # Reported company net changes
    for sid, name in [("netadd_tcs", "TCS"), ("netadd_infosys", "Infosys"), ("netadd_wipro", "Wipro"),
                      ("netadd_hcltech", "HCLTech"), ("netadd_tcs_infy_wipro", "TCS+Infosys+Wipro"),
                      ("TCS_NETCHG_FY24", "TCS"), ("INFY_NETCHG_FY24", "Infosys"), ("WIPRO_NETCHG_FY24", "Wipro"),
                      ("HCL_NETCHG_FY24", "HCLTech"), ("TOP3_NETCHG_FY24", "TCS+Infosys+Wipro")]:
        for _, r in df[df["series_id"] == sid].iterrows():
            if r["annual_label"] == "":  # half-years and quarters do not belong in an annual panel
                continue
            out.append(_panel_row(r, f"reported_net_additions_{name}", "as reported (press/company)"))
    # Top-3 (TCS+Infosys+Wipro) level, only where all three annual levels exist
    for lab in sorted(set(levels.get("TCS", {})) & set(levels.get("Infosys", {})) & set(levels.get("Wipro", {}))):
        vals = [levels[c][lab] for c in ("TCS", "Infosys", "Wipro")]
        st = "estimated" if any(v[1] == "estimated" for v in vals) else "observed"
        out.append(dict(panel_year=int(lab[2:]), fiscal_year=int(lab[2:]), calendar_year=np.nan, period=lab,
                        indicator="headcount_top3_TCS_Infosys_Wipro", value=sum(v[0] for v in vals), value_low=np.nan,
                        value_high=np.nan, unit="persons", status=st, source_grade=max(v[2] for v in vals),
                        source_org="derived", source_url="", basis="sum of three company levels (Wipro rounded pre-FY25)",
                        derived=True, note="Derived sum; global company headcounts, not India-only", obs_id=""))
    # GCC headcount: kept here for context, explicitly NOT additive with NASSCOM from FY25
    for _, r in _rows(df, "gcc_employees", ["fiscal_year"]).iterrows():
        out.append(_panel_row(r, "gcc_employees", "Zinnov-NASSCOM GCC landscape; INSIDE NASSCOM total from FY25 - do not add",
                              unit="million persons"))
    p = pd.DataFrame(out, columns=PANEL_COLS).sort_values(["indicator", "panel_year"], kind="stable")
    log("- `india_it_employment_annual.csv`: NASSCOM levels and net additions kept on their published basis "
        "(FY25+ levels are on the GCC-restated base and are not differenced against FY24). Company headcounts are "
        "global period-end totals. Net additions are derived only between consecutive annual levels; TechM is excluded "
        "from derivation (definition warning) and LTIMindtree FY22->FY23 (merger). GCC headcount is included for "
        f"context with a do-not-add flag. Rows: {len(p)}.")
    return one_row_per_fact(p)


def panel_fresher(df) -> pd.DataFrame:
    rows = []

    def add(fy, estimator, scope, measure, r=None, value=None, lo=np.nan, hi=np.nan, status=None, grade=None,
            org=None, url=None, note="", in_bottom_up=False, derived=False):
        # value=None means "take it from the row"; value=np.nan means "there is no point estimate, only a bound"
        bound_only = value is not None and pd.isna(value)
        value = np.nan if value is None else value
        if r is not None:
            if not bound_only and pd.isna(value):
                value = r["value_num"]
            if not bound_only and pd.isna(value) and pd.notna(r["value_low"]):
                lo, hi = r["value_low"], r["value_high"]
            status = status or r["status"]
            grade = grade or r["source_grade"]
            org = org or r["source_org"]
            url = url or r["source_url"]
            note = note or r["notes"]
        if pd.notna(value) and pd.isna(lo):
            lo = hi = value
        rows.append(dict(fiscal_year=fy, estimator=estimator, scope=scope, measure=measure, value=value,
                         value_low=lo, value_high=hi, status=status, source_grade=grade, source_org=org,
                         source_url=url, in_bottom_up=in_bottom_up, derived=derived, comparability_note=note))

    def first(sid, period):
        s = df[(df["series_id"] == sid) & (df["period"] == period)]
        return s.iloc[0] if len(s) else None

    # --- Sector-level third-party estimates (competing; never reconciled into one number) ---
    for _, r in df[df["series_id"] == "fresher_sector_xpheno"].iterrows():
        fy = _fy(r)
        add(fy, "Xpheno (via press)", "India IT sector, all degrees", "estimate" if r["status"] != "projected" else "outlook", r,
            note=r["notes"] + "; methodology undisclosed")
    for _, r in df[df["series_id"] == "fresher_eng_teamlease"].iterrows():
        fy = _fy(r) if _fy(r) == _fy(r) else 2026
        add(fy, "TeamLease (via AIM)", "engineering freshers (scope unclear)", "estimate" if r["status"] == "estimated" else "outlook", r,
            note=r["notes"] + "; period label ambiguous (FY25/26)" if "FY2025/26" in r["period"] else r["notes"])
    r = first("HAN_FRESH_FY27", "FY27")
    if r is not None:
        add(2027, "HAN Digital", "IT-BPM freshers", "forecast (upper bound 'up to')", r, lo=np.nan, hi=r["value_num"],
            value=np.nan, note="'up to' 2.1 lakh; forecaster date/assumptions not seen; single D-grade relay")
        add(2026, "HAN Digital", "IT-BPM freshers", "estimate", value=175000, status="estimated", grade="D",
            org=r["source_org"], url=r["source_url"],
            note="Taken from the notes field of HAN_FRESH_FY27 ('vs est. 175,000 in FY26'); D-grade", derived=False)
    r = first("QUESS_FRESH_FY27", "FY27")
    if r is not None:
        add(2027, "Quess (attribution UNVERIFIED)", "IT freshers", "forecast", r,
            note="UNVERIFIED: Quess primary not located; must not be used as a model input")
    r = first("fresher_top5", "FY2025")
    if r is not None:
        add(2025, "Outsource Accelerator headline", "top-5 IT firms", "plan headline", r,
            note="Headline 90,000; listed components sum to ~81,000-88,000")

    # --- Company components ---
    comp_specs = [(fy, firm, sid, f"FY{fy}", "joiners") for fy in (2025, 2026) for firm, sid in [
        ("TCS", "tcs_freshers_hired_fy"), ("Infosys", "infy_freshers_hired_fy"), ("HCLTech", "hcl_freshers_hired_fy"),
        ("Wipro", "wipro_freshers_hired_fy"), ("Tech Mahindra", "techm_freshers_hired_fy"), ("LTIMindtree", "ltm_freshers_hired_fy")]] + [
        (2027, "TCS", "tcs_campus_offers", "FY2027 (offers as of Apr-2026)", "campus offers (not joiners)"),
        (2027, "Infosys", "infy_fresher_plan", "FY2027", "announced target"),
        (2027, "HCLTech", "fresher_hcltech", "FY2027", "guided range"),
        (2027, "Wipro", "wipro_fresher_plan", "FY2027", "stated intent, not a target"),
        (2027, "LTIMindtree", "ltm_fresher_plan", "FY2027", "lower bound from 'more than 1,000 a quarter'"),
    ]
    comp_rows = {}
    for fy, firm, sid, period, measure in comp_specs:
        s = df[(df["series_id"] == sid) & (df["period"] == period) & (df["value_num"].notna() | df["value_low"].notna())]
        assert len(s), f"no company figure for {sid} {period}"
        add(fy, firm, "company (India campus/fresher intake)", measure, s.iloc[0], in_bottom_up=True)
        comp_rows[(fy, firm)] = rows[-1]

    # --- Bottom-up sums (partial coverage, explicitly labelled) ---
    for fy in (2025, 2026, 2027):
        comps = [v for (y, _), v in comp_rows.items() if y == fy]
        if not comps:
            continue
        lo = np.nansum([c["value_low"] for c in comps])
        hi = np.nansum([c["value_high"] if pd.notna(c["value_high"]) else c["value_low"] for c in comps])
        firms = ", ".join(sorted(f for (y, f) in comp_rows if y == fy))
        stat = "projected" if fy == 2027 else ("estimated")
        add(fy, "Bottom-up sum of disclosed company figures (this project)", f"PARTIAL: {firms} only",
            "sum of plans and offers" if fy == 2027 else "sum of reported joiners", lo=lo, hi=hi,
            value=np.nan, status=stat, grade="C", org="derived", url="",
            note=("Excludes GCCs, product firms, startups, mid-tier IT and non-IT employers; mixes joiners, offers "
                  "and plans as labelled in component rows; NOT comparable to sector-wide estimates"), derived=True)
    p = pd.DataFrame(rows).sort_values(["fiscal_year", "in_bottom_up", "estimator"], kind="stable")
    log("- `fresher_hiring_estimates.csv`: competing sector estimates (Xpheno, TeamLease, HAN Digital, the unverified "
        "Quess figure, the top-5 headline) are kept side by side with their scope and measure. Company components "
        "and a labelled PARTIAL bottom-up sum are added. No single 'true' series is chosen. "
        f"Rows: {len(p)}.")
    return p


GRAD_FAMILIES = {
    "AICTE_ENGG_DD_": "AICTE degree + diploma (all engineering)",
    "AICTE_BTECH_INTAKE_C360": "AICTE 'BTech' per Careers360 (likely broader than UG)",
    "AICTE_BTECH_ENROL_C360": "AICTE 'BTech' per Careers360 (likely broader than UG)",
    "AICTE_ENGG_ENROL_C360_27": "AICTE engineering enrolment per Careers360 (likely degree+diploma)",
    "AICTE_ENGG_INTAKE_C360_27": "AICTE engineering intake per Careers360 (likely all levels)",
    "AICTE_BTECH_PLACED": "AICTE dashboard placements (institution self-report)",
    "AICTE_BTECH_FILL_RATE": "AICTE UG BTech fill rate",
    "AICTE_UG_": "AICTE UG BTech (EducationPost)",
    "AICTE_CS_SHARE_ENROL": "AICTE UG BTech (EducationPost)",
    "AICTE_SEATS_CUT": "AICTE seat reductions",
    "AISHE_": "AISHE (all HEIs; actual-response basis)",
    "CSFAM_": "Research-team estimate of CS-family BTech graduates",
}


def panel_grad_supply(df) -> pd.DataFrame:
    sub = df[df["source_file"] == "graduate_supply_outcomes.csv"].copy()
    fam = []
    for sid in sub["series_id"]:
        f = next((v for k, v in GRAD_FAMILIES.items() if sid.startswith(k)), None)
        fam.append(f)
    sub["definition_family"] = fam
    sub = sub[sub["definition_family"].notna()]
    out = sub.assign(
        academic_year=sub["period"], ay_end_year=sub["period_end"].str[:4].astype(float),
        indicator=sub["series_id"]
    )[["academic_year", "ay_end_year", "indicator", "series_name", "definition_family", "value_num", "value_low",
       "value_high", "unit", "status", "source_grade", "source_org", "source_url", "notes", "obs_id"]]
    out = out.rename(columns={"value_num": "value", "notes": "note"})
    out["comparability"] = np.where(out["definition_family"].str.startswith("AICTE degree"),
                                    "Comparable within family only (2012-13..2018-19)",
                                    "Do not splice with other families")
    log("- `graduate_supply_annual.csv`: supply measures kept within their definition family (AICTE degree+diploma "
        "2012-13..2018-19, AICTE UG BTech, AISHE, research estimates). Families are never spliced into one series. "
        f"Rows: {len(out)}.")
    return out.sort_values(["definition_family", "indicator", "ay_end_year"], kind="stable")


def panel_salary(df) -> pd.DataFrame:
    c = df[df["series_id"] == "CPI_INDIA_WB"]
    cpi = {int(p): v for p, v in zip(c["period"], c["value_num"]) if str(p).isdigit()}
    imf = df[(df["series_id"] == "IMF_PCPIPCH_IND")]
    imf = {int(p): (v, s) for p, v, s in zip(imf["period"], imf["value_num"], imf["status"]) if str(p).isdigit()}
    # Extend CPI beyond the last WB observation ONLY with IMF projected inflation, flagged.
    cpi_status = {y: "observed (World Bank CPI, 2010=100)" for y in cpi}
    last = max(cpi)
    for y in range(last + 1, 2028):
        if y in imf and (y - 1) in cpi:
            cpi[y] = cpi[y - 1] * (1 + imf[y][0] / 100)
            cpi_status[y] = f"{imf[y][1]} (WB {y-1} index x IMF WEO Oct-2026 India inflation {imf[y][0]}% for {y}; IMF India data are FY-basis)"
    anchors = [
        ("TCS", "salary_fresher_tcs", None), ("TCS", "TCS_FRESHER_CTC", None), ("TCS", "TCS_FRESHER_CTC_PM", None),
        ("Infosys", "salary_fresher_infosys", None), ("Infosys", "INFY_FRESHER_CTC_PM", None),
        ("TCS/Infosys", "salary_fresher_tcs_infy", None),
    ]
    recs = []
    for firm, sid, _ in anchors:
        for _, r in df[(df["series_id"] == sid) & (df["source_grade"] != "D")].iterrows():  # unconfirmed pay figures stay out
            y = int(r["period_end"][:4]) if r["period_end"] else None
            lo, hi = (r["value_num"], r["value_num"]) if pd.notna(r["value_num"]) else (r["value_low"], r["value_high"])
            recs.append(dict(year=y, employer=firm, concept="mass-recruiter fresher CTC (nominal)", nominal_lpa=r["value_num"],
                             nominal_low=lo, nominal_high=hi, status=r["status"], source_grade=r["source_grade"],
                             source_org=r["source_org"], source_url=r["source_url"], note=r["notes"], obs_id=r["obs_id"]))
    s = pd.DataFrame(recs)
    # Remove the same anchor relayed twice (same employer/year/value), keeping the better grade
    s = s.sort_values(["source_grade"]).drop_duplicates(["employer", "year", "nominal_low", "nominal_high"], keep="first")
    s["cpi_2010_100"] = s["year"].map(cpi)
    s["cpi_status"] = s["year"].map(cpi_status)
    s["real_lpa_2010_prices"] = s["nominal_low"] / s["cpi_2010_100"] * 100
    s["real_lpa_2010_prices_high"] = s["nominal_high"] / s["cpi_2010_100"] * 100
    s["real_lpa_2025_prices"] = s["nominal_low"] * cpi[2025] / s["cpi_2010_100"]
    s["real_lpa_2025_prices_high"] = s["nominal_high"] * cpi[2025] / s["cpi_2010_100"]
    # PLFS take-home wage: different concept, separate row
    w = df[df["series_id"] == "PLFS_ENGG_WAGE_LT1Y_MED"]
    for _, r in w.iterrows():
        s = pd.concat([s, pd.DataFrame([dict(
            year=2025, employer="All employers (PLFS)", concept="PLFS median monthly take-home, engineering grads <1yr experience (NOT CTC)",
            nominal_lpa=r["value_num"] * 12 / 1e5, nominal_low=r["value_num"] * 12 / 1e5, nominal_high=r["value_num"] * 12 / 1e5,
            status=r["status"], source_grade=r["source_grade"], source_org=r["source_org"], source_url=r["source_url"],
            note="Annualised x12 by this project; take-home not CTC; n=182; NOT comparable with CTC anchors",
            obs_id=r["obs_id"], cpi_2010_100=cpi[2025], cpi_status=cpi_status[2025],
            real_lpa_2010_prices=r["value_num"] * 12 / 1e5 / cpi[2025] * 100,
            real_lpa_2010_prices_high=r["value_num"] * 12 / 1e5 / cpi[2025] * 100,
            real_lpa_2025_prices=r["value_num"] * 12 / 1e5, real_lpa_2025_prices_high=r["value_num"] * 12 / 1e5)])])
    s = s.sort_values(["year", "employer"]).reset_index(drop=True)
    cpi_tab = pd.DataFrame([(y, cpi[y], cpi_status[y]) for y in sorted(cpi)], columns=["year", "cpi_2010_100", "cpi_status"])
    write_csv(cpi_tab, PROCESSED / "india_cpi_deflator.csv")
    log("- `fresher_salary_real.csv`: only the sparse nominal anchors that exist (2007, 2008, 2015, 2022, 2026) are "
        "deflated; no line is interpolated between them. Deflator: World Bank CPI (2010=100) to 2025; 2026-2027 "
        "extended with IMF WEO Oct-2026 projected India inflation and labelled as such "
        "(`india_cpi_deflator.csv`). The PLFS take-home wage is a separate concept row. "
        f"Rows: {len(s)}.")
    return s


def _year_end_step(changes: pd.DataFrame, years, cutoff=CUTOFF) -> list:
    """Policy rate in effect on 31 Dec (or the cut-off date for the current year).
    The policy rate is a step function that holds between decisions, so this
    is a reading of an observed level, not an interpolation."""
    ch = changes.copy()
    ch["d"] = pd.to_datetime(ch["period_start"])
    ch = ch.sort_values("d")
    out = []
    for y in years:
        asof = min(pd.Timestamp(f"{y}-12-31"), cutoff)
        prior = ch[ch["d"] <= asof]
        if len(prior):
            out.append((y, prior.iloc[-1]["value_num"], prior.iloc[-1]["d"].date().isoformat(), asof.date().isoformat()))
    return out


def panel_macro(df, scope: str) -> pd.DataFrame:
    out = []

    def addseries(sid, indicator, geo=None, years=None, note_extra="", ptypes=("calendar_year",)):
        s = df[(df["series_id"] == sid) & df["period_type"].isin(ptypes)]
        if geo:
            s = s[s["geography"] == geo]
        for _, r in s.iterrows():
            if pd.isna(r["value_num"]):
                continue
            row = _panel_row(r, indicator, basis=r["geography"], note=(r["notes"] + note_extra).strip())
            row["geography"] = r["geography"]
            if row["panel_year"] != row["panel_year"]:
                row["panel_year"] = int(r["period_end"][:4])
            out.append(row)

    if scope == "global":
        for sid in df["series_id"].unique():
            if sid.startswith("IMF_NGDP_RPCH_") or sid.startswith("IMF_PCPIPCH_"):
                geo = df.loc[df["series_id"] == sid, "geography"].iloc[0]
                if geo == "India":
                    continue
                addseries(sid, ("real_gdp_growth_" if "NGDP" in sid else "cpi_inflation_") + sid.split("_")[-1])
        for sid, ind in [("FRED_FEDFUNDS_AVG", "us_effective_fed_funds_avg"), ("FRED_DGS10_AVG", "us_10y_yield_avg"),
                         ("FRED_UNRATE_AVG", "us_unemployment_avg"), ("FRED_NASDAQCOM_AVG", "nasdaq_composite_avg"),
                         ("FRED_NASDAQCOM_END", "nasdaq_composite_year_end"),
                         ("FRED_DCOILBRENTEU_AVG", "brent_usd_avg"), ("CALC_US_CPI_INFL", "us_cpi_inflation"),
                         ("FRED_IRSTCI01JPM156N_AVG", "japan_call_rate_avg"),
                         ("CB_GLOBAL_VC", "global_vc_usd_bn"), ("CB_GLOBAL_AI_VC", "global_ai_vc_usd_bn"),
                         ("CB_US_VC", "us_vc_usd_bn"), ("CB_US_TECH_LAYOFFS", "us_tech_layoffs"),
                         ("FOMC_SEP_2027", "fomc_median_fed_funds_end_year_projection"),
                         ("WB_BRENT_FCST", "world_bank_brent_forecast"), ("IMF_OIL_ASSUMP", "imf_oil_assumption")]:
            addseries(sid, ind, ptypes=("calendar_year", "date"))
        # Gartner vintages kept as separate rows
        for _, r in df[df["series_id"] == "GARTNER_WW_IT_SPEND"].iterrows():
            row = _panel_row(r, "gartner_ww_it_spending", basis="forecast vintage: " + r["period"])
            row["panel_year"] = int(r["period"][:4])
            row["geography"] = "World"
            out.append(row)
        # Year-end policy rates from decision dates
        for sid, ind, geo in [("FRED_DFEDTARU_CHANGE", "fed_target_upper_year_end", "United States"),
                              ("FRED_ECBDFR_CHANGE", "ecb_deposit_rate_year_end", "Euro area")]:
            ch = df[df["series_id"] == sid]
            src = ch.iloc[0]
            for y, v, last_change, asof in _year_end_step(ch, range(2010, 2027)):
                out.append(dict(panel_year=y, fiscal_year=np.nan, calendar_year=y, period=f"{asof}", indicator=ind,
                                value=v, value_low=np.nan, value_high=np.nan, unit="% p.a.", status="observed",
                                source_grade=src["source_grade"], source_org=src["source_org"], source_url=src["source_url"],
                                basis=geo, derived=True,
                                note=f"Level in effect on {asof} (last decision {last_change}); step-function reading, not interpolation",
                                obs_id="", geography=geo))
        # AI share of global VC (derived ratio of two same-source series)
        vc = {r["period"]: r["value_num"] for _, r in df[df["series_id"] == "CB_GLOBAL_VC"].iterrows()}
        ai = {r["period"]: r["value_num"] for _, r in df[df["series_id"] == "CB_GLOBAL_AI_VC"].iterrows()}
        for y in sorted(set(vc) & set(ai)):
            out.append(dict(panel_year=int(y), fiscal_year=np.nan, calendar_year=int(y), period=y, indicator="global_ai_vc_share",
                            value=ai[y] / vc[y] * 100, value_low=np.nan, value_high=np.nan, unit="%", status="observed",
                            source_grade="B", source_org="derived (Crunchbase)", source_url="", basis="World", derived=True,
                            note="AI VC / total VC, same source", obs_id="", geography="World"))
    else:
        for sid, ind in [("IMF_NGDP_RPCH_IND", "real_gdp_growth_imf"), ("IMF_PCPIPCH_IND", "cpi_inflation_imf"),
                         ("FRED_DEXINUS_AVG", "inr_per_usd_avg"), ("FRED_DEXINUS_END", "inr_per_usd_year_end"),
                         ("FRED_INTDSRINM193N_AVG", "rbi_bank_rate_avg")]:
            addseries(sid, ind, ptypes=("calendar_year", "date"),
                      note_extra=" [IMF India figures are on a fiscal-year basis: 2025 = FY2025-26]" if sid.startswith("IMF") else "")
        for sid in ["ict_services_exports_usd_wb", "services_exports_usd_wb", "fdi_net_inflows_usd_wb", "cpi_inflation_wb",
                    "agri_share_gdp_wb", "mfg_share_gdp_wb", "services_share_gdp_wb", "gdp_nominal_usd_wb",
                    "gdp_real_growth_wb", "gdp_pc_usd_wb", "youth_ur_15_24_ilo_model", "CPI_INDIA_WB",
                    "INC42_IN_FUNDING", "INC42_IN_DEALS", "XS_STARTUP_FUNDING"]:
            addseries(sid, sid.lower())
        for sid in ["TRACXN_IN_FUNDING", "sw_exports_total", "sw_exports_incl_mode3", "computer_services_exports",
                    "it_services_exports", "dpiit_startups_new", "dpiit_jobs_new", "gdp_real_growth_nso"]:
            addseries(sid, sid.lower(), ptypes=("fiscal_year", "calendar_year"))  # full years only
        for sid in ["bank_rate_eom", "repo_rate_eom"]:
            addseries(sid, sid.lower() + "_march", ptypes=("month",))
        for sid in [c for c in df["series_id"].unique() if c.startswith("plfs_ur_youth_us_")]:
            addseries(sid, sid.lower(), ptypes=("survey_year",))
        # RBI repo at year-end only for years where a decision inside the data establishes the level
        ch = df[(df["series_id"] == "RBI_REPO")]
        src = ch[ch["source_grade"] == "A"].iloc[0]
        for y, v, last_change, asof in _year_end_step(ch, [2025, 2026]):
            out.append(dict(panel_year=y, fiscal_year=np.nan, calendar_year=y, period=asof, indicator="rbi_repo_year_end",
                            value=v, value_low=np.nan, value_high=np.nan, unit="% p.a.", status="observed",
                            source_grade="C" if y == 2025 else "A", source_org=src["source_org"], source_url=src["source_url"],
                            basis="India", derived=True,
                            note=f"Level after last decision {last_change}; 2023-2024 year-end levels are not in the data and are left missing",
                            obs_id="", geography="India"))
    p = pd.DataFrame(out)
    return one_row_per_fact(p).sort_values(["indicator", "panel_year"], kind="stable")


def main():
    LOG.extend(["# Data collection and transformation log", "",
                f"Generated by `analysis/python/build_datasets.py` (run date {TODAY_STR}). This file is overwritten on every run.",
                ""])
    sync_raw()
    df = build_long()
    log("## 6. Curated panels")
    log("")
    write_csv(panel_it_employment(df), PROCESSED / "india_it_employment_annual.csv")
    write_csv(panel_fresher(df), PROCESSED / "fresher_hiring_estimates.csv")
    write_csv(panel_grad_supply(df), PROCESSED / "graduate_supply_annual.csv")
    write_csv(panel_salary(df), PROCESSED / "fresher_salary_real.csv")
    g = panel_macro(df, "global")
    write_csv(g, PROCESSED / "macro_global_annual.csv")
    log(f"- `macro_global_annual.csv`: IMF WEO growth/inflation (observed to 2024, estimated 2025, projected "
        f"2026-27 as tagged by the source), FRED annual averages, Crunchbase VC, Gartner forecast vintages kept "
        f"separately, and year-end Fed/ECB policy levels read from decision dates (step function). Rows: {len(g)}.")
    i = panel_macro(df, "india")
    write_csv(i, PROCESSED / "macro_india_annual.csv")
    log(f"- `macro_india_annual.csv`: WDI (calendar-year BoP basis), IMF (fiscal-year basis for India; flagged), FRED "
        f"INR and Bank Rate, end-March Bank Rate/derived repo, RBI repo year-end 2025-26 only, Inc42 and Tracxn "
        f"startup funding as separate indicators (different trackers are not spliced), RBI software-exports survey, "
        f"PLFS annual youth unemployment. Rows: {len(i)}.")
    log("")
    log("## 7. Rules applied throughout")
    log("")
    for rule in [
        "No interpolation anywhere. Missing years stay missing; charts draw markers, not lines, across gaps.",
        "Ranges (e.g. '15000-20000') are stored as value_low/value_high and never averaged into a point.",
        "Definitions are not merged: NASSCOM pre/post GCC restatement, AICTE degree+diploma vs UG, EUS vs PLFS, "
        "PLFS usual status vs CWS, WDI calendar-year vs RBI/NASSCOM fiscal-year exports, Inc42 vs Tracxn funding.",
        "GCC headcount is inside the NASSCOM total from FY25 and is never added to it (no double counting).",
        "Statuses are carried from source rows; derived rows are marked `derived=True`.",
        "Grade-D rows are retained for transparency but flagged `grade_D_not_for_major_conclusions`.",
    ]:
        log(f"- {rule}")
    (LOGS).mkdir(parents=True, exist_ok=True)
    (LOGS / "data_collection_log.md").write_text("\n".join(LOG) + "\n", encoding="utf-8")
    print(f"observations_long: {len(df)} rows; panels written to {PROCESSED}")


if __name__ == "__main__":
    main()
