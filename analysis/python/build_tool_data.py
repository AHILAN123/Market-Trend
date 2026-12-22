#!/usr/bin/env python3
"""Build the data for the student decision explainer (tool/).

Reads the repo's sector files, research notes, reports and processed CSVs and writes
  tool/tool_data.json   the data the page uses
  tool/index.html       tool/template.html with that JSON inlined (self-contained page)

Rules this script enforces
  * Every curated figure carries a repo file and a verbatim snippet. The build fails if
    the snippet is not found in that file, so no figure can drift away from its source.
  * Sector ratings, reasons, confidence and 2027 sector scenarios are parsed from
    sectors/README.md and sectors/<name>/README.md, not retyped.
  * Pay bands by NIRF rank come from research/notes/graduate_supply_outcomes.md.
  * Real-wage points come from data/processed/fresher_salary_real.csv.
  * 2027 scenario bands come from reports/forecast_report_2027.md and
    data/forecasts/scenarios_2027.csv.
  * No placement probabilities are produced anywhere.

Stdlib only. Run from anywhere:
  .venv/bin/python analysis/python/build_tool_data.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "tool"
REPO_URL = "https://github.com/AHILAN123/Market-Trend"
BLOB = REPO_URL + "/blob/main/"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CUTOFF_TEXT, FORECAST_DATE, TODAY_STR as DATA_CUTOFF  # noqa: E402

NOTES_GRAD = "research/notes/graduate_supply_outcomes.md"
NOTES_IT = "research/notes/india_it_gcc_startups.md"
NOTES_AI = "research/notes/ai_automation_entry_level.md"
NOTES_NOW = "research/notes/current_2026_outlook_2027_structural_breaks.md"
FULL = "reports/full_report_2010_2027.md"
FCST = "reports/forecast_report_2027.md"
LIMITS = "evaluations/research_limitations.md"

_cache: dict[str, str] = {}
_errors: list[str] = []


def read(rel: str) -> str:
    if rel not in _cache:
        _cache[rel] = (ROOT / rel).read_text(encoding="utf-8")
    return _cache[rel]


def verify(rel: str, snippet: str) -> None:
    if snippet not in read(rel):
        _errors.append(f"snippet not found in {rel}: {snippet!r}")


_also: dict[str, list[str]] = {}  # repo file -> further repo files that back numbers quoted beside it


def numbers(text: str) -> set[str]:
    """Figures in a text, with separators removed. Years and fiscal-year labels are not figures."""
    t = re.sub(r"\b(?:FY|Q[1-4] ?FY|H[12] ?FY)\d{2,4}\b|\b(?:19|20)\d{2}(?:[-–/]\d{2,4})?\b|\bL\d\b", " ", plain(text))
    found = set()
    for n in re.findall(r"\d[\d,]*(?:\.\d+)?", t):
        n = n.replace(",", "").rstrip(".")
        found.add(n.rstrip("0").rstrip(".") if "." in n else n)
    return found


def check_numbers(item: dict) -> None:
    """Every figure in a displayed text must appear in one of the repo files it cites."""
    if isinstance(item, list):
        for x in item:
            check_numbers(x)
    elif isinstance(item, dict):
        if isinstance(item.get("text"), str) and item.get("src"):
            refs = item["src"] if isinstance(item["src"], list) else [item["src"]]
            files = [f for r in refs for f in [r["repo"], *r.get("also", [])]]
            known = set().union(*(numbers(read(f)) for f in files))
            missing = {n for n in numbers(item["text"]) if n not in known}
            if missing:
                _errors.append(f"{sorted(missing)} not in {files}: {item['text'][:110]!r}")
        for x in item.values():
            check_numbers(x)


def src(label: str, url: str | None, repo: str, snippet: str, grade: str | None = None, also: tuple = ()) -> dict:
    """A source reference; the snippet must appear verbatim in the repo file. `also`: more repo files behind the text."""
    verify(repo, snippet)
    if also:
        return {"label": label, "url": url, "repo": repo, "repo_url": BLOB + repo, "grade": grade, "also": list(also)}
    return {"label": label, "url": url, "repo": repo, "repo_url": BLOB + repo, "grade": grade}


def section(text: str, heading_regex: str) -> str:
    m = re.search(rf"^##\s+{heading_regex}.*?$\n(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""


def md_table(block: str) -> list[list[str]]:
    rows = []
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|") or re.match(r"^\|[\s:|-]+\|$", line):
            continue
        rows.append([c.strip() for c in line.strip("|").split("|")])
    return rows


def plain(s: str) -> str:
    """Markdown to plain text (links keep their text)."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"(?<!\w)\*(\S[^*]*?)\*(?!\w)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def first_sentence(s: str) -> str:
    m = re.match(r"(.+?[.!?])(\s|$)", s)
    return m.group(1) if m else s


# ---------------------------------------------------------------- sectors
RATING_SCALE = [  # ordered: first match wins; the number only orders the repo's words
    (r"^very low", 1, "Very low"),
    (r"^high", 6, "High"),
    (r"^medium-high", 5, "Medium-high"),
    (r"^(low-medium|medium-low|low to moderate|moderate to low)", 3, "Low-medium"),
    (r"^(medium|moderate)", 4, "Medium"),
    (r"^low", 2, "Low"),
]

# Where a sector file says the route depends on campus tier. Each note quotes the file.
TIER_NOTES = {
    "gcc": ("tier12", "Real graduate programmes exist, mostly at tier-1/2 campuses"),
    "banking_fintech": ("tier12", "**Medium-high** for BFSI GCCs (tier-1/2 campuses)"),
    "retail_ecommerce": ("tier1", "**Moderate for tier-1 campus graduates, low for others.**"),
    "startups": ("tier1", "Small cohorts, mostly from tier-1 campuses"),
    "automotive_ev": ("tier1", "OEM GCCs favour tier-1 campuses"),
}
RETAIL_LOW_FOR_OTHERS = "retail_ecommerce"


def rating_level(text: str) -> tuple[int, str]:
    t = plain(text).lower()
    for rx, n, word in RATING_SCALE:
        if re.match(rx, t):
            return n, word
    _errors.append(f"unrated accessibility text: {text!r}")
    return 0, "Unrated"


def sector_scenarios(body: str) -> dict:
    sec = section(body, r"5\.")
    basis_m = re.search(r"^\*(Forecast[^*]*)\*", sec, re.M)
    basis = basis_m.group(1).strip() if basis_m else "Forecast"
    out = {"basis": basis, "conservative": "", "base": "", "optimistic": ""}
    bullets = dict(re.findall(r"^- \*\*(Conservative|Base|Optimistic):\*\*\s*(.+)$", sec, re.M))
    if bullets:
        for k, v in bullets.items():
            out[k.lower()] = plain(v)
        return out
    rows = md_table(sec)
    if rows:
        head = [h.lower() for h in rows[0]]
        idx = {}
        for i, h in enumerate(head):
            for k in ("conservative", "base", "optimistic"):
                if h.startswith(k):
                    idx[k] = i
        label_col = 0 if head[0] == "" or not any(head[0].startswith(k) for k in idx) else None
        for k, i in idx.items():
            parts = []
            for r in rows[1:]:
                cell = plain(r[i]) if i < len(r) else ""
                if label_col is not None and len(idx) < len(head):
                    parts.append(f"{plain(r[0])}: {cell}")
                else:
                    parts.append(cell)
            out[k] = "; ".join(p for p in parts if p)
    if not out["base"]:
        _errors.append(f"no 2027 scenario parsed for sector body starting {body[:40]!r}")
    return out


def build_sectors() -> list[dict]:
    index = read("sectors/README.md")
    rows = md_table(index)
    head, rows = rows[0], rows[1:]
    sectors = []
    for r in rows:
        name, access, direction, base27, conf, link = r[:6]
        key = re.search(r"\(([^)/]+)/README\.md\)", link).group(1)
        rel = f"sectors/{key}/README.md"
        body = read(rel)
        title = plain(body.splitlines()[0].lstrip("# "))
        overview = plain(section(body, r"Executive overview"))
        fa = section(body, r"Fresher accessibility")
        # The one-line reason is the page's own plain-words answer, without its rating word.
        box = re.search(r"^> \*\*Can a fresher get in\?\*\* (.+)$", body, re.M)
        if not box:
            _errors.append(f"no 'Can a fresher get in?' line in {rel}")
        # Drop the leading bold rating word (e.g. "**MODERATE.**"); the index table already gives it.
        conf_detail = plain(re.sub(r"^\*\*[^*]+\*\*\s*", "", section(body, r"Confidence")))
        level, word = rating_level(access)
        fa_plain = plain(fa)
        reason = plain(box.group(1)).split(". ", 1)[-1] if box and re.match(r"[\w-]+( \w+)?\. ", box.group(1)) else plain(box.group(1)) if box else fa_plain
        item = {
            "key": key,
            "name": name,
            "title": title,
            "rating_text": access,
            "level": level,
            "level_word": word,
            "accessibility_detail": fa_plain,
            "reason": reason,
            "direction_2026": direction,
            "base_2027": base27,
            "confidence": plain(conf).split(" ")[0].strip("()"),
            "confidence_text": plain(conf),
            "confidence_detail": first_sentence(conf_detail),
            "overview": first_sentence(overview),
            "scenarios_2027": sector_scenarios(body),
            "repo": rel,
            "repo_url": BLOB + rel,
            "judgement": True,
            "tier_skew": None,
            "tier_note": None,
        }
        if key in TIER_NOTES:
            skew, snippet = TIER_NOTES[key]
            verify(rel, snippet)
            item["tier_skew"] = skew
            item["tier_note"] = plain(snippet)
        if key == RETAIL_LOW_FOR_OTHERS:
            item["level_by_tier"] = {"t1": 4, "t2": 2, "t3": 2, "t4": 2}
        if key == "banking_fintech":
            item["sub_note"] = "Trading firms inside this sector are rated very low: they hire almost only at IITs."
            verify(rel, "**very low** for quant/HFT (IIT-centric)")
        sectors.append(item)
    verify("sectors/README.md", "The rating is our judgement, based on the evidence on each page")
    return sectors


# ---------------------------------------------------------------- pay
def build_pay() -> dict:
    g = read(NOTES_GRAD)
    nirf = []
    for lo, hi, med in re.findall(r"^\s*- (?:Ranks )?(\d+)–(\d+): [\d.]+%, ₹([\d.]+) lakh\.", g, re.M):
        nirf.append({"band": f"{lo}–{hi}", "lo": int(lo), "hi": int(hi), "median_lakh": float(med)})
    if len(nirf) != 6:
        _errors.append(f"expected 6 NIRF bands, found {len(nirf)}")
    avanti_emp = "https://docs.avantifellows.org/analyses/employability/"
    avanti_plfs = "https://docs.avantifellows.org/analyses/plfs/entry/engineering/"
    bt_pay = ("https://www.businesstoday.in/latest/trends/story/rs-316-lpa-in-2007-rs-336-lpa-in-2026-"
              "indias-it-fresher-pay-freezes-even-as-revenues-double-515211-2026-02-09")
    pm = ("https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-"
          "rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362")
    bt_quant = ("https://www.businesstoday.in/india/story/quant-giants-bypass-ai-hiring-slump-with-rs2-crore-"
                "packages-in-campus-placements-for-iit-engineers-571578-2026-12-07")
    bt_quant2 = ("https://www.businesstoday.in/education/story/iit-placements-students-get-crore-plus-packages-"
                 "as-nk-securities-offers-rs2-6-crore-quadeye-rs2-3-crore-570812-2026-12-02")
    bt_kgp = ("https://www.businesstoday.in/latest/trends/photo/iit-placements-2026-a-rs9-crore-offer-but-crore-"
              "plus-packages-are-under-3-of-kharagpurs-offers-572006-2026-12-09")
    iitb = ("https://www.newsx.com/education/iit-bombay-placement-report-2025-placement-rate-declines-to-70-percent-"
            "but-average-salary-rises-to-rs-2645-lakh-222564/")
    flex = "https://flexiple.com/gcc/statistics"

    nirf_src = src("Avanti Fellows, NIRF x PLFS (self-reported CTC, median of institute medians)", avanti_emp,
                   NOTES_GRAD, "Placed share and median salary (median of institute medians):", "B")

    # Ladder rows: lo/hi in lakh per year. Kind: mass | band | premium | outlier
    ladder = [
        {"id": "plfs", "label": "PLFS median take-home, engineering grads under 1 year in a formal job",
         "lo": 3.0, "hi": 3.0, "kind": "mass", "tiers": ["t3", "t4"],
         "note": "₹25,000 a month take-home, annualised by the project; not CTC, so not comparable with offers.",
         "src": src("Avanti Fellows, PLFS 2025", avanti_plfs, NOTES_GRAD,
                    "Formal wage at under one year of tenure: median ₹25,000 a month, p75 ₹35,000, p90 ₹50,000", "B")},
        {"id": "mass", "label": "Mass-recruiter fresher CTC (TCS, Infosys, Wipro and peers)",
         "lo": 3.0, "hi": 3.6, "kind": "mass", "tiers": ["t2", "t3", "t4"],
         "note": "Roughly flat in nominal terms since 2007–08.",
         "src": src("People Matters; Business Today, Feb 2026", pm, NOTES_IT,
                    "Mass-recruiter fresher pay has stayed at roughly ₹3–3.6 LPA in nominal terms from 2007–08 to 2026", "B/C")},
    ]
    tier_of_band = {1: "t1", 11: "t1", 26: "t2", 51: "t2", 101: "t3", 151: "t3"}
    for b in nirf:
        ladder.append({"id": f"nirf{b['lo']}", "label": f"NIRF rank {b['band']}: median salary",
                       "lo": b["median_lakh"], "hi": b["median_lakh"], "kind": "band",
                       "tiers": [tier_of_band[b["lo"]]],
                       "note": "Self-reported by colleges; median of institute medians.", "src": nirf_src})
    ladder += [
        {"id": "aiml", "label": "Entry-level AI/ML roles", "lo": 6.0, "hi": 12.0, "kind": "premium",
         "tiers": ["t1", "t2", "t3", "t4"],
         "note": "Niche GenAI roles pay more than ₹22 lakh. Entry AI, cloud and cyber roles pay 30–60% more than commodity roles.",
         "src": src("TeamLease Digital via People Matters", pm, NOTES_IT,
                    "entry-level AI/ML roles pay ₹6–12 lakh, and niche GenAI roles pay more than ₹22 lakh", "B/C")},
        {"id": "banks", "label": "Banks, fresh IIT hires", "lo": 10.0, "hi": 25.0, "kind": "premium", "tiers": ["t1"],
         "note": "Engineering and risk-modelling roles.",
         "src": src("Business Today/Bloomberg, Dec 2026", bt_quant, NOTES_GRAD, "Banks pay fresh IIT hires ₹10–25 lakh.", "C")},
        {"id": "gccmed", "label": "GCC software engineer median, Bengaluru (all experience levels)",
         "lo": 15.7, "hi": 15.7, "kind": "premium", "tiers": ["t1", "t2"],
         "note": "All experience levels, so a fresher figure would be lower. Chennai median is ₹7.6 lakh.",
         "src": src("Flexiple", flex, FULL, "median software engineer salary of about **₹15.7 lakh in Bengaluru** across all experience levels", "C")},
        {"id": "iitb", "label": "IIT Bombay median, 2024-25 season", "lo": 20.0, "hi": 20.0, "kind": "band", "tiers": ["t1"],
         "note": "Average ₹26.45 lakh.",
         "src": src("NewsX", iitb, NOTES_GRAD, "Median ₹20 lakh; average ₹26.45 lakh.", "C")},
        {"id": "quant", "label": "Quant/HFT offers at IITs (outlier)", "lo": 100.0, "hi": 240.0, "kind": "outlier", "tiers": ["t1"],
         "note": "Up to ₹2.4 crore for about 40 IIT students at one firm; mid-tier quant ₹1–1.5 crore; base pay inside crore-plus CTCs is reported at ₹50–70 lakh. Crore-plus packages were under 3% of IIT Kharagpur's offers.",
         "src": src("Business Today, 7 Dec 2026", bt_quant, NOTES_GRAD, "QuadEye: up to ₹2.4 crore for 40 IIT students", "C"),
         "src2": src("Business Today, 9 Dec 2026 (under 3% of IIT Kharagpur offers)", bt_kgp, FULL,
                     "crore-plus packages were under 3% of IIT Kharagpur's offers", "B"),
         "src3": src("Business Today, 2 Dec 2026 (base pay ₹50–70 lakh)", bt_quant2, NOTES_GRAD,
                     "Base pay within such packages is reported at only ₹50–70 lakh.", "C")},
    ]

    # Real-wage points from the processed CSV (CTC anchors only; PLFS take-home excluded)
    real = []
    with (ROOT / "data/processed/fresher_salary_real.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if "CTC" not in r["concept"] or "NOT CTC" in r["concept"]:
                continue
            nom = r["nominal_lpa"] or None
            lo, hi = float(r["nominal_low"]), float(r["nominal_high"])
            real.append({
                "year": int(r["year"]), "employer": r["employer"],
                "nominal": float(nom) if nom else round((lo + hi) / 2, 2),
                "nominal_range": None if nom else [lo, hi],
                "real_2025": round(float(r["real_lpa_2025_prices"]), 2) if nom else
                round((float(r["real_lpa_2025_prices"]) + float(r["real_lpa_2025_prices_high"])) / 2, 2),
                "grade": r["source_grade"], "url": r["source_url"], "org": r["source_org"],
                "cpi_status": r["cpi_status"],
            })
    real.sort(key=lambda x: (x["year"], x["employer"]))

    context = [
        {"text": "Pay is bimodal: a mass mode around ₹3–4.5 lakh and a thin elite tail.",
         "src": src("Main report", None, FULL, "Pay is now bimodal: a mass mode around ₹3–4.5 lakh and a thin elite tail.")},
        {"text": "Real entry pay at mass recruiters fell about 55% from 2010 to 2025 (₹3.2 lakh to ₹3.36 lakh nominal; central estimate, CPI-deflated by the project).",
         "src": src("Project calculation, World Bank CPI", None, NOTES_GRAD, "| ₹3.2 LPA (2010) → ₹3.36 LPA (2025), central | −55% |")},
        {"text": "Only about 4.4% of 22–24-year-old engineering graduates nationally hold formal jobs paying ₹6 lakh a year or more (PLFS 2025, all branches; small sample).",
         "src": src("Avanti Fellows, PLFS 2025", avanti_plfs, NOTES_GRAD, "Only 4.42% of the 22–24 cohort (range 3.6–4.4%) hold formal jobs at ₹6 LPA or more.", "B")},
        {"text": "College tier moves pay far more than placement: NIRF medians fall about five times from the top band to ranks 151–200.",
         "src": src("Main report", avanti_emp, FULL, "a gap of about five times", "B")},
    ]
    return {"nirf": nirf, "nirf_src": nirf_src, "ladder": ladder, "real": real, "context": context}


# ---------------------------------------------------------------- tiers and branches
def build_tiers() -> list[dict]:
    g = NOTES_GRAD
    cov = src("Avanti Fellows", "https://docs.avantifellows.org/analyses/employability/", g,
              "Only 263 of 2,897 AICTE engineering colleges (9.1%, covering 27% of graduates) publish NIRF outcomes.", "B")
    return [
        {"id": "t1", "label": "IIT or top NIT", "nirf": ["1–10", "11–25"], "group": "top",
         "mapping": "Closest NIRF bands: ranks 1–25. Our approximation."},
        {"id": "t2", "label": "Other NIT, IIIT or top private", "nirf": ["26–50", "51–100"], "group": "mid",
         "mapping": "Closest NIRF bands: ranks 26–100. Our approximation."},
        {"id": "t3", "label": "Tier-2 private or state college", "nirf": ["101–150", "151–200"], "group": "mass",
         "mapping": "Closest NIRF bands: ranks 101–200. Our approximation."},
        {"id": "t4", "label": "Tier-3 college", "nirf": [], "group": "mass",
         "mapping": "Not in NIRF data: only 263 of 2,897 AICTE engineering colleges publish outcomes. Mass-recruiter pay and the PLFS median are the closest anchors.",
         "src": cov},
    ]


def build_branches() -> list[dict]:
    smart = "https://news.careers360.com/tcs-skips-campus-placement-adopts-smart-hiring-program-for-bca-bsc-math-statistics-electronics/amp"
    aishe = "https://educationforallinindia.com/wp-content/uploads/2024/04/AISHE_Report_2021-22_Ministry_of_Education.pdf"
    rung = "https://docs.avantifellows.org/analyses/plfs/rungs/07-degree-engineering/"
    isro = "https://www.isro.gov.in/media_isro/pdf/recruitmentNotice/2026/August/Bilingual_Advertisement_27082026.pdf"
    edp = "https://educationpost.in/news/education/aicte-data-shows-btech-seat-enrolment-hits-eightyear-high-as-computer-science-drives-growth"
    nk = "https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm"
    aim_semi = "https://analyticsindiamag.com/ai-hirings/indias-electronics-engineers-face-new-hiring-realities"
    return [
        {"id": "cse", "label": "CSE or IT", "related": ["it_services", "gcc", "banking_fintech", "consulting"],
         "points": [
             {"text": "The sector ratings on this page were made for a median fresh BTech CS graduate, so they apply most directly to you.",
              "src": src("Sector index", None, "sectors/README.md", "for a typical new BTech computer science graduate")},
             {"text": "Competition is large: 3,90,245 of 12.53 lakh BTech entrants in 2024-25 chose CS and allied branches, and computer engineering graduates are heading for about 4.4 lakh in 2026-27, up from 2.62 lakh in 2023-24 (forecast).",
              "src": src("EducationPost; AISHE; project estimate", edp, FULL, "3,90,245 of 12.53 lakh BTech entrants (about 31%)", "C", also=(FCST,))},
         ]},
        {"id": "aiml", "label": "AI, ML or data science", "related": ["artificial_intelligence", "gcc", "banking_fintech"],
         "points": [
             {"text": "AI/ML hiring rose 29% in 2026 (81% since 2024), but demand is heavily skewed towards experienced professionals.",
              "src": src("Naukri via NewKerala/ANI", nk, "sectors/artificial_intelligence/README.md", "heavily skewed towards experienced professionals", "C")},
             {"text": "The real fresher channel is AI-augmented software engineering across all sectors, not the AI sector itself. Entry AI/ML roles pay ₹6–12 lakh.",
              "src": src("AI sector file", None, "sectors/artificial_intelligence/README.md", "AI-augmented software engineering across all sectors")},
             {"text": "AI and data science branches took their first students around 2020-21, so the first large cohorts graduate from 2024-25 to 2026. The repo has no outcome data for these branches yet.",
              "src": src("AICTE/AISHE notes", None, NOTES_GRAD, "Their first large graduating cohorts would arrive in 2024-25 to 2026.")},
         ]},
        {"id": "ece", "label": "ECE", "related": ["semiconductors", "automotive_ev", "telecommunications", "defence_aerospace_space"],
         "points": [
             {"text": "Core chip design (RTL, physical design) is ECE-dominated. Design-GCC hiring fell 22% year on year; about 35% of design-GCC recruitment is software-type work.",
              "src": src("Analytics India Magazine", aim_semi, "sectors/semiconductors/README.md", "Core RTL/physical design is ECE-dominated", "C")},
             {"text": "ISRO's 2026 notice listed 99 electronics posts against 21 computer science posts.",
              "src": src("ISRO recruitment notice", isro, "sectors/defence_aerospace_space/README.md", "21 CS posts vs 99 electronics", "A")},
             {"text": "Software routes stay open too: about half of formally employed engineering graduates of all branches work in software and IT.",
              "src": src("Avanti Fellows, PLFS 2025", rung, NOTES_GRAD, "51.6% of all formally employed engineering graduates (all branches) work in Software & IT", "B")},
         ]},
        {"id": "oth", "label": "Other engineering", "related": ["it_services", "automotive_ev", "manufacturing", "energy"],
         "points": [
             {"text": "51.6% of formally employed engineering graduates of all branches work in software and IT, so many mechanical, civil and electrical graduates compete for the same software roles.",
              "src": src("Avanti Fellows, PLFS 2025", rung, NOTES_GRAD, "That implies many mechanical, civil, ECE and EE graduates compete for the same software roles.", "B")},
             {"text": "Automotive ER&D drives are branch-mixed. The repo has no sector ratings made specifically for non-CS branches.",
              "src": src("Automotive sector file", None, "sectors/automotive_ev/README.md", "drives are branch-mixed")},
         ]},
        {"id": "bca", "label": "BCA or BSc", "related": ["it_services", "consulting", "cybersecurity"],
         "points": [
             {"text": "IT services formally opened entry hiring to BCA and BSc graduates; TCS Smart Hiring (2021) is the clearest example. No volumes or salaries were disclosed.",
              "src": src("Careers360, Oct 2021", smart, NOTES_GRAD, "No volumes or salaries were disclosed.", "C")},
             {"text": "About 1.46 lakh BCA graduates a year (AISHE 2021-22) compete in the same entry pool as CS BTech graduates.",
              "src": src("AISHE 2021-22", aishe, FULL, "about **1.46 lakh BCA graduates** a year", "A")},
             {"text": "The sector ratings were made for BTech CS graduates. The repo has no BCA or BSc outcome data, so read every rating here as an upper bound for you.",
              "src": src("Graduate supply notes", None, NOTES_GRAD, "No figures were found on Infosys's hiring of BCA/BSc graduates")},
         ]},
    ]


# ---------------------------------------------------------------- 2027 scenarios
def build_scenarios() -> dict:
    fr = read(FCST)
    rows = md_table(section(fr, r"2\. Scenario table"))
    head = rows[0]
    names = ["conservative", "base", "optimistic"]
    weights = [re.search(r"~(\d+)%", h).group(1) for h in head[1:4]]
    table = []
    for r in rows[1:]:
        table.append({"indicator": plain(r[0]), "values": {n: plain(r[i + 1]) for i, n in enumerate(names)}})
    verify(FCST, "probability weights are analyst judgement, not model outputs")

    model = {}
    with (ROOT / "data/forecasts/scenarios_2027.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            ind, per = r["indicator"], r["period"]
            pick = None
            if ind == "Mass-recruiter fresher CTC, nominal":
                pick = ("ctc_nominal", "Mass-recruiter fresher CTC, nominal, 2027", "₹ lakh a year", 2)
            elif ind == "Mass-recruiter fresher CTC, real change 2026->2027":
                pick = ("ctc_real_change", "Mass-recruiter CTC, real change 2026 to 2027", "%", 1)
            elif ind == "GCC headcount in India" and per == "FY2027":
                pick = ("gcc", "GCC headcount in India, FY2027", "million people", 2)
            elif ind.startswith("IT-sector fresher hiring - Xpheno") and per == "FY2027":
                pick = ("xpheno", "IT-sector fresher hiring, Xpheno definition, FY2027", "freshers", -3)
            elif ind == "Indian startup funding (Tracxn basis)" and per == "CY2027":
                pick = ("funding", "Indian startup funding, 2027", "US$ bn", 1)
            if not pick:
                continue
            key, label, unit, nd = pick
            m = model.setdefault(key, {"label": label, "unit": unit, "confidence": r["confidence"], "values": {}})
            m["values"][r["scenario"]] = [round(float(r["p10"]), nd), round(float(r["p50"]), nd), round(float(r["p90"]), nd)]
    interval_note = ("P10–P90 = 80% interval of a Monte Carlo over each scenario's stated assumption ranges. "
                     "It is the spread inside one scenario, not a probability of the scenario.")
    verify("data/forecasts/scenarios_2027.csv", "not a probability of the scenario")

    fr_src = src("Forecast report 2027", None, FCST, "## 2. Scenario table (calendar 2027 unless stated)")
    it_src = src("IT services sector file", None, "sectors/it_services/README.md", "Top-five fresher intake (annualised)")
    gcc_src = src("GCC sector file", None, "sectors/gcc/README.md", "GCC headcount growth")
    st_src = src("Startups sector file", None, "sectors/startups/README.md", "AI-startup hiring hit first if AI valuations reprice")
    reading = {
        "conservative": {
            "mass": ["Mass-recruiter intake is the line to watch: the top five would take under 55k freshers with offers deferred, and pay stays flat in nominal terms, which is a fall in real terms.", [fr_src, it_src]],
            "mid": ["GCC growth slows to about 5% and AI-ML postings grow under 10%, so the better-paid routes your campus feeds narrow, and mass-recruiter offers become the fallback.", [fr_src, gcc_src]],
            "top": ["The top tier is not immune: AI-startup hiring is hit first if AI valuations reprice, and GCC growth slows to about 5%.", [fr_src, st_src]],
        },
        "base": {
            "mass": ["Volumes stay about where FY26 left them: top-five intake of 60k–85k and pay flat at ₹3–3.6 lakh, about a 5% real fall. Not a collapse, and not a recovery.", [fr_src, it_src]],
            "mid": ["GCCs grow 8–12% and AI-ML postings 15–30%, but both stay experience-weighted. Graduate programmes, mostly at tier-1/2 campuses, are the realistic entry point.", [fr_src, gcc_src]],
            "top": ["The gap between a small, well-paid top tier and a large, stagnant median keeps widening, in your favour on pay.", [fr_src]],
        },
        "optimistic": {
            "mass": ["Top-five intake rises above 90k and FY28 offers go up. Even this case does not restore FY22-style mass hiring, and pay rises only in premium tracks.", [fr_src, it_src]],
            "mid": ["GCC growth of 12–15% and AI-ML postings above +30% open more AI, data and cyber graduate cohorts.", [fr_src, gcc_src]],
            "top": ["AI services revenue takes off and GCCs add AI, data and cyber cohorts. FY22-style mass hiring still does not return.", [fr_src, gcc_src]],
        },
    }
    verify(FCST, "**Even the optimistic case does not restore FY22-style mass hiring**")
    verify(FCST, "The gap between a small, well-paid top tier and a large, stagnant median **keeps widening**.")
    for n in names:
        for g in reading[n]:
            t, s = reading[n][g]
            reading[n][g] = {"text": t, "src": s}
    triggers = [plain(r[0]) + ": conservative if " + plain(r[1]) + "; optimistic if " + plain(r[2])
                for r in md_table(section(fr, r"4\. Triggers"))[1:]]
    return {
        "made_on": FORECAST_DATE,
        "names": names, "weights": dict(zip(names, weights)),
        "weights_note": "Scenario weights are analyst judgement about the economy, not your chance of a job.",
        "table": table, "model": model, "interval_note": interval_note,
        "reading": reading, "triggers": triggers[:3],
        "conflict_note": ("The report's base case says starting pay falls about 4–5% after inflation, and the model in "
                          "data/forecasts/scenarios_2027.csv gives about 4% (range 3–5%)."),
        "src": fr_src,
        "csv_src": {"label": "data/forecasts/scenarios_2027.csv", "url": None,
                    "repo": "data/forecasts/scenarios_2027.csv", "repo_url": BLOB + "data/forecasts/scenarios_2027.csv"},
    }


# ---------------------------------------------------------------- levers ("what improves your odds")
def build_levers() -> list[dict]:
    fortune = "https://fortune.com/2026/12/08/young-workers-ai-entry-level-software-jobs-bar-going-up-burning-glass-girls-who-code/"
    signal = "https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026"
    nk = "https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm"
    pm = ("https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-"
          "rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362")
    iitk = "https://www.iitk.ac.in/placement-day-1-2026-27"
    iitd = "https://news.careers360.com/iit-delhi-placements-2025-2026-1275-job-offers-33-pc-ppo-rise-record-international-japan-united-kingdom"
    dtn = "https://www.dtnext.in/national/2019/03/21/employability-for-newage-jobs-on-average-is-mere-17-percent-report"
    bt_jun = "https://www.businesstoday.in/technology/story/it-hiring-falls-to-28-month-low-but-demand-for-ai-talent-remains-strong-535469-2026-06-08"
    quess = "https://cxotoday.com/media-coverage/india-gccs-shift-from-hiring-to-role-adjacent-reskilling-to-build-ai-talent-quess-corp/"
    fm = "https://news.careers360.com/indias-gcc-workforce-expected-create-4-lakh-jobs-for-freshers-2030-firstmeridian/amp"
    pib = "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf"
    flex = "https://flexiple.com/gcc/statistics"
    h1b = "https://businesstoday.in/nri/visa/story/h-1b-visa-registrations-plunge-92-percent-as-top-six-indian-it-firms-cut-down-filing-report-558420-2026-09-29"
    icef = "https://monitor.icef.com/2026/11/new-international-enrolments-in-us-fell-18-in-2025-26-new-data-says-trend-is-continuing"
    return [
        {"id": "proof", "title": "Show work that AI does not automate",
         "claim": "Employers have stopped hiring juniors to learn on the job, so evidence of real work counts: debugging and reviewing AI-generated code, systems and security work, domain knowledge.",
         "strength": "Moderate", "tiers": ["t1", "t2", "t3", "t4"], "branches": [], "sectors": [],
         "evidence": [
             {"text": "In entry-level computing postings, mentions of problem-solving, communication and collaboration rose 18% in three years; named tools fell 11% (US data).",
              "src": src("Fortune / Burning Glass, Dec 2026", fortune, NOTES_AI, "mentions of problem-solving, communication and collaboration rose **18%**", "C")},
             {"text": "Classic fresher tasks (maintenance, manual testing, L1 support) are the most AI-exposed.",
              "src": src("IT services sector file", None, "sectors/it_services/README.md", "Classic fresher tasks (maintenance, manual testing, L1 support) are the most AI-exposed.")},
             {"text": "The report's conclusion names the scarce asset as evidence of debugging and reviewing AI-generated code, systems and security work, and domain knowledge (our inference from mostly US evidence).",
              "src": src("Main report, conclusion", None, FULL, "debugging and reviewing AI-generated code, systems and security work, domain knowledge")},
         ]},
        {"id": "ai", "title": "Become fluent with AI tools, on top of fundamentals",
         "claim": "AI/ML is the fastest-growing job family and AI-skilled entry roles pay a premium, but most AI demand is for experienced people.",
         "strength": "Moderate", "tiers": ["t1", "t2", "t3", "t4"], "branches": ["aiml", "cse"], "sectors": ["artificial_intelligence", "gcc"],
         "evidence": [
             {"text": "Naukri AI/ML hiring +29% in 2026 (+81% since 2024) while IT-software services hiring was flat.",
              "src": src("NewKerala/ANI, Naukri year-end", nk, FULL, "Naukri's 2026 year-end review shows **AI/ML hiring +29%**", "C")},
             {"text": "Entry-level AI, cloud and cybersecurity roles pay 30–60% more than commodity roles.",
              "src": src("TeamLease Digital via People Matters", pm, NOTES_IT, "Entry-level AI, cloud and cybersecurity roles pay 30–60% more than commodity roles", "B/C")},
             {"text": "Front-end engineer share fell about 25% since ChatGPT; AI/ML rose 39% and cybersecurity 3% (US data).",
              "src": src("SignalFire 2026", signal, NOTES_AI, "**Front-end engineer share** fell about 25% since ChatGPT, while cybersecurity rose 3% and AI/ML 39%.", "C")},
         ]},
        {"id": "intern", "title": "Turn an internship into a pre-placement offer",
         "claim": "PPOs are a large and growing channel at top campuses; internships are still a minority experience, which makes them a differentiator. There is no data on PPOs at tier-2/3 colleges.",
         "strength": "Indicative", "tiers": ["t1", "t2", "t3", "t4"], "branches": [], "sectors": [],
         "evidence": [
             {"text": "IIT Kanpur, Dec 2026: 313 PPOs extended and 271 accepted, alongside a record 817 Day 1 offers.",
              "src": src("IIT Kanpur official release", iitk, NOTES_NOW, "313 PPOs extended and 271 accepted", "A")},
             {"text": "IIT Delhi had 1,275 offers by December 2025, with PPOs up 33%.",
              "src": src("Careers360", iitd, NOTES_NOW, "IIT Delhi had 1,275 offers by December 2025, with PPOs up 33%.", "B")},
             {"text": "In 2019 only 40% of engineering students had done an internship, 7% more than one, and 36% had projects beyond coursework.",
              "src": src("Aspiring Minds 2019 via DT Next", dtn, NOTES_GRAD, "40% of engineering students had internships, 7% had multiple internships, 36% had done projects beyond coursework", "C")},
         ]},
        {"id": "gcc", "title": "Target GCC graduate programmes",
         "claim": "GCCs are the fastest-growing employer and pay better, but most of their demand is for experienced engineers and their graduate programmes recruit mostly at tier-1/2 campuses.",
         "strength": "Moderate", "tiers": ["t1", "t2"], "branches": [], "sectors": ["gcc", "banking_fintech", "healthcare", "logistics", "automotive_ev"],
         "evidence": [
             {"text": "GCCs were 18% of active tech openings by June 2026, up 31% year on year.",
              "src": src("Business Today, Jun 2026", bt_jun, FULL, "By June 2026 they accounted for 18% of active tech openings, up 31% year on year", "B")},
             {"text": "Engineers with 4–12 years' experience were about 56% of GCC demand in Q1 FY27.",
              "src": src("CXOToday/Quess", quess, FULL, "about **56% of GCC demand**", "C")},
             {"text": "The most optimistic projection is about 1 lakh entry-level GCC jobs over roughly two years to 2026, from a staffing firm.",
              "src": src("Careers360/PTI (FirstMeridian)", fm, FULL, "about 1 lakh entry-level GCC jobs over roughly two years to 2026", "D")},
         ]},
        {"id": "bfsi", "title": "Look at BFSI technology, not only quant",
         "claim": "BFSI GCCs are probably the largest non-IT-services employer of CS freshers by volume. Quant/HFT pays the most but hires tens per firm, almost all at IITs.",
         "strength": "Moderate", "tiers": ["t1", "t2", "t3"], "branches": ["cse", "aiml"], "sectors": ["banking_fintech", "gcc"],
         "evidence": [
             {"text": "BFSI is probably the most important non-IT-services employer of CS freshers by volume, mainly through BFSI GCCs.",
              "src": src("Banking sector file", None, "sectors/banking_fintech/README.md", "**most important non-IT-services employer of CS freshers by volume**", "B/C")},
             {"text": "Crore-plus packages were under 3% of IIT Kharagpur's offers in Dec 2026.",
              "src": src("Business Today, 9 Dec 2026", "https://www.businesstoday.in/latest/trends/photo/iit-placements-2026-a-rs9-crore-offer-but-crore-plus-packages-are-under-3-of-kharagpurs-offers-572006-2026-12-09",
                         FULL, "crore-plus packages were under 3% of IIT Kharagpur's offers", "B")},
         ]},
        {"id": "cyber", "title": "Use the cybersecurity and data-protection route",
         "claim": "L1 SOC analyst roles at managed security providers and IT-services SOCs are a real fresher route, and India's data-protection law adds compliance work from May 2027. Hands-on practice matters more than headcount gaps suggest.",
         "strength": "Moderate", "tiers": ["t2", "t3", "t4"], "branches": ["cse", "bca", "ece"], "sectors": ["cybersecurity", "consulting", "government_digital"],
         "evidence": [
             {"text": "Main route is L1 SOC analyst; home-lab or CTF experience and a certification help (analyst judgement).",
              "src": src("Cybersecurity sector file", None, "sectors/cybersecurity/README.md", "home-lab/CTF experience and a certification help")},
             {"text": "DPDP core obligations take effect on 13 May 2027, a likely boost to privacy, security and compliance engineering (forecast).",
              "src": src("PIB", pib, FCST, "DPDP core obligations in force", "A")},
             {"text": "The talent gap is now a skills gap, not a headcount gap: shortages eased in 2025 and employers want hands-on experience.",
              "src": src("Cybersecurity sector file", None, "sectors/cybersecurity/README.md", "**skills gap, not a headcount gap**")},
         ]},
        {"id": "mass", "title": "Keep mass recruiters in the plan",
         "claim": "IT services is still the largest single entry route, at roughly a third of FY22 intake. For most colleges it remains the volume option, at flat pay.",
         "strength": "Strong", "tiers": ["t3", "t4"], "branches": ["cse", "bca", "oth", "ece"], "sectors": ["it_services", "consulting"],
         "evidence": [
             {"text": "Infosys about 20k and HCLTech 10–11k planned for FY27; TCS made about 25,000 FY27 offers versus more than 40,000 a year before.",
              "src": src("IT services sector file", None, "sectors/it_services/README.md", "Infosys ~20k and HCLTech 10–11k planned for FY27", "B")},
             {"text": "Wipro: \"We don't have any target for fresher hiring\" for FY27.",
              "src": src("Business Today, Apr 2026", "https://www.businesstoday.in/technology/story/wipro-hits-pause-on-campus-hiring-as-ai-shift-forces-526096-2026-04-17",
                         "sectors/it_services/README.md", "\"We don't have any target for fresher hiring\"", "B")},
         ]},
        {"id": "city", "title": "Be ready to move to the GCC cities",
         "claim": "Better-paid entry routes (GCCs, AI roles) are more concentrated in Bengaluru, Hyderabad and Pune than mass IT-services hiring is.",
         "strength": "Indicative", "tiers": ["t2", "t3", "t4"], "branches": [], "sectors": ["gcc", "artificial_intelligence"],
         "evidence": [
             {"text": "GCC shares: Bengaluru about 34–39%, Hyderabad about 20%, Pune 15–20%.",
              "src": src("Flexiple (citing JLL and state governments)", flex, NOTES_IT, "For GCCs, Bengaluru (about 34–39%), Hyderabad (about 20%) and Pune (15–20%) dominate.", "C")},
             {"text": "Median software-engineer pay is ₹15.7 lakh in Bengaluru against ₹7.6 lakh in Chennai (all experience levels).",
              "src": src("Flexiple", flex, NOTES_IT, "median software-engineer pay is ₹15.7L in Bengaluru, against ₹7.6L in Chennai", "C")},
         ]},
        {"id": "abroad", "title": "Do not count on going abroad as a fallback",
         "claim": "The outward routes narrowed in 2026, so going abroad is not an easy exit from a weak domestic market.",
         "strength": "Moderate", "tiers": ["t1", "t2", "t3", "t4"], "branches": [], "sectors": [],
         "evidence": [
             {"text": "H-1B registrations from the six largest Indian IT firms fell 92%, from 21,919 to 1,763, for FY2027.",
              "src": src("Business Today, Sep 2026", h1b, FULL, "fell **92%, from 21,919 to 1,763**", "B")},
             {"text": "Indian graduate enrolment in the US fell 34% in 2025/26.",
              "src": src("ICEF Monitor", icef, FULL, "Indian graduate enrolment in the US fell **34% in 2025/26**", "B")},
         ]},
    ]


# ---------------------------------------------------------------- honesty
def build_honesty() -> dict:
    xph = "https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21"
    careers = "https://news.careers360.com/btech-engineering-college-aicte-data-course-placement-admission-graduation-aishe-vacant-seats"
    return {
        "why": [
            {"text": "No dataset links individual students to outcomes, so nothing here can be turned into your personal odds.",
             "src": src("Research limitations", None, LIMITS, "No official fresher-hiring series exists for India.")},
            {"text": "College placement figures are self-reported. NIRF colleges report 67–81% placed in every rank band, and AICTE's \"placed\" counts exceed the number of graduates in several states.",
             "src": src("Main report", careers, FULL, "self-reported placement rates are 67–81% in every rank band", "B")},
            {"text": "Sector-wide fresher levels are uncertain by about ±50%. Read every band as a range, and the direction (flat volumes, sharper sorting) as the most reliable finding.",
             "src": src("Forecast report", None, FCST, "Sector-wide fresher levels are uncertain by about ±50%.")},
        ],
        "gaps": [
            {"title": "No CS-specific PLFS data",
             "text": "National labour surveys report engineering graduates as one group, so CS outcomes cannot be separated from other branches.",
             "src": src("Main report, conclusion", None, FULL, "CS-specific outcomes in PLFS")},
            {"title": "No agreed GCC fresher count",
             "text": "GCC headcount is well sourced, but estimates of freshers hired run from about 0.6 to 1.5 lakh a year, all degrees, depending on who counts as a fresher.",
             "src": src("GCC sector file", None, "sectors/gcc/README.md", "fresher intake has no agreed figure")},
            {"title": "Disputed fresher-hiring totals",
             "text": "Xpheno's 600k (FY22) to 120k (FY25) has no published method. A bottom-up count of five firms alone gives about 83–88k for FY25, which leaves little room for everyone else. Figures from TCS, Infosys, Wipro and HCLTech show a 63% fall from FY22 to FY26.",
             "src": src("Business Today (Xpheno); IT services sector file", xph, "sectors/it_services/README.md", "The Xpheno \"600k → 120k\" fresher claim is **disputed** (no method published)", "B", also=(FULL,))},
            {"title": "Few tier-2 and tier-3 outcomes",
             "text": "Only 263 of 2,897 AICTE engineering colleges publish NIRF outcomes, and there is no verified tier-2/3 data for the 2026-27 season.",
             "src": src("Current outlook notes", None, NOTES_NOW, "There is no verified data on salaries or on tier-2/3 colleges.", also=(NOTES_GRAD,))},
            {"title": "No study of AI and actual hires in India",
             "text": "For India there is a World Bank study of job ads: entry-level ads exposed to AI grew 21% more slowly. Nobody has followed actual fresher hires.",
             "src": src("World Bank, via the main report", "https://documents1.worldbank.org/curated/en/099520310212533663/pdf/IDU-1bf9cfe2-ce51-4c62-b46e-613807362ae4.pdf", FULL, "**No study follows actual fresher hires in India by how exposed the job is to AI.**", "A")},
        ],
    }


def main() -> int:
    data = {
        "meta": {
            "title": "Fresher market explainer",
            "data_cutoff": DATA_CUTOFF,
            "repo_url": REPO_URL,
            "blob": BLOB,
            "generator": "analysis/python/build_tool_data.py",
            "rating_scale": [{"level": n, "word": w} for _, n, w in sorted(RATING_SCALE, key=lambda x: x[1])],
        },
        "tiers": build_tiers(),
        "branches": build_branches(),
        "sectors": build_sectors(),
        "pay": build_pay(),
        "scenarios": build_scenarios(),
        "levers": build_levers(),
        "honesty": build_honesty(),
    }
    check_numbers(data)
    if _errors:
        print("Build failed; every figure must trace to a repo file:", file=sys.stderr)
        for e in _errors:
            print("  -", e, file=sys.stderr)
        return 1

    TOOL.mkdir(exist_ok=True)
    js = json.dumps(data, ensure_ascii=False, indent=1)
    (TOOL / "tool_data.json").write_text(js + "\n", encoding="utf-8")

    template = (TOOL / "template.html").read_text(encoding="utf-8")
    marker = "/*__TOOL_DATA__*/null"
    template = template.replace("{{CUTOFF}}", CUTOFF_TEXT)
    if template.count(marker) != 1:
        print(f"template must contain {marker!r} exactly once", file=sys.stderr)
        return 1
    inline = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    (TOOL / "index.html").write_text(template.replace(marker, inline), encoding="utf-8")
    print(f"wrote {TOOL / 'tool_data.json'} ({len(data['sectors'])} sectors, "
          f"{len(data['pay']['ladder'])} pay rows, {len(data['levers'])} levers)")
    print(f"wrote {TOOL / 'index.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
