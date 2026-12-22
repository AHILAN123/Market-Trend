#!/usr/bin/env python3
"""Build the data for the student tool (tool/).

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
    num = r"\d[\d,]*(?:\.\d+)?"
    full = lambda n: f"{float(n.replace(',', '')) * 1000:.0f}"  # 60k and 60,000 are the same figure
    t = re.sub(rf"({num})[–-]({num})k\b", lambda m: f"{full(m[1])} {full(m[2])}", t)
    t = re.sub(rf"({num})k\b", lambda m: full(m[1]), t)
    found = set()
    for n in re.findall(num, t):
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


# ---------------------------------------------------------------- sectors
RATING_SCALE = [  # ordered: first match wins; the number only orders the repo's words
    (r"^very low", 1, "Very low"),
    (r"^high", 6, "High"),
    (r"^medium-high", 5, "Medium-high"),
    (r"^(low-medium|medium-low|low to moderate|moderate to low)", 3, "Low-medium"),
    (r"^(medium|moderate)", 4, "Medium"),
    (r"^low", 2, "Low"),
]

# Where a sector file says the college matters: who it favours, the words in the file, and the note we show.
TIER_NOTES = {
    "gcc": ("tier12", "Real graduate programmes exist, mostly at tier-1/2 campuses", "the graduate programmes are mostly at tier-1 and tier-2 colleges"),
    "banking_fintech": ("tier12", "**Medium-high** for BFSI GCCs (tier-1/2 campuses)", "global banks hire mostly at tier-1 and tier-2 colleges"),
    "retail_ecommerce": ("tier1", "**Moderate for tier-1 campus graduates, low for others.**", "chances are medium at tier-1 colleges and low at the rest"),
    "startups": ("tier1", "Small cohorts, mostly from tier-1 campuses", "startups hire small batches, mostly at tier-1 colleges"),
    "automotive_ev": ("tier1", "OEM GCCs favour tier-1 campuses", "car makers' own offices prefer tier-1 colleges"),
}
CONFIDENCE_WORDS = {"HIGH": "High", "MODERATE": "Medium", "LOW": "Low"}
RETAIL_LOW_FOR_OTHERS = "retail_ecommerce"


def rating_level(text: str) -> tuple[int, str]:
    t = plain(text).lower()
    for rx, n, word in RATING_SCALE:
        if re.match(rx, t):
            return n, word
    _errors.append(f"unrated accessibility text: {text!r}")
    return 0, "Unrated"


CASES = {"Bad case": "conservative", "Most likely": "base", "Good case": "optimistic"}


def sector_scenarios(body: str) -> dict:
    """The three 2027 cases on a sector page: a list ("- **Bad case:** ...") or a table with one column per case."""
    sec = section(body, r"5\.")
    basis_m = re.search(r"^\*(Forecast.*)\*$", sec, re.M)
    out = {"basis": plain(basis_m.group(1)) if basis_m else "Forecast", **{k: "" for k in CASES.values()}}
    for name, text in re.findall(r"^- \*\*(Bad case|Most likely|Good case):\*\*\s*(.+)$", sec, re.M):
        text = plain(text)
        out[CASES[name]] = text[0].upper() + text[1:]
    rows = md_table(sec)
    if rows:
        for i, h in enumerate(rows[0]):
            for name, k in CASES.items():
                if h.startswith(name):
                    out[k] = ". ".join(f"{plain(r[0])}: {plain(r[i])}" for r in rows[1:]) + "."
    if not all(out[k] for k in CASES.values()):
        _errors.append(f"a 2027 case is missing for the sector page starting {body[:40]!r}")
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
        # The one-line reason is the page's own plain-words answer, without its rating word.
        box = re.search(r"^> \*\*Can a fresher get in\?\*\* (.+)$", body, re.M)
        if not box:
            _errors.append(f"no 'Can a fresher get in?' line in {rel}")
        # Drop the leading bold rating word (e.g. "**MODERATE.**"); the index table already gives it.
        conf_detail = plain(re.sub(r"^\*\*[^*]+\*\*\s*", "", section(body, r"Confidence")))
        conf_detail = re.sub(r",? ?\(?\b[A-D](?:/[A-D])?\)", lambda m: ")" if m[0].startswith(",") else "", conf_detail)  # no letter grades here
        level, word = rating_level(access)
        reason = re.sub(r"^[\w-]+( \w+)?\. ", "", plain(box.group(1))) if box else ""
        item = {
            "key": key,
            "name": name,
            "rating_text": access,
            "level": level,
            "level_word": word,
            "reason": reason,
            "direction_2026": direction,
            "base_2027": base27,
            "confidence": CONFIDENCE_WORDS[plain(conf).split(" ")[0]],
            "confidence_detail": conf_detail,
            "scenarios_2027": sector_scenarios(body),
            "repo": rel,
            "repo_url": BLOB + rel,
            "tier_skew": None,
            "tier_note": None,
        }
        if key in TIER_NOTES:
            skew, snippet, note = TIER_NOTES[key]
            verify(rel, snippet)
            item["tier_skew"] = skew
            item["tier_note"] = note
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

    nirf_src = src("Avanti Fellows, from what colleges report to the NIRF ranking", avanti_emp,
                   NOTES_GRAD, "Placed share and median salary (median of institute medians):", "B")

    # Ladder rows: lo/hi in lakh per year. Kind: mass | band | premium | outlier
    ladder = [
        {"id": "plfs", "label": "Money in hand in the first year of a formal job, all engineers",
         "lo": 3.0, "hi": 3.0, "kind": "mass", "tiers": ["t3", "t4"],
         "note": "₹25,000 a month in hand, times 12. An offer (CTC) also counts things you never see in hand, so don't compare the two directly.",
         "src": src("Avanti Fellows, from the national job survey (PLFS) 2025", avanti_plfs, NOTES_GRAD,
                    "Formal wage at under one year of tenure: median ₹25,000 a month, p75 ₹35,000, p90 ₹50,000", "B")},
        {"id": "mass", "label": "First offer at big IT firms (TCS, Infosys, Wipro and others)",
         "lo": 3.0, "hi": 3.6, "kind": "mass", "tiers": ["t2", "t3", "t4"],
         "note": "About the same number of rupees since 2007–08.",
         "src": src("People Matters; Business Today, Feb 2026", pm, NOTES_IT,
                    "Mass-recruiter fresher pay has stayed at roughly ₹3–3.6 LPA in nominal terms from 2007–08 to 2026", "B/C")},
    ]
    tier_of_band = {1: "t1", 11: "t1", 26: "t2", 51: "t2", 101: "t3", 151: "t3"}
    for b in nirf:
        ladder.append({"id": f"nirf{b['lo']}", "label": f"Colleges ranked {b['band']}, typical salary",
                       "lo": b["median_lakh"], "hi": b["median_lakh"], "kind": "band",
                       "tiers": [tier_of_band[b["lo"]]],
                       "note": "Reported by the colleges themselves to the government ranking (NIRF). Typical means the middle one: half report more, half less.", "src": nirf_src})
    ladder += [
        {"id": "aiml", "label": "First jobs in AI", "lo": 6.0, "hi": 12.0, "kind": "premium",
         "tiers": ["t1", "t2", "t3", "t4"],
         "note": "Rare generative-AI jobs pay more than ₹22 lakh. First jobs in AI, cloud and security pay 30–60% more than ordinary ones.",
         "src": src("TeamLease Digital via People Matters", pm, NOTES_IT,
                    "entry-level AI/ML roles pay ₹6–12 lakh, and niche GenAI roles pay more than ₹22 lakh", "B/C")},
        {"id": "banks", "label": "Banks, students hired at IITs", "lo": 10.0, "hi": 25.0, "kind": "premium", "tiers": ["t1"],
         "note": "Engineering and risk jobs.",
         "src": src("Business Today/Bloomberg, Dec 2026", bt_quant, NOTES_GRAD, "Banks pay fresh IIT hires ₹10–25 lakh.", "C")},
        {"id": "gccmed", "label": "Software engineers at GCCs in Bengaluru, all levels of experience",
         "lo": 15.7, "hi": 15.7, "kind": "premium", "tiers": ["t1", "t2"],
         "note": "This includes people with years of experience, so a fresher gets less. In Chennai it is ₹7.6 lakh.",
         "src": src("Flexiple", flex, FULL, "median software engineer salary of about **₹15.7 lakh in Bengaluru** across all experience levels", "C")},
        {"id": "iitb", "label": "IIT Bombay, typical offer in 2024-25", "lo": 20.0, "hi": 20.0, "kind": "band", "tiers": ["t1"],
         "note": "The average is ₹26.45 lakh, because a few very big offers pull it up.",
         "src": src("NewsX", iitb, NOTES_GRAD, "Median ₹20 lakh; average ₹26.45 lakh.", "C")},
        {"id": "quant", "label": "Trading firms at IITs", "lo": 100.0, "hi": 240.0, "kind": "outlier", "tiers": ["t1"],
         "note": "Up to ₹2.4 crore for about 40 IIT students at one firm, and ₹1–1.5 crore at others. The fixed salary inside such offers is reported at ₹50–70 lakh. Offers above ₹1 crore were under 3% of all offers at IIT Kharagpur.",
         "src": src("Business Today, 7 Dec 2026", bt_quant, NOTES_GRAD, "QuadEye: up to ₹2.4 crore for 40 IIT students", "C"),
         "src2": src("Business Today, 9 Dec 2026 (share of offers)", bt_kgp, FULL,
                     "crore-plus packages were under 3% of IIT Kharagpur's offers", "B"),
         "src3": src("Business Today, 2 Dec 2026 (fixed salary)", bt_quant2, NOTES_GRAD,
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
                "grade": r["source_grade"], "url": r["source_url"],
                # Two Careers360 pages have been taken down since; say so in words a reader understands.
                "org": re.sub(r" - via search snippet \(410 on fetch\)", " (page since removed)", r["source_org"]),
                "cpi_status": r["cpi_status"],
            })
    real.sort(key=lambda x: (x["year"], x["employer"]))

    context = [
        {"text": "Most freshers start at around ₹3–4.5 lakh. A small group at the top earns many times more.",
         "src": src("Our main report", None, FULL, "Pay is now bimodal: a mass mode around ₹3–4.5 lakh and a thin elite tail.")},
        {"text": "At the big IT firms the first salary went from ₹3.2 lakh in 2010 to ₹3.36 lakh in 2025. After inflation, that is about 55% less.",
         "src": src("Our calculation, with World Bank inflation data", None, NOTES_GRAD, "| ₹3.2 LPA (2010) → ₹3.36 LPA (2025), central | −55% |")},
        {"text": "Only about 4.4% of engineering graduates aged 22–24 have a formal job that pays ₹6 lakh a year or more (2025, all branches, a small sample).",
         "src": src("Avanti Fellows, from the national job survey (PLFS) 2025", avanti_plfs, NOTES_GRAD, "Only 4.42% of the 22–24 cohort (range 3.6–4.4%) hold formal jobs at ₹6 LPA or more.", "B")},
        {"text": "Your college changes pay far more than it changes whether you get placed. Typical pay at the top 10 is about five times that at colleges ranked 151–200.",
         "src": src("Avanti Fellows, from what colleges report to the NIRF ranking", avanti_emp, FULL, "a gap of about five times", "B")},
    ]
    return {"nirf": nirf, "nirf_src": nirf_src, "ladder": ladder, "real": real, "context": context}


# ---------------------------------------------------------------- tiers and branches
def build_tiers() -> list[dict]:
    g = NOTES_GRAD
    cov = src("Avanti Fellows", "https://docs.avantifellows.org/analyses/employability/", g,
              "Only 263 of 2,897 AICTE engineering colleges (9.1%, covering 27% of graduates) publish NIRF outcomes.", "B")
    return [
        {"id": "t1", "label": "IIT or top NIT", "nirf": ["1–10", "11–25"], "group": "top",
         "mapping": "We matched your college type to these ranks. It is a rough match."},
        {"id": "t2", "label": "Other NIT, IIIT or top private", "nirf": ["26–50", "51–100"], "group": "mid",
         "mapping": "We matched your college type to these ranks. It is a rough match."},
        {"id": "t3", "label": "Tier-2 private or state college", "nirf": ["101–150", "151–200"], "group": "mass",
         "mapping": "We matched your college type to these ranks. It is a rough match."},
        {"id": "t4", "label": "Tier-3 college", "nirf": [], "group": "mass",
         "mapping": "Only 263 of 2,897 engineering colleges publish results in the government ranking, and yours is probably not one of them.",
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
             {"text": "The ratings on this page were made for a new BTech CS graduate, so they fit you best.",
              "src": src("Our sector list", None, "sectors/README.md", "for a typical new BTech computer science graduate")},
             {"text": "There is a lot of competition. Of the 12.53 lakh students who started a BTech in 2024-25, 3,90,245 chose CS or a related branch. About 4.4 lakh computer engineers should graduate in 2026-27, up from 2.62 lakh in 2023-24 (forecast).",
              "src": src("EducationPost; AISHE; our estimate", edp, FULL, "3,90,245 of 12.53 lakh BTech entrants (about 31%)", "C", also=(FCST,))},
         ]},
        {"id": "aiml", "label": "AI, ML or data science", "related": ["artificial_intelligence", "gcc", "banking_fintech"],
         "points": [
             {"text": "Job ads for AI rose 29% in 2026 and 81% since 2024, but most of them ask for experience.",
              "src": src("Naukri via NewKerala/ANI", nk, "sectors/artificial_intelligence/README.md", "heavily skewed towards experienced professionals", "C")},
             {"text": "For a fresher the real opening is a normal software job where you work with AI, not a job at an AI company. First jobs in AI pay ₹6–12 lakh.",
              "src": src("Our AI page", None, "sectors/artificial_intelligence/README.md", "AI-augmented software engineering across all sectors")},
             {"text": "These branches are new. They took their first students around 2020-21, so the first big batches are only graduating now, and we found no data on how they are doing.",
              "src": src("Our notes on graduates", None, NOTES_GRAD, "Their first large graduating cohorts would arrive in 2024-25 to 2026.")},
         ]},
        {"id": "ece", "label": "ECE", "related": ["semiconductors", "automotive_ev", "telecommunications", "defence_aerospace_space"],
         "points": [
             {"text": "Chip design itself is mostly for electronics students. Openings at chip design offices fell 22% in a year, and about 35% of their hiring is for software-type work.",
              "src": src("Analytics India Magazine", aim_semi, "sectors/semiconductors/README.md", "Core RTL/physical design is ECE-dominated", "C")},
             {"text": "ISRO's 2026 notice had 99 posts for electronics and 21 for computer science.",
              "src": src("ISRO recruitment notice", isro, "sectors/defence_aerospace_space/README.md", "21 CS posts vs 99 electronics", "A")},
             {"text": "Software is open to you too. About half of all engineering graduates with a formal job, from every branch, work in software and IT.",
              "src": src("Avanti Fellows, from the national job survey (PLFS) 2025", rung, NOTES_GRAD, "51.6% of all formally employed engineering graduates (all branches) work in Software & IT", "B")},
         ]},
        {"id": "oth", "label": "Other engineering", "related": ["it_services", "automotive_ev", "manufacturing", "energy"],
         "points": [
             {"text": "Of all engineering graduates with a formal job, 51.6% work in software and IT. So many mechanical, civil and electrical graduates go for the same software jobs.",
              "src": src("Avanti Fellows, from the national job survey (PLFS) 2025", rung, NOTES_GRAD, "That implies many mechanical, civil, ECE and EE graduates compete for the same software roles.", "B")},
             {"text": "Engineering firms that work for car makers often hire several branches in one drive. We have no ratings made for branches other than CS.",
              "src": src("Our page on cars", None, "sectors/automotive_ev/README.md", "drives are branch-mixed")},
         ]},
        {"id": "bca", "label": "BCA or BSc", "related": ["it_services", "consulting", "cybersecurity"],
         "points": [
             {"text": "IT firms do hire BCA and BSc graduates for first jobs. TCS Smart Hiring, started in 2021, is the clearest example. TCS gave no numbers and no pay when it announced it.",
              "src": src("Careers360, Oct 2021", smart, NOTES_GRAD, "No volumes or salaries were disclosed.", "C")},
             {"text": "About 1.46 lakh people finished a BCA in 2021-22, and they apply for the same first jobs as BTech CS graduates.",
              "src": src("AISHE 2021-22", aishe, FULL, "about **1.46 lakh BCA graduates** a year", "A")},
             {"text": "The ratings were made for BTech CS graduates, and we have no job results for BCA or BSc. Read every rating here as the best case for you.",
              "src": src("Our notes on graduates", None, NOTES_GRAD, "No figures were found on Infosys's hiring of BCA/BSc graduates")},
         ]},
    ]


# ---------------------------------------------------------------- 2027 scenarios
def build_scenarios() -> dict:
    fr = read(FCST)
    rows = md_table(section(fr, r"2\. Three ways"))
    names = ["conservative", "base", "optimistic"]  # the names used in the data files
    weights = [re.search(r"~(\d+)%", h).group(1) for h in rows[0][1:4]]
    table = [{"indicator": plain(r[0]), "values": {n: plain(r[i + 1]) for i, n in enumerate(names)}} for r in rows[1:]]
    verify(FCST, "are our judgement, not the output of a model")

    model = {}
    with (ROOT / "data/forecasts/scenarios_2027.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            ind, per = r["indicator"], r["period"]
            pick = None
            if ind == "Mass-recruiter fresher CTC, nominal":
                pick = ("ctc_nominal", "First salary at big IT firms in 2027", "₹{} to ₹{} lakh", 2)
            elif ind == "Mass-recruiter fresher CTC, real change 2026->2027":
                pick = ("ctc_real_change", "The same salary after inflation, change from 2026", "{}% to {}%", 1)
            elif ind == "GCC headcount in India" and per == "FY2027":
                pick = ("gcc", "People working at GCCs by March 2027", "{} to {} million", 2)
            elif ind.startswith("IT-sector fresher hiring - Xpheno") and per == "FY2027":
                pick = ("xpheno", "Freshers hired by IT firms in FY27, as the staffing firm Xpheno counts them", "{} to {}", -3)
            elif ind == "Indian startup funding (Tracxn basis)" and per == "CY2027":
                pick = ("funding", "Money raised by Indian startups in 2027", "${}bn to ${}bn", 1)
            if not pick:
                continue
            key, label, form, nd = pick
            m = model.setdefault(key, {"label": label, "confidence": r["confidence"], "ranges": {}, "values": {}})
            vals = [round(float(r[p]), nd) for p in ("p10", "p50", "p90")]
            m["values"][r["scenario"]] = vals
            show = [f"{v:+g}" if key == "ctc_real_change" and v else f"{v:,.0f}" if key == "xpheno" else f"{v:g}" for v in vals]
            m["ranges"][r["scenario"]] = form.format(show[0], show[2]).replace("-", "−")
    interval_note = ("We ran each case many times on a computer, each time with slightly different assumptions. Eight out of ten runs "
                     "fell inside these ranges. They do not say how likely the case itself is.")
    verify("data/forecasts/scenarios_2027.csv", "not a probability of the scenario")

    fr_src = src("Our 2027 forecast", None, FCST, "## 2. Three ways 2027 could go")
    it_src = src("Our IT services page", None, "sectors/it_services/README.md", "| Freshers hired by the top five in a year |")
    gcc_src = src("Our GCC page", None, "sectors/gcc/README.md", "- **Most likely:** staff grow 8–12%")
    st_src = src("Our startups page", None, "sectors/startups/README.md", "AI startups cut hiring first if investors lose faith in AI")
    reading = {
        "conservative": {
            "mass": ["Watch the big IT firms. The top five would take fewer than 55,000 freshers, and some offers would be delayed. The first salary would not move, so after inflation it would be worth less.", [fr_src, it_src]],
            "mid": ["GCCs would grow only about 5%, and job ads for AI less than 10%. The better-paid ways in get narrower, and offers from the big IT firms become the backup.", [fr_src, gcc_src]],
            "top": ["Top colleges would feel it too. AI startups cut hiring first if investors lose faith in AI, and GCCs would grow only about 5%.", [fr_src, st_src]],
        },
        "base": {
            "mass": ["Much like this year. The top five IT firms take 60,000–85,000 freshers, and the first salary stays at ₹3–3.6 lakh, about 4–5% less after inflation. No collapse, and no recovery.", [fr_src, it_src]],
            "mid": ["GCCs grow 8–12% and job ads for AI 15–30%, but both still want mostly experienced people. Graduate programmes, mostly at tier-1 and tier-2 colleges, are the realistic way in.", [fr_src, gcc_src]],
            "top": ["The gap between a small, well-paid group at the top and everyone else keeps growing. On pay, that works in your favour.", [fr_src]],
        },
        "optimistic": {
            "mass": ["The top five IT firms take more than 90,000 freshers and make more offers for the year after. Even then the mass hiring of FY22 does not come back, and pay rises only on the better-paid tracks.", [fr_src, it_src]],
            "mid": ["GCCs grow 12–15% and job ads for AI more than 30%, so more graduate batches open up in AI, data and security.", [fr_src, gcc_src]],
            "top": ["Companies earn real money from AI services, and GCCs add batches in AI, data and security. The mass hiring of FY22 still does not come back.", [fr_src, gcc_src]],
        },
    }
    verify(FCST, "**Even the good case does not bring back the mass hiring of FY22.**")
    verify(FCST, "The gap between a small, well-paid group at the top and everyone else **keeps growing**.")
    for n in names:
        for g in reading[n]:
            t, refs = reading[n][g]
            reading[n][g] = {"text": t, "src": refs}
    triggers = [{"what": plain(r[0]), "bad": plain(r[1]), "good": plain(r[2])} for r in md_table(section(fr, r"4\. What to watch"))[1:]]
    if len(triggers) < 3 or len(table) < 8:
        _errors.append("the 2027 tables in the forecast report were not found")
    y, mo, d = FORECAST_DATE.split("-")
    return {
        "made_on": f"{int(d)} {['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][int(mo) - 1]} {y}",
        "names": names, "weights": dict(zip(names, weights)),
        "table": table, "model": model, "interval_note": interval_note,
        "reading": reading, "triggers": triggers[:4],
        "src": fr_src,
        "csv_src": {"label": "Data file", "url": None,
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
        {"id": "proof", "title": "Show work that AI can't do alone",
         "claim": "Employers hire fewer juniors just to train them, so proof of real work counts: finding bugs in AI-written code, systems and security work, knowing one industry well.",
         "strength": "Medium", "tiers": ["t1", "t2", "t3", "t4"], "branches": [], "sectors": [],
         "evidence": [
             {"text": "In US job ads for first jobs in computing, mentions of problem-solving, communication and teamwork rose 18% in three years. Mentions of named tools fell 11%.",
              "src": src("Fortune, with Burning Glass data, Dec 2026", fortune, NOTES_AI, "mentions of problem-solving, communication and collaboration rose **18%**", "C")},
             {"text": "The usual fresher tasks (maintenance, manual testing, basic support) are the ones AI can take over most easily.",
              "src": src("Our IT services page", None, "sectors/it_services/README.md", "Classic fresher tasks (maintenance, manual testing, L1 support) are the most AI-exposed.")},
             {"text": "Our own conclusion: what is rare, and so valuable, is proof that you can check AI-written code, do systems or security work, and understand an industry. Most of the evidence is from the US.",
              "src": src("Our main report", None, FULL, "debugging and reviewing AI-generated code, systems and security work, domain knowledge")},
         ]},
        {"id": "ai", "title": "Get good with AI tools, and keep the basics strong",
         "claim": "Job ads for AI grow faster than any others, and first jobs that need AI skills pay more. But most AI jobs are for experienced people.",
         "strength": "Medium", "tiers": ["t1", "t2", "t3", "t4"], "branches": ["aiml", "cse"], "sectors": ["artificial_intelligence", "gcc"],
         "evidence": [
             {"text": "On Naukri, AI hiring rose 29% in 2026 and 81% since 2024, while hiring in IT services was flat.",
              "src": src("NewKerala/ANI, Naukri year-end", nk, FULL, "Naukri's 2026 year-end review shows **AI/ML hiring +29%**", "C")},
             {"text": "First jobs in AI, cloud and security pay 30–60% more than ordinary ones.",
              "src": src("TeamLease Digital via People Matters", pm, NOTES_IT, "Entry-level AI, cloud and cybersecurity roles pay 30–60% more than commodity roles", "B/C")},
             {"text": "In the US, the share of front-end engineers has fallen about 25% since ChatGPT. AI rose 39% and security 3%.",
              "src": src("SignalFire 2026", signal, NOTES_AI, "**Front-end engineer share** fell about 25% since ChatGPT, while cybersecurity rose 3% and AI/ML 39%.", "C")},
         ]},
        {"id": "intern", "title": "Turn an internship into a job offer",
         "claim": "At top colleges more and more students get their job through an internship (a pre-placement offer, or PPO). Many students never do an internship, so one sets you apart. There is no data on PPOs at tier-2 and tier-3 colleges.",
         "strength": "Thin", "tiers": ["t1", "t2", "t3", "t4"], "branches": [], "sectors": [],
         "evidence": [
             {"text": "IIT Kanpur, December 2026: 313 PPOs made and 271 accepted, next to a record 817 offers on Day 1.",
              "src": src("IIT Kanpur official release", iitk, NOTES_NOW, "313 PPOs extended and 271 accepted", "A")},
             {"text": "IIT Delhi had 1,275 offers by December 2025, and PPOs were up 33%.",
              "src": src("Careers360", iitd, NOTES_NOW, "IIT Delhi had 1,275 offers by December 2025, with PPOs up 33%.", "B")},
             {"text": "In 2019 only 40% of engineering students had done an internship, 7% had done more than one, and 36% had built projects outside their courses.",
              "src": src("Aspiring Minds 2019 via DT Next", dtn, NOTES_GRAD, "40% of engineering students had internships, 7% had multiple internships, 36% had done projects beyond coursework", "C")},
         ]},
        {"id": "gcc", "title": "Apply to the graduate programmes of global companies (GCCs)",
         "claim": "GCCs are the fastest-growing part of Indian tech and pay better. But they mostly want experienced engineers, and their graduate programmes hire mostly at tier-1 and tier-2 colleges.",
         "strength": "Medium", "tiers": ["t1", "t2"], "branches": [], "sectors": ["gcc", "banking_fintech", "healthcare", "logistics", "automotive_ev"],
         "evidence": [
             {"text": "In June 2026 GCCs had 18% of all open tech jobs. Their openings grew 31% in a year.",
              "src": src("Business Today, Jun 2026", bt_jun, FULL, "By June 2026 they accounted for 18% of active tech openings, up 31% year on year", "B")},
             {"text": "Engineers with 4–12 years of experience were about 56% of what GCCs asked for in Q1 FY27.",
              "src": src("CXOToday/Quess", quess, FULL, "about **56% of GCC demand**", "C")},
             {"text": "The most hopeful estimate, from a staffing firm, is about 1 lakh first jobs at GCCs over roughly two years to 2026.",
              "src": src("Careers360/PTI (FirstMeridian)", fm, FULL, "about 1 lakh entry-level GCC jobs over roughly two years to 2026", "D")},
         ]},
        {"id": "bfsi", "title": "Look at banks' tech jobs, not only trading firms",
         "claim": "The tech offices of global banks are probably the largest employer of CS freshers after the IT firms. Trading firms pay the most, but each hires only tens of people, almost all at IITs.",
         "strength": "Medium", "tiers": ["t1", "t2", "t3"], "branches": ["cse", "aiml"], "sectors": ["banking_fintech", "gcc"],
         "evidence": [
             {"text": "Outside IT services, banking and finance probably hire the most CS freshers, mainly at the tech offices of global banks.",
              "src": src("Our banking page", None, "sectors/banking_fintech/README.md", "**most important non-IT-services employer of CS freshers by volume**", "B/C")},
             {"text": "Offers above ₹1 crore were under 3% of all offers at IIT Kharagpur in December 2026.",
              "src": src("Business Today, 9 Dec 2026", "https://www.businesstoday.in/latest/trends/photo/iit-placements-2026-a-rs9-crore-offer-but-crore-plus-packages-are-under-3-of-kharagpurs-offers-572006-2026-12-09",
                         FULL, "crore-plus packages were under 3% of IIT Kharagpur's offers", "B")},
         ]},
        {"id": "cyber", "title": "Consider security and data privacy",
         "claim": "Junior monitoring jobs at security companies and IT firms are a real way in, and India's privacy law adds work from May 2027. Employers want people who have practised, so build something you can show.",
         "strength": "Medium", "tiers": ["t2", "t3", "t4"], "branches": ["cse", "bca", "ece"], "sectors": ["cybersecurity", "consulting", "government_digital"],
         "evidence": [
             {"text": "The main way in is a junior security monitoring job (SOC analyst). A home lab, hacking contests (CTFs) and a certificate help. This is our judgement.",
              "src": src("Our security page", None, "sectors/cybersecurity/README.md", "home-lab/CTF experience and a certification help")},
             {"text": "The main duties under the privacy law (DPDP) start on 13 May 2027. That should add privacy and security work (forecast).",
              "src": src("Government notice (PIB)", pib, FCST, "DPDP core obligations in force", "A")},
             {"text": "Companies are short of skills, not of people. Shortages eased in 2025, and employers want hands-on experience.",
              "src": src("Our security page", None, "sectors/cybersecurity/README.md", "**skills gap, not a headcount gap**")},
         ]},
        {"id": "mass", "title": "Keep the big IT firms in your plan",
         "claim": "IT services still has more first jobs than any other sector, even at roughly a third of FY22 hiring. For most colleges it is the option with the most seats, at pay that does not move.",
         "strength": "Strong", "tiers": ["t3", "t4"], "branches": ["cse", "bca", "oth", "ece"], "sectors": ["it_services", "consulting"],
         "evidence": [
             {"text": "For FY27 Infosys plans about 20,000 freshers and HCLTech 10,000–11,000. TCS made about 25,000 offers, against more than 40,000 a year before.",
              "src": src("Our IT services page", None, "sectors/it_services/README.md", "Infosys plans about 20,000 freshers for FY27 and HCLTech 10,000–11,000", "B")},
             {"text": "Wipro on FY27: \"We don't have any target for fresher hiring.\"",
              "src": src("Business Today, Apr 2026", "https://www.businesstoday.in/technology/story/wipro-hits-pause-on-campus-hiring-as-ai-shift-forces-526096-2026-04-17",
                         "sectors/it_services/README.md", "\"We don't have any target for fresher hiring\"", "B")},
         ]},
        {"id": "city", "title": "Be ready to move",
         "claim": "The better-paid first jobs, at GCCs and in AI, are mostly in Bengaluru, Hyderabad and Pune. The big IT firms are more spread out.",
         "strength": "Thin", "tiers": ["t2", "t3", "t4"], "branches": [], "sectors": ["gcc", "artificial_intelligence"],
         "evidence": [
             {"text": "Bengaluru has about 34–39% of GCCs, Hyderabad about 20% and Pune 15–20%.",
              "src": src("Flexiple (citing JLL and state governments)", flex, NOTES_IT, "For GCCs, Bengaluru (about 34–39%), Hyderabad (about 20%) and Pune (15–20%) dominate.", "C")},
             {"text": "A typical software engineer earns ₹15.7 lakh in Bengaluru and ₹7.6 lakh in Chennai, counting all levels of experience.",
              "src": src("Flexiple", flex, NOTES_IT, "median software-engineer pay is ₹15.7L in Bengaluru, against ₹7.6L in Chennai", "C")},
         ]},
        {"id": "abroad", "title": "Don't count on going abroad as plan B",
         "claim": "The ways out got narrower in 2026, so going abroad is not an easy escape from a weak market at home.",
         "strength": "Medium", "tiers": ["t1", "t2", "t3", "t4"], "branches": [], "sectors": [],
         "evidence": [
             {"text": "The six largest Indian IT firms signed up 1,763 people for US work visas (H-1B) for FY2027, down 92% from 21,919 the year before.",
              "src": src("Business Today, Sep 2026", h1b, FULL, "fell **92%, from 21,919 to 1,763**", "B")},
             {"text": "The number of Indians enrolled in graduate courses in the US fell 34% in 2025/26.",
              "src": src("ICEF Monitor", icef, FULL, "Indian graduate enrolment in the US fell **34% in 2025/26**", "B")},
         ]},
    ]


# ---------------------------------------------------------------- honesty
def build_honesty() -> dict:
    xph = "https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21"
    careers = "https://news.careers360.com/btech-engineering-college-aicte-data-course-placement-admission-graduation-aishe-vacant-seats"
    return {
        "why": [
            {"text": "No public data follows individual students into jobs. So nothing here can be turned into your personal chances.",
             "src": src("Our limitations page", None, LIMITS, "No official fresher-hiring series exists for India.")},
            {"text": "Colleges report their own placement numbers. In every group of ranks they say 67–81% were placed, and in several states the count of \"placed\" students is higher than the number who graduated.",
             "src": src("Our main report", careers, FULL, "self-reported placement rates are 67–81% in every rank band", "B")},
            {"text": "The count of freshers hired across the whole sector could be off by about 50% either way. Trust the direction (flat hiring, a growing gap) more than the exact numbers.",
             "src": src("Our 2027 forecast", None, FCST, "The count of freshers across the whole sector could be off by about ±50%.")},
        ],
        "gaps": [
            {"title": "How CS graduates as a group are doing",
             "text": "The national job survey counts all engineers together, so CS graduates cannot be told apart from other branches.",
             "src": src("Our main report", None, FULL, "CS-specific outcomes in PLFS")},
            {"title": "How many freshers GCCs hire",
             "text": "We know how many people work at GCCs. But estimates of the freshers they hire run from about 0.6 to 1.5 lakh a year, all degrees, depending on who counts as a fresher.",
             "src": src("Our GCC page", None, "sectors/gcc/README.md", "There is no agreed count of the freshers hired")},
            {"title": "How far fresher hiring really fell",
             "text": "The most quoted figure, a fall from 600,000 (FY22) to 120,000 (FY25), comes from the staffing firm Xpheno, which does not say how it counted. Five firms alone add up to about 83,000–88,000 in FY25, which leaves little room for everyone else. At TCS, Infosys, Wipro and HCLTech together the fall from FY22 to FY26 was 63%.",
             "src": src("Business Today; our IT services page", xph, "sectors/it_services/README.md", "The Xpheno \"600k → 120k\" fresher claim is **disputed** (no method published)", "B", also=(FULL,))},
            {"title": "What happens at tier-2 and tier-3 colleges",
             "text": "Only 263 of 2,897 engineering colleges publish results in the government ranking. For the 2026-27 season there is no checked data on these colleges at all.",
             "src": src("Our notes on 2026", None, NOTES_NOW, "There is no verified data on salaries or on tier-2/3 colleges.", also=(NOTES_GRAD,))},
            {"title": "What AI has done to fresher hiring in India",
             "text": "The World Bank studied job ads: ads for first jobs that AI can affect grew 21% more slowly. Nobody has followed the freshers who were actually hired.",
             "src": src("World Bank, October 2025", "https://documents1.worldbank.org/curated/en/099520310212533663/pdf/IDU-1bf9cfe2-ce51-4c62-b46e-613807362ae4.pdf", FULL, "**No study follows actual fresher hires in India by how exposed the job is to AI.**", "A")},
        ],
    }


def main() -> int:
    data = {
        "meta": {
            "title": "Where CS freshers get hired in India: student tool",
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
    template = template.replace("{{CUTOFF}}", CUTOFF_TEXT).replace("{{FORECAST_DATE}}", data["scenarios"]["made_on"])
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
