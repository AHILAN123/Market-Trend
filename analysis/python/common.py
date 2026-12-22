"""Shared paths, constants and helpers for the Market-Trend quantitative layer.

Everything here is deterministic and dependency-light so that every script in
analysis/python can import it.
"""
from __future__ import annotations

import calendar
import datetime as dt
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
NOTES_DIR = ROOT / "research" / "notes"
NOTES_DATA = ROOT / "data" / "raw" / "collection"
RAW = ROOT / "data" / "raw"
RAW_GLOBAL = RAW / "global"
RAW_INDIA = RAW / "india"
PROCESSED = ROOT / "data" / "processed"
METADATA = ROOT / "data" / "metadata"
FORECASTS = ROOT / "data" / "forecasts"
VALIDATION = ROOT / "data" / "validation"
OUTPUTS = ROOT / "analysis" / "outputs"
VIS = ROOT / "visualizations"
EVALS = ROOT / "evaluations"
LOGS = ROOT / "logs"
REGISTRY = ROOT / "research" / "source_registry"

# The research cut-off. Nothing dated after this may carry status "observed".
CUTOFF = pd.Timestamp("2026-12-22")
TODAY_STR = "2026-12-22"
CUTOFF_TEXT = f"{CUTOFF.day} {CUTOFF:%B %Y}"  # every page that shows the date takes it from here
FORECAST_DATE = "2026-12-18"  # when the 2027 forecasts were made; change it only if the forecast assumptions change

SCHEMA = [
    "series_id", "series_name", "geography", "period", "value", "unit", "status",
    "source_title", "source_org", "source_url", "source_grade", "access_date", "notes",
]
VALID_STATUS = {"observed", "estimated", "projected"}
VALID_GRADES = {"A", "B", "C", "D"}
CONFIDENCE_LEVELS = ["HIGH", "MODERATE", "LOW", "INSUFFICIENT EVIDENCE"]

# Files in the notes data folder that do NOT follow the observation schema.
NON_OBSERVATION_FILES = {"global_events.csv", "india_policy_timeline.csv"}
# Hand-entered subset that build_global_macro_finance.py already merges into
# global_macro_finance.csv. It is copied to raw for provenance but loaded only
# once (the dedupe step would catch it anyway).
SUBSET_FILES = {"global_macro_finance_manual.csv", "official_india_series.csv"}  # the second is inside india_world_panel.csv

# Which raw sub-folder each known file belongs to. Unknown future files are
# routed by name (anything containing "global" or "international" goes to
# global/, everything else to india/).
RAW_ROUTING = {
    "global_macro_finance.csv": "global",
    "global_macro_finance_manual.csv": "global",
    "global_events.csv": "global",
    "international_comparisons.csv": "global",
    "ai_automation.csv": "global",
    "india_it_gcc_startups.csv": "india",
    "india_macro_labour.csv": "india",
    "india_policy_timeline.csv": "india",
    "graduate_supply_outcomes.csv": "india",
    "sectors_consumer_public_ai.csv": "india",
    "sectors_industrial_deeptech.csv": "india",
    "current_2026_outlook_2027.csv": "india",
}


def route_raw(fname: str) -> str:
    if fname in RAW_ROUTING:
        return RAW_ROUTING[fname]
    low = fname.lower()
    return "global" if ("global" in low or "international" in low) else "india"


# --------------------------------------------------------------------------
# Period parsing
# --------------------------------------------------------------------------
MONTHS = {m.lower(): i for i, m in enumerate(calendar.month_abbr) if m}
MONTHS.update({m.lower(): i for i, m in enumerate(calendar.month_name) if m})
MON_RE = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*"


def _end_of_month(y: int, m: int) -> dt.date:
    return dt.date(y, m, calendar.monthrange(y, m)[1])


def _fy_end_year(token: str) -> int:
    """'2025' -> 2025, '25' -> 2025, '2024-25' -> 2025."""
    token = token.strip()
    if "-" in token:
        a, b = token.split("-", 1)
        a = int(a)
        b = int(b)
        if b < 100:
            b = (a // 100) * 100 + b
            if b < a:
                b += 100
        return b
    y = int(token)
    return y + 2000 if y < 100 else y


def _month_num(s: str) -> int:
    s = s.lower()[:3]
    return MONTHS[s]


def _paren_range(text: str):
    """Parse explicit month ranges inside parentheses, e.g. '(Jul-Sep 2026)',
    '(Sep 2026-Aug 2027)', '(Jun-2026)', '(Apr-Jun 2026)'."""
    m = re.search(rf"\(\s*{MON_RE}\s*(\d{{4}})?\s*[-–]\s*{MON_RE}[- ]?(\d{{4}})\s*\)", text)
    if m:
        m1 = _month_num(m.group(1))
        y2 = int(m.group(4))
        m2 = _month_num(m.group(3))
        y1 = int(m.group(2)) if m.group(2) else (y2 if m1 <= m2 else y2 - 1)
        return dt.date(y1, m1, 1), _end_of_month(y2, m2)
    m = re.search(rf"\(\s*{MON_RE}[- ](\d{{4}})\s*\)", text)
    if m:
        mo = _month_num(m.group(1))
        y = int(m.group(2))
        return None, _end_of_month(y, mo)
    return None


def parse_period(period: str, ay_series: bool = True) -> dict:
    """Normalise a free-text period into a sortable key.

    Returns a dict with period_type, period_start, period_end (ISO dates),
    year_key (decimal year of period_end, sortable), annual_label (CYyyyy /
    FYyyyy / AYyyyy-yy for annual periods, else ''), parse_flag ('' if clean,
    otherwise 'approximate' / 'unparsed' / 'range' etc.).

    ay_series: whether a 'YYYY-YY'-looking token in this series should be read
    as a split (academic/fiscal) year rather than a calendar month. Decided per
    series by the caller.
    """
    p = (period or "").strip()
    out = dict(period_type="unknown", period_start=None, period_end=None,
               annual_label="", parse_flag="")
    if not p:
        out["parse_flag"] = "empty"
        return _finish(out)

    approx = bool(re.search(r"~|early|mid|late|approx|recent|latest|by |through|to Mar|undated|unspecified|n\.d\.", p, re.I))

    # --- explicit parenthetical month range wins (Accenture FY, quarters) ---
    pr = _paren_range(p)

    # Quarter of Indian FY: 'Q2 FY27', 'Q2FY27 (Sep-2026)', 'Q3 FY2026-27', 'FY2026-27 Q3'
    m = re.search(r"Q([1-4])\s*FY\s*(\d{2,4}(?:-\d{2})?)", p) or re.search(r"FY\s*(\d{4}-\d{2})\s*Q([1-4])", p)
    if m and "CY" not in p:
        if m.re.pattern.startswith("Q"):
            q, fy = int(m.group(1)), _fy_end_year(m.group(2))
        else:
            fy, q = _fy_end_year(m.group(1)), int(m.group(2))
        start_m = 4 + 3 * (q - 1)
        y = fy - 1 if start_m <= 12 else fy
        if start_m > 12:
            start_m -= 12
        start = dt.date(y, start_m, 1)
        end_m = start_m + 2
        end = _end_of_month(y, end_m)
        if pr:  # company FY that is not Apr-Mar (e.g. Accenture)
            start = pr[0] or start
            end = pr[1]
        out.update(period_type="quarter_fy", period_start=start, period_end=end)
        if "cumulative" in p:
            out["parse_flag"] = "cumulative_to_quarter"
        return _finish(out)

    # Quarter of calendar year: '2025-Q3', '2026Q1', 'Q3CY2026', 'Q3 2026'
    m = re.search(r"(\d{4})\s*-?\s*Q([1-4])(?!\s*[-+])", p) or re.search(r"Q([1-4])\s*(?:CY)?\s*(\d{4})", p)
    if m and not re.search(r"Q\d-Q\d|\+|to", p):
        if m.re.pattern.startswith(r"(\d{4})"):
            y, q = int(m.group(1)), int(m.group(2))
        else:
            q, y = int(m.group(1)), int(m.group(2))
        start = dt.date(y, 3 * (q - 1) + 1, 1)
        end = _end_of_month(y, 3 * q)
        out.update(period_type="quarter_cy", period_start=start, period_end=end)
        return _finish(out)

    # Half of Indian FY: 'H1FY27', 'H1 FY27', 'FY2026-27 H1'
    m = re.search(r"H([12])\s*FY\s*(\d{2,4}(?:-\d{2})?)", p) or re.search(r"FY\s*(\d{4}-\d{2})\s*H([12])", p)
    if m:
        if m.re.pattern.startswith("H"):
            h, fy = int(m.group(1)), _fy_end_year(m.group(2))
        else:
            fy, h = _fy_end_year(m.group(1)), int(m.group(2))
        start = dt.date(fy - 1, 4, 1) if h == 1 else dt.date(fy - 1, 10, 1)
        end = dt.date(fy - 1, 9, 30) if h == 1 else dt.date(fy, 3, 31)
        out.update(period_type="half_fy", period_start=start, period_end=end)
        return _finish(out)

    # Multi-FY span 'FY2010-FY2024' or 'FY2024-FY2026 avg'
    m = re.search(r"FY(\d{4})\s*-\s*FY(\d{4})", p)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        out.update(period_type="multi_year", period_start=dt.date(a - 1, 4, 1), period_end=dt.date(b, 3, 31),
                   parse_flag="range")
        return _finish(out)

    # Indian fiscal year: 'FY2025', 'FY25', 'FY2024-25', 'FY2025 (revised)', 'FY27', 'FY2025/26'
    m = re.search(r"FY\s*(\d{4}-\d{2}|\d{4}|\d{2})(?!\d)", p)
    if m and "cap season" not in p:
        fy = _fy_end_year(m.group(1))
        start, end = dt.date(fy - 1, 4, 1), dt.date(fy, 3, 31)
        # 'FY2026 (Aug-2026)' ends after March, so August is the company's own year end (Accenture).
        # 'FY2026 (Dec-2025)' falls inside the Indian year, so December is only when it was reported.
        own_year_end = bool(pr and pr[0] is None and pr[1] > end)
        non_std = bool(pr and pr[0] is not None) or own_year_end
        if own_year_end:
            first = pr[1] + dt.timedelta(days=1)
            start, end = first.replace(year=first.year - 1), pr[1]
        elif non_std:  # e.g. Accenture 'FY27 (Sep 2026-Aug 2027)'
            start, end = pr[0], pr[1]
            out["parse_flag"] = "non_indian_fy"
        ambiguous = bool(re.search(r"FY\d{4}/\d{2}", p))
        if ambiguous:
            out["parse_flag"] = "ambiguous_fy"
        out.update(period_type="fiscal_year", period_start=start, period_end=end,
                   annual_label="" if (non_std or ambiguous) else f"FY{fy}")
        if approx:
            out["parse_flag"] = out["parse_flag"] or "approximate"
        return _finish(out)

    # US federal fiscal 'FY2027 cap season' (H-1B): Oct-Sep
    m = re.search(r"FY(\d{4}) cap season", p)
    if m:
        fy = int(m.group(1))
        out.update(period_type="us_fiscal_year", period_start=dt.date(fy - 1, 10, 1),
                   period_end=dt.date(fy, 9, 30), parse_flag="us_fy_cap_season")
        return _finish(out)

    # PLFS / EUS survey years 'PLFS 2017-18 (Jul-Jun)', 'EUS 2004-05'
    m = re.search(r"(PLFS|EUS)\s*(\d{4})-(\d{2})", p)
    if m:
        ey = _fy_end_year(f"{m.group(2)}-{m.group(3)}")
        out.update(period_type="survey_year", period_start=dt.date(ey - 1, 7, 1), period_end=dt.date(ey, 6, 30),
                   annual_label=f"AY{ey - 1}-{str(ey)[2:]}")
        return _finish(out)

    # Full ISO date '2026-12-04'
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", p)
    if m:
        d = dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        out.update(period_type="date", period_start=d, period_end=d)
        return _finish(out)

    # '31-Dec-2025'
    m = re.fullmatch(rf"(\d{{1,2}})-{MON_RE}-(\d{{4}})", p)
    if m:
        d = dt.date(int(m.group(3)), _month_num(m.group(2)), int(m.group(1)))
        out.update(period_type="date", period_start=d, period_end=d)
        return _finish(out)

    # Calendar year 'CY2024', 'CY2022 (to 8-Dec)'
    m = re.search(r"CY\s*(\d{4})", p)
    if m:
        y = int(m.group(1))
        out.update(period_type="calendar_year", period_start=dt.date(y, 1, 1), period_end=dt.date(y, 12, 31),
                   annual_label=f"CY{y}")
        if "(" in p:
            out["parse_flag"] = "partial_year"
            out["annual_label"] = ""
        return _finish(out)

    # Split year 'YYYY-YY' / 'YYYY/YY' (academic or fiscal) vs month 'YYYY-MM'
    m = re.fullmatch(r"(\d{4})[-/](\d{2})", p)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        is_split = (b == (a + 1) % 100)
        if is_split and (ay_series or b > 12 or "/" in p):
            ey = a + 1
            out.update(period_type="academic_year", period_start=dt.date(a, 7, 1), period_end=dt.date(ey, 6, 30),
                       annual_label=f"AY{a}-{str(ey)[2:]}")
            if "/" in p:
                out["parse_flag"] = "split_year_slash"
            return _finish(out)
        if 1 <= b <= 12:
            out.update(period_type="month", period_start=dt.date(a, b, 1), period_end=_end_of_month(a, b))
            return _finish(out)

    # Split year with season suffix '2026-27 season', '2024-25'
    m = re.match(r"(\d{4})-(\d{2})\b", p)
    if m and int(m.group(2)) == (int(m.group(1)) + 1) % 100:
        a = int(m.group(1))
        out.update(period_type="academic_year", period_start=dt.date(a, 7, 1), period_end=dt.date(a + 1, 6, 30),
                   parse_flag="season_or_qualified")
        return _finish(out)

    # Month-range 'Oct-Nov 2026', 'Jan-Nov 2026', 'Jul-Dec 2026'
    m = re.fullmatch(rf"{MON_RE}\s*-\s*{MON_RE}\s+(\d{{4}})", p)
    if m:
        y = int(m.group(3))
        out.update(period_type="month_range", period_start=dt.date(y, _month_num(m.group(1)), 1),
                   period_end=_end_of_month(y, _month_num(m.group(2))))
        return _finish(out)

    # Single month 'Nov 2026', 'Aug-2026', 'Dec 2025'
    m = re.fullmatch(rf"{MON_RE}[\s-](\d{{4}})", p)
    if m:
        y, mo = int(m.group(2)), _month_num(m.group(1))
        out.update(period_type="month", period_start=dt.date(y, mo, 1), period_end=_end_of_month(y, mo))
        return _finish(out)

    # Plain year '2024', possibly with qualifier '2026 (Oct-2025 vintage)'
    m = re.fullmatch(r"(\d{4})", p)
    if m:
        y = int(m.group(1))
        out.update(period_type="calendar_year", period_start=dt.date(y, 1, 1), period_end=dt.date(y, 12, 31),
                   annual_label=f"CY{y}")
        return _finish(out)
    m = re.match(r"(\d{4})\s*\((.*)\)$", p)
    if m and not re.search(r"\d{4}-\d{2}-\d{2} to", p):
        y = int(m.group(1))
        out.update(period_type="calendar_year", period_start=dt.date(y, 1, 1), period_end=dt.date(y, 12, 31),
                   parse_flag="qualified_year")
        if "vintage" in m.group(2):
            out["parse_flag"] = "forecast_vintage"
        return _finish(out)

    # Half calendar year '2026-H1', 'H1 2026'
    m = re.fullmatch(r"(\d{4})-?H([12])", p) or re.fullmatch(r"H([12])\s+(\d{4})", p)
    if m:
        if m.re.pattern.startswith(r"(\d{4})"):
            y, h = int(m.group(1)), int(m.group(2))
        else:
            h, y = int(m.group(1)), int(m.group(2))
        out.update(period_type="half_cy", period_start=dt.date(y, 1 if h == 1 else 7, 1),
                   period_end=dt.date(y, 6, 30) if h == 1 else dt.date(y, 12, 31))
        return _finish(out)

    # Generic fallback: take the years mentioned (range or single), flagged.
    years = [int(y) for y in re.findall(r"(?<!\d)(19\d{2}|20\d{2})(?!\d)", p)]
    months = re.findall(r"(?<!\d)(\d{4})-(\d{2})(?!\d)", p)
    if len(years) >= 2:
        a, b = min(years), max(years)
        start, end = dt.date(a, 1, 1), dt.date(b, 12, 31)
        if months:
            ma = [dt.date(int(y), int(mm), 1) for y, mm in months if 1 <= int(mm) <= 12]
            if ma:
                start = min(ma)
                end_c = max(ma)
                end = _end_of_month(end_c.year, end_c.month) if end_c.year == b else end
        full = re.findall(r"(\d{4}-\d{2}-\d{2})", p)
        if len(full) >= 2:
            start, end = dt.date.fromisoformat(full[0]), dt.date.fromisoformat(full[-1])
        out.update(period_type="range", period_start=start, period_end=end, parse_flag="range")
        return _finish(out)
    if len(years) == 1:
        y = years[0]
        out.update(period_type="approx_year", period_start=dt.date(y, 1, 1), period_end=dt.date(y, 12, 31),
                   parse_flag="approximate")
        if re.search(r"by\s+\d{4}", p):
            out["parse_flag"] = "target_year"
        return _finish(out)
    out["parse_flag"] = "unparsed"
    return _finish(out)


def _finish(out: dict) -> dict:
    s, e = out["period_start"], out["period_end"]
    out["period_start"] = s.isoformat() if s else ""
    out["period_end"] = e.isoformat() if e else ""
    out["year_key"] = round(e.year + (e.month - 1) / 12 + (e.day - 1) / 365, 4) if e else np.nan
    return out


def decide_ay_series(periods) -> bool:
    """A series reads 'YYYY-YY' tokens as split years if every such token is
    consistent with a split year (second part == first+1 mod 100)."""
    toks = [p for p in periods if re.fullmatch(r"\d{4}-\d{2}", str(p).strip())]
    if not toks:
        return True
    ok = [int(t[5:]) == (int(t[:4]) + 1) % 100 for t in toks]
    if all(ok):
        # A monthly series could contain '2011-12'; if the series also has
        # month tokens elsewhere it would have failed 'all(ok)'.
        return len(toks) > 1 or int(toks[0][5:]) > 12
    return False


def to_number(v) -> float:
    """Strict numeric conversion. Ranges like '15000-20000' and words return NaN
    (ranges are handled explicitly where needed, never silently averaged)."""
    if v is None:
        return np.nan
    s = str(v).strip().replace(",", "")
    if re.fullmatch(r"[-+]?\d+(\.\d+)?([eE][-+]?\d+)?", s):
        return float(s)
    return np.nan


def parse_range(v):
    """'15000-20000' -> (15000, 20000); '1300+' -> (1300, nan); '-30 to -35' -> (-35, -30)."""
    s = str(v).strip().replace(",", "")
    m = re.fullmatch(r"(-?\d+(?:\.\d+)?)\s*(?:-|to)\s*(-?\d+(?:\.\d+)?)", s)
    if m:
        a, b = float(m.group(1)), float(m.group(2))
        return (min(a, b), max(a, b))
    m = re.fullmatch(r"(\d+(?:\.\d+)?)\+", s)
    if m:
        return (float(m.group(1)), np.nan)
    x = to_number(s)
    return (x, x)


def event_start(text) -> pd.Timestamp:
    """Start of an event from its date text: '2022-11-30 onward', '2008-09 to 2009-12', '2010-2013', 'FY2019 to FY2026'."""
    t = str(text).strip()
    m = re.match(r"(\d{4})(?:-(0[1-9]|1[0-2])(?!\d)(?:-(\d{2})(?!\d))?)?", t)
    if m:
        return pd.Timestamp(int(m.group(1)), int(m.group(2) or 1), int(m.group(3) or 1))
    p = parse_period(t.split(" to ")[0].split(" (")[0].strip())
    return pd.Timestamp(p["period_start"]) if p["period_start"] else pd.NaT


def load_long() -> pd.DataFrame:
    path = PROCESSED / "observations_long.csv"
    df = pd.read_csv(path, dtype={"period": str, "value": str}, keep_default_na=False, na_values=[""])
    for c in df.columns:
        if df[c].dtype == object or str(df[c].dtype).startswith("str"):
            df[c] = df[c].fillna("")
    for c in ("value_num", "value_low", "value_high"):
        df[c] = pd.to_numeric(df[c].replace("", np.nan), errors="coerce")
    df["year_key"] = pd.to_numeric(df["year_key"], errors="coerce")
    return df


def series(df: pd.DataFrame, sid: str, **filters) -> pd.DataFrame:
    s = df[df["series_id"] == sid]
    for k, v in filters.items():
        s = s[s[k] == v]
    return s.sort_values("year_key")


def write_csv(df: pd.DataFrame, path: Path, **kw):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, **kw)
    return path


def md_table(df: pd.DataFrame, floatfmt: str = "{:,.3g}") -> str:
    """Minimal markdown table writer (avoids the optional tabulate dependency)."""
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (float, np.floating)):
                cells.append("" if pd.isna(v) else floatfmt.format(v))
            else:
                cells.append(str(v).replace("|", "/").replace("\n", " "))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)
