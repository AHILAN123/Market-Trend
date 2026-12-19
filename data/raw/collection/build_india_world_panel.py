#!/usr/bin/env python3
"""Build india_world_panel.csv: official GoI series joined with harmonised international series.

Sources pulled by machine (all official APIs, grade A):
  1. MoSPI PLFS API (api.mospi.gov.in/api/plfs/getData) -- GoI national definitions
     (usual status PS+SS and current weekly status CWS; ages 15-29 and 15+; education levels;
     rural / urban; annual agricultural-year 2017-18..2023-24, calendar-year 2022..2025, and the
     revamped monthly / quarterly PLFS from 2025).
  2. ILOSTAT rplumber API (rplumber.ilo.org/data/indicator) -- ILO harmonised series:
     unemployment by education (survey-based, ILO re-processing of national microdata),
     ILO modelled estimates (Nov. 2026 vintage) for youth unemployment and NEET,
     employment in ISIC Rev.4 section J / division 62 and ISCO-08 groups 25 / 35.
  3. World Bank Data360 API (data360api.worldbank.org) -- WDI series. The classic WDI v2 API
     (api.worldbank.org/v2) returned HTTP 502 / WAF block pages on 2026-12-19, so Data360,
     which serves the same WB_WDI database, is used instead.
  4. UNESCO UIS public data API (api.uis.unesco.org) -- share of tertiary graduates in ICT and in
     engineering, manufacturing and construction.
Hand-transcribed GoI rows (EUS, NSS 68th round, AISHE, AICTE, EPFO, RBI, DPIIT) live in
official_india_series.csv and are appended to the panel unchanged.

Every downloaded response is cached under cache_india_world/; re-runs read the cache.
Cached files are gzipped; delete one to refresh it. Run:  .venv/bin/python -I build_india_world_panel.py [--offline]
"""
import csv, gzip, json, os, subprocess, sys, time, urllib.parse, urllib.request

ACCESS = "2026-12-19"
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache_india_world")
OUT = os.path.join(HERE, "india_world_panel.csv")
OUT_WIDE = os.path.join(HERE, "india_world_panel_headline_wide.csv")
OUT_PAIRS = os.path.join(HERE, "india_goi_vs_harmonised.csv")
OUT_DEFS = os.path.join(HERE, "india_world_definitions.csv")
OFFICIAL = os.path.join(HERE, "official_india_series.csv")
OFFLINE = "--offline" in sys.argv
COLS = ["series_id", "series_name", "geography", "period", "value", "unit", "status", "source_title",
        "source_org", "source_url", "source_grade", "access_date", "notes"]
Y0, Y1 = 2010, 2026
os.makedirs(CACHE, exist_ok=True)

COUNTRIES = {"IND": "India", "USA": "United States", "CHN": "China", "GBR": "United Kingdom",
             "DEU": "Germany", "JPN": "Japan", "KOR": "South Korea", "BRA": "Brazil",
             "IDN": "Indonesia", "VNM": "Vietnam", "PHL": "Philippines"}
AGGS_WB = {"WLD": "World", "OED": "OECD members"}
AGGS_ILO = {"X01": "World"}
GOI = "basis=GOI_NATIONAL"
INTL_SURVEY = "basis=INTL_HARMONISED (ILO re-tabulation of national survey microdata to ILO/ICLS definitions)"
INTL_MODEL = "basis=INTL_HARMONISED_MODELLED (ILO modelled estimate; imputed where no survey)"
INTL_WB = "basis=INTL_HARMONISED (World Bank WDI compilation)"
INTL_UIS = "basis=INTL_HARMONISED (UNESCO UIS, ISCED-F 2013 fields)"

rows, log = [], []


def add(sid, name, geo, period, value, unit, status, title, org, url, grade, notes):
    rows.append(dict(zip(COLS, [sid, name, geo, period, value, unit, status, title, org, url, grade, ACCESS, notes])))


def fetch(url, fname):
    """Return text of url, cached in CACHE/fname. urllib first, curl fallback (MoSPI resets Python TLS)."""
    path = os.path.join(CACHE, fname + ".gz")  # cache is gzipped to keep the repo small
    if os.path.exists(path) and os.path.getsize(path) > 0:
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            return f.read()
    if OFFLINE:
        raise RuntimeError(f"offline and not cached: {fname}")
    txt, err = None, None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research data client)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                txt = r.read().decode("utf-8")
            break
        except Exception as e:  # noqa: BLE001
            err = e
            p = subprocess.run(["curl", "-s", "-f", "-m", "120", "-A", "Mozilla/5.0", url], capture_output=True)
            if p.returncode == 0 and p.stdout:
                txt = p.stdout.decode("utf-8")
                break
            time.sleep(2 + 3 * attempt)
    if txt is None:
        raise RuntimeError(f"download failed {url}: {err}")
    with gzip.open(path, "wt", encoding="utf-8", newline="") as f:
        f.write(txt)
    return txt


def safe(label, fn):
    n0 = len(rows)
    try:
        fn()
        log.append(f"OK   {label}: {len(rows) - n0} rows")
    except Exception as e:  # noqa: BLE001
        del rows[n0:]  # never keep a partial block
        log.append(f"FAIL {label}: {e}")


# =====================================================================================
# 1. MoSPI PLFS API (GoI national definitions)
# =====================================================================================
PLFS_IND = {1: ("LFPR", "Labour force participation rate"), 2: ("WPR", "Worker population ratio"),
            3: ("UR", "Unemployment rate")}
EDU_KEEP = {"all": "ALLEDU", "6.diploma/ certificate course": "DIPLOMA", "7.graduate": "GRAD",
            "8.post graduate & above": "PGPLUS", "9.secondary & above": "SECPLUS"}
AGE_KEEP = {"15-29 years": "Y15_29", "15 years and above": "Y15PLUS"}
SEX = {"person": "T", "male": "M", "female": "F"}
SECTOR = {"rural + urban": "RU", "rural": "R", "urban": "U"}
MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                      "September", "October", "November", "December"], 1)}
QTR = {"Jan-Mar": "Q1", "Apr-Jun": "Q2", "Jul-Sep": "Q3", "Oct-Dec": "Q4"}


def mospi_pull(ind):
    out, page = [], 1
    while True:
        q = urllib.parse.urlencode({"indicator_code": ind, "state_code": 99, "limit": 200, "page": page})
        url = "https://api.mospi.gov.in/api/plfs/getData?" + q
        d = json.loads(fetch(url, f"mospi_plfs_ind{ind}_p{page:03d}.json"))
        out += d.get("data", [])
        tp = (d.get("meta_data") or {}).get("totalPages", 1)
        if page >= tp:
            return out
        page += 1


def mospi():
    for ind, (code, label) in PLFS_IND.items():
        seen = set()
        for r in mospi_pull(ind):
            if r.get("religion") not in ("all", None) or r.get("socialGroup") not in ("all", None):
                continue
            edu = r.get("General_Education") or "all"
            if edu not in EDU_KEEP:
                continue
            freq, yr, yt = r.get("frequency"), r.get("year"), r.get("year_type")
            age = r.get("AgeGroup")
            ws = r.get("weekly_status")
            if freq == "Annually" and yt == "Calendar Year":
                # calendar-year rows carry no AgeGroup; the CY annual bulletins report persons 15+.
                if age is None:
                    age = "15 years and above"
                period = yr.replace("PLFS ", "")
                ref = f"calendar year Jan-Dec {period}"
            elif freq == "Annually":
                period = yr
                y = int(yr[:4])
                ref = f"agricultural year Jul {y}-Jun {y + 1}"
            elif freq == "Quarterly":
                period = f"{yr}-{QTR.get(r.get('quarter'), r.get('quarter'))}"
                ref = f"quarter {r.get('quarter')} {yr} (revamped PLFS, CWS)"
                ws = ws or "CWS"
            elif freq == "Monthly":
                period = f"{yr}-{MONTHS.get(r.get('month'), 0):02d}"
                ref = f"month {r.get('month')} {yr} (revamped PLFS, CWS)"
                ws = ws or "CWS"
            else:
                continue
            if age not in AGE_KEEP:
                continue
            sid = "_".join(["GOI_PLFS", code, (ws or "NA").replace("+", ""), AGE_KEEP[age], EDU_KEEP[edu],
                            SECTOR[r["sector"]], SEX[r["gender"]]])
            if freq != "Annually":
                sid += "_" + freq[0]  # _M / _Q for sub-annual
            key = (sid, period)
            if key in seen:
                continue
            seen.add(key)
            try:
                val = float(r["value"])
            except (TypeError, ValueError):
                continue
            name = (f"PLFS {label}, {ws}, age {age}, education: {edu}, {r['sector']}, {r['gender']}"
                    + ("" if freq == "Annually" else f" ({freq.lower()})"))
            notes = (f"{GOI}; status concept {'usual status (principal+subsidiary), 365-day reference' if ws == 'PS+SS' else 'current weekly status, 7-day reference'}; "
                     f"reference period {ref}; MoSPI education class '{edu}'.")
            if freq == "Annually" and yt == "Calendar Year" and period == "2025":
                notes += " CY2025 is the first full year of the revamped PLFS sample design (from Jan 2025, larger rural+urban sample); a level shift against CY2022-2024 is possible."
            if freq == "Annually" and yt == "Calendar Year":
                notes += " CY and Jul-Jun annual estimates are separate official series; do not mix them in one trend line."
            if freq != "Annually":
                notes += " Revamped PLFS design from Jan 2025 (monthly rural+urban CWS); not directly comparable with pre-2025 urban-only quarterly bulletins."
            add(sid, name, "India", period, val, "%", "observed",
                "Periodic Labour Force Survey via MoSPI official API (getData)", "MoSPI (NSO), Government of India",
                f"https://api.mospi.gov.in/api/plfs/getData?indicator_code={ind}&state_code=99", "A", notes)


# =====================================================================================
# 2. ILOSTAT
# =====================================================================================
ILO_SRC_LABEL = {}


def ilo_sources():
    txt = fetch("https://rplumber.ilo.org/metadata/dic/?var=source&format=.csv", "ilo_dic_source.csv")
    for r in csv.DictReader(txt.splitlines()):
        ILO_SRC_LABEL[(r["source"], r["ref_area"])] = r["source.label"]


def ilo(id_, areas, extra=""):
    q = f"id={id_}&ref_area={'+'.join(areas)}&timefrom={Y0}&format=.csv{extra}"
    url = "https://rplumber.ilo.org/data/indicator/?" + q
    txt = fetch(url, f"ilo_{id_}_{'-'.join(areas) if len(areas) < 4 else 'panel'}{extra.replace('&', '_').replace('=', '-')}.csv")
    return url, [r for r in csv.DictReader(txt.splitlines()) if (r.get("obs_value") or "").strip() not in ("", "NA")]


def pick_source(rs):
    """Per country: the national source with the most years in 2010-2026 (ties: 'BA' LFS first), plus any other
    source whose years do not overlap with it (e.g. India NSS 2010/2012 before PLFS 2018+). Returns {area: [sources]}."""
    by = {}
    for r in rs:
        by.setdefault(r["ref_area"], {}).setdefault(r["source"], set()).add(r["time"])
    chosen = {}
    for area, srcs in by.items():
        order = sorted(srcs, key=lambda s: (-len(srcs[s]), not s.startswith("BA"), s))
        keep, years = [order[0]], set(srcs[order[0]])
        for s in order[1:]:
            if not (srcs[s] & years):
                keep.append(s)
                years |= srcs[s]
        chosen[area] = keep
    return chosen


AGE_ILO = {"AGE_YTHADULT_YGE15": ("Y15PLUS", "15+"), "AGE_YTHADULT_Y15-24": ("Y15_24", "15-24"),
           "AGE_YTHADULT_YGE25": ("Y25PLUS", "25+")}
EDU_ILO = {"EDU_AGGREGATE_TOTAL": ("ALLEDU", "all levels"), "EDU_AGGREGATE_BAS": ("BASIC", "basic"),
           "EDU_AGGREGATE_INT": ("INTER", "intermediate"), "EDU_AGGREGATE_ADV": ("ADV", "advanced (ISCED 5-8)")}
ALL_AREAS = list(COUNTRIES)


def geo(a):
    return COUNTRIES.get(a) or AGGS_ILO.get(a) or AGGS_WB.get(a) or a


def ilo_note_base(r, best_src):
    lab = ILO_SRC_LABEL.get((r["source"], r["ref_area"]), r["source"])
    n = f"ILO source {r['source']} ({lab})"
    if r.get("obs_status"):
        n += f"; obs_status={r['obs_status']}"
    if r["source"] != best_src[0]:
        n += "; SERIES BREAK: earlier/later years of this country come from a different national survey"
    if r["ref_area"] == "IND" and r["source"] == "BA:14121":
        n += ("; India PLFS microdata re-tabulated by ILO to its own (ICLS) unemployment definition and labelled by ILOSTAT year;"
              " compare with PLFS CWS, not PS+SS; ILO year t tracks the PLFS calendar-year estimates more closely than the Jul-Jun ones")
    if r["ref_area"] == "IND" and r["source"] == "BX:2228":
        n += "; India NSS employment-unemployment rounds (ILOSTAT labels 2010 and 2012, read here as the 66th round 2009-10 and 68th round 2011-12)"
    return n


def ilo_edu_unemp():
    url, rs = ilo("UNE_DEAP_SEX_AGE_EDU_RT_A", ALL_AREAS, "&sex=SEX_T")
    rs = [r for r in rs if r["classif1"] in AGE_ILO and r["classif2"] in EDU_ILO and Y0 <= int(r["time"]) <= Y1]
    best = pick_source(rs)
    for r in rs:
        if r["source"] not in best[r["ref_area"]]:
            continue
        a, ag, ed = r["ref_area"], AGE_ILO[r["classif1"]], EDU_ILO[r["classif2"]]
        add(f"INTL_ILO_UR_EDU_{ag[0]}_{ed[0]}", f"Unemployment rate, age {ag[1]}, education {ed[1]} (ILO harmonised, survey-based)",
            geo(a), r["time"], float(r["obs_value"]), "%", "observed",
            "ILOSTAT UNE_DEAP_SEX_AGE_EDU_RT_A", "ILO", url, "A",
            f"{INTL_SURVEY}; {ilo_note_base(r, best[a])}; ISCED-2011 aggregates: advanced = short-cycle tertiary and above.")


def ilo_edu_lfpr():
    url, rs = ilo("EAP_DWAP_SEX_AGE_EDU_RT_A", ALL_AREAS, "&sex=SEX_T")
    keep_age = {"AGE_YTHADULT_YGE15", "AGE_YTHADULT_Y15-24"}
    rs = [r for r in rs if r["classif1"] in keep_age and r["classif2"] in ("EDU_AGGREGATE_TOTAL", "EDU_AGGREGATE_ADV")
          and Y0 <= int(r["time"]) <= Y1]
    best = pick_source(rs)
    for r in rs:
        if r["source"] not in best[r["ref_area"]]:
            continue
        a, ag, ed = r["ref_area"], AGE_ILO[r["classif1"]], EDU_ILO[r["classif2"]]
        add(f"INTL_ILO_LFPR_EDU_{ag[0]}_{ed[0]}", f"Labour force participation rate, age {ag[1]}, education {ed[1]} (ILO harmonised)",
            geo(a), r["time"], float(r["obs_value"]), "%", "observed", "ILOSTAT EAP_DWAP_SEX_AGE_EDU_RT_A", "ILO", url, "A",
            f"{INTL_SURVEY}; {ilo_note_base(r, best[a])}")


def ilo_youth_survey():
    url, rs = ilo("UNE_DEAP_SEX_AGE_RT_A", ALL_AREAS, "&sex=SEX_T")
    rs = [r for r in rs if r["classif1"] in ("AGE_YTHADULT_YGE15", "AGE_YTHADULT_Y15-24") and Y0 <= int(r["time"]) <= Y1]
    best = pick_source(rs)
    for r in rs:
        if r["source"] not in best[r["ref_area"]]:
            continue
        a, ag = r["ref_area"], AGE_ILO[r["classif1"]]
        add(f"INTL_ILO_UR_SURVEY_{ag[0]}", f"Unemployment rate, age {ag[1]} (ILO harmonised, survey-based)", geo(a), r["time"],
            float(r["obs_value"]), "%", "observed", "ILOSTAT UNE_DEAP_SEX_AGE_RT_A", "ILO", url, "A",
            f"{INTL_SURVEY}; {ilo_note_base(r, best[a])}")


def ilo_modelled():
    areas = ALL_AREAS + list(AGGS_ILO)
    url, rs = ilo("UNE_2EAP_SEX_AGE_RT_A", areas, "&sex=SEX_T")
    for r in rs:
        t = int(r["time"])
        if r["classif1"] not in AGE_ILO or not (Y0 <= t <= Y1):
            continue
        ag = AGE_ILO[r["classif1"]]
        st = "estimated" if t <= 2025 else "projected"
        add(f"INTL_ILO_UR_MODEL_{ag[0]}", f"Unemployment rate, age {ag[1]} (ILO modelled estimates, Nov. 2026)", geo(r["ref_area"]),
            str(t), float(r["obs_value"]), "%", st, "ILOSTAT UNE_2EAP_SEX_AGE_RT_A (ILO modelled estimates, Nov. 2026)", "ILO", url, "A",
            f"{INTL_MODEL}; source {r['source']}; " + ("PROJECTION - not observed." if t > 2025 else "Model-harmonised; equals WDI SL.UEM.* (modeled ILO estimate)."))
    url, rs = ilo("EIP_2EET_SEX_RT_A", areas)
    for r in rs:
        t = int(r["time"])
        if not (Y0 <= t <= Y1):
            continue
        sx = r["sex"].replace("SEX_", "")
        add(f"INTL_ILO_NEET_MODEL_Y15_24_{sx}", f"NEET rate, youth 15-24, sex {sx} (ILO modelled estimates, Nov. 2026)", geo(r["ref_area"]),
            str(t), float(r["obs_value"]), "% of youth population", "estimated" if t <= 2025 else "projected",
            "ILOSTAT EIP_2EET_SEX_RT_A", "ILO", url, "A",
            f"{INTL_MODEL}; source {r['source']}" + ("; PROJECTION - not observed." if t > 2025 else ""))


def ilo_neet_survey():
    url, rs = ilo("EIP_NEET_SEX_RT_A", ALL_AREAS, "&sex=SEX_T")
    rs = [r for r in rs if Y0 <= int(r["time"]) <= Y1]
    best = pick_source(rs)
    for r in rs:
        if r["source"] not in best[r["ref_area"]]:
            continue
        add("INTL_ILO_NEET_SURVEY_Y15_24", "NEET rate, youth 15-24 (ILO harmonised, survey-based)", geo(r["ref_area"]), r["time"],
            float(r["obs_value"]), "% of youth population", "observed", "ILOSTAT EIP_NEET_SEX_RT_A", "ILO", url, "A",
            f"{INTL_SURVEY}; {ilo_note_base(r, best[r['ref_area']])}")


def ilo_shares(id_, cls_total, parts, sid_prefix):
    url, rs = ilo(id_, ALL_AREAS, "&sex=SEX_T")
    rs = [r for r in rs if Y0 <= int(r["time"]) <= Y1 and (r["classif1"] == cls_total or r["classif1"] in parts)]
    best = pick_source([r for r in rs if r["classif1"] == cls_total])
    tab = {}
    for r in rs:
        if r["source"] not in best.get(r["ref_area"], []):
            continue
        tab.setdefault((r["ref_area"], r["time"]), {})[r["classif1"]] = (float(r["obs_value"]), r)
    for (a, t), d in sorted(tab.items()):
        if cls_total not in d:
            continue
        tot, r0 = d[cls_total]
        for c, (v, r) in d.items():
            if c == cls_total:
                continue
            code, lab = parts[c]
            base = f"{INTL_SURVEY}; {ilo_note_base(r, best[a])}"
            add(f"{sid_prefix}_{code}_NB", f"Employment in {lab} (thousands)", geo(a), t, v, "thousands", "observed",
                f"ILOSTAT {id_}", "ILO", url, "A", base)
            if tot > 0:
                add(f"{sid_prefix}_{code}_SHARE", f"Employment in {lab}, share of total employment", geo(a), t,
                    round(100 * v / tot, 3), "% of total employment", "observed", f"ILOSTAT {id_} (derived share)", "ILO", url, "A",
                    base + f"; derived = {c} / {cls_total} x 100 (same source and year).")


def ilo_ict_employment():
    ilo_shares("EMP_TEMP_SEX_ECO_NB_A", "ECO_ISIC4_TOTAL", {"ECO_ISIC4_J": ("ISIC4_J", "ISIC Rev.4 section J, information and communication")},
               "INTL_ILO_EMP")
    ilo_shares("EMP_TEMP_SEX_EC2_NB_A", "EC2_ISIC4_TOTAL",
               {"EC2_ISIC4_J62": ("ISIC4_62", "ISIC Rev.4 division 62, computer programming and consultancy"),
                "EC2_ISIC4_J63": ("ISIC4_63", "ISIC Rev.4 division 63, information service activities")}, "INTL_ILO_EMP")
    ilo_shares("EMP_TEMP_SEX_OC2_NB_A", "OC2_ISCO08_TOTAL",
               {"OC2_ISCO08_25": ("ISCO08_25", "ISCO-08 group 25, ICT professionals"),
                "OC2_ISCO08_35": ("ISCO08_35", "ISCO-08 group 35, ICT technicians")}, "INTL_ILO_EMP")


# =====================================================================================
# 3. World Bank WDI via Data360
# =====================================================================================
WDI = [("BX.GSR.CCIS.CD", "ICT service exports (BoP, current US$)", "USD", ""),
       ("BX.GSR.CCIS.ZS", "ICT service exports (% of service exports, BoP)", "%", ""),
       ("SE.TER.ENRR", "School enrollment, tertiary (% gross)", "%", "UNESCO UIS via WDI."),
       ("GB.XPD.RSDV.GD.ZS", "Research and development expenditure (% of GDP)", "% of GDP", "UNESCO UIS via WDI."),
       ("SP.POP.SCIE.RD.P6", "Researchers in R&D (per million people)", "per million people", "UNESCO UIS via WDI."),
       ("SL.UEM.ADVN.ZS", "Unemployment with advanced education (% of total labor force with advanced education)", "%", "Identical to ILOSTAT UNE_DEAP advanced-education 15+ series."),
       ("SL.TLF.ADVN.ZS", "Labor force with advanced education (% of total working-age population with advanced education)", "%", ""),
       ("SL.UEM.1524.NE.ZS", "Unemployment, youth total (% of labor force ages 15-24) (national estimate)", "%", "Labelled national estimate by WDI, but sourced from ILOSTAT."),
       ("SL.UEM.NEET.ZS", "Share of youth not in education, employment or training, total (% of youth population)", "% of youth population", ""),
       ("IT.NET.USER.ZS", "Individuals using the Internet (% of population)", "% of population", "ITU via WDI."),
       ("SL.TLF.CACT.ZS", "Labor force participation rate, total (% of total population ages 15+) (modeled ILO estimate)", "%", "Modelled.")]


def wdi():
    areas = ALL_AREAS + list(AGGS_WB)
    for code, name, unit, extra in WDI:
        ind = "WB_WDI_" + code.replace(".", "_")
        vals, skip = [], 0
        while True:
            url = ("https://data360api.worldbank.org/data360/data?" +
                   urllib.parse.urlencode({"DATABASE_ID": "WB_WDI", "INDICATOR": ind, "REF_AREA": ",".join(areas),
                                           "timePeriodFrom": str(Y0), "skip": skip}))
            d = json.loads(fetch(url, f"wb360_{code}_s{skip}.json"))
            v = d.get("value", [])
            vals += v
            skip += len(v)
            if not v or skip >= d.get("count", 0):
                break
        human = f"https://data.worldbank.org/indicator/{code}"
        modelled = "modeled" in name.lower()
        for r in vals:
            try:
                t, x = int(r["TIME_PERIOD"]), float(r["OBS_VALUE"])
            except (TypeError, ValueError):
                continue
            if not (Y0 <= t <= Y1) or r.get("SEX", "_T") != "_T":
                continue
            add(f"INTL_WDI_{code.replace('.', '_')}", name, geo(r["REF_AREA"]), str(t), x, unit,
                "estimated" if modelled else "observed", f"World Development Indicators {code} (via Data360 API)",
                "World Bank", human, "A",
                f"{INTL_MODEL if modelled else INTL_WB}; Data360 indicator {ind}; obs_status={r.get('OBS_STATUS')}; "
                f"pulled via data360api.worldbank.org because api.worldbank.org/v2 returned 502 on {ACCESS}. {extra}".strip())


# =====================================================================================
# 4. UNESCO UIS
# =====================================================================================
UIS = [("FOSGP.5T8.F600", "Share of tertiary graduates from ICT programmes (ISCED-F 06)"),
       ("FOSGP.5T8.F700", "Share of tertiary graduates from engineering, manufacturing and construction (ISCED-F 07)")]


def uis():
    for code, name in UIS:
        q = f"indicator={code}&" + "&".join(f"geoUnit={a}" for a in ALL_AREAS) + f"&start={Y0}"
        url = "https://api.uis.unesco.org/api/public/data/indicators?" + q
        d = json.loads(fetch(url, f"uis_{code}.json"))
        for r in d.get("records", []):
            if r.get("value") is None or not (Y0 <= int(r["year"]) <= Y1):
                continue
            add(f"INTL_UIS_{code.replace('.', '_')}", name, geo(r["geoUnit"]), str(r["year"]), round(float(r["value"]), 3),
                "% of tertiary graduates", "observed", f"UNESCO UIS data API indicator {code}", "UNESCO Institute for Statistics",
                url, "A", f"{INTL_UIS}; qualifier={r.get('qualifier')}; magnitude={r.get('magnitude')}; "
                "National programme names are mapped to ISCED-F fields; the India series moves abruptly between years, so do not read a trend from it.")


# =====================================================================================
# 5. Hand-transcribed GoI rows
# =====================================================================================
def official():
    if not os.path.exists(OFFICIAL):
        raise RuntimeError("official_india_series.csv not found")
    for r in csv.DictReader(open(OFFICIAL, encoding="utf-8")):
        if not r["notes"].startswith("basis="):
            r["notes"] = f"{GOI}; " + r["notes"]
        rows.append({c: r.get(c, "") for c in COLS})


# =====================================================================================
# 6. Definitions table
# =====================================================================================
DEFS = [
    ("PLFS unemployment rate, usual status (PS+SS)", "MoSPI PLFS, Jul-Jun 2017-18 to 2023-24 and calendar 2022-2025", "ILO unemployment rate (UNE_DEAP_*)", "ILOSTAT re-tabulation of PLFS microdata",
     "GoI 15+, 15-29 | ILO 15+, 15-24, 25+", "365 days | 7 days", "PS+SS counts a person as employed on majority activity over the year, or on 30+ days of subsidiary work. ILO asks about the reference week: no work, available, seeking.",
     "GoI general education classes | ISCED aggregates", "The year-long test finds some work for more people, so PS+SS reads lowest. {GAP_US}", "LOW for levels, MEDIUM for direction"),
    ("PLFS unemployment rate, current weekly status (CWS)", "MoSPI PLFS annual, plus monthly and quarterly from 2025", "ILO unemployment rate (UNE_DEAP_*)", "ILOSTAT",
     "GoI 15+, 15-29 | ILO 15+, 15-24", "7 days | 7 days", "CWS: unemployed if no work for even one hour in the week but seeking or available. ILO: seeking and available.", "Same as above",
     "Closest GoI match to ILO. ILO still reads lower because seeking AND available is stricter than seeking OR available. {GAP_CWS}", "MEDIUM-HIGH"),
    ("PLFS youth unemployment, age 15-29", "MoSPI PLFS", "ILO youth unemployment, age 15-24", "ILOSTAT / WDI SL.UEM.1524.*", "15-29 | 15-24", "365 or 7 days | 7 days", "As above", "Not applicable",
     "India's headline youth band is five years wider. Adding 25-29 year-olds, who have lower unemployment, pulls the GoI rate down against a 15-24 rate.", "LOW: never compare 15-29 with another country's 15-24"),
    ("PLFS unemployment, 'graduate' and 'post graduate & above'", "MoSPI PLFS, age 15+, PS+SS only", "Unemployment with advanced education", "ILOSTAT EDU_AGGREGATE_ADV = WDI SL.UEM.ADVN.ZS", "15+ | 15+", "365 days | 7 days",
     "As above", "Graduate = completed bachelor's; diploma/certificate is a separate class. ILO advanced = ISCED 5-8, pooling short-cycle tertiary, bachelor's, master's and doctorate.",
     "Two differences work at once, the reference period and the pooling of levels. MoSPI's API has no CWS rate by education, so they cannot be separated. {GAP_ADV}", "MEDIUM"),
    ("PLFS technical education (engineering degree or diploma)", "MoSPI PLFS unit records", "None", "-", "-", "-", "-", "ILO aggregates do not split by field of study; UIS gives fields for graduates (a flow), not for unemployment",
     "There is no harmonised engineering-graduate unemployment rate. Any cross-country claim about engineers must use all advanced education instead.", "NONE"),
    ("NSS 66th and 68th round unemployment (2009-10, 2011-12)", "NSSO Report 554", "ILO unemployment rate, India 2010 and 2012", "ILOSTAT source BX:2228", "15+, 15-29 | 15+, 15-24", "365 or 7 days | 7 days", "Same concepts as PLFS",
     "'Graduate & above' pools graduates and postgraduates", "Different sample design from PLFS. The rise between 2011-12 and 2017-18 mixes a real change with a survey change.", "MEDIUM, with a break before 2017-18"),
    ("Labour Bureau EUS unemployment (2011-12 to 2016-17)", "Labour Bureau, rounds 2 to 6", "None (not carried by ILOSTAT)", "-", "15+", "365 days", "UPS ignores subsidiary work; UPSS includes it", "Rates by education published only in round 6",
     "A separate survey and sample from NSS and PLFS. It covers the gap years, but chaining it to PLFS is not valid.", "LOW"),
    ("All PLFS unemployment rates", "MoSPI PLFS", "ILO modelled estimates, Nov. 2026 (UNE_2EAP, EIP_2EET)", "ILOSTAT; WDI series marked 'modeled ILO estimate'", "15+, 15-24, 25+", "Annual", "Survey values adjusted to one definition; years without a survey are imputed",
     "Not available by education", "Best for comparing countries in one year. India has no ILOSTAT survey point for 2011 or 2013-2017, so those years are model output, and 2026 is a projection.", "HIGH across countries, LOW for India's yearly changes"),
    ("AISHE out-turn and enrolment by discipline", "Ministry of Education, AISHE", "Share of tertiary graduates in ICT (F06) and engineering (F07)", "UNESCO UIS", "-", "Academic year", "-",
     "AISHE separates Computer Engineering (inside engineering) from IT & Computer (outside it); UIS uses ISCED-F fields", "AISHE gives counts, UIS gives shares, and computer engineering can be filed under either field. Use AISHE for India's volumes and UIS only for rough cross-country shares.", "MEDIUM"),
    ("RBI software services exports", "RBI survey, fiscal year", "ICT service exports BX.GSR.CCIS.CD", "World Bank WDI (balance of payments)", "-", "Apr-Mar | Jan-Dec", "-", "-",
     "RBI adds ITES/BPO and engineering services; WDI counts telecommunications, computer and information services. {GAP_RBI}", "MEDIUM: same direction, different scope"),
    ("National accounts GVA for IT services", "MoSPI NAS, base 2011-12 and base 2022-23", "ISIC section J value added or employment", "ILOSTAT (employment)", "-", "Fiscal year | calendar year", "-", "-",
     "MoSPI's headline tables put communication with trade, hotels and transport, and IT with finance and real estate, so no headline ISIC J total exists. Use the ILO section J employment share instead.", "NONE at headline level"),
    ("EPFO net payroll", "EPFO, via MoSPI and PIB", "None", "-", "18-21, 22-25 and others", "Monthly flow", "-", "-", "An administrative flow of formal enrolments, including re-joining. It is not employment and has no international counterpart.", "NONE"),
    ("DPIIT recognised startups and jobs", "DPIIT", "None", "-", "-", "Calendar or fiscal year", "-", "-", "A registration scheme with self-reported jobs. Other countries' startup counts use different rules.", "NONE"),
    ("AICTE intake, enrolment, passed, placed", "AICTE", "None", "-", "-", "Academic year", "-", "Degree and diploma are often pooled", "College-reported. 'Placed' has exceeded 'passed' in some years, so placement rates built on it are not safe.", "NONE"),
]


# India paired view: each GoI measure beside its closest harmonised counterpart, same year
PAIRS = [("unemployment_15plus_cws_vs_ilo", "GOI_PLFS_UR_CWS_Y15PLUS_ALLEDU_RU_T", "INTL_ILO_UR_EDU_Y15PLUS_ALLEDU", "%"),
         ("unemployment_15plus_usual_vs_ilo", "GOI_PLFS_UR_PSSS_Y15PLUS_ALLEDU_RU_T", "INTL_ILO_UR_EDU_Y15PLUS_ALLEDU", "%"),
         ("unemployment_graduate_usual_vs_ilo_advanced", "GOI_PLFS_UR_PSSS_Y15PLUS_GRAD_RU_T", "INTL_ILO_UR_EDU_Y15PLUS_ADV", "%"),
         ("youth_15_29_usual_vs_ilo_15_24", "GOI_PLFS_UR_PSSS_Y15_29_ALLEDU_RU_T", "INTL_ILO_UR_SURVEY_Y15_24", "%"),
         ("software_exports_rbi_vs_wdi_ict", "GOI_RBI_SWEXP_TOTAL", "INTL_WDI_BX_GSR_CCIS_CD", "USD bn")]


def pairs():
    """Year t pairs: PLFS calendar-year estimate if published, else the Jul-Jun round ending in t;
    RBI fiscal year starting in t (nine months of overlap) against WDI calendar year t."""
    ix = {(r["series_id"], r["period"]): float(r["value"]) for r in rows if r["geography"] == "India"}
    out = []
    for name, g, i, unit in PAIRS:
        for t in range(Y0, Y1 + 1):
            if "RBI" in g:
                per = f"FY{t}-{(t + 1) % 100:02d}"
            else:
                per = str(t) if (g, str(t)) in ix else f"{t - 1}-{t % 100:02d}"
            a, b = ix.get((g, per)), ix.get((i, str(t)))
            if a is None or b is None:
                continue
            if unit == "USD bn":
                b = round(b / 1e9, 1)
            out.append([name, t, g, per, a, i, round(b, 2), unit, round(b - a, 2)])
    return out


def write_pairs(ps):
    with open(OUT_PAIRS, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["comparison", "year", "goi_series_id", "goi_period", "goi_value", "intl_series_id", "intl_value", "unit", "intl_minus_goi"])
        w.writerows(ps)


def gap_text(ps):
    """Fill the definitions table with gaps computed from the panel, so the text cannot drift from the data."""
    def rng(name):
        v = [p for p in ps if p[0] == name]
        return (f"In this panel ILO minus GoI ranges from {min(p[8] for p in v):+.1f} to {max(p[8] for p in v):+.1f} points over {v[0][1]}-{v[-1][1]}."
                if v else "")
    r = [p for p in ps if p[0].startswith("software")]
    rbi = (f"In this panel WDI is {min(-100 * p[8] / p[4] for p in r):.0f}% to {max(-100 * p[8] / p[4] for p in r):.0f}% below RBI over {r[0][1]}-{r[-1][1]}." if r else "")
    return {"{GAP_US}": rng("unemployment_15plus_usual_vs_ilo"), "{GAP_CWS}": rng("unemployment_15plus_cws_vs_ilo"),
            "{GAP_ADV}": rng("unemployment_graduate_usual_vs_ilo_advanced"), "{GAP_RBI}": rbi}


def write_defs(gaps):
    hdr = ["goi_measure", "goi_source", "international_measure", "international_source", "age_bands", "reference_period",
           "activity_status_concept", "education_classification", "why_values_differ", "comparability"]
    with open(OUT_DEFS, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(hdr)
        for d in DEFS:
            for k, v in gaps.items():
                d = tuple(c.replace(k, v) for c in d)
            w.writerow([c.strip() for c in d])


# =====================================================================================
# 7. Headline wide view (country x year) for quick comparison
# =====================================================================================
HEADLINE = [
    ("INTL_ILO_UR_MODEL_Y15_24", "youth_ur_15_24_ilo_model"),
    ("INTL_ILO_UR_MODEL_Y15PLUS", "ur_15plus_ilo_model"),
    ("INTL_ILO_UR_EDU_Y15PLUS_ADV", "ur_advanced_edu_15plus_ilo"),
    ("INTL_ILO_UR_EDU_Y15_24_ADV", "ur_advanced_edu_15_24_ilo"),
    ("INTL_ILO_UR_EDU_Y15PLUS_ALLEDU", "ur_15plus_ilo_survey"),
    ("INTL_ILO_NEET_MODEL_Y15_24_T", "neet_15_24_ilo_model"),
    ("INTL_ILO_EMP_ISIC4_J_SHARE", "emp_share_isic_j_pct"),
    ("INTL_ILO_EMP_ISIC4_62_SHARE", "emp_share_isic_62_pct"),
    ("INTL_ILO_EMP_ISCO08_25_SHARE", "emp_share_ict_professionals_pct"),
    ("INTL_WDI_BX_GSR_CCIS_CD", "ict_service_exports_usd"),
    ("INTL_WDI_SE_TER_ENRR", "tertiary_gross_enrolment_pct"),
    ("INTL_WDI_GB_XPD_RSDV_GD_ZS", "rnd_pct_gdp"),
    ("INTL_WDI_SP_POP_SCIE_RD_P6", "researchers_per_million"),
    ("INTL_WDI_IT_NET_USER_ZS", "internet_users_pct"),
    ("INTL_UIS_FOSGP_5T8_F600", "ict_share_of_tertiary_grads_pct"),
    ("INTL_UIS_FOSGP_5T8_F700", "eng_share_of_tertiary_grads_pct"),
]


def write_wide():
    want = dict(HEADLINE)
    tab = {}
    for r in rows:
        if r["series_id"] in want and r["period"].isdigit():
            tab.setdefault((r["geography"], r["period"]), {})[want[r["series_id"]]] = r["value"]
    cols = ["geography", "year"] + [c for _, c in HEADLINE]
    with open(OUT_WIDE, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for (g, y) in sorted(tab):
            w.writerow([g, y] + [tab[(g, y)].get(c, "") for c in cols[2:]])


if __name__ == "__main__":
    safe("ILO source dictionary", ilo_sources)
    safe("MoSPI PLFS API", mospi)
    safe("ILO unemployment by education", ilo_edu_unemp)
    safe("ILO LFPR by education", ilo_edu_lfpr)
    safe("ILO unemployment by age (survey)", ilo_youth_survey)
    safe("ILO modelled UR + NEET", ilo_modelled)
    safe("ILO NEET (survey)", ilo_neet_survey)
    safe("ILO ICT employment (ISIC J, 62, ISCO 25/35)", ilo_ict_employment)
    safe("World Bank WDI (Data360)", wdi)
    safe("UNESCO UIS", uis)
    safe("official_india_series.csv (hand-transcribed GoI)", official)
    ps = pairs()
    write_pairs(ps)
    write_defs(gap_text(ps))
    rows.sort(key=lambda r: (r["series_id"], r["geography"], r["period"]))
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    write_wide()
    with open(os.path.join(CACHE, "build_log.txt"), "w") as f:
        f.write("\n".join(log) + "\n")
    print("\n".join(log))
    print(f"wrote {len(rows)} rows -> {OUT}")
