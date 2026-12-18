#!/usr/bin/env python3
"""Rebuild global_macro_finance.csv.

Machine-pulled series: IMF WEO DataMapper API (Oct 2026 vintage at access time) and FRED CSV downloads.
Hand-entered series: figures transcribed from press releases / reports fetched on 2026-12-18 (see MANUAL list).
Usage: python3 build_global_macro_finance.py [cache_dir]
If cache_dir holds imf_<IND>.json / fred_<ID>.csv files they are used; otherwise they are downloaded.
"""
import csv, json, os, statistics, sys, urllib.request

ACCESS = "2026-12-18"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "global_macro_finance.csv")
CACHE = sys.argv[1] if len(sys.argv) > 1 else None
COLS = ["series_id","series_name","geography","period","value","unit","status","source_title",
        "source_org","source_url","source_grade","access_date","notes"]
rows = []

def add(sid, name, geo, period, value, unit, status, title, org, url, grade, notes=""):
    rows.append(dict(zip(COLS, [sid, name, geo, period, value, unit, status, title, org, url, grade, ACCESS, notes])))

def get(url, fname):
    if CACHE and os.path.exists(os.path.join(CACHE, fname)):
        return open(os.path.join(CACHE, fname), encoding="utf-8").read()
    with urllib.request.urlopen(url, timeout=90) as r:
        return r.read().decode("utf-8")

# ---------------- IMF WEO (Oct 2026) ----------------
IMF_GEO = {"WEOWORLD":"World","ADVEC":"Advanced economies","OEMDC":"Emerging market and developing economies",
           "USA":"United States","IND":"India","CHN":"China","EURO":"Euro area","JPN":"Japan"}
for ind, name, unit in [("NGDP_RPCH","Real GDP growth","% change, annual"),
                        ("PCPIPCH","Inflation, average consumer prices","% change, annual average")]:
    url = f"https://www.imf.org/external/datamapper/api/v1/{ind}"
    d = json.loads(get(url, f"imf_{ind}.json"))["values"][ind]
    for code, geo in IMF_GEO.items():
        for y in range(2010, 2028):
            v = d.get(code, {}).get(str(y))
            if v is None: continue
            status = "observed" if y <= 2024 else ("estimated" if y == 2025 else "projected")
            note = "WEO Oct 2026 vintage (DataMapper last-modified 2026-10-08); data cutoff 1 Oct 2026."
            if code == "IND": note += " India data are on a fiscal-year basis (FY starting April)."
            if y >= 2026: note += " PROJECTION - not observed."
            add(f"IMF_{ind}_{code}", name, geo, str(y), v, unit, status,
                "World Economic Outlook database (October 2026) via DataMapper API", "IMF", url, "A", note)

# ---------------- FRED ----------------
def fred(sid):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"
    txt = get(url, f"fred_{sid}.csv").splitlines()[1:]
    out = []
    for line in txt:
        dt, v = line.split(",")
        if v not in (".", ""): out.append((dt, float(v)))
    return url, out

def annual(sid, name, geo, unit, grade_note, first=2010, last=2026, endval=True, org="FRED (St. Louis Fed)"):
    url, obs = fred(sid)
    by = {}
    for dt, v in obs: by.setdefault(int(dt[:4]), []).append((dt, v))
    for y in range(first, last + 1):
        if y not in by: continue
        vals = by[y]; partial = y == 2026
        st = "estimated" if partial else "observed"
        n = f"{grade_note} Annual mean of {len(vals)} obs." + (f" 2026 is partial year through {vals[-1][0]}." if partial else "")
        add(f"FRED_{sid}_AVG", name + " (annual average)", geo, str(y), round(statistics.mean(v for _, v in vals), 3), unit, st,
            f"FRED series {sid}", org, url, "A", n)
        if endval:
            add(f"FRED_{sid}_END", name + " (last obs of year)", geo, vals[-1][0], vals[-1][1], unit, "observed",
                f"FRED series {sid}", org, url, "A", grade_note)

def changes(sid, name, geo, unit, note, since="2008-12-01"):
    url, obs = fred(sid)
    prev = None
    for dt, v in obs:
        if v != prev and dt >= since:
            add(f"FRED_{sid}_CHANGE", name + " (new level on change date)", geo, dt, v, unit, "observed",
                f"FRED series {sid}", "FRED (St. Louis Fed)", url, "A", note)
        prev = v

changes("DFEDTARU", "Federal funds target range - upper limit", "United States", "% p.a.",
        "Source: Board of Governors of the Federal Reserve System via FRED. Lower limit = upper - 0.25.")
changes("ECBDFR", "ECB deposit facility rate", "Euro area", "% p.a.", "Source: ECB via FRED.")
annual("FEDFUNDS", "Effective federal funds rate", "United States", "% p.a.", "Monthly effective rate (Fed H.15 via FRED).", endval=False)
annual("IRSTCI01JPM156N", "Japan immediate (call money) interbank rate", "Japan", "% p.a.",
       "OECD MEI via FRED; proxy for BoJ policy stance (negative 2016-2023; BoJ ended NIRP 2024).", endval=False)
annual("INTDSRINM193N", "India discount rate (IMF IFS; tracks RBI Bank Rate/MSF = repo + corridor spread)", "India", "% p.a.",
       "IMF IFS via FRED. NOT the repo rate: equals repo + 100bp (to Apr 2016) or + 25bp (after). Series ends Jul 2022.", last=2022)
annual("UNRATE", "US unemployment rate", "United States", "%", "BLS via FRED.", endval=False)
annual("DGS10", "US 10-year Treasury constant maturity yield", "United States", "% p.a.", "Fed H.15 via FRED.")
annual("DEXINUS", "Indian rupees per US dollar", "India", "INR per USD", "Fed H.10 noon buying rates via FRED.")
annual("DCOILBRENTEU", "Brent crude oil spot price", "World", "USD per barrel", "EIA via FRED.")
annual("NASDAQCOM", "NASDAQ Composite index", "United States", "index level", "NASDAQ OMX via FRED (tech valuation proxy).")

# US CPI annual average inflation computed from CPIAUCSL
url, obs = fred("CPIAUCSL")
d = {dt: v for dt, v in obs}
for y in range(2010, 2027):
    a = [v for k, v in d.items() if k.startswith(str(y))]; b = [v for k, v in d.items() if k.startswith(str(y - 1))]
    st = "estimated" if (y == 2026 or len(a) < 12) else "observed"
    add("CALC_US_CPI_INFL", "US CPI-U inflation (annual avg / prior annual avg, computed)", "United States", str(y),
        round((sum(a) / len(a)) / (sum(b) / len(b)) * 100 - 100, 2), "% change", st, "FRED series CPIAUCSL (computed)",
        "BLS via FRED; calculation by researcher", url, "A",
        f"{len(a)} monthly obs in year (Oct-2025 CPI missing in FRED - US government shutdown); 2026 through Nov.")
for m in ["2026-06-01", "2026-09-01", "2026-11-01"]:
    pm = str(int(m[:4]) - 1) + m[4:]
    add("CALC_US_CPI_YOY", "US CPI-U inflation, year over year (computed)", "United States", m[:7],
        round(d[m] / d[pm] * 100 - 100, 2), "% y/y", "observed", "FRED series CPIAUCSL (computed)",
        "BLS via FRED; calculation by researcher", url, "A", "Seasonally adjusted index.")

# ---------------- MANUAL (transcribed) ----------------
MANUAL = os.path.join(HERE, "global_macro_finance_manual.csv")
if os.path.exists(MANUAL):
    for r in csv.DictReader(open(MANUAL, encoding="utf-8")):
        rows.append({k: r.get(k, "") for k in COLS})

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
print(f"wrote {len(rows)} rows to {OUT}")
