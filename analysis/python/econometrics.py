#!/usr/bin/env python3
"""Exploratory regressions (brief §42). All models are descriptive associations
estimated on very small samples. Standard errors are Newey-West (HAC). Nothing
here identifies a causal effect.

Models
E1  US policy rates vs Indian startup funding (contemporaneous and 1-year lag)   n < 10
E2  US / world real GDP growth vs India ICT services export growth (distributed lag 0-1, INR control)   n = 14-15
E3  US real GDP growth vs Indian IT company headcount growth (Infosys FY, Cognizant CY)   n = 15-16
E4  Gartner worldwide IT spending vs Indian exports - NOT ESTIMABLE (only forecast vintages for 2026-27)
E5  Revenue-headcount elasticity: NASSCOM levels (log-log) and growth pairs   n = 5 / 4
E6  Global VC vs Indian startup funding   n = 4
E7  Graduate supply vs campus placement (AICTE degree+diploma)   n = 6
E8  US policy rate vs US software-development postings (monthly distributed lag)   n ~ 70
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUTPUTS, PROCESSED, load_long, md_table, write_csv

CAVEAT = ("Endogeneity and reverse causality (hiring, revenue and exports are jointly determined); omitted variables "
          "(AI adoption, currency, client mix, pandemic shocks); confounding by common trends; measurement error in "
          "C/D-grade series; very small N (HAC standard errors are themselves unreliable below ~30 observations); "
          "and multiple testing across specifications. Treat coefficients as descriptive associations only.")


def annual(df, sid, observed_only=True):
    s = df[(df["series_id"] == sid) & (df["annual_label"] != "") & df["value_num"].notna()]
    if observed_only:
        s = s[s["status"] != "projected"]
    s = s.assign(year=s["annual_label"].str[2:6].astype(int)).drop_duplicates("year").sort_values("year")
    return s.set_index("year")["value_num"].astype(float)


def yrs(*series) -> str:
    """Years present in every series, for notes that must not go stale when data is added."""
    idx = sorted(set.intersection(*[set(s.index) for s in series]))
    return f"{', '.join(map(str, idx))} (n={len(idx)})"


def fit(y: pd.Series, X: pd.DataFrame, maxlags: int, name: str, dep: str, notes: str = ""):
    d = pd.concat([y.rename("y"), X], axis=1).dropna()
    n = len(d)
    rows = []
    if n < X.shape[1] + 2:
        rows.append(dict(model=name, dependent=dep, term="(not estimated)", n=n, note=f"too few observations ({n}); {notes}"))
        return rows, None
    Xc = sm.add_constant(d[X.columns])
    res = sm.OLS(d["y"], Xc).fit(cov_type="HAC", cov_kwds={"maxlags": maxlags}, use_t=True)  # t, not normal: the samples are tiny
    for term in Xc.columns:
        rows.append(dict(model=name, dependent=dep, term=term, coef=res.params[term], se_hac=res.bse[term],
                         t=res.tvalues[term], p_value=res.pvalues[term], n=n, r2=res.rsquared,
                         adj_r2=res.rsquared_adj, hac_maxlags=maxlags, sample=f"{d.index.min()}-{d.index.max()}",
                         note=notes))
    return rows, res


def main():
    df = load_long()
    rows = []
    ffr = annual(df, "FRED_FEDFUNDS_AVG")
    usg = annual(df, "IMF_NGDP_RPCH_USA")
    wg = annual(df, "IMF_NGDP_RPCH_WEOWORLD")
    inr = annual(df, "FRED_DEXINUS_AVG")
    # IMF marks 2025 as estimated; keep observed+estimated, drop projections (done in annual()).

    # E1 ---------------------------------------------------------------------------------
    fund = annual(df, "INC42_IN_FUNDING")
    X = pd.DataFrame({"fed_funds_avg": ffr})
    r, _ = fit(np.log(fund), X, 1, "E1a log Indian startup funding ~ Fed funds (same year)", "ln INC42 funding",
               f"Inc42 years {yrs(fund, ffr)}; C-grade; descriptive only")
    rows += r
    X = pd.DataFrame({"fed_funds_avg_lag1": ffr.shift(1, freq=None).reindex(ffr.index).rename(index=lambda i: i)})
    X = pd.DataFrame({"fed_funds_avg_lag1": pd.Series(ffr.values, index=ffr.index + 1)})
    r, _ = fit(np.log(fund), X, 1, "E1b log Indian startup funding ~ Fed funds (t-1)", "ln INC42 funding",
               f"Inc42 years {yrs(fund)}, each matched to the previous year's rate")
    rows += r
    corr = pd.concat([np.log(fund), ffr], axis=1).dropna().corr().iloc[0, 1]

    # E2 ---------------------------------------------------------------------------------
    ict = annual(df, "ict_services_exports_usd_wb")
    g_ict = (np.log(ict).diff() * 100)[ict.index.to_series().diff() == 1]
    d_inr = (np.log(inr).diff() * 100)
    X = pd.DataFrame({"us_gdp_growth": usg, "us_gdp_growth_lag1": pd.Series(usg.values, index=usg.index + 1)})
    r, res_e2a = fit(g_ict, X, 2, "E2a India ICT export growth ~ US GDP growth (lags 0-1)", "dln ICT exports x100",
                     "WDI CY BoP exports in current USD; IMF US growth")
    rows += r
    X = pd.DataFrame({"us_gdp_growth": usg, "us_gdp_growth_lag1": pd.Series(usg.values, index=usg.index + 1),
                      "inr_depreciation": d_inr})
    r, _ = fit(g_ict, X, 2, "E2b ... + INR depreciation control", "dln ICT exports x100",
               "INR depreciation (% change INR/USD) as a control; USD-valued exports")
    rows += r
    X = pd.DataFrame({"world_gdp_growth": wg, "world_gdp_growth_lag1": pd.Series(wg.values, index=wg.index + 1)})
    r, _ = fit(g_ict, X, 2, "E2c India ICT export growth ~ world GDP growth (lags 0-1)", "dln ICT exports x100",
               "2020 COVID year included; one outlier dominates")
    rows += r
    # Excluding 2020-2021 (pandemic swing) as a robustness check
    mask = ~g_ict.index.isin([2020, 2021])
    X = pd.DataFrame({"us_gdp_growth": usg, "us_gdp_growth_lag1": pd.Series(usg.values, index=usg.index + 1)})
    r, _ = fit(g_ict[mask], X, 2, "E2d as E2a excluding 2020-2021", "dln ICT exports x100", "robustness: pandemic years dropped")
    rows += r

    # E3 ---------------------------------------------------------------------------------
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    infy = p[p["indicator"] == "headcount_Infosys"].set_index("panel_year")["value"].astype(float).sort_index()
    g_infy = (np.log(infy).diff() * 100)[infy.index.to_series().diff() == 1]
    # FY t (Apr t-1 .. Mar t) overlaps CY t-1 for nine months
    X = pd.DataFrame({"us_gdp_growth_cy_t_minus_1": pd.Series(usg.values, index=usg.index + 1),
                      "us_gdp_growth_cy_t_minus_2": pd.Series(usg.values, index=usg.index + 2)})
    r, _ = fit(g_infy, X, 2, "E3a Infosys headcount growth (FY t) ~ US GDP growth (CY t-1, t-2)", "dln Infosys headcount x100",
               "FY t maps to CY t-1 (9-month overlap); global company headcount")
    rows += r
    cog = p[p["indicator"] == "headcount_Cognizant"].set_index("panel_year")["value"].astype(float).sort_index()
    g_cog = (np.log(cog).diff() * 100)[cog.index.to_series().diff() == 1]
    X = pd.DataFrame({"us_gdp_growth": usg, "us_gdp_growth_lag1": pd.Series(usg.values, index=usg.index + 1)})
    r, _ = fit(g_cog, X, 2, "E3b Cognizant headcount growth (CY) ~ US GDP growth (lags 0-1)", "dln Cognizant headcount x100",
               "Cognizant ~70%+ India-based workforce (not verified here); CY 2012 value flagged suspect")
    rows += r

    # E4 ---------------------------------------------------------------------------------
    rows.append(dict(model="E4 Gartner IT spending vs Indian IT exports/headcount", dependent="-", term="(not estimated)",
                     n=0, note="Only Gartner forecast vintages for 2026-2027 were collected; no historical actuals "
                               "series exists in the data. Not estimable. Qualitative note: Gartner 2026 +14% vs "
                               "NASSCOM FY26 +6.1% suggests low pass-through."))

    # E5 ---------------------------------------------------------------------------------
    emp = annual(df, "nasscom_employment")
    rev = df[(df["series_id"] == "nasscom_revenue") & (df["annual_label"] != "") & ~df["period"].str.contains("revised")]
    rev = rev.assign(y=rev["annual_label"].str[2:].astype(int)).set_index("y")["value_num"].astype(float)
    lv = pd.concat([np.log(emp[emp.index <= 2024]).rename("ln_emp"), np.log(rev[rev.index <= 2024]).rename("ln_rev")], axis=1).dropna()
    r, res5 = fit(lv["ln_emp"], lv[["ln_rev"]], 1, "E5a NASSCOM log employment ~ log revenue (levels, original basis <= FY24)",
                  "ln NASSCOM employment", f"years {list(lv.index)}; FY12 revenue is a rounded milestone ($100bn); spurious-regression risk with trending levels")
    rows += r
    na = annual(df, "nasscom_net_additions")
    pairs = []
    stated_rev_growth = {2022: 15.5, 2024: 3.8, 2026: 6.1}  # growth rates stated by NASSCOM/press for these years
    for fy in sorted(set(emp.index) | set(na.index)):
        if fy in (2025,):
            continue
        rg = np.nan
        if fy in rev.index and (fy - 1) in rev.index and fy <= 2025:
            rg = (rev[fy] / rev[fy - 1] - 1) * 100
        elif fy in stated_rev_growth:
            rg = stated_rev_growth[fy]
        eg = np.nan
        basis = ""
        if fy in na.index and (fy - 1) in emp.index and not (fy - 1 <= 2024 < fy):
            eg = na[fy] / (emp[fy - 1] * 1e6) * 100
            basis = "net additions / prior-year level" + (" (FY25 restated incl. GCC; revised revenue)" if fy - 1 >= 2025 else "")
        elif fy in na.index and fy == 2026:
            eg = na[fy] / (emp[2025] * 1e6) * 100
            basis = "net additions / FY25 restated level"
        if np.isfinite(rg) and np.isfinite(eg) and rg != 0:
            pairs.append(dict(fiscal_year=fy, revenue_growth_pct=rg, headcount_growth_pct=eg, elasticity=eg / rg, basis=basis))
    el = pd.DataFrame(pairs)
    for _, e in el.iterrows():
        rows.append(dict(model="E5b NASSCOM revenue-headcount elasticity (growth pairs)", dependent="headcount growth / revenue growth",
                         term=f"FY{int(e['fiscal_year'])}", coef=e["elasticity"], n=1,
                         note=f"revenue growth {e['revenue_growth_pct']:.1f}%, headcount growth {e['headcount_growth_pct']:.1f}% ({e['basis']})"))
    write_csv(el, OUTPUTS / "revenue_headcount_elasticity.csv")

    # E6 ---------------------------------------------------------------------------------
    gvc = annual(df, "CB_GLOBAL_VC")
    gvc = gvc[gvc.index >= 2020]  # the 2012 figure is only an upper bound
    r, _ = fit(np.log(fund), pd.DataFrame({"ln_global_vc": np.log(gvc)}), 1, "E6 log Indian funding ~ log global VC",
               "ln INC42 funding", f"years {yrs(fund, gvc)}; global VC rose 2023->2025 while Indian funding stayed flat")
    rows += r

    # E7 ---------------------------------------------------------------------------------
    passed = df[df["series_id"] == "AICTE_ENGG_DD_PASSED"].dropna(subset=["value_num"])
    placed = df[df["series_id"] == "AICTE_ENGG_DD_PLACED"].dropna(subset=["value_num"])
    a = passed.set_index("period")["value_num"]
    b = placed.set_index("period")["value_num"]
    ab = pd.concat([np.log(a).rename("ln_passed"), np.log(b).rename("ln_placed")], axis=1).dropna()
    ab.index = [int(i[:4]) + 1 for i in ab.index]
    r, _ = fit(ab["ln_placed"], ab[["ln_passed"]], 1, "E7 log AICTE placed ~ log AICTE passed (degree+diploma)", "ln placed",
               "2012-13..2017-18; institution self-reported placements; supply and demand not separately identified")
    rows += r

    # E8 ---------------------------------------------------------------------------------
    ind = df[(df["series_id"] == "US_INDEED_SWDEV_IDX") & df["value_num"].notna()].sort_values("period_start").drop_duplicates("period")
    ind = ind.set_index(pd.to_datetime(ind["period_start"]))["value_num"].astype(float)
    ch = df[df["series_id"] == "FRED_DFEDTARU_CHANGE"].copy()
    ch["d"] = pd.to_datetime(ch["period_start"])
    ch = ch.sort_values("d").set_index("d")["value_num"]
    months = pd.date_range("2018-01-01", "2026-12-01", freq="MS")
    fed_m = pd.Series([ch[ch.index <= (m + pd.offsets.MonthEnd(0))].iloc[-1] for m in months], index=months)
    y12 = (np.log(ind) - np.log(ind.shift(12))) * 100
    X = pd.DataFrame({"fed_upper_lag6": fed_m.shift(6), "fed_upper_lag12": fed_m.shift(12)})
    r, _ = fit(y12, X.reindex(y12.index), 12, "E8 US software postings 12m growth ~ Fed upper bound (lags 6, 12 months)",
               "12-month log change in Indeed US software-dev index x100",
               "monthly 2021-02..2026-12; overlapping 12m changes -> strong autocorrelation; post-COVID normalisation and GenAI confound")
    rows += r

    out = pd.DataFrame(rows)
    write_csv(out, OUTPUTS / "econometrics_results.csv")
    india = out[(out["n"] > 1) & (out["n"] < 40)]["n"]
    show = out[out["term"] != "const"][["model", "term", "coef", "se_hac", "p_value", "n", "r2", "note"]]
    md = ["# Exploratory econometrics", "",
          "Generated by `analysis/python/econometrics.py`. Full table: `econometrics_results.csv`.", "",
          "> **Caveats (apply to every row).** " + CAVEAT, "",
          f"> The India models have between {int(india.min())} and {int(india.max())} observations, so the p-values are fragile and are "
          "shown only for completeness.", "",
          md_table(show, floatfmt="{:.3g}"), "",
          f"Simple correlation of ln(Indian funding) with the same-year Fed funds rate (n={len(fund.index.intersection(ffr.index))}): {corr:.2f}.", "",
          "## Revenue-headcount elasticity (NASSCOM)", "", md_table(el, floatfmt="{:.2f}"), "",
          "Elasticities are ratios of two growth rates for single years, not estimates with standard errors. "
          "FY25 is excluded because the headcount base was restated to include GCCs. FY26 uses net additions "
          "over the restated FY25 level and the revised revenue growth.", "",
          "## Reading the results", "",
          "- E1/E6: fewer than ten annual points cannot separate the Fed cycle from the 2021 bubble unwinding, "
          "the AI concentration of global VC or India-specific factors. INSUFFICIENT EVIDENCE for a rate effect.",
          "- E2/E3: whatever association exists is driven by the 2020-2022 swing; the robustness run without "
          "2020-2021 shows how fragile it is. LOW confidence.",
          "- E5: the levels regression is close to an accounting identity on trending series. The year-pair "
          "ratios are more informative: " + ", ".join(f"{r.elasticity:.2f} in FY{int(r.fiscal_year) % 100}" for r in el.itertuples()) + ". MODERATE confidence that the ratio fell; LOW confidence in any precise value.",
          "- E8: the only model with a usable N, but it is a US series and the 2022 hiking cycle coincides with "
          "post-COVID normalisation and the arrival of GenAI coding tools. Correlation, not causation.", ""]
    (OUTPUTS / "econometrics_summary.md").write_text("\n".join(md), encoding="utf-8")
    pd.set_option("display.width", 250)
    print(show.drop(columns="note").round(3).to_string())
    print(el.round(2))


if __name__ == "__main__":
    main()
