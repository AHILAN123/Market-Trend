"""Build the open-dataset release package in dataset_release/.

The release is a flat folder: cleaned CSVs, a dataset card (README.md),
excluded_series.csv and CHECKSUMS.sha256. scripts/huggingface_folder.py makes a
copy with the settings block that Hugging Face needs. It is regenerated from data/processed, data/metadata,
data/forecasts, research/source_registry and evaluations/.

Licensing and redistribution filter
-----------------------------------
* Raw API caches and bulk third-party data are never copied.
* Rows from scraped, paywalled or ToS-restricted platforms (Levels.fyi,
  Naukri/Info Edge, Indeed, LinkedIn, Glassdoor, Crunchbase, Tracxn, PitchBook,
  layoffs.fyi, The Ken, Mint, StockAnalysis, ...) are kept only as individual
  summary figures with their link, and are tagged `access_class =
  restricted_platform_summary`.
* A series taken in bulk from a proprietary dataset (more than ~20 points from
  one platform table, or an explicit rule below) is dropped and replaced by a
  pointer row in excluded_series.csv giving the reason and the URL. Derived
  rows computed from a dropped series are dropped too.

Every released data row carries source_url, source_grade (A-D) and status
(observed / estimated / projected). The output is deterministic: no run
timestamps are written, so CHECKSUMS.sha256 only changes when the data does.

Run:  .venv/bin/python analysis/python/build_dataset_release.py
"""
from __future__ import annotations

import hashlib
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CUTOFF, EVALS, FORECASTS, METADATA, PROCESSED, REGISTRY, ROOT, TODAY_STR  # noqa: E402

RELEASE = ROOT / "dataset_release"
VERSION = (ROOT / "VERSION").read_text().strip() if (ROOT / "VERSION").exists() else "1.0.0"
REPO = "https://github.com/AHILAN123/Market-Trend"
BLOB = REPO + "/blob/main/"
RAW = "https://raw.githubusercontent.com/AHILAN123/Market-Trend/main/dataset_release/"
TITLE = "Market-Trend: India CS Graduate Job Market Evidence, 2010-2027"
GRADE_ORDER = {"A": 0, "B": 1, "C": 2, "D": 3}
THRESHOLD = 20  # max points one restricted platform table may contribute before the series is dropped
GENERATED = {"README.md", "CHECKSUMS.sha256"}  # written by this script; other non-CSV files are hand-written

# --------------------------------------------------------------------------
# Restricted platforms (scraped, paywalled or ToS-restricted). Matched against
# source_url + source_org (+ source_title where present), case-insensitive.
# --------------------------------------------------------------------------
RESTRICTED = [
    ("Levels.fyi", r"levels\.fyi"),
    ("Naukri / Info Edge", r"naukri\.com|info ?edge|jobspeak|(?<![a-z])naukri(?!mitra)"),
    ("Indeed / Hiring Lab", r"indeed|hiring-lab|hiringlab"),
    ("LinkedIn", r"linkedin"),
    ("Glassdoor", r"glassdoor"),
    ("Crunchbase", r"crunchbase"),
    ("Tracxn", r"tracxn"),
    ("PitchBook", r"pitchbook"),
    ("layoffs.fyi", r"layoffs\.fyi"),
    ("The Ken", r"the-ken\.com|\bthe ken\b"),
    ("Mint (paywall)", r"livemint|\bmint\b"),
    ("Moneycontrol (paywall)", r"moneycontrol"),
    ("Bloomberg (paywall)", r"bloomberg"),
    ("CB Insights", r"cb ?insights|cbinsights"),
    ("StockAnalysis.com", r"stockanalysis"),
    ("TrueUp", r"trueup"),
    ("Blind", r"teamblind|\bblind\b"),
    ("foundit / AmbitionBox", r"foundit|ambitionbox"),
    ("Nasdaq index data (copyrighted, hosted on FRED)", r"nasdaqcom"),
]
RESTRICTED_RE = [(name, re.compile(p, re.I)) for name, p in RESTRICTED]

# Explicit exclusion rules (bulk series). The generic >THRESHOLD rule is applied
# on top of these.
EXCLUDE_RULES = [
    dict(rule_id="X1", category="licensing", platform="Indeed / Hiring Lab",
         url=r"github\.com/hiring-lab",
         reason=("Bulk monthly Indeed Job Postings Index series (software development postings) taken from Indeed "
                 "Hiring Lab's job_postings_tracker repository. More than 20 points per platform table; this is a "
                 "proprietary postings dataset, so the series is not redistributed. Individual figures quoted in "
                 "Hiring Lab blog posts remain in the release."),
         how=("Download the series directly from Indeed Hiring Lab (job_postings_tracker) under Indeed's own terms; "
              "the analysis in the source repository used the software-development index, Feb 2020 = 100.")),
    dict(rule_id="X2", category="licensing", platform="StockAnalysis.com",
         url=r"stockanalysis\.com/(stocks|quote)/.*/employees",
         reason=("Annual company headcount histories read from StockAnalysis.com employee pages (an aggregator "
                 "whose terms restrict copying and redistribution). Together they exceed 20 points from one "
                 "proprietary database, so the series and the net additions derived from them are not "
                 "redistributed."),
         how=("The underlying figures are public in each company's annual report / Form 20-F / 10-K; re-source "
              "them from the filings (contributions welcome).")),
    dict(rule_id="X3", category="licensing", platform="Nasdaq index data (copyrighted, hosted on FRED)",
         url=r"NASDAQCOM",
         reason=("NASDAQ Composite index annual averages and year-end levels computed from the FRED series "
                 "NASDAQCOM. FRED states the series is copyrighted by Nasdaq and may not be reproduced without "
                 "permission, so the series is not redistributed."),
         how="Retrieve NASDAQCOM from FRED under its terms and aggregate to annual averages / year-end levels."),
]
# Excluded for verification, not licensing: a single-source claim that the
# project itself keeps out of every model input.
VERIFY_EXCLUDE = [
    dict(rule_id="V1", category="verification", platform="-", series_ids={"NVDA_CEO"},
         reason=("Single-source, unverified claim (reported Nvidia CEO resignation, 12 Nov 2026) found in one "
                 "research stream only and contradicted on magnitude elsewhere. The project never uses it as an "
                 "input; it is documented in contradictory_evidence_register.csv (C10) instead of being released "
                 "as an observation."),
         how="See contradictory_evidence_register.csv row C10 and event IE12 (graded INSUFFICIENT EVIDENCE)."),
]

OPEN_STATS = re.compile(
    r"imf\.org|worldbank\.org|fred\.stlouisfed\.org|newyorkfed\.org|federalreserve\.gov|ec\.europa\.eu|"
    r"ecb\.europa\.eu|bls\.gov|census\.gov|ilo\.org|oecd|rbi\.org\.in|mospi|pib\.gov\.in|dge\.gov\.in|"
    r"\.gov(/|$)|\.gov\.in|\.nic\.in|\.gov\.uk|aiu\.ac\.in|aishe|uscis\.gov|sec\.gov|stats\.govt|abs\.gov\.au|"
    r"statcan\.gc\.ca|destatis|insee\.fr|data\.gov", re.I)

NOTE_FOR_FILE = {
    "ai_automation.csv": "research/notes/ai_automation_entry_level.md",
    "india_it_gcc_startups.csv": "research/notes/india_it_gcc_startups.md",
    "india_macro_labour.csv": "research/notes/india_macro_policy_labour.md",
    "india_policy_timeline.csv": "research/notes/india_macro_policy_labour.md",
    "international_comparisons.csv": "research/notes/international_labour_markets.md",
    "global_macro_finance.csv": "research/notes/global_macro_finance_transmission.md",
    "global_macro_finance_manual.csv": "research/notes/global_macro_finance_transmission.md",
    "global_events.csv": "research/notes/global_macro_finance_transmission.md",
    "sectors_consumer_public_ai.csv": "research/notes/sectors_consumer_public_ai.md",
    "sectors_industrial_deeptech.csv": "research/notes/sectors_industrial_deeptech.md",
    "current_2026_outlook_2027.csv": "research/notes/current_2026_outlook_2027_structural_breaks.md",
    "graduate_supply_outcomes.csv": "research/notes/graduate_supply_outcomes.md",
}
DERIVED_URL = BLOB + "analysis/python/build_datasets.py"
FORECAST_URL = BLOB + "analysis/python/forecast_2027.py"
REGISTER_URL = BLOB + "evaluations/contradictory_evidence_register.csv"

# Contradictions register: one URL per claim, looked up in the observation
# table / research notes. Claim B may have no URL (absence of corroboration).
REGISTER_URLS = {
    "C01": ("https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21",
            "https://news.outsourceaccelerator.com/indian-it-giants-fresh-grads-fy25/"),
    "C02": ("https://www.businessinsider.in/careers/news/tech-industry-in-india-hits-254-bn-in-revenue-in-fy24-adds-60k-employees/articleshow/107755597.cms",
            "https://yourstory.com/enterprise-story/2026/02/india-tech-industry-revenue-to-touch-315-billion-in-fy26-nasscom"),
    "C03": ("https://yourstory.com/enterprise-story/2025/08/bfsi-gccs-in-india-to-touch-125-billion-in-value",
            "https://cxotoday.com/media-coverage/india-gccs-shift-from-hiring-to-role-adjacent-reskilling-to-build-ai-talent-quess-corp/"),
    "C04": ("https://newsonair.gov.in/india-accounts-for-20-of-global-semiconductor-design-workforce-says-meity/",
            "https://analyticsindiamag.com/ai-hirings/indias-electronics-engineers-face-new-hiring-realities"),
    "C05": ("https://fortune.com/2025/12/24/trumps-100000-h-1b-visa-application-fee-upheld-by-judge/",
            "https://www.foley.com/insights/publications/2026/06/immigration-now-at-least-for-a-while-costs-less-federal-court-blocks-100k-fee-for-h-1b-visas/"),
    "C06": ("https://www.policyedge.in/p/indias-growth-forecast-holds-at-7-as-energy-shock-divides-global-outlook",
            "https://www.businesstoday.in/latest/economy/story/imf-trims-indias-2026-growth-forecast-to-6-4-raises-2027-outlook-to-6-7-541744-2026-07-08"),
    "C07": (REGISTER_URL,
            "https://blog.google/intl/en-in/company-news/our-first-ai-hub-in-india-powered-by-a-15-billion-investment/"),
    "C08": ("https://glorytecks.com/blog/tech-jobs-in-india-2027-what-the-hiring-data-says",
            "https://cxotoday.com/media-coverage/india-gccs-shift-from-hiring-to-role-adjacent-reskilling-to-build-ai-talent-quess-corp/"),
    "C09": ("https://wheebox.com/assets/pdf/ISR_Report_2024.pdf",
            "https://docs.avantifellows.org/analyses/plfs/entry/engineering/"),
    "C10": ("https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm", ""),
    "C11": ("https://www.businesstoday.in/markets/stocks/story/tcs-adds-4258-employees-in-q2-marks-third-quarter-of-headcount-addition-560460-2026-10-08",
            "https://glorytecks.com/blog/tech-jobs-in-india-2027-what-the-hiring-data-says"),
    "C12": ("https://lapaasvoice.com/indian-it-companies-add-16055-employees-in-h1fy27",
            "https://lapaasvoice.com/tcs-infosys-hcltech-wipro-and-tech-mahindra-add-13918-employees-in-q2-fy27"),
    "C13": ("https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm",
            "https://tmv.in/article/india-job-market-shifts-towards-ai-skills-as-it-hiring-falls-5-report-reveals"),
    "C14": ("https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/",
            "https://techcrunch.com/2025/12/27/india-startup-funding-hits-11b-in-2025-as-investors-grow-more-selective"),
    "C15": ("https://news.careers360.com/btech-engineering-college-aicte-data-course-placement-admission-graduation-aishe-vacant-seats",
            "https://educationpost.in/news/education/aicte-data-shows-btech-seat-enrolment-hits-eightyear-high-as-computer-science-drives-growth"),
    "C16": ("https://www.angelone.in/news/economy/pm-vbry-registers-60-lakh-first-time-employees-since-august-2025-more-than-18-lakh-women-benefit",
            ""),
    "C17": ("https://stockanalysis.com/stocks/ctsh/employees/", ""),
}


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def s(x) -> str:
    return "" if x is None or (isinstance(x, float) and np.isnan(x)) or pd.isna(x) else str(x)


def platform_of(*texts) -> str:
    t = " ".join(s(x) for x in texts)
    for name, rx in RESTRICTED_RE:
        if rx.search(t):
            return name
    return ""


def access_class(url: str, platform: str) -> str:
    if platform:
        return "restricted_platform_summary"
    if not url or url.startswith(REPO):
        return "project_derived"
    if OPEN_STATS.search(url):
        return "open_statistics"
    return "cited_public_source"


def url_type(url: str) -> str:
    return "project" if s(url).startswith(REPO) else ("external" if s(url) else "")


def worst(grades) -> str:
    g = [x for x in grades if x in GRADE_ORDER]
    return max(g, key=GRADE_ORDER.get) if g else ""


def grades_in(text: str, lead_only=False) -> list[str]:
    text = s(text)
    if lead_only:  # e.g. "A (FRED); B (Crunchbase); C (Inc42)" -> A, B, C
        out = []
        for seg in text.split(";"):
            m = re.match(r"\s*([A-D](?:\s*/\s*[A-D])*)\b", seg)
            if m:
                out += re.findall(r"[A-D]", m.group(1))
        return out
    out = []
    for m in re.finditer(r"\(([A-D](?:\s*/\s*[A-D])*)(?:[,;][^)]*)?\)", text):
        out += re.findall(r"[A-D]", m.group(1))
    out += [a or b for a, b in re.findall(r"\b([A-D])-grade\b|grade ([A-D])\b", text)]
    return out


def first_date(text: str):
    t = s(text)
    m = re.search(r"(?:FY\s?)?(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", t)
    if not m:
        return pd.NaT
    y, mo, d = int(m.group(1)), int(m.group(2) or 1), int(m.group(3) or 1)
    if t[m.start():m.start() + 2].upper() == "FY":
        return pd.Timestamp(y - 1, 4, 1)
    try:
        return pd.Timestamp(y, mo, d)
    except ValueError:
        return pd.Timestamp(y, 1, 1)


def modal(series: pd.Series, worse_on_tie=True) -> str:
    v = series.dropna().astype(str)
    v = v[v != ""]
    if v.empty:
        return ""
    c = v.value_counts()
    top = c[c == c.max()].index.tolist()
    return worst(top) if worse_on_tie and all(t in GRADE_ORDER for t in top) else sorted(top)[0]


# --------------------------------------------------------------------------
# 1. observations + exclusion decisions
# --------------------------------------------------------------------------
def build_observations():
    o = pd.read_csv(PROCESSED / "observations_long.csv")
    o["platform"] = [platform_of(u, org, t, sid) for u, org, t, sid in
                     zip(o["source_url"], o["source_org"], o["source_title"], o["series_id"])]
    o["exclusion_rule"] = ""
    for rule in EXCLUDE_RULES:
        m = o["source_url"].fillna("").str.contains(rule["url"], case=False, regex=True) & (o["exclusion_rule"] == "")
        o.loc[m, "exclusion_rule"] = rule["rule_id"]
    for rule in VERIFY_EXCLUDE:
        o.loc[o["series_id"].isin(rule["series_ids"]) & (o["exclusion_rule"] == ""), "exclusion_rule"] = rule["rule_id"]
    # Generic bulk rule: a restricted platform contributing > THRESHOLD points
    # from one table (same URL) or one series is dropped.
    r = o[(o["platform"] != "") & (o["exclusion_rule"] == "")]
    by_url = r.groupby("source_url").size()
    by_sid = r.groupby(["platform", "series_id"]).size()
    bulk_urls = set(by_url[by_url > THRESHOLD].index)
    bulk_sids = {sid for (_, sid), n in by_sid.items() if n > THRESHOLD}
    m = (o["exclusion_rule"] == "") & (o["platform"] != "") & (o["source_url"].isin(bulk_urls) | o["series_id"].isin(bulk_sids))
    o.loc[m, "exclusion_rule"] = "X0"
    return o


def excluded_pointer_rows(o: pd.DataFrame) -> list[dict]:
    rules = {r["rule_id"]: r for r in EXCLUDE_RULES + VERIFY_EXCLUDE}
    rules["X0"] = dict(rule_id="X0", category="licensing", platform="",
                       reason=f"Restricted-platform series with more than {THRESHOLD} points from one table; bulk "
                              "proprietary data are not redistributed.",
                       how="Obtain from the platform under its own terms.")
    rows = []
    ex = o[o["exclusion_rule"] != ""]
    for (rid, sid, url), g in ex.groupby(["exclusion_rule", "series_id", "source_url"], sort=True, dropna=False):
        rule = rules[rid]
        per = g.sort_values("period_start")
        rows.append(dict(
            series_id=sid, series_name=s(g["series_name"].iloc[0]), geography=s(g["geography"].iloc[0]),
            unit=s(g["unit"].iloc[0]), n_points_excluded=len(g),
            period_first=s(per["period"].iloc[0]), period_last=s(per["period"].iloc[-1]),
            platform=rule["platform"] or s(g["platform"].iloc[0]), source_org=s(g["source_org"].iloc[0]),
            source_url=s(url), source_grade=modal(g["source_grade"]), status=modal(g["status"], False),
            exclusion_rule=rid, exclusion_category=rule["category"], reason=rule["reason"],
            how_to_obtain=rule["how"], found_in="observations_long.csv"))
    return rows


def finish_obs(o: pd.DataFrame) -> pd.DataFrame:
    rel = o[o["exclusion_rule"] == ""].copy()
    blank = rel["source_url"].isna() | (rel["source_url"].astype(str).str.strip() == "")
    rel.loc[blank, "source_url"] = rel.loc[blank, "source_file"].map(lambda f: BLOB + NOTE_FOR_FILE.get(f, "research/notes"))
    rel["source_url_type"] = rel["source_url"].map(url_type)
    rel["access_class"] = [access_class(u, p) for u, p in zip(rel["source_url"], rel["platform"])]
    rel = rel.drop(columns=["exclusion_rule"])
    return rel.reset_index(drop=True)


# --------------------------------------------------------------------------
# 2. curated panels
# --------------------------------------------------------------------------
def panel_period_start(df: pd.DataFrame, obs_start: dict) -> pd.Series:
    out = []
    for _, r in df.iterrows():
        oid = s(r.get("obs_id"))
        if oid and oid in obs_start and pd.notna(obs_start[oid]):
            out.append(pd.Timestamp(obs_start[oid]))
            continue
        if "fiscal_year" in r and s(r["fiscal_year"]):
            out.append(pd.Timestamp(int(float(r["fiscal_year"])) - 1, 4, 1))
        elif "calendar_year" in r and s(r["calendar_year"]):
            out.append(pd.Timestamp(int(float(r["calendar_year"])), 1, 1))
        elif "ay_end_year" in r and s(r["ay_end_year"]):
            out.append(pd.Timestamp(int(float(r["ay_end_year"])) - 1, 7, 1))
        elif "year" in r and s(r["year"]):
            out.append(pd.Timestamp(int(float(r["year"])), 1, 1))
        elif "period" in r:
            out.append(first_date(r["period"]))
        else:
            out.append(pd.NaT)
    return pd.Series(out, index=df.index)


def filter_panel(name: str, df: pd.DataFrame, excluded_ids: set, pointers: list) -> pd.DataFrame:
    df = df.copy()
    url = df["source_url"].fillna("").astype(str)
    drop = pd.Series(False, index=df.index)
    if "obs_id" in df:
        drop |= df["obs_id"].fillna("").astype(str).isin(excluded_ids)
    for rule in EXCLUDE_RULES:
        drop |= url.str.contains(rule["url"], case=False, regex=True)
    # Derived rows computed from a dropped level series are dropped too.
    if name == "india_it_employment_annual" and drop.any():
        lv = df[drop & df["indicator"].str.startswith("headcount_")]
        gone = {(i.replace("headcount_", ""), p) for i, p in zip(lv["indicator"], lv["period"])}

        def prev(p):
            m = re.match(r"([A-Z]+)(\d{4})$", s(p))
            return f"{m.group(1)}{int(m.group(2)) - 1}" if m else ""

        dep = pd.Series(False, index=df.index)
        for i, r in df.iterrows():
            ind, p = s(r["indicator"]), s(r["period"])
            if ind.startswith("net_additions_"):
                c = ind.replace("net_additions_", "")
                dep[i] = (c, p) in gone or (c, prev(p)) in gone
            elif ind == "headcount_top3_TCS_Infosys_Wipro":
                dep[i] = any((c, p) in gone for c in ("TCS", "Infosys", "Wipro"))
        dep &= ~drop
        for ind, g in df[dep].groupby("indicator"):
            pointers.append(dict(
                series_id=ind, series_name=f"{ind} (derived in {name}.csv)", geography="", unit=s(g["unit"].iloc[0]),
                n_points_excluded=len(g), period_first=s(g["period"].iloc[0]), period_last=s(g["period"].iloc[-1]),
                platform="StockAnalysis.com", source_org="derived", source_url=DERIVED_URL,
                source_grade=modal(g["source_grade"]), status=modal(g["status"], False), exclusion_rule="X2",
                exclusion_category="licensing",
                reason=("Derived by this project (differences or sums) from company headcount levels that are "
                        "excluded under rule X2; releasing the derived values would reconstruct the excluded series."),
                how_to_obtain="Recompute from company filings once the levels are re-sourced.",
                found_in=f"{name}.csv"))
        drop |= dep
    df = df[~drop].copy()
    blank = df["source_url"].isna() | (df["source_url"].astype(str).str.strip() == "")
    df.loc[blank, "source_url"] = DERIVED_URL
    df["source_url_type"] = df["source_url"].map(url_type)
    df["platform"] = [platform_of(u, org) for u, org in zip(df["source_url"], df["source_org"])]
    df["access_class"] = [access_class(u, p) for u, p in zip(df["source_url"], df["platform"])]
    return df.reset_index(drop=True)


# --------------------------------------------------------------------------
# 3. matrices, forecasts, registry, dictionary, contradictions
# --------------------------------------------------------------------------
def build_events():
    e = pd.read_csv(PROCESSED / "event_impact_matrix.csv")
    g = []
    for q in e["evidence_quality"]:
        gs = grades_in(q, lead_only=True)
        g.append(worst(gs) if gs else "D")
    e["source_grade"] = g
    e["grade_basis"] = ["weakest grade listed in evidence_quality" if grades_in(q, True)
                        else "no graded evidence collected; set to D" for q in e["evidence_quality"]]
    starts = e["date"].map(first_date)
    e["status"] = np.where(e["event_id"].str.startswith("F") | (starts > CUTOFF), "projected", "observed")
    blank = e["source_url"].isna() | (e["source_url"].astype(str).str.strip() == "")

    def note(eid):
        if eid.startswith("GE"):
            return BLOB + NOTE_FOR_FILE["global_events.csv"]
        if eid.startswith("IP"):
            return BLOB + NOTE_FOR_FILE["india_policy_timeline.csv"]
        return BLOB + NOTE_FOR_FILE["current_2026_outlook_2027.csv"]

    e.loc[blank, "source_url"] = e.loc[blank, "event_id"].map(note)
    e["source_url_type"] = e["source_url"].map(url_type)
    t = pd.read_csv(PROCESSED / "global_india_transmission_matrix.csv")
    t = t.merge(e[["event_id", "source_grade", "status"]], on="event_id", how="left")
    blank = t["source_url"].isna() | (t["source_url"].astype(str).str.strip() == "")
    t.loc[blank, "source_url"] = t.loc[blank, "event_id"].map(note)
    t["source_url_type"] = t["source_url"].map(url_type)
    return e, t


def build_scenarios():
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    gr = []
    for _, r in sc.iterrows():
        gs = grades_in(" ".join(s(r[c]) for c in ("indicator", "sources", "assumptions")))
        gr.append(worst(gs) if gs else "C")
    sc["source_grade"] = gr
    sc["grade_basis"] = "weakest grade cited in sources/assumptions (default C when none is cited)"
    sc["status"] = "projected"
    sc["source_url"] = FORECAST_URL
    sc["source_url_type"] = "project"
    return sc


def build_fresher_and_supply(obs_all: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """The firm-by-firm fresher forecast, its plans-vs-results check, and the graduate-supply forecast."""
    notes = "https://github.com/AHILAN123/Market-Trend/blob/main/research/notes/firms_it_services.md"
    firms = pd.read_csv(FORECASTS / "firm_fresher_forecast.csv")
    plans = pd.read_csv(FORECASTS / "company_plans_vs_actual.csv").assign(status="observed")
    for t in (firms, plans):
        t["source_grade"], t["source_url"], t["source_url_type"] = "C", notes, "project"
        t["grade_basis"] = "weakest grade among the company figures used (A-C); each figure is in observations.csv"
    sup = pd.read_csv(FORECASTS / "cs_graduate_supply_forecast.csv")
    aishe = obs_all[obs_all["series_id"] == "GOI_AISHE_UG_COMPENG_OUTTURN"].set_index("period")
    seen = sup["status"] == "observed"
    sup["source_grade"] = "A"
    sup["source_url"] = sup["academic_year"].map(aishe["source_url"]).where(seen, FORECAST_URL)
    sup["source_url_type"] = np.where(seen, "external", "project")
    sup["grade_basis"] = np.where(seen, "AISHE, Ministry of Education", "projection from grade-A inputs; the projection itself is rated MODERATE")
    return {"firm_fresher_forecast": firms, "company_plans_vs_actual": plans, "cs_graduate_supply_forecast": sup}


def build_iit_placements(obs: pd.DataFrame) -> pd.DataFrame:
    """One row per IIT per year: what each IIT reported for a question in Parliament, side by side."""
    d = obs[obs["source_file"] == "iit_placements_parliament.csv"].copy()
    d["institute"] = d["series_name"].str.split(":").str[0]
    d["column"] = np.where(d["series_id"].str.contains("_reg"), "students_registered", "students_placed")
    d = d[~d["series_id"].str.endswith("_pct")]
    wide = d.pivot(index=["institute", "period"], columns="column", values="value_num").astype(int)
    first = d.drop_duplicates(["institute", "period"]).set_index(["institute", "period"])
    wide = wide[["students_registered", "students_placed"]].join(first[["status", "source_grade", "source_url", "source_url_type", "notes"]])
    wide.insert(2, "placed_pct", (wide["students_placed"] / wide["students_registered"] * 100).round(1))
    wide = wide.reset_index().rename(columns={"period": "academic_year"})
    order = (wide["institute"] != "All 23 IITs").rename("o")
    return wide.assign(o=order).sort_values(["o", "institute", "academic_year"]).drop(columns="o").reset_index(drop=True)


def build_own_work() -> dict[str, pd.DataFrame]:
    """Three small tables written by this project: a ratio, the answered questions and the dated predictions."""
    jobs = pd.read_csv(PROCESSED / "jobs_per_100_graduates.csv").rename(columns={"status": "graduates_status"})
    jobs["status"] = np.where(jobs["graduates_status"] == "projected", "projected", "estimated")
    jobs["source_grade"] = "C"
    jobs["grade_basis"] = "weakest grade among the company figures used; graduates are grade A up to FY2025"
    jobs["source_url"] = BLOB + "analysis/python/make_charts.py"

    q = pd.read_csv(ROOT / "Questions" / "questions.csv", keep_default_na=False)
    pages = q["evidence_file"].map(lambda f: [BLOB + x.strip() for x in f.split(";") if x.strip()])
    asked = pd.DataFrame({
        "id": q["id"], "topic": q["topic"], "question": q["question"], "answer": q["answer"], "our_view": q["our_take"],
        "confidence": q["confidence"], "asked_on": q["asked_on"], "evidence_pages": pages.map(" ; ".join),
        "status": "estimated", "source_grade": "C",
        "grade_basis": "set to C for the whole table: these are our short answers. Each evidence page gives the grade of every number",
        "source_url": pages.map(lambda p: p[0] if p else BLOB + "Questions/README.md")})

    bets = pd.read_csv(FORECASTS / "bets_2027.csv")
    bets["status"], bets["source_grade"] = "projected", "D"
    bets["grade_basis"] = "our own judgement, not evidence"
    bets["source_url"] = BLOB + "thinking.md#9-our-bets-for-2027"
    out = {"jobs_per_100_graduates": jobs, "questions_answered": asked, "bets_2027": bets}
    for t in out.values():
        t["source_url_type"] = "project"
    return out


def build_backtesting(obs_all: pd.DataFrame, excluded_sids: set, panel_raw: pd.DataFrame):
    import forecast_2027 as f27
    bt = pd.read_csv(FORECASTS / "forecast_backtesting.csv")
    spec = {d["key"]: d for d in f27.SERIES}
    urls, grades, inrel, sids = [], [], [], []
    for key in bt["series"]:
        d = spec.get(key)
        if d is None:
            urls.append(FORECAST_URL); grades.append("C"); inrel.append(True); sids.append("")
            continue
        if d["source"] == "panel":
            src = panel_raw[panel_raw["indicator"] == d["sid"]]
            excluded = src["source_url"].fillna("").str.contains("|".join(r["url"] for r in EXCLUDE_RULES), regex=True).any()
        else:
            src = obs_all[obs_all["series_id"] == d["sid"]]
            excluded = d["sid"] in excluded_sids
        u = src["source_url"].dropna()
        urls.append(u.value_counts().index[0] if len(u) else FORECAST_URL)
        grades.append(worst(src["source_grade"].dropna().tolist()) or "C")
        inrel.append(not excluded)
        sids.append(d["sid"])
    bt["underlying_series_id"] = sids
    bt["source_url"] = urls
    bt["source_grade"] = grades
    bt["status"] = "estimated"
    bt["underlying_series_in_release"] = inrel
    bt["source_url_type"] = bt["source_url"].map(url_type)
    return bt


def build_registry(obs: pd.DataFrame, unverified_urls: set[str]):
    """`obs` is the released observations table: counts must describe what is actually in the release."""
    r = pd.read_csv(REGISTRY / "source_registry.csv").rename(columns={"url": "source_url", "grade": "source_grade"})
    pairs = obs[["source_url", "status"]].dropna()
    mix = pairs.groupby("source_url")["status"].agg(lambda x: ";".join(f"{k}:{v}" for k, v in x.value_counts().sort_index().items()))
    dom = pairs.groupby("source_url")["status"].agg(lambda x: modal(x, False))
    r["status"] = r["source_url"].map(dom).fillna("observed")
    r["status_mix"] = r["source_url"].map(mix).fillna("")
    r["status_basis"] = np.where(r["source_url"].isin(dom.index), "most common status of the rows citing this source",
                                 "no released row cites this URL; status of the source document itself")
    excl = r["source_url"].fillna("").str.contains("|".join(x["url"] for x in EXCLUDE_RULES), case=False, regex=True)
    r["in_release"] = ~excl
    r.loc[excl, "key_findings"] = "Bulk series excluded from this release; see excluded_series.csv"
    unv = r["source_url"].isin(unverified_urls)
    r.loc[unv, "in_release"] = False
    r.loc[unv, "source_grade"] = "D"
    r.loc[unv, ["key_findings", "title"]] = "Unverified claim, not used or released; see contradictory_evidence_register.csv"
    r["platform"] = [platform_of(u, org) for u, org in zip(r["source_url"], r["organisation"])]
    r["access_class"] = [access_class(s(u), p) for u, p in zip(r["source_url"], r["platform"])]
    r["source_url_type"] = r["source_url"].map(url_type)
    return r


def build_dictionary(obs_rel: pd.DataFrame):
    d = pd.read_csv(METADATA / "data_dictionary.csv")
    d = d[d["variable"].isin(obs_rel["series_id"])].copy()
    g = obs_rel.groupby("series_id")
    d["n_obs_in_release"] = d["variable"].map(g.size())
    d["source_url"] = d["variable"].map(g["source_url"].agg(lambda x: " ; ".join(sorted(set(x.dropna())))))
    d["source_grade"] = d["variable"].map(g["source_grade"].agg(modal))
    d["status"] = d["variable"].map(g["status"].agg(lambda x: modal(x, False)))
    d["n_urls"] = d["source_url"].str.count(" ; ") + 1
    return d.reset_index(drop=True)


def build_register():
    c = pd.read_csv(EVALS / "contradictory_evidence_register.csv").rename(columns={"status": "resolution_status"})
    c["source_grade"] = [worst(grades_in_simple(a) + grades_in_simple(b)) or "D" for a, b in zip(c["grade_a"], c["grade_b"])]
    c["status"] = "estimated"
    c["source_url"] = c["id"].map(lambda i: REGISTER_URLS.get(i, (REGISTER_URL, ""))[0])
    c["source_url_b"] = c["id"].map(lambda i: REGISTER_URLS.get(i, ("", ""))[1])
    c["source_url_type"] = c["source_url"].map(url_type)
    return c


def grades_in_simple(text) -> list[str]:
    return re.findall(r"\b([A-D])\b", s(text))


# --------------------------------------------------------------------------
# 4. validation
# --------------------------------------------------------------------------
VALUE_COLS = ["value", "value_num", "value_low", "value_high", "nominal_lpa", "p50"]


def validate(tables: dict[str, pd.DataFrame], starts: dict[str, pd.Series], folder: Path) -> list[str]:
    errs = []
    for name, df in tables.items():
        path = folder / f"{name}.csv"
        try:
            back = pd.read_csv(path)
        except Exception as ex:  # noqa: BLE001
            errs.append(f"{name}: does not parse ({ex})")
            continue
        if len(back) != len(df):
            errs.append(f"{name}: row count changed on re-read")
        for col in ("source_url", "source_grade", "status"):
            if col not in back:
                errs.append(f"{name}: missing column {col}")
        if not {"source_url", "source_grade", "status"} <= set(back.columns):
            continue
        has_val = pd.Series(True, index=back.index)
        vc = [c for c in VALUE_COLS if c in back]
        if vc:
            has_val = back[vc].notna().any(axis=1)
        empty = back["source_url"].isna() | (back["source_url"].astype(str).str.strip() == "")
        if (empty & has_val).any():
            errs.append(f"{name}: {(empty & has_val).sum()} rows with a value but no source_url")
        bad_g = ~back["source_grade"].isin(list(GRADE_ORDER))
        if bad_g.any():
            errs.append(f"{name}: {bad_g.sum()} rows with source_grade outside A-D")
        bad_s = ~back["status"].isin(["observed", "estimated", "projected"])
        if bad_s.any():
            errs.append(f"{name}: {bad_s.sum()} rows with invalid status")
        if name in starts:
            st = pd.to_datetime(starts[name], errors="coerce").reset_index(drop=True)
            late = (back["status"] == "observed") & (st > CUTOFF)
            if late.any():
                errs.append(f"{name}: {late.sum()} 'observed' rows dated after {TODAY_STR}")
        if "platform" in back:
            r = back[back["platform"].fillna("") != ""]
            bulk = r.groupby("source_url").size()
            if (bulk > THRESHOLD).any():
                errs.append(f"{name}: restricted-platform URL with > {THRESHOLD} rows: {list(bulk[bulk > THRESHOLD].index)}")
    return errs


# --------------------------------------------------------------------------
# 5. dataset card
# --------------------------------------------------------------------------
DESCRIPTIONS = {
    "observations": "Every sourced data point in long format (one row per series x period), including ranges and non-numeric values. The master table.",
    "india_it_employment_annual": "Annual India IT / IT-BPM panel: NASSCOM revenue, headcount and net additions (original vs GCC-restated basis), GCC headcount, company headcounts from public disclosures, derived net additions.",
    "fresher_hiring_estimates": "All competing estimates of Indian IT fresher (entry-level) hiring, side by side, with estimator, scope and measure. The bottom-up company sum is a separate, explicitly partial row.",
    "graduate_supply_annual": "Engineering / CS graduate supply (AISHE, AICTE, NIRF, PLFS-based) by academic year and definition family. Families are never spliced.",
    "fresher_salary_real": "Mass-recruiter fresher CTC (nominal) deflated to 2010 and 2025 prices with the World Bank CPI.",
    "macro_global_annual": "Annual global macro-finance panel (policy rates, yields, oil, FX, VC funding, US labour) from FRED, IMF, ECB and cited sources.",
    "macro_india_annual": "Annual India macro panel (GDP, inflation, rates, trade, labour force) from World Bank, IMF, RBI, MoSPI.",
    "event_impact_matrix": "Global and Indian events / policies (2008-2027) with mechanism, affected sectors, evidence and confidence.",
    "global_india_transmission_matrix": "How each global event transmitted to Indian sectors, companies, policy and CS-graduate employment.",
    "scenarios_2027": "Conservative / base / optimistic 2027 scenarios with P5-P95 Monte Carlo intervals. Projections, not data.",
    "firm_fresher_forecast": "Freshers hired by six large Indian IT firms: FY26 actual, joined so far in FY27, and FY27 scenarios, with the evidence for each range.",
    "company_plans_vs_actual": "Eight cases where a firm's fresher-hiring plan can be compared with how many actually joined.",
    "cs_graduate_supply_forecast": "Computer engineering enrolment and graduates (AISHE, 2012-13 to 2023-24) and projected graduates to 2026-27.",
    "iit_placements": "Students registered and placed at each of the 23 IITs, 2014-15 to 2024-25, one row per IIT per year, as each IIT told Parliament.",
    "jobs_per_100_graduates": "Freshers hired by TCS, Infosys, Wipro and HCLTech for every 100 computer engineering graduates of the year before, FY2021 to FY2027 (projected).",
    "questions_answered": "Questions students asked online, each with a short answer, our own view, how sure we are and the evidence page. Our words, not data.",
    "bets_2027": "Eight dated predictions with the odds we give them, and empty columns to score them in 2027. Opinion, not evidence.",
    "forecast_backtesting": "Rolling-origin backtest metrics (MAE, RMSE, MAPE, bias, 80% coverage) for the statistical forecast models.",
    "source_registry": "One row per source: publisher, date, topic, grade, methodology, limitations, verification status.",
    "data_dictionary": "One row per variable (series_id): definition, unit, coverage, methodology, reliability and the URLs behind it.",
    "contradictory_evidence_register": "Documented conflicts between sources (claim A vs claim B), why they differ, and how the project treats them.",
    "excluded_series": "Pointer rows for series NOT redistributed (licensing or verification), with reason, URL and how to obtain them.",
}
COLS = {
    "source_url": "Link to the page the figure was taken from. `source_url_type=project` means the row is derived by this project and the link points to the code or research note in the GitHub repository.",
    "source_url_type": "`external` (original publisher) or `project` (derived here; link to repo code / notes).",
    "source_grade": "Evidence grade A-D (see Grading scheme).",
    "status": "observed / estimated / projected (see Status labels).",
    "access_class": "open_statistics, cited_public_source, restricted_platform_summary or project_derived (see Third-party terms).",
    "platform": "Name of the restricted platform the figure originates from, if any.",
    "obs_id": "Stable 12-character id of the observation; joins panels to observations.csv.",
    "series_id": "Variable id; documented in data_dictionary.csv.",
    "value": "Value as recorded (text; may be a range or a word).",
    "value_num": "Strict numeric value (empty for ranges and words).",
    "value_low": "Lower bound for ranges (never averaged with value_high).",
    "value_high": "Upper bound for ranges.",
    "period": "Period label as published (e.g. FY2026 = Apr 2025-Mar 2026, CY2025, 2026-10).",
    "period_start": "ISO start date of the period.",
    "period_end": "ISO end date of the period.",
    "qa_flags": "Semicolon list of quality flags (grade_D_not_for_major_conclusions, range_value, ...).",
    "conflict_group": "Shared id for rows with the same series and period but different values.",
    "status_source": "Status exactly as recorded by the research stream (before cutoff checks).",
    "basis": "Definition / basis of the value (e.g. restated incl. GCCs; global company headcount).",
    "derived": "True when computed by this project (differences, sums, ratios).",
    "grade_basis": "How source_grade was assigned for this table.",
    "resolution_status": "Whether the contradiction is explained, partially resolved or unresolved.",
    "source_url_b": "Link for claim B (empty when claim B is an absence of corroboration).",
    "underlying_series_in_release": "False when the backtested series itself is excluded from the release (metrics only).",
    "in_release": "False when the source's bulk series is excluded (see excluded_series.csv).",
    "status_mix": "Counts of statuses among released rows that cite this source.",
    "n_obs_in_release": "Number of rows for this variable in observations.csv.",
    "p50": "Median of the scenario's Monte Carlo draws.",
    "placed_pct": "Students placed as a share of students registered. Each IIT counts 'registered' in its own way, so compare one IIT over the years, not one IIT with another.",
    "graduates_status": "Whether the number of graduates is published, estimated or projected.",
    "our_view": "Our opinion on the question. Separate from `answer`, which sticks to the evidence.",
    "chance_pct": "The odds we give a prediction, in percent.",
    "exclusion_rule": "X0-X3 licensing rules, V1 verification rule.",
}


def schema_block(name: str, df: pd.DataFrame) -> str:
    return f"`{name}.csv`: " + ", ".join(f"`{c}`" for c in df.columns)


# What each raw file is about, in words a student would use: (subject, examples, files)
SUBJECTS = [
    ("Freshers and IT companies", "Fresher hiring, headcount, attrition and starting pay at TCS, Infosys, Wipro, HCLTech and others",
     ["firms_it_services.csv", "india_it_gcc_startups.csv"]),
    ("Big Tech, GCCs (India offices of global companies), startups and trading firms", "Campus offers, pay, share of jobs open to freshers, layoffs at each company",
     ["firms_bigtech_gcc.csv", "firms_startups_quant_consulting.csv"]),
    ("Students and colleges", "Enrolment, graduates, campus placements, unemployment by age, internships, joining delays, exams, study abroad",
     ["graduate_supply_outcomes.csv", "student_impact.csv", "student_outcomes_2026.csv"]),
    ("Placements at every IIT", "How many students registered and how many were placed at each of the 23 IITs, by year, as they told Parliament",
     ["iit_placements_parliament.csv"]),
    ("Company rules and pay tracks", "Minimum marks, backlog and gap rules, TCS pay by track, pay rises, bench and notice periods, bonds",
     ["company_rules_and_pay.csv"]),
    ("What job ads ask for", "Share of ads open to freshers, applicants per ad, skills named, remote jobs", ["job_ads_2026.csv"]),
    ("AI and jobs", "AI use at work, exposure of jobs, measured effects on junior hiring and on Indian job ads", ["ai_automation.csv", "ai_and_india_jobs.csv"]),
    ("GitHub, AI and hiring", "Visible GitHub activity of students and engineers in India (group totals), AI-written code, AI skills on LinkedIn", ["github_and_hiring_2026.csv"]),
    ("Other industries in India", "Chips, cars, telecom, health, e-commerce, data centres, space, government",
     ["sectors_consumer_public_ai.csv", "sectors_industrial_deeptech.csv"]),
    ("Startup funding and layoffs", "Yearly funding by stage, unicorns, layoffs in India and worldwide",
     ["vc_startup_funding.csv", "layoffs_aggregates.csv"]),
    ("Latest news and 2027 plans", "Figures reported from July to December 2026, hiring plans, other people's forecasts",
     ["current_2026_outlook_2027.csv", "media_sweep_2026.csv"]),
    ("The economy", "Interest rates, inflation, growth, the rupee, software exports, jobs surveys",
     ["global_macro_finance.csv", "india_macro_labour.csv"]),
    ("Software jobs in other countries", "Pay, employment, visas and graduates in the US, UK, Germany and others", ["international_comparisons.csv", "global_ai_and_migration.csv"]),
    ("India compared with other countries", "Official jobs, education and growth statistics from the World Bank, the ILO, UNESCO and the Indian government",
     ["india_world_panel.csv"]),
]


def in_plain_words(obs: pd.DataFrame) -> str:
    listed = [f for _, _, files in SUBJECTS for f in files]
    assert sorted(listed) == sorted(obs["source_file"].unique()), "give every raw file a subject in SUBJECTS"
    panel = int((obs["source_file"] == "india_world_panel.csv").sum())
    years = pd.to_datetime(obs["period_start"], errors="coerce").dt.year
    early, late = int((years < 2010).sum()), int((years > CUTOFF.year).sum())
    india = int(obs["geography"].str.contains("India", na=False).sum())
    rows = "\n".join(f"| {name} | {what} | {int(obs['source_file'].isin(files).sum()):,} |" for name, what, files in SUBJECTS)
    ex = obs[(obs["series_id"] == "tcs_freshers_hired_fy") & (obs["period"] == "FY2026")].iloc[0]
    return f"""## What this dataset is, in plain words

**A collection of published numbers about jobs for computer science graduates in India, 2010 to 2026, with forecasts for
2027.** We gathered the numbers from company filings, government statistics, research and news, put them in one
format, and marked how far each can be trusted.

**One row is one published number.** For example:

| What | Where | When | Number | Trust | Link |
|---|---|---|---|---|---|
| {ex['series_name']} | {ex['geography']} | {ex['period']} | {ex['value_num']:,.0f} | Grade {ex['source_grade']}, {ex['status']} | [source]({ex['source_url']}) |

Trust grades: A is an official source or company filing, B a reputable secondary source, C a weaker one, D unverified.

**What is inside** (`observations.csv`, {len(obs):,} rows)

| Subject | Examples | Rows |
|---|---|---:|
{rows}

Most rows ({panel:,}) are official statistics that compare India with other countries. The other {len(obs) - panel:,} were
collected for this study, and they are the part you won't easily find in one place elsewhere. {india:,} rows are about India.
{early} rows are from before 2010 and {late} are about years after {CUTOFF.year}.

The other files are built from this one or written by us: yearly tables, {len(pd.read_csv(PROCESSED / "event_impact_matrix.csv"))} events
and how they affected jobs, forecasts for 2027, {len(pd.read_csv(ROOT / "Questions" / "questions.csv"))} answered questions, and a list of places where sources disagree.

**What is not inside**

- No data about individual people: no students, salaries of named persons, or CVs.
- No job adverts and no survey of our own. We collected numbers that others published.
- No full count of freshers hired in India. Nobody publishes one.
- Very little on tier-3 colleges, and nothing that can predict one person's chances.

**Which file to open**

| You want | Open |
|---|---|
| How many freshers were hired, and who says so | `fresher_hiring_estimates.csv` |
| What freshers are paid, before and after inflation | `fresher_salary_real.csv` |
| How many CS students and graduates there are | `graduate_supply_annual.csv`, `cs_graduate_supply_forecast.csv` |
| How many fresher jobs there are for every 100 graduates | `jobs_per_100_graduates.csv` |
| How many students each IIT placed, year by year | `iit_placements.csv` |
| Short answers to questions students ask | `questions_answered.csv` |
| How the IT industry grew | `india_it_employment_annual.csv` |
| What 2027 could look like | `scenarios_2027.csv`, `firm_fresher_forecast.csv`, `bets_2027.csv` |
| What happened when, and why it mattered | `event_impact_matrix.csv` |
| Where the sources contradict each other | `contradictory_evidence_register.csv` |
| Everything | `observations.csv` |

New to this? [USING_THIS_DATA.md](USING_THIS_DATA.md) has examples you can copy, or [try the data in your browser](https://colab.research.google.com/github/AHILAN123/Market-Trend/blob/main/notebooks/start_here.ipynb).
"""


def size_category(n: int) -> str:
    return "- " + ("1K<n<10K" if n < 10_000 else "10K<n<100K" if n < 100_000 else "100K<n<1M")


def hub_settings(names: list[str], total_rows: int) -> str:
    """The block Hugging Face reads from the top of README.md. GitHub would show it as a long table above the text,
    so only scripts/huggingface_folder.py adds it."""
    yaml = ["---", "license: cc-by-4.0", "language:", "- en", f"pretty_name: \"{TITLE}\"",
            "size_categories:", size_category(total_rows), "task_categories:", "- time-series-forecasting", "tags:",
            "- india", "- labour-market", "- employment", "- computer-science", "- graduates", "- it-services",
            "- gcc", "- ai-and-jobs", "- economics", "- forecasting", "- evidence-grading", "- tabular", "configs:"]
    for i, name in enumerate(names):
        yaml += [f"- config_name: {name}", "  data_files:", "  - split: train", f"    path: {name}.csv"]
        if i == 0:
            yaml.append("  default: true")
    return "\n".join([*yaml, "---", ""])


def card(tables: dict[str, pd.DataFrame], sizes: dict[str, int], excluded: pd.DataFrame, obs: pd.DataFrame) -> str:
    total_rows = sum(len(t) for t in tables.values())

    g = obs["source_grade"].value_counts()
    st = obs["status"].value_counts()
    ac = obs["access_class"].value_counts()
    file_rows = "\n".join(
        f"| `{n}.csv` | {len(t):,} | {sizes[n] / 1024:,.0f} KB | {DESCRIPTIONS[n]} |" for n, t in tables.items())
    ex_lic = excluded[excluded["exclusion_category"] == "licensing"]
    ex_ver = excluded[excluded["exclusion_category"] == "verification"]
    ex_summary = "\n".join(
        f"| {rid} | {grp['platform'].iloc[0]} | {grp['series_id'].nunique()} | {int(grp['n_points_excluded'].sum())} |"
        for rid, grp in excluded.groupby("exclusion_rule"))
    schemas = "\n\n".join(schema_block(n, t) for n, t in tables.items())
    col_desc = "\n".join(f"- `{k}`: {v}" for k, v in COLS.items())

    body = f"""
# {TITLE}

Version {VERSION}. Data cutoff {TODAY_STR}. Compiled by Ahilan Bhattacharya and Market-Trend contributors.
Source repository (code, research notes, charts): {REPO}

{in_plain_words(obs)}
## Summary for researchers

An evidence-graded, reconciled dataset on how the global and Indian economy changed the job market for Indian
computer-science undergraduates between 2010 and 2026, with scenario projections for 2027. It brings together
{len(obs):,} sourced data points (IT industry revenue and headcount, fresher hiring, graduate supply, starting
salaries, macro and finance indicators, AI-and-jobs signals, international comparisons), annual panels built
from them, an event-impact matrix, 2027 scenarios and forecast backtests.

Every row carries three provenance fields:

- `source_url`: where the figure comes from;
- `source_grade` (A-D): how much to trust it;
- `status` (observed, estimated or projected): what kind of number it is.

The release has {len(tables)} CSV files and {total_rows:,} rows in total.

Headline pattern in the data: the industry kept growing, but it stopped hiring at the bottom.
NASSCOM industry revenue rose from about US$227bn (FY22) to US$315bn (FY26), while net hiring fell from about
450k (FY22) to about 135k (FY26). Mass-recruiter starting pay has been roughly flat in nominal terms since about
2010, which means a large real-terms decline.

## What is unique: the reconciliation work

Most public discussion of this topic recycles a few headline numbers. This dataset keeps the competing numbers
side by side and records why they differ.

- **The disputed "600k to 120k" fresher figure.** Xpheno, a staffing firm, estimated Indian IT fresher hiring at
  about 600,000 in FY22 and about 120,000 in FY25 (-80%). It does not disclose its method or scope.
  Our bottom-up count of disclosed joiners at six large firms (TCS, Infosys, HCLTech, Wipro, Tech Mahindra, LTIMindtree)
  is 85,529 for FY25 and 90,894 for FY26. TeamLease estimates about 230,000 engineering freshers in FY23 and about 160,000
  for FY26. NASSCOM's FY22 net hiring for *all* roles was 450,000, below Xpheno's 600,000 fresher figure.
  No single series is chosen: `fresher_hiring_estimates.csv` keeps each estimator, scope and measure (joiners,
  offers, plans, estimates) separate. The bottom-up row is explicitly labelled as partial. See register row C01.
- **GCC headcount is inside the NASSCOM totals and is never added to them.** From FY25, NASSCOM's industry headcount
  is on a base restated to include Global Capability Centres. GCC headcount (Zinnov-NASSCOM: 1.9M in FY24, 2.36M in
  FY26) is carried for context with the basis "INSIDE NASSCOM total from FY25 - do not add", which prevents
  double counting.
- **NASSCOM's FY25 restatement.** FY25 revenue was first published as US$282.6bn and revised to US$297bn in the
  2026 Strategic Review, and headcount moved to the GCC-inclusive base (5.8M FY25, 5.95M FY26). Both vintages are
  kept, labelled "as first published" and "revised". Growth rates are never computed across the break. FY25 net
  additions (133k) come from a D-grade source and are flagged.
- **One unverified claim left out.** One research stream reported a leadership change at Nvidia in
  November 2026. We did not verify it and nothing else supports it. It is not
  released as an observation: it is listed in `excluded_series.csv` (rule V1) and documented in the
  contradictions register (C10). The project only names it as a risk in the conservative scenario.
- In total, `contradictory_evidence_register.csv` documents {len(tables["contradictory_evidence_register"])} such conflicts, with treatment and confidence.
  Other examples are the Inc42 vs Tracxn startup-funding trackers, the IMF fiscal-year vs calendar-year growth
  figures, the Wheebox "employability" scores, and AICTE placement data where more students are placed than
  graduate.

## Files

| File | Rows | Size | Description |
|---|---:|---:|---|
{file_rows}

Plus `README.md` (this card), `USING_THIS_DATA.md` (a plain-language guide with worked pandas examples for
students, journalists, placement cells and researchers) and `CHECKSUMS.sha256` (SHA-256 of every file,
`sha256sum -c` compatible).

### Common columns

{col_desc}

### Schemas

Every data table has `source_url`, `source_grade` and `status`. Full variable definitions are in
`data_dictionary.csv`. Column lists:

{schemas}

## Grading scheme (A-D)

| Grade | Meaning | Examples | Use |
|---|---|---|---|
| A | Official: government data, regulators, and companies' own filings and results | MoSPI/PLFS, RBI, IMF, World Bank, FRED, company filings | Main conclusions |
| B | Industry bodies, job portals, research firms and papers that publish their own counts or explain their method, or good newspapers reporting what a company or government said | NASSCOM, Naukri JobSpeak, Business Standard | Main conclusions, with care |
| C | Recruitment firms' estimates, data aggregators, smaller news sites, press reports that don't say where a number comes from, one person's account | Xpheno, TeamLease, Quess, StockAnalysis | Supporting evidence, ranges |
| D | Could not be checked: blogs, social posts, and figures seen only in a search result. Never used alone for a main finding | Unattributed figures, social posts, search snippets | Never used for major conclusions (`qa_flags` marks them) |

Grade mix in `observations.csv`: A {g.get('A', 0):,}, B {g.get('B', 0):,}, C {g.get('C', 0):,}, D {g.get('D', 0):,}.
In tables without a single source per row, the grade is assigned as follows (documented in the `grade_basis`
column):

- `event_impact_matrix.csv`: the weakest grade listed in `evidence_quality`, or D when no graded evidence was
  collected.
- `scenarios_2027.csv`: the weakest grade cited among the scenario's inputs.
- `contradictory_evidence_register.csv`: the weakest grade of the two claims.
- `forecast_backtesting.csv`: the weakest grade of the backtested series.
- `data_dictionary.csv`: the most common grade of the variable's rows.
- `jobs_per_100_graduates.csv`: C, the weakest grade of the company figures behind it.
- `questions_answered.csv`: C for the whole table, because these are our own short answers.
- `bets_2027.csv`: D, because it is opinion.

## Status labels and the {TODAY_STR} cutoff

- **observed**: reported for a period that has already happened, as published.
- **estimated**: a modelled, derived, approximate or third-party estimate of a past period. This includes
  differences and sums computed by this project, staffing-firm estimates and chart reads.
- **projected**: refers to the future, or is a forecast, target, plan or guidance.

The research cutoff is **{TODAY_STR}**. No row dated after the cutoff is labelled `observed`. The pipeline
reclassifies future-dated "observed" rows to `projected`, and this release is validated for it. Status counts in
`observations.csv`: observed {st.get('observed', 0):,}, estimated {st.get('estimated', 0):,}, projected
{st.get('projected', 0):,}.

Period conventions:

- Indian fiscal year FYyyyy runs from April of yyyy-1 to March of yyyy (FY2026 = Apr 2025-Mar 2026).
- CY is the calendar year.
- AY is the academic year.

## Forecast caveats

- Everything in `scenarios_2027.csv` is a **projection** (`status = projected`), not data.
- The scenarios come from Monte Carlo draws over stated assumption ranges. The intervals reflect only those
  ranges and are narrower than the statistical uncertainty.
- The scenario indicators themselves cannot be backtested.
- `forecast_backtesting.csv` shows that simple baselines (naive, drift) are hard to beat at these sample sizes.
  Nominal 80% intervals under-cover in backtests.
- Some series are tiny (5-6 annual points) and are flagged `tiny_sample`.
- Three backtested series are company headcounts that are not themselves redistributed. Only their metrics are
  included (`underlying_series_in_release = False`).
- Treat the 2027 numbers as scenario ranges for planning and discussion, not point predictions. Confidence labels
  (HIGH, MODERATE, LOW, INSUFFICIENT EVIDENCE) are given for each scenario row.

## Known limitations and comparability breaks

- **EUS to PLFS.** The NSSO/Labour Bureau Employment-Unemployment Surveys (to 2015-16) and the Periodic Labour
  Force Survey (2017-18 on) are not comparable. The PLFS monthly current-weekly-status series from January 2025
  is not comparable with the annual usual-status series. They are kept as separate series and never spliced.
- **GDP base change.** India's GDP moved to base year 2022-23 in 2026, from 2011-12. History uses World Bank and
  IMF series, and new-base points are kept separate.
- **CPI base change.** CPI moved to 2024=100 in late 2026, from 2012=100. Real salaries use the World Bank CPI
  (2010=100) to 2025, extended with IMF projections (see `cpi_status`).
- **NASSCOM GCC restatement** from FY25 (see above). Growth rates never cross the break.
- **Company headcounts** are global, period-end totals, not India-only. Cognizant reports on a calendar year.
- **IMF India growth** is published on a fiscal-year basis for India but on a calendar-year basis in some
  coverage.
- **Graduate supply definitions.** AICTE, AISHE and Careers360 "BTech" families differ. They are tagged
  `definition_family` and never combined.
- **Coverage gaps.** There is no official, regular series of Indian IT fresher hiring, and college-level
  placement outcomes are largely missing. Several 2026 values come from press relays (grade B/C) because primary
  releases were not yet available or were inaccessible (403).
- **Bulk series excluded for licensing** (see below). Users who need them must obtain them from the original
  platform.
- Collection was done by an AI-assisted research process with human review, and some dates in the policy
  timeline are flagged "NOT VERIFIED". Check `qa_flags`, the `evidence` text and the grade before relying on any
  single row.

## Third-party terms and what was excluded

The **CC BY 4.0 licence applies to this compilation and its annotations**:

- the selection and arrangement;
- the grades, status labels, reconciliations, derived values, matrices, scenarios and documentation.

It does not apply to the underlying facts or publications. **Each original source keeps its own terms.**
Consult them before reusing a figure outside this compilation.

Every row is tagged with an `access_class`. Counts in `observations.csv`:

- `open_statistics` ({ac.get('open_statistics', 0):,} rows): official and intergovernmental statistics (IMF,
  World Bank, FRED-hosted public series, RBI, MoSPI, PIB, Eurostat, NY Fed, BLS and others), reused with
  attribution under their terms.
- `cited_public_source` ({ac.get('cited_public_source', 0):,} rows): individual figures quoted from public
  articles, reports and company statements, each with its link.
- `restricted_platform_summary` ({ac.get('restricted_platform_summary', 0):,} rows): figures that originate from
  scraped, paywalled or ToS-restricted platforms (for example Levels.fyi, Naukri JobSpeak, Indeed Hiring Lab
  posts, Crunchbase News, Tracxn, Moneycontrol, Bloomberg, layoffs.fyi). Only individual summary figures as cited
  publicly are kept, each with its link, never bulk series.
- `project_derived` ({ac.get('project_derived', 0):,} rows): computed by this project, with a link to the code or
  research note.

No raw API caches and no bulk third-party data are included. A restricted platform that contributes more than
about {THRESHOLD} points from one proprietary table is dropped from the release. `excluded_series.csv` keeps one
pointer row for each dropped series, with the reason and URL:

| Rule | Platform | Series | Points excluded |
|---|---|---:|---:|
{ex_summary}

- **X1:** the Indeed Job Postings Index monthly series (6 countries).
- **X2:** company headcount histories read from StockAnalysis.com, plus the net additions derived from them. The
  underlying figures are public in company filings and can be re-sourced from them.
- **X3:** the NASDAQ Composite, which is copyrighted and hosted on FRED.
- **V1:** the single-source Nvidia claim, excluded for verification reasons, not licensing.

{len(ex_lic)} licensing pointers and {len(ex_ver)} verification pointer(s) in total. If you are a rights holder
and believe a figure here should not be redistributed, open an issue in the GitHub repository.

## Citation

```bibtex
@misc{{bhattacharya2026markettrend,
  author       = {{Ahilan Bhattacharya}},
  title        = {{Market-Trend: the Indian CS graduate job market, 2010--2027 (open dataset release v{VERSION})}},
  year         = {{{CUTOFF.year}}},
  month        = {CUTOFF:%b},
  howpublished = {{\\url{{{REPO}}}}},
  note         = {{Evidence-graded dataset, data cutoff {TODAY_STR}. Compilation licensed CC BY 4.0}}
}}
```

## How to load

With pandas, straight from GitHub (or from your own copy, with just the file name):

```python
import pandas as pd

folder = "{RAW}"
obs = pd.read_csv(folder + "observations.csv")
# Main conclusions should rest on A/B-graded, observed rows:
solid = obs[obs["source_grade"].isin(["A", "B"]) & (obs["status"] == "observed")]

fresher = pd.read_csv(folder + "fresher_hiring_estimates.csv")
print(fresher[["fiscal_year", "estimator", "measure", "value", "value_low", "value_high", "source_grade"]])
```

Those links always give the newest version. For work you will cite, download a tagged release and check the files with
`sha256sum -c CHECKSUMS.sha256`.

## Versioning and contributions

Releases are versioned (`MAJOR.MINOR.PATCH`, see `CHANGELOG.md` in the repository):

- MAJOR versions change the method or schema;
- MINOR versions are data refreshes;
- PATCH versions are corrections.

The release is rebuilt from the repository with `analysis/python/build_dataset_release.py`.

Contributions of new data points are welcome, especially college-level placement outcomes. Each one needs a
source, URL, grade and an observed/projected label. See `CONTRIBUTING.md` in the repository.
"""
    return body.lstrip("\n")


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def main():
    # Build and check in a temporary folder. The current release is replaced only if everything passes.
    RELEASE.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=RELEASE.parent, prefix=".dataset_release_") as tmp:
        build(Path(tmp))


def build(stage: Path):
    obs_all = build_observations()
    pointers = excluded_pointer_rows(obs_all)
    excluded_ids = set(obs_all.loc[obs_all["exclusion_rule"] != "", "obs_id"].astype(str))
    excluded_sids = set(obs_all.loc[obs_all["exclusion_rule"] != "", "series_id"]) - set(
        obs_all.loc[obs_all["exclusion_rule"] == "", "series_id"])
    unverified = (set(obs_all.loc[obs_all["exclusion_rule"].isin([v["rule_id"] for v in VERIFY_EXCLUDE]), "source_url"])
                  - set(obs_all.loc[obs_all["exclusion_rule"] == "", "source_url"]))
    obs = finish_obs(obs_all)
    obs_start = dict(zip(obs_all["obs_id"].astype(str), pd.to_datetime(obs_all["period_start"], errors="coerce")))

    tables: dict[str, pd.DataFrame] = {"observations": obs}
    starts: dict[str, pd.Series] = {"observations": pd.to_datetime(obs["period_start"], errors="coerce")}
    panel_raw = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    for name in ["india_it_employment_annual", "fresher_hiring_estimates", "graduate_supply_annual",
                 "fresher_salary_real", "macro_global_annual", "macro_india_annual"]:
        df = filter_panel(name, pd.read_csv(PROCESSED / f"{name}.csv"), excluded_ids, pointers)
        tables[name] = df
        starts[name] = panel_period_start(df, obs_start)
    ev, tm = build_events()
    tables["event_impact_matrix"] = ev
    starts["event_impact_matrix"] = ev["date"].map(first_date)
    tables["global_india_transmission_matrix"] = tm
    starts["global_india_transmission_matrix"] = tm["event_period"].map(first_date)
    tables["scenarios_2027"] = build_scenarios()
    tables.update(build_fresher_and_supply(obs_all))
    tables["iit_placements"] = build_iit_placements(obs)
    tables.update(build_own_work())
    tables["forecast_backtesting"] = build_backtesting(obs_all, excluded_sids, panel_raw)
    tables["source_registry"] = build_registry(obs, unverified)
    tables["data_dictionary"] = build_dictionary(obs)
    tables["contradictory_evidence_register"] = build_register()
    excluded = pd.DataFrame(pointers).sort_values(["exclusion_rule", "series_id", "source_url"]).reset_index(drop=True)
    tables["excluded_series"] = excluded

    sizes = {}
    for name, df in tables.items():
        p = stage / f"{name}.csv"
        df.to_csv(p, index=False, lineterminator="\n")
        sizes[name] = p.stat().st_size

    errs = validate(tables, starts, stage)
    if errs:
        for e in errs:
            print("VALIDATION ERROR:", e)
        sys.exit(1)

    (stage / "README.md").write_text(card(tables, sizes, excluded, obs), encoding="utf-8")
    # Passed. Remove only generated files (USING_THIS_DATA.md is hand-written and stays), then move the new ones in.
    for p in RELEASE.iterdir():
        if p.is_file() and (p.suffix == ".csv" or p.name in GENERATED):
            p.unlink()
    for p in stage.iterdir():
        p.replace(RELEASE / p.name)
    files = sorted(p for p in RELEASE.iterdir() if p.is_file() and p.name != "CHECKSUMS.sha256")
    (RELEASE / "CHECKSUMS.sha256").write_text(
        "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files), encoding="utf-8")

    total = sum(p.stat().st_size for p in RELEASE.iterdir() if p.is_file())
    print(f"dataset_release/ v{VERSION}: {len(tables)} CSVs, {sum(len(t) for t in tables.values()):,} rows, "
          f"{total / 1024:,.0f} KB")
    for name, df in tables.items():
        print(f"  {name}.csv  {len(df):>6,} rows  {sizes[name] / 1024:>7,.0f} KB")
    print(f"  excluded: {int(excluded['n_points_excluded'].sum())} points in {len(excluded)} pointer rows")


if __name__ == "__main__":
    main()
