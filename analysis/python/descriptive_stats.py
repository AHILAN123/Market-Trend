#!/usr/bin/env python3
"""Descriptive statistics (brief §40): distributions, CAGR, YoY growth, rolling
averages, real versus nominal growth and sectoral shares.

Outputs (analysis/outputs/):
  descriptive_summary.csv   one row per key series
  yoy_growth.csv            YoY changes between consecutive annual observations only
  real_vs_nominal.csv       nominal vs real growth comparisons
  sectoral_shares.csv       composition tables
  distributions.csv         cross-sectional distributions (NIRF bands, attrition, salaries by city)
  descriptive_summary.md    narrative summary
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUTPUTS, PROCESSED, load_long, md_table, write_csv

# (series_id, label, kind, geography filter or None, basis note)
KEY_SERIES = [
    ("ict_services_exports_usd_wb", "India ICT services exports (WDI, CY, USD)", "level", None, "BoP calendar-year, current USD"),
    ("services_exports_usd_wb", "India services exports (WDI, CY, USD)", "level", None, "BoP calendar-year, current USD"),
    ("gdp_nominal_usd_wb", "India nominal GDP (WDI, USD)", "level", None, "current USD"),
    ("gdp_real_growth_wb", "India real GDP growth (WDI)", "rate", None, "% y/y"),
    ("youth_ur_15_24_ilo_model", "India youth unemployment 15-24 (ILO modelled)", "rate", None, "% of labour force"),
    ("CPI_INDIA_WB", "India CPI index (WB, 2010=100)", "level", None, "index"),
    ("headcount_infosys", "Infosys headcount (FY, global)", "level", None, "31 March"),
    ("headcount_wipro", "Wipro headcount (FY, global; rounded pre-FY25)", "level", None, "31 March, rounded"),
    ("headcount_tcs", "TCS headcount (FY, global; gaps)", "level", None, "31 March"),
    ("headcount_cognizant", "Cognizant headcount (CY, global)", "level", None, "31 December"),
    ("nasscom_employment", "NASSCOM direct employment", "level", None, "million; FY25+ restated incl. GCC"),
    ("nasscom_revenue", "NASSCOM industry revenue (first published)", "level", None, "USD bn"),
    ("nasscom_exports", "NASSCOM export revenue", "level", None, "USD bn"),
    ("INC42_IN_FUNDING", "Indian startup funding (Inc42, CY)", "level", None, "USD bn"),
    ("CB_GLOBAL_VC", "Global VC (Crunchbase)", "level", None, "USD bn"),
    ("CB_GLOBAL_AI_VC", "Global AI VC (Crunchbase)", "level", None, "USD bn"),
    ("FRED_FEDFUNDS_AVG", "US effective fed funds (annual avg)", "rate", None, "% p.a."),
    ("FRED_DEXINUS_AVG", "INR per USD (annual avg)", "level", None, "INR/USD"),
    ("FRED_NASDAQCOM_AVG", "NASDAQ Composite (annual avg)", "level", None, "index"),
    ("WHEEBOX_BTECH_EMPLOYABILITY", "Wheebox BTech 'employability' (test score share)", "rate", None, "% of test-takers"),
    ("AICTE_ENGG_DD_PASSED", "AICTE engineering passed (degree+diploma)", "level", None, "students"),
    ("AICTE_ENGG_DD_PLACED", "AICTE engineering placed (degree+diploma)", "level", None, "students"),
    ("IMF_NGDP_RPCH_IND", "India real GDP growth (IMF, FY basis)", "rate", None, "% change; 2025+ estimated/projected"),
]


# Series whose published base changes: last year on the old basis (CAGR/YoY never cross it)
RESTATED_LAST_OLD = {"nasscom_employment": 2024, "nasscom_revenue": 2025, "nasscom_exports": 2025}


def annual(df, sid, geo=None, observed_only=False):
    s = df[(df["series_id"] == sid) & (df["annual_label"] != "") & df["value_num"].notna()]
    if geo:
        s = s[s["geography"] == geo]
    if sid == "nasscom_revenue":
        s = s[~s["period"].str.contains("revised")]
    if observed_only:
        s = s[s["status"] != "projected"]
    s = s.assign(year=s["annual_label"].str[2:6].astype(int)).sort_values("year")
    s = s.drop_duplicates("year", keep="first")
    return s.set_index("year")


def summarise(df):
    rows, yoy_rows = [], []
    for sid, label, kind, geo, basis in KEY_SERIES:
        s = annual(df, sid, geo)
        if s.empty:
            continue
        hist = s[s["status"] != "projected"]
        v = hist["value_num"]
        yrs = v.index.to_numpy()
        row = dict(series_id=sid, label=label, kind=kind, basis=basis, n_obs=len(v), first_year=int(yrs[0]),
                   last_year=int(yrs[-1]), contiguous=bool(len(yrs) == yrs[-1] - yrs[0] + 1),
                   first_value=v.iloc[0], last_value=v.iloc[-1], mean=v.mean(), median=v.median(), std=v.std(ddof=1),
                   variance=v.var(ddof=1), min=v.min(), max=v.max(), p10=v.quantile(.1), p25=v.quantile(.25),
                   p75=v.quantile(.75), p90=v.quantile(.9),
                   status_mix="/".join(f"{k}:{n}" for k, n in hist["status"].value_counts().items()),
                   grade_mix="/".join(f"{k}:{n}" for k, n in hist["source_grade"].value_counts().items()))
        span = yrs[-1] - yrs[0]
        if kind == "level" and span > 0 and v.iloc[0] > 0 and v.iloc[-1] > 0:
            if sid in RESTATED_LAST_OLD:
                # CAGR only within the original published basis
                o = v[v.index <= RESTATED_LAST_OLD[sid]]
                row["cagr_pct"] = ((o.iloc[-1] / o.iloc[0]) ** (1 / (o.index[-1] - o.index[0])) - 1) * 100
                row["cagr_note"] = f"FY{o.index[0]}-FY{o.index[-1]} original basis only (later years restated/revised)"
            else:
                row["cagr_pct"] = ((v.iloc[-1] / v.iloc[0]) ** (1 / span) - 1) * 100
                row["cagr_note"] = f"{yrs[0]}-{yrs[-1]} endpoints" + ("" if row["contiguous"] else " (gaps inside span)")
        elif kind == "rate":
            row["change_pp"] = v.iloc[-1] - v.iloc[0]
        # YoY between consecutive years only
        ch = []
        for a, b in zip(yrs, yrs[1:]):
            if b - a != 1:
                continue
            if sid in RESTATED_LAST_OLD and a <= RESTATED_LAST_OLD[sid] < b:
                continue  # restatement break
            va, vb = v.loc[a], v.loc[b]
            g = (vb / va - 1) * 100 if kind == "level" and va != 0 else vb - va
            ch.append(g)
            yoy_rows.append(dict(series_id=sid, label=label, year=b, value=vb, prior=va,
                                 yoy=g, yoy_unit="% change" if kind == "level" else "pp change",
                                 status=hist.loc[b, "status"]))
        if ch:
            row.update(yoy_mean=np.mean(ch), yoy_median=np.median(ch), yoy_std=np.std(ch, ddof=1) if len(ch) > 1 else np.nan,
                       yoy_n=len(ch))
        rows.append(row)
    summ = pd.DataFrame(rows)
    yoy = pd.DataFrame(yoy_rows)
    # 3-year rolling mean of the level (centred=False) only on contiguous stretches
    yoy["rolling3_yoy_mean"] = yoy.groupby("series_id")["yoy"].transform(lambda x: x.rolling(3).mean())
    return summ, yoy


def real_vs_nominal(df):
    out = []
    usinf = annual(df, "CALC_US_CPI_INFL")["value_num"]
    us_index = {2010: 100.0}
    for y in range(2011, 2027):
        if y in usinf.index and (y - 1) in us_index:
            us_index[y] = us_index[y - 1] * (1 + usinf.loc[y] / 100)
    ict = annual(df, "ict_services_exports_usd_wb")["value_num"] / 1e9
    for a, b in [(2010, 2025), (2010, 2019), (2019, 2025), (2021, 2025)]:
        if a in ict.index and b in ict.index and a in us_index and b in us_index:
            nom = ((ict[b] / ict[a]) ** (1 / (b - a)) - 1) * 100
            real = (((ict[b] / us_index[b]) / (ict[a] / us_index[a])) ** (1 / (b - a)) - 1) * 100
            out.append(dict(series="India ICT services exports (WDI)", period=f"{a}-{b}", nominal_cagr_pct=nom,
                            real_cagr_pct=real, deflator="US CPI-U (CALC_US_CPI_INFL; 2026 partial-year)",
                            note="USD values deflated by US CPI to express purchasing power in USD terms"))
    # NASSCOM revenue (first-published basis)
    nr = annual(df, "nasscom_revenue")["value_num"]
    for a, b in [(2012, 2024), (2022, 2024)]:
        if a in nr.index and b in nr.index:
            # FY b ~ CY b-1 for deflation
            nom = ((nr[b] / nr[a]) ** (1 / (b - a)) - 1) * 100
            real = (((nr[b] / us_index[b - 1]) / (nr[a] / us_index[a - 1])) ** (1 / (b - a)) - 1) * 100
            out.append(dict(series="NASSCOM industry revenue (as first published)", period=f"FY{a}-FY{b}",
                            nominal_cagr_pct=nom, real_cagr_pct=real, deflator="US CPI of CY(b-1)",
                            note="Pre-restatement basis; FY25 revised figure excluded"))
    sal = pd.read_csv(PROCESSED / "fresher_salary_real.csv")
    sal = sal[sal["concept"].str.startswith("mass-recruiter")]
    pairs = [("Infosys", 2010, "TCS", 2026), ("TCS", 2008, "TCS", 2026), ("Infosys", 2008, "Infosys", 2022)]
    for e1, y1, e2, y2 in pairs:
        a = sal[(sal["employer"] == e1) & (sal["year"] == y1)]
        b = sal[(sal["employer"] == e2) & (sal["year"] == y2)]
        if len(a) and len(b):
            a, b = a.iloc[0], b.iloc[0]
            n = y2 - y1
            nom = ((b["nominal_low"] / a["nominal_low"]) ** (1 / n) - 1) * 100
            real = ((b["real_lpa_2010_prices"] / a["real_lpa_2010_prices"]) ** (1 / n) - 1) * 100
            cum_real = (b["real_lpa_2010_prices"] / a["real_lpa_2010_prices"] - 1) * 100
            out.append(dict(series=f"Mass-recruiter fresher CTC ({e1} {y1} -> {e2} {y2})", period=f"{y1}-{y2}",
                            nominal_cagr_pct=nom, real_cagr_pct=real, cumulative_real_change_pct=cum_real,
                            deflator=f"India CPI (WB 2010=100); {b['cpi_status'][:60]}",
                            note=f"Two point anchors, grades {a['source_grade']}/{b['source_grade']}; not a time series"))
    gdp = annual(df, "gdp_nominal_usd_wb")["value_num"]
    rg = annual(df, "gdp_real_growth_wb")["value_num"]
    if 2010 in gdp.index and 2025 in gdp.index:
        nom = ((gdp[2025] / gdp[2010]) ** (1 / 15) - 1) * 100
        real = (np.prod([(1 + rg[y] / 100) for y in range(2011, 2026) if y in rg.index]) ** (1 / 15) - 1) * 100
        out.append(dict(series="India GDP (WDI)", period="2010-2025", nominal_cagr_pct=nom, real_cagr_pct=real,
                        deflator="real = chained WDI real growth (local currency); nominal in USD",
                        note="Nominal USD growth includes INR depreciation; not a like-for-like deflation"))
    return pd.DataFrame(out)


def shares(df):
    out = []
    seg = {"NASSCOM_INDIA_IT_SERVICES_REVENUE": "IT services", "NASSCOM_INDIA_BPM_REVENUE": "BPM",
           "NASSCOM_INDIA_ER&D_REVENUE": "ER&D", "NASSCOM_INDIA_SOFTWARE_PRODUCTS_REVENUE": "Software products",
           "NASSCOM_INDIA_HARDWARE_REVENUE": "Hardware"}
    tot = df[(df["series_id"] == "NASSCOM_INDIA_TECH_INDUSTRY_REVENUE")]["value_num"].iloc[0]
    for sid, name in seg.items():
        v = df[df["series_id"] == sid]["value_num"]
        if len(v):
            out.append(dict(table="NASSCOM FY26 revenue by segment (USD bn)", category=name, value=v.iloc[0],
                            share_pct=v.iloc[0] / tot * 100, total=tot, source_grade="B (NASSCOM)"))
    for fy in ("FY2024-25", "FY2025-26"):
        total = df[(df["series_id"] == "sw_exports_total") & (df["period"] == fy)]["value_num"]
        for sid, name in [("computer_services_exports", "Computer services"), ("ites_exports", "ITeS/BPO"),
                          ("engg_services_exports", "Engineering services"), ("sw_product_dev_exports", "Software products")]:
            v = df[(df["series_id"] == sid) & (df["period"] == fy)]["value_num"]
            if len(v) and len(total):
                out.append(dict(table=f"RBI software & ITeS exports survey {fy} (USD bn)", category=name, value=v.iloc[0],
                                share_pct=v.iloc[0] / total.iloc[0] * 100, total=total.iloc[0], source_grade="A (RBI survey)"))
    g = df[(df["series_id"] == "gcc_employees") & (df["period"] == "FY2026")]["value_num"]
    n = df[(df["series_id"] == "nasscom_employment") & (df["period"] == "FY2026")]["value_num"]
    if len(g) and len(n):
        out.append(dict(table="GCC share of NASSCOM FY26 (restated) employment", category="GCC employees", value=g.iloc[0],
                        share_pct=g.iloc[0] / n.iloc[0] * 100, total=n.iloc[0],
                        source_grade="B; GCCs are INSIDE the NASSCOM total"))
    b = df[(df["series_id"] == "AICTE_UG_ENROL_BRANCH")]
    for _, r in b.iterrows():
        out.append(dict(table="AICTE UG BTech enrolment by branch 2024-25", category=r["series_name"].split(":")[-1].strip(),
                        value=r["value_num"], share_pct=r["value_num"] / 1253000 * 100, total=1253000,
                        source_grade=r["source_grade"] + " (total = AICTE_UG_ENROL_EP 12.53 lakh)"))
    return pd.DataFrame(out)


def distributions(df):
    out = []
    for sid, title in [("NIRF_ENGG_BAND_MEDSAL", "NIRF engineering median salary by rank band (INR lakh)"),
                       ("NIRF_ENGG_BAND_PLACED", "NIRF placed share by rank band (%)"),
                       ("salary_swe_median_flexiple", "Flexiple SWE median salary by city (INR lakh, all experience)")]:
        s = df[df["series_id"] == sid]
        for _, r in s.iterrows():
            out.append(dict(distribution=title, category=r["series_name"] + " | " + r["geography"], value=r["value_num"],
                            source_grade=r["source_grade"], status=r["status"]))
    att = df[df["series_id"].str.startswith("attrition_") & (df["period"].isin(["Q2FY27"]))]
    for _, r in att.iterrows():
        out.append(dict(distribution="IT services LTM attrition Q2 FY27 (%)", category=r["series_id"].replace("attrition_", ""),
                        value=r["value_num"], source_grade=r["source_grade"], status=r["status"]))
    d = pd.DataFrame(out)
    stats = d.groupby("distribution")["value"].agg(["count", "min", "median", "max", "mean", "std"]).reset_index()
    return d, stats


def main():
    df = load_long()
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    summ, yoy = summarise(df)
    rvn = real_vs_nominal(df)
    sh = shares(df)
    dist, dstats = distributions(df)
    write_csv(summ, OUTPUTS / "descriptive_summary.csv")
    write_csv(yoy, OUTPUTS / "yoy_growth.csv")
    write_csv(rvn, OUTPUTS / "real_vs_nominal.csv")
    write_csv(sh, OUTPUTS / "sectoral_shares.csv")
    write_csv(dist, OUTPUTS / "distributions.csv")
    cols = ["label", "n_obs", "first_year", "last_year", "contiguous", "first_value", "last_value", "cagr_pct",
            "change_pp", "yoy_median", "yoy_std"]
    md = ["# Descriptive statistics", "",
          "Generated by `analysis/python/descriptive_stats.py`. Only clean annual observations are used "
          "(approximate, range and partial-year periods are excluded). Projected values are excluded from all "
          "statistics. YoY changes are computed only between consecutive years; no gaps are bridged.", "",
          "## Key series", "", md_table(summ[[c for c in cols if c in summ.columns]]), "",
          "Notes: CAGR uses endpoints; where `contiguous` is False the span contains missing years. NASSCOM "
          "employment CAGR is restricted to the original (pre-GCC-restatement, <=FY24) basis and NASSCOM revenue/exports "
          "to the pre-SR2026-revision basis (<=FY25). Wipro levels before FY25 are "
          "rounded to ~10,000, so its YoY figures are coarse.", "",
          "## Real versus nominal", "", md_table(rvn.drop(columns=[c for c in ["note"] if c in rvn.columns])), "",
          "The fresher-salary rows compare two point anchors from different sources and grades. They are "
          "indicative of direction (real erosion), not a measured trend.", "",
          "## Composition", "", md_table(sh), "",
          "## Cross-sectional distributions", "", md_table(dstats), ""]
    (OUTPUTS / "descriptive_summary.md").write_text("\n".join(md), encoding="utf-8")
    print(summ[["label", "n_obs", "cagr_pct", "yoy_median"]].to_string())
    print(rvn[["series", "period", "nominal_cagr_pct", "real_cagr_pct"]].to_string())


if __name__ == "__main__":
    main()
