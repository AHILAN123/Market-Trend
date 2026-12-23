#!/usr/bin/env python3
"""Source registry (brief §38), data dictionary (brief §37) and source coverage
matrix (brief §53).

Outputs
- research/source_registry/source_registry.csv  one row per distinct source URL
- data/metadata/data_dictionary.csv              one row per series_id (variable)
- data/metadata/processed_schema.csv             column definitions of processed files
- evaluations/source_quality/source_coverage_matrix.csv  topic x source type with grade mix

Fields the CSVs do not record (author, publication date, methodology) are filled
only when they can be read from the data (e.g. a date inside the URL) and are
otherwise marked 'not recorded' rather than guessed.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROCESSED, TODAY_STR, EVALS, METADATA, RAW_GLOBAL, RAW_INDIA, REGISTRY, load_long, write_csv

TOPIC = {
    "ai_automation.csv": "AI, automation and entry-level work",
    "current_2026_outlook_2027.csv": "Current state 2026 and 2027 outlook",
    "global_macro_finance.csv": "Global macro, finance and transmission",
    "graduate_supply_outcomes.csv": "Graduate supply and outcomes",
    "india_it_gcc_startups.csv": "Indian IT, GCCs and startups",
    "india_macro_labour.csv": "Indian macro, policy and labour",
    "international_comparisons.csv": "International comparisons",
    "sectors_consumer_public_ai.csv": "Sectors: consumer, public, AI",
    "sectors_industrial_deeptech.csv": "Sectors: industrial and deep tech",
    "global_macro_finance_manual.csv": "Global macro, finance and transmission",
    "official_india_series.csv": "Official India statistics and world comparison",
    "india_world_panel.csv": "Official India statistics and world comparison",
    "vc_startup_funding.csv": "Venture and startup funding",
    "layoffs_aggregates.csv": "Layoffs",
    "firms_it_services.csv": "Companies: IT services",
    "firms_bigtech_gcc.csv": "Companies: Big Tech and GCCs",
    "firms_startups_quant_consulting.csv": "Companies: startups, trading firms and consulting",
    "github_and_hiring_2026.csv": "GitHub activity, AI and hiring, December 2026",
    "media_sweep_2026.csv": "News sweep, July to December 2026",
    "student_impact.csv": "Students: internships, waiting, debt and alternatives",
    "ai_and_india_jobs.csv": "AI and Indian entry-level jobs",
    "job_ads_2026.csv": "Job ads, 2026",
    "company_rules_and_pay.csv": "Company hiring rules, pay tracks and worker rights",
    "student_outcomes_2026.csv": "Students: first jobs, exams and campus surveys",
    "iit_placements_parliament.csv": "IIT placements reported to Parliament",
    "global_ai_and_migration.csv": "AI use and moving abroad",
    "global_events.csv": "Global events register",
    "india_policy_timeline.csv": "Indian policy timeline",
}
EVENT_FILES = ["global_events.csv", "india_policy_timeline.csv"]

OFFICIAL = ["gov.in", "nic.in", "rbi.org.in", "federalreserve.gov", "imf.org", "worldbank.org", "stlouisfed.org",
            "europa.eu", "uscis", "govdelivery", "mospi", "pib.gov", "sansad", "eparlib", "rsdebate", "ilo.org",
            "bls.gov", "census.gov", "ec.europa", "gov.uk", "canada.ca", "stats.gov.cn", "meti.go.jp", "newsonair",
            "iitk.ac.in", "aicte", "isro.gov", "digitalindia.gov", "data.gov", "oecd.org", "whitehouse.gov", "dhs.gov",
            "unesco.org", "nsf.gov", "bis.gov", "commerce.gov", "congress.gov", "fdic.gov", "efta.int", "mom.gov.sg", "sidbi.in", "daad.in",
            "arbeitsagentur.de", "iitg.ac.in", "opendoorsdata.org", "educationforallinindia.com", "newyorkfed.org", "rti.iitd.ac.in", "jeeadv.ac.in", "uidai", "npci", "aiu.ac.in", "education.gov", "epfindia", "dst.gov", "nasa.gov", "abs.gov.au"]
ACADEMIC = ["stanford.edu", "nber.org", "arxiv", "pnas", "ssrn", "harvard", "mit.edu", "metr.org", "brookings", "ceew",
            "ac.uk", ".edu", "iza.org", "anthropic.com", "hiringlab", "aeaweb", "avantifellows", "icrier.org", "doi.org", "githack", "iwkoeln.de", "swp-berlin.org"]
INDUSTRY = ["nasscom", "cloudfront.net", "nvca.org", "bain.com", "challengergray", "gartner", "kpmg", "zinnov", "crunchbase", "tracxn", "deloitte", "wheebox", "xpheno", "naukri",
            "teamlease", "quess", "mckinsey", "bcg", "pwc", "ey.com", "accenture", "careernet", "lumikai", "indeed",
            "cbinsights", "jll", "colliers", "cushman", "cbre", "servicenow", "github", "linkedin", "burning-glass",
            "lightcast", "iie", "opendoors", "aspiringminds", "shl", "inc42", "dsci", "comptia", "isc2", "hirepro", "authbridge", "taggd", "prepnplaced"]
COMPANY = ["sec.gov", "indiacampus.accenture", "nseindia.com", "bseindia.com", "tcs.com", "infosys.com", "wipro.com", "hcltech", "techmahindra", "ltimindtree", "cognizant", "nvidia",
           "google", "microsoft", "amazon", "meta.com", "blog.google", "about.fb", "jio", "airtel", "coforge", "ltts.com", "persistent.com", "fedex", "dhl", "airbus", "mercedes-benz", "ril.com",
           "prnewswire", "morganstanley", "nykaa"]
AGGREGATOR = ["stockanalysis", "lapaasvoice", "glorytecks", "wikipedia", "flexiple", "digg", "medium.com", "scribd",
              "slideshare", "dazeinfo", "naukrimitra", "macrotrends", "companiesmarketcap", "hiredoor", "applyin",
              "collegesimplified", "latintimes", "quartr", "goodreturns", "mediavault", "masai", "indiamacroindicators",
              "statista", "careers360", "outsourceaccelerator", "domain-b", "tmv.in", "kotakneo", "angelone", "dev.to", "oliveboard", "instadwell"]


def source_type(url: str, org: str, grade: str) -> str:
    # Host only: a headline in the address ("...google-microsoft-layoffs") says nothing about who published it.
    u = urlparse((url or "").lower()).netloc
    o = (org or "").lower()
    if not u:
        return "no URL recorded"
    if any(k in u for k in COMPANY) and "news" not in re.sub("newsroom|prnewswire", "", u):
        return "company disclosure / company site"
    if any(k in u for k in OFFICIAL):
        return "official / government / central bank"
    if any(k in u for k in ACADEMIC):
        return "academic / independent research"
    if any(k in u for k in AGGREGATOR):
        return "aggregator / blog / wiki"
    if any(k in u for k in INDUSTRY) or any(k in o for k in ["nasscom", "cloudfront.net", "nvca.org", "bain.com", "challengergray", "gartner", "crunchbase", "tracxn", "naukri", "xpheno"]) and "via" not in o and "citing" not in o:
        return "industry research / association / data vendor"
    return "news media / press"


def pub_date_from_url(url: str) -> str:
    u = url or ""
    m = re.search(r"/(20\d{2})/(\d{1,2})/(\d{1,2})/", u) or re.search(r"(20\d{2})-(\d{2})-(\d{2})", u)
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    m = re.search(r"/(20\d{2})/(\d{1,2})/", u)
    if m and 1 <= int(m.group(2)) <= 12:
        return f"{m.group(1)}-{int(m.group(2)):02d}"
    return "not recorded"


def verification_status(rows: pd.DataFrame) -> str:
    notes = " ".join(rows["notes"].astype(str)).lower() + " " + " ".join(rows["source_org"].astype(str)).lower()
    grades = set(rows["source_grade"])
    if "snippet" in notes:
        return "search snippet only (page not fully read)"
    if grades == {"D"}:
        return "unverified (grade D)"
    if "403" in notes or "not fetched" in notes or "not directly" in notes:
        return "secondary relay; primary not fetched"
    if "via " in notes or "citing" in notes or "reporting" in notes:
        return "secondary relay of a primary source"
    if grades <= {"A"}:
        return "primary source (per collection notes)"
    return "as collected (not independently re-verified)"


OFFICIAL_HOST = re.compile(r"(\.gov(\.[a-z]{2})?|\.nic\.in|europa\.eu|sansad\.in|rbi\.org\.in|npci\.org\.in|ilo\.org|imf\.org|worldbank\.org|"
                      r"stlouisfed\.org|govdelivery\.com|sec\.gov|ril\.com)$")


def event_grade(url: str) -> str:
    """Events carry no grade of their own: A for official bodies and company releases, B for press and research."""
    host = urlparse(url).netloc.split(":")[0]
    return "C" if "wikipedia" in host else "A" if OFFICIAL_HOST.search(host) else "B"


# Official and first-hand sources, in plain words, for docs/SOURCES.md: domain -> (who, what we used it for)
WHO = {
    "Indian government and regulators": {
        "mospi.gov.in": ("Ministry of Statistics (MoSPI)", "Unemployment survey (PLFS), GDP, inflation"),
        "dge.gov.in": ("Ministry of Labour", "Unemployment tables, provident-fund job data"),
        "s3waas.gov.in": ("Ministry of Education (AISHE)", "College enrolment and graduates, 2012-13 to 2023-24"),
        "rbi.org.in": ("Reserve Bank of India", "Interest rates, software exports, 2016 note ban"),
        "pib.gov.in": ("Press Information Bureau", "Government announcements and their dates"),
        "uidai.gov.in": ("UIDAI", "Aadhaar launch"), "npci.org.in": ("NPCI", "UPI launch and volumes"),
        "startupindia.gov.in": ("Startup India", "Startup policy"), "digitalindia.gov.in": ("Digital India", "Digital policy"),
        "labour.gov.in": ("Ministry of Labour", "Labour codes"), "isro.gov.in": ("ISRO", "Computer science vacancies"),
        "iitd.ac.in": ("IIT Delhi's right-to-information page", "Placements at all 23 IITs, as each one told Parliament"),
        "jeeadv.ac.in": ("JEE (Advanced)", "Students who sat, qualified and got an IIT seat"),
    },
    "International bodies and foreign governments": {
        "ilo.org": ("International Labour Organization", "Unemployment on one definition for every country"),
        "imf.org": ("International Monetary Fund", "Growth, inflation, price levels"),
        "worldbank.org": ("World Bank", "Prices, exports, GDP, and how AI changed job ads in India"),
        "stlouisfed.org": ("US Federal Reserve data (FRED)", "Interest rates, exchange rates"),
        "federalreserve.gov": ("US Federal Reserve", "Rate decisions and projections"),
        "newyorkfed.org": ("New York Fed", "Jobs for US graduates by subject"),
        "europa.eu": ("European Union", "Tech employment, AI Act"), "uscis.gov": ("US immigration service", "H-1B numbers"),
        "bls.gov": ("US Bureau of Labor Statistics", "Developer jobs and pay"),
        "bis.gov": ("US Commerce Department (BIS)", "Chip export controls"), "commerce.gov": ("US Commerce Department", "Chip shortage"),
        "fdic.gov": ("US FDIC", "Silicon Valley Bank failure"), "congress.gov": ("US Congress", "HIRE Act text"),
    },
    "Company filings": {
        "sec.gov": ("US Securities and Exchange Commission", "Infosys, Wipro, Cognizant and Accenture filings"),
        "nseindia.com": ("National Stock Exchange", "Tech Mahindra and LTIMindtree filings"),
        "bseindia.com": ("Bombay Stock Exchange", "Indian company filings"),
        "ril.com": ("Reliance Industries", "Jio launch release"),
        "tcs.com": ("TCS careers pages", "Who can apply, and starting pay on each track"),
        "accenture.com": ("Accenture India careers pages", "Who can apply"),
    },
    "Research": {
        "digitaleconomy.stanford.edu": ("Stanford Digital Economy Lab", "AI and young workers in the US"),
        "githack.com": ("Hosseini and Lichtinger (Harvard)", "AI adoption and junior hiring in the US"),
        "docs.avantifellows.org": ("Avanti Fellows", "Engineering graduates in India's labour survey"),
        "icrier.org": ("ICRIER", "Survey of Indian IT firms on AI"), "nber.org": ("NBER", "AI and jobs"),
        "opendoorsdata.org": ("Open Doors (IIE)", "Indian students in the US"),
        "azimpremjiuniversity.edu.in": ("Azim Premji University", "How long the first job takes, and what a degree is worth"),
        "arxiv.org": ("arXiv papers", "AI and hiring, caste and graduate jobs"),
        "iwkoeln.de": ("German Economic Institute", "Pay and jobs of Indians in Germany"),
    },
    "Industry reports": {
        "nasscom.in": ("NASSCOM", "Tech industry revenue and jobs"), "cloudfront.net": ("NASSCOM Strategic Review 2026", "Latest industry totals"),
        "bain.com": ("Bain and IVCA", "Venture funding in India"), "kpmg.com": ("KPMG Venture Pulse", "World venture funding"),
        "hiringlab.indeed.com": ("Indeed Hiring Lab", "Software job ads"), "naukri.com": ("Naukri JobSpeak", "Job ads in India"),
    },
}


def write_sources_page(reg: pd.DataFrame):
    host = reg["url"].map(lambda u: urlparse(u).netloc)
    n = reg["grade"].value_counts()
    out = ["# Where the numbers come from", "",
           f"The project uses {len(reg):,} sources. Each has a grade: **A** official: government data, regulators, and companies' own filings and results ({n.get('A', 0)}); "
           f"**B** industry bodies, job portals, research firms and papers that publish their own counts or explain their method, or good newspapers reporting what a company or government said ({n.get('B', 0)}); "
           f"**C** recruitment firms' estimates, data aggregators, smaller news sites, press reports that don't say where a number comes from, one person's account ({n.get('C', 0)}); "
           f"**D** could not be checked: blogs, social posts, and figures seen only in a search result. Never used alone for a main finding ({n.get('D', 0)}).", "",
           "The most credible ones are listed here. The complete list, with links, is in "
           "[source_registry.csv](../research/source_registry/source_registry.csv).", ""]
    for group, doms in WHO.items():
        out += [f"## {group}", "", "| Source | What we used it for | Pages used | Example |", "|---|---|---|---|"]
        for dom, (who, use) in doms.items():
            m = reg[host.map(lambda h: h == dom or h.endswith("." + dom)) & ~reg["url"].str.contains("ceotransit")].sort_values(["grade", "n_observations"], ascending=[True, False])
            if len(m):
                out.append(f"| {who} | {use} | {len(m)} | [open]({m['url'].iloc[0].replace(' ', '%20').replace('(', '%28').replace(')', '%29')}) |")
        out.append("")
    out += ["## What to be careful with", "",
            "- **Press reports.** Many company hiring numbers come from Business Today, Business Standard, Economic Times and similar outlets, because "
            "the company page was blocked or the figure was only said on a call.",
            "- **Pages we could not open.** Some official pages refused automated access. Their figures were read through search results or press "
            "coverage, and the source list says so.",
            "- **Sellers of a product.** Job portals, staffing firms and AI tool makers have an interest in the story their data tells.", "",
            "*Built by `analysis/python/build_registry.py`.*", ""]
    (REGISTRY.parents[1] / "docs" / "SOURCES.md").write_text("\n".join(out), encoding="utf-8")


def build_registry(df: pd.DataFrame) -> pd.DataFrame:
    # Event / policy registers also cite sources
    extra = []
    ge = pd.read_csv(RAW_GLOBAL / "global_events.csv", dtype=str, keep_default_na=False)
    for _, e in ge.iterrows():
        if e["source_url"]:
            extra.append(dict(source_url=e["source_url"], source_title=e["event"], source_org="", source_grade=event_grade(e["source_url"]),
                              source_file="global_events.csv", series_name=e["event"], period=e["date_or_period"],
                              geography=e["origin"], notes=e["evidence"], value="", access_date=""))
    im = pd.read_csv(PROCESSED / "event_impact_matrix.csv", dtype=str, keep_default_na=False)
    for _, e in im[im["event_id"].str.match(r"IE|F\d")].iterrows():  # events defined in build_event_matrices.py
        extra.append(dict(source_url=e["source_url"], source_title=e["event"], source_org="", source_grade=event_grade(e["source_url"]),
                          source_file="global_events.csv", series_name=e["event"], period=e["date"],
                          geography=e["country_or_region"], notes=e["evidence"], value="", access_date=""))
    pol = pd.read_csv(RAW_INDIA / "india_policy_timeline.csv", dtype=str, keep_default_na=False)
    for _, p in pol.iterrows():
        if p["source_url"]:
            extra.append(dict(source_url=p["source_url"], source_title=p["policy"], source_org=p["ministry"],
                              source_grade=p["source_grade"], source_file="india_policy_timeline.csv",
                              series_name=p["policy"], period=p["date"], geography="India",
                              notes=p["measured_outcomes"], value="", access_date=""))
    base = df[["source_url", "source_title", "source_org", "source_grade", "source_file", "series_name", "period",
               "geography", "notes", "value", "access_date", "qa_flags", "status"]].copy()
    allrows = pd.concat([base, pd.DataFrame(extra)], ignore_index=True).fillna("")
    allrows = allrows[allrows["source_url"].str.strip() != ""]
    unknown = sorted(set(allrows["source_file"]) - set(TOPIC))
    assert not unknown, f"give these files a topic in TOPIC: {unknown}"
    recs = []
    for i, (url, g) in enumerate(sorted(allrows.groupby("source_url"), key=lambda t: t[0])):
        title = g["source_title"].mode().iloc[0] if g["source_title"].str.len().gt(0).any() else ""
        org = g["source_org"][g["source_org"] != ""].mode().iloc[0] if (g["source_org"] != "").any() else urlparse(url).netloc
        grades = g["source_grade"][g["source_grade"] != ""]
        grade = grades.mode().iloc[0] if len(grades) else "ungraded"
        mix = "/".join(sorted(set(grades))) if len(grades) else "ungraded"
        files = sorted(set(g["source_file"]))
        periods = sorted(set(g["period"]))
        kf = "; ".join(f"{n} = {v}" for n, v in list(dict.fromkeys(zip(g["series_name"], g["value"])))[:3] if v)
        lim = "; ".join(dict.fromkeys(n for n in g["notes"] if n))[:400]
        flags = sorted(set(x for s in g.get("qa_flags", pd.Series(dtype=str)) for x in str(s).split(";") if x))
        recs.append(dict(
            source_id=f"SRC{i + 1:04d}", title=title, author="not recorded", organisation=org,
            publication_date=pub_date_from_url(url),
            observation_period=(periods[0] if len(periods) == 1 else f"{periods[0]} .. {periods[-1]}")[:80],
            country="; ".join(sorted(set(g["geography"])))[:120], sector="; ".join(TOPIC.get(f, f) for f in files),
            topic="; ".join(TOPIC.get(f, f) for f in files), url=url,
            access_date=(g["access_date"][g["access_date"] != ""].max() if (g["access_date"] != "").any() else TODAY_STR),
            source_type=source_type(url, org, grade), grade=grade, grade_mix=mix,
            methodology="not recorded in the collected CSVs; see the research note for this topic",
            key_findings=kf[:400], limitations=(lim + (" | QA: " + ", ".join(flags) if flags else ""))[:600],
            verification_status=verification_status(g.assign(source_grade=g["source_grade"].replace("", "?"))),
            n_observations=int((~g["source_file"].isin(EVENT_FILES)).sum()),
        ))
    reg = pd.DataFrame(recs)
    write_csv(reg, REGISTRY / "source_registry.csv")
    return reg


def build_dictionary(df: pd.DataFrame) -> pd.DataFrame:
    recs = []
    for sid, g in df.groupby("series_id", sort=True):
        g = g.sort_values("year_key")
        periods = g["period"].tolist()
        grades = g["source_grade"].value_counts().to_dict()
        status = g["status"].value_counts().to_dict()
        name = g["series_name"].iloc[0]
        pop = ""
        m = re.search(r"(age[sd]?\s*[\d\-–+ ]+|\d{2}-\d{2}|engineering[^,;]*|graduates?[^,;]*|youth[^,;]*|freshers?[^,;]*)", name, re.I)
        if m:
            pop = m.group(0).strip()
        flags = sorted(set(x for s in g["qa_flags"] for x in str(s).split(";") if x))
        recs.append(dict(
            variable=sid, description=name if g["series_name"].nunique() == 1 else name + f" (+{g['series_name'].nunique() - 1} variants)",
            unit="; ".join(sorted(set(g["unit"])))[:80], country="; ".join(sorted(set(g["geography"])))[:120],
            sector=TOPIC.get(g["source_file"].iloc[0], g["source_file"].iloc[0]), population=pop or "see description",
            observation_period=f"{periods[0]} .. {periods[-1]}" if len(periods) > 1 else periods[0],
            n_obs=len(g), n_numeric=int(g["value_num"].notna().sum()),
            source="; ".join(sorted(set(g["source_org"])))[:200],
            publication_date="not recorded (access date " + ", ".join(sorted(set(g["access_date"]))) + ")",
            methodology=(g["notes"].iloc[0] or "not recorded")[:200],
            missing_value_handling="Missing periods are left missing (no interpolation); ranges stored as value_low/value_high; gap rows kept with empty value",
            reliability=f"grades {grades}; status {status}",
            limitations=("; ".join(flags) or "none flagged")[:300],
            source_file=g["source_file"].iloc[0],
        ))
    dd = pd.DataFrame(recs)
    write_csv(dd, METADATA / "data_dictionary.csv")
    schema = [
        ("observations_long.csv", "obs_id", "Stable 12-char hash of file, series, name, geography, period, value, unit, URL"),
        ("observations_long.csv", "status", "Working status (observed/estimated/projected); future-dated 'observed' rows reclassified to projected"),
        ("observations_long.csv", "status_source", "Status exactly as recorded by the research stream"),
        ("observations_long.csv", "value_num", "Strict numeric value; NaN for ranges and words"),
        ("observations_long.csv", "value_low / value_high", "Bounds for range values such as '15000-20000'; never averaged"),
        ("observations_long.csv", "period_type", "calendar_year, fiscal_year (Indian Apr-Mar), academic_year, survey_year, quarter_fy, month, date, range, ..."),
        ("observations_long.csv", "period_start / period_end", "ISO dates bounding the period"),
        ("observations_long.csv", "year_key", "Decimal year of period_end; a sort key only"),
        ("observations_long.csv", "annual_label", "CYyyyy / FYyyyy / AYyyyy-yy for clean annual periods, else blank"),
        ("observations_long.csv", "parse_flag", "range / approximate / unparsed / forecast_vintage etc."),
        ("observations_long.csv", "conflict_group", "Shared id for rows with the same series/name/geography/period but different values"),
        ("observations_long.csv", "qa_flags", "Semicolon list: grade_D_not_for_major_conclusions, range_value, verification_caveat_in_notes, ..."),
        ("india_it_employment_annual.csv", "basis", "Definition/basis of the value (e.g. restated incl. GCCs; global company headcount)"),
        ("india_it_employment_annual.csv", "derived", "True when computed by this project (differences, sums)"),
        ("fresher_hiring_estimates.csv", "estimator / scope / measure", "Who estimated it, for what population, and whether joiners, offers, plans or estimates"),
        ("fresher_hiring_estimates.csv", "in_bottom_up", "True for company components used in the partial bottom-up sum"),
        ("graduate_supply_annual.csv", "definition_family", "Families are never spliced together"),
        ("fresher_salary_real.csv", "real_lpa_2010_prices", "Nominal / CPI(2010=100) x 100; CPI 2026-27 extended with IMF projections (cpi_status)"),
        ("macro_*_annual.csv", "indicator / geography / derived", "Tidy annual macro panel; derived rows are step-function policy levels or same-source ratios"),
        ("data/forecasts/scenarios_2027.csv", "status", "Always 'projected'"),
        ("data/forecasts/forecast_backtesting.csv", "coverage_80", "Share of backtest actuals inside the model's nominal 80% interval"),
    ]
    write_csv(pd.DataFrame(schema, columns=["file", "column", "definition"]), METADATA / "processed_schema.csv")
    return dd


def build_coverage(reg: pd.DataFrame, df: pd.DataFrame) -> pd.DataFrame:
    # explode multi-topic sources
    r = reg.assign(topic=reg["topic"].str.split("; ")).explode("topic")
    counts = r.pivot_table(index="topic", columns="source_type", values="source_id", aggfunc="count", fill_value=0)
    grades = r.pivot_table(index="topic", columns="grade", values="source_id", aggfunc="count", fill_value=0)
    grades.columns = [f"grade_{c}_sources" for c in grades.columns]
    obs = df.groupby(df["source_file"].map(TOPIC))["source_grade"].value_counts().unstack(fill_value=0)
    obs.columns = [f"grade_{c}_observations" for c in obs.columns]
    out = counts.join(grades).join(obs).fillna(0).astype(int)
    out["total_sources"] = counts.sum(axis=1)
    out["share_primary_official_pct"] = (counts.get("official / government / central bank", 0) / out["total_sources"] * 100).round(1)
    out["share_grade_AB_sources_pct"] = ((out.get("grade_A_sources", 0) + out.get("grade_B_sources", 0)) / out["total_sources"] * 100).round(1)
    out = out.reset_index()
    tot = out.drop(columns="topic").sum(numeric_only=True)
    # source-level columns for the ALL row must count distinct URLs, not topic-exploded rows
    for st, n in reg["source_type"].value_counts().items():
        tot[st] = n
    for gname, n in reg["grade"].value_counts().items():
        tot[f"grade_{gname}_sources"] = n
    tot["share_primary_official_pct"] = round(r[r["source_type"] == "official / government / central bank"]["url"].nunique() / reg.shape[0] * 100, 1)
    tot["share_grade_AB_sources_pct"] = round(reg["grade"].isin(["A", "B"]).mean() * 100, 1)
    tot["total_sources"] = reg.shape[0]
    out = pd.concat([out, pd.DataFrame([{"topic": "ALL (distinct URLs)", **tot.to_dict()}])], ignore_index=True)
    write_csv(out, EVALS / "source_quality" / "source_coverage_matrix.csv")
    return out


def main():
    df = load_long()
    reg = build_registry(df)
    dd = build_dictionary(df)
    cov = build_coverage(reg, df)
    write_sources_page(reg)
    print(f"source_registry: {len(reg)} sources; data_dictionary: {len(dd)} variables; coverage rows: {len(cov)}")
    print(reg["source_type"].value_counts().to_string())
    print(reg["verification_status"].value_counts().to_string())


if __name__ == "__main__":
    main()
