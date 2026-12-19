#!/usr/bin/env python3
"""Structural-break analysis (brief §15-16).

For the longest annual series available (WDI ICT and services exports, company
headcounts, derived company net additions, ILO youth unemployment) and the one
long monthly series (US Indeed software-development postings index):

* Chow tests at pre-specified candidate dates (2020, 2022, 2023; for the monthly
  series 2022-03 = first Fed hike and 2022-12 = first month after ChatGPT);
* Bai-Perron-style least-squares segmentation (ruptures Dynp/Binseg with a
  piecewise-linear cost) with the number of breaks chosen by BIC;
* OLS-residual CUSUM (Ploberger-Kramer) and recursive-residual CUSUM;
* before/after comparisons of YoY growth (Welch t-test).

Caveats written into every output: with ~15 annual points the tests have low
power, multiple candidate dates inflate false positives, and a statistical
break says nothing about its cause.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import ruptures as rpt
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.diagnostic import breaks_cusumolsresid, recursive_olsresiduals

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUTPUTS, PROCESSED, load_long, md_table, write_csv

POWER_NOTE = ("Low power: n is small, so failing to reject is weak evidence of no break; with several candidate "
              "dates the family-wise false-positive rate is inflated (Bonferroni threshold shown). A break is a "
              "statistical regime change, not evidence of its cause.")


def annual_series(df, sid, use_log=True):
    s = df[(df["series_id"] == sid) & (df["annual_label"] != "") & df["value_num"].notna() & (df["status"] != "projected")]
    s = s.assign(year=s["annual_label"].str[2:6].astype(int)).drop_duplicates("year").sort_values("year")
    y = s.set_index("year")["value_num"].astype(float)
    return np.log(y) if use_log else y


def derived_net_adds(sid_level):
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    s = p[p["indicator"] == sid_level].dropna(subset=["value"])
    return s.set_index("panel_year")["value"].astype(float).sort_index()


def chow(y: np.ndarray, X: np.ndarray, b: int):
    """Chow F-test for a break before index b (second regime = y[b:])."""
    n, k = X.shape
    if b < k + 1 or n - b < k + 1:
        return np.nan, np.nan, (k, n - 2 * k)
    rss = lambda yy, XX: float(np.sum(sm.OLS(yy, XX).fit().resid ** 2))
    r_p = rss(y, X)
    r_1, r_2 = rss(y[:b], X[:b]), rss(y[b:], X[b:])
    dfd = n - 2 * k
    if dfd <= 0 or (r_1 + r_2) <= 0:
        return np.nan, np.nan, (k, dfd)
    F = ((r_p - r_1 - r_2) / k) / ((r_1 + r_2) / dfd)
    return F, 1 - stats.f.cdf(F, k, dfd), (k, dfd)


def bic_segmentation(y: np.ndarray, X: np.ndarray, max_bkps: int, min_size: int, method="dynp"):
    """Least-squares multiple-break segmentation (Bai-Perron style) with BIC selection."""
    sig = np.column_stack([y, X])
    n, k = X.shape
    algo = (rpt.Dynp(model="linear", min_size=min_size, jump=1) if method == "dynp"
            else rpt.Binseg(model="linear", min_size=min_size, jump=1)).fit(sig)
    best = None
    rows = []
    for m in range(0, max_bkps + 1):
        try:
            bk = [n] if m == 0 else algo.predict(n_bkps=m)
        except Exception:
            break
        segs = np.split(np.arange(n), bk[:-1])
        rss = sum(float(np.sum(sm.OLS(y[s], X[s]).fit().resid ** 2)) for s in segs if len(s) > 0)
        p = k * (m + 1) + m
        bic = n * np.log(max(rss, 1e-12) / n) + p * np.log(n)
        rows.append((m, bk[:-1], bic))
        if best is None or bic < best[2]:
            best = (m, bk[:-1], bic)
    return best, rows


def cusum_tests(y, X, index):
    res = sm.OLS(y, X).fit()
    stat, pval, _ = breaks_cusumolsresid(res.resid, ddof=X.shape[1])
    out = dict(ols_cusum_stat=stat, ols_cusum_p=pval)
    try:
        rr = recursive_olsresiduals(res, skip=X.shape[1] + 1, alpha=0.95)
        cus, ci = rr[5], rr[6]
        # statsmodels returns one more CUSUM point than bound points; align both on the
        # last observations (CUSUM element j refers to observation n - m + j).
        m = min(len(cus), ci.shape[1])
        cus, lo, hi = cus[-m:], ci[0][-m:], ci[1][-m:]
        cross = np.where((cus < lo) | (cus > hi))[0]
        out["rec_cusum_crosses"] = bool(len(cross))
        n = len(y)
        out["rec_cusum_first_cross"] = str(index[n - m + cross[0]]) if len(cross) else ""
    except Exception as e:  # pragma: no cover
        out["rec_cusum_crosses"] = np.nan
        out["rec_cusum_first_cross"] = f"error: {e}"
    return out


def before_after(levels: pd.Series, year: int, window: int = 4, is_log=True, is_flow=False):
    if is_flow:
        g = levels
    else:
        g = levels.diff() * 100 if is_log else levels.diff()  # log-growth in %, or pp change for rates
        # only consecutive years
        idx = levels.index.to_series()
        g = g[idx.diff() == 1]
    pre = g[(g.index < year) & (g.index >= year - window)].dropna()
    post = g[(g.index >= year) & (g.index < year + window)].dropna()
    if len(pre) >= 2 and len(post) >= 2:
        t, p = stats.ttest_ind(pre, post, equal_var=False)
    else:
        t, p = np.nan, np.nan
    return dict(pre_mean=pre.mean(), post_mean=post.mean(), pre_n=len(pre), post_n=len(post), welch_t=t, welch_p=p,
                pre_window=f"{pre.index.min() if len(pre) else ''}-{pre.index.max() if len(pre) else ''}",
                post_window=f"{post.index.min() if len(post) else ''}-{post.index.max() if len(post) else ''}")


ANNUAL = [
    ("ict_services_exports_usd_wb", "India ICT services exports (WDI, log USD)", "log_level"),
    ("services_exports_usd_wb", "India services exports (WDI, log USD)", "log_level"),
    ("headcount_infosys", "Infosys headcount (log)", "log_level"),
    ("headcount_cognizant", "Cognizant headcount (CY, log)", "log_level"),
    ("headcount_wipro", "Wipro headcount (log; rounded pre-FY25)", "log_level"),
    ("GOI_AISHE_UG_COMPENG_ENROL", "Computer engineering enrolment (AISHE, log; year the session starts)", "log_level"),
    ("GOI_AISHE_UG_COMPENG_OUTTURN", "Computer engineering graduates (AISHE, log; year the session starts)", "log_level"),
    ("BAIN_IN_VC_USD", "India venture funding (Bain, log USD)", "log_level"),
    ("BAIN_IN_VC_DEALS", "India venture deals (Bain, log count)", "log_level"),
    ("youth_ur_15_24_ilo_model", "India youth unemployment 15-24 (ILO modelled, %)", "level"),
    ("net_additions_Infosys", "Infosys net additions (derived, persons)", "flow"),
    ("net_additions_Cognizant", "Cognizant net additions (derived, persons)", "flow"),
]
CANDIDATES = [2020, 2022, 2023]


def run_annual(df):
    rows = []
    for sid, label, kind in ANNUAL:
        if kind == "flow":
            y = derived_net_adds(sid)
        else:
            y = annual_series(df, sid, use_log=(kind == "log_level"))
        yrs = y.index.to_numpy()
        contiguous = len(yrs) == yrs[-1] - yrs[0] + 1
        n = len(y)
        t = (yrs - yrs[0]).astype(float)
        X = sm.add_constant(t) if kind != "flow" else np.ones((n, 1))
        model = "trend (const + t)" if kind != "flow" else "mean (const)"
        base = dict(series_id=sid, label=label, frequency="annual", n=n, span=f"{yrs[0]}-{yrs[-1]}",
                    contiguous=contiguous, model=model)
        for c in CANDIDATES:
            b = int(np.searchsorted(yrs, c))
            F, p, (k, dfd) = chow(y.values, X, b)
            rows.append(dict(base, test="Chow", candidate_break=str(c), statistic=F, p_value=p, df=f"({k},{dfd})",
                             bonferroni_alpha=0.05 / len(CANDIDATES),
                             reject_5pct=bool(p < 0.05) if p == p else np.nan,
                             reject_bonferroni=bool(p < 0.05 / len(CANDIDATES)) if p == p else np.nan,
                             note="second regime starts in candidate year"))
            ba = before_after(y, c, is_log=(kind == "log_level"), is_flow=(kind == "flow"))
            rows.append(dict(base, test="Before/after (Welch t on YoY growth; levels for flows)", candidate_break=str(c),
                             statistic=ba["welch_t"], p_value=ba["welch_p"], pre_mean=ba["pre_mean"], post_mean=ba["post_mean"],
                             pre_n=ba["pre_n"], post_n=ba["post_n"], note=f"pre {ba['pre_window']}, post {ba['post_window']}; "
                             + ("growth in % (log-diff x100)" if kind == "log_level" else "pp change" if kind == "level" else "persons")))
        if kind != "flow":
            # Robustness: mean shift in YoY growth (less sensitive to trend curvature than the level-trend Chow)
            g = y.diff()
            g = g[y.index.to_series().diff() == 1].dropna()
            g = g * (100 if kind == "log_level" else 1)
            gy = g.index.to_numpy()
            Xg = np.ones((len(g), 1))
            for c in CANDIDATES:
                b = int(np.searchsorted(gy, c))
                F, p, (k, dfd) = chow(g.values, Xg, b)
                rows.append(dict(base, n=len(g), model="mean of YoY growth", test="Chow (growth mean shift)",
                                 candidate_break=str(c), statistic=F, p_value=p, df=f"({k},{dfd})",
                                 bonferroni_alpha=0.05 / len(CANDIDATES),
                                 reject_5pct=bool(p < 0.05) if p == p else np.nan,
                                 reject_bonferroni=bool(p < 0.05 / len(CANDIDATES)) if p == p else np.nan,
                                 note="robustness check on growth rates"))
        best, path = bic_segmentation(y.values, X, max_bkps=2, min_size=max(3, X.shape[1] + 1))
        detected = ", ".join(str(int(yrs[i])) for i in best[1]) if best[1] else "none"
        rows.append(dict(base, test="Bai-Perron-style LS segmentation (ruptures Dynp, BIC)", candidate_break="",
                         detected_break=detected, statistic=best[2], p_value=np.nan,
                         note="BIC by number of breaks: " + "; ".join(f"m={m}: {bic:.1f}" for m, _, bic in path)
                         + "; min segment 3"))
        cu = cusum_tests(y.values, X, yrs)
        rows.append(dict(base, test="OLS-residual CUSUM (Ploberger-Kramer)", candidate_break="", statistic=cu["ols_cusum_stat"],
                         p_value=cu["ols_cusum_p"], reject_5pct=bool(cu["ols_cusum_p"] < 0.05), note="tests parameter stability over the whole sample"))
        rows.append(dict(base, test="Recursive-residual CUSUM (95% bounds)", candidate_break="",
                         detected_break=cu["rec_cusum_first_cross"] or "no crossing",
                         statistic=np.nan, p_value=np.nan, reject_5pct=cu["rec_cusum_crosses"],
                         note="first period where CUSUM leaves the 95% band"))
    return rows


def run_monthly(df):
    s = df[(df["series_id"] == "US_INDEED_SWDEV_IDX") & df["value_num"].notna()].sort_values("period_start")
    s = s.drop_duplicates("period")
    y = np.log(s["value_num"].to_numpy())
    idx = s["period"].to_numpy()
    n = len(y)
    t = np.arange(n, dtype=float)
    X = sm.add_constant(t)
    base = dict(series_id="US_INDEED_SWDEV_IDX", label="US Indeed software-development postings index (log, monthly)",
                frequency="monthly", n=n, span=f"{idx[0]}-{idx[-1]}", contiguous=True, model="trend (const + t)")
    rows = []
    cands = {"2022-03": "first Fed hike of 2022 cycle", "2022-12": "first full month after ChatGPT release (30 Nov 2022)",
             "2020-04": "COVID shock"}
    for c, why in cands.items():
        b = int(np.where(idx == c)[0][0]) if c in idx else None
        if b is None:
            continue
        F, p, (k, dfd) = chow(y, X, b)
        rows.append(dict(base, test="Chow", candidate_break=c, statistic=F, p_value=p, df=f"({k},{dfd})",
                         bonferroni_alpha=0.05 / len(cands), reject_5pct=bool(p < 0.05),
                         reject_bonferroni=bool(p < 0.05 / len(cands)),
                         note=why + "; residuals autocorrelated, so the F-test over-rejects"))
    best, path = bic_segmentation(y, X, max_bkps=5, min_size=6, method="binseg")
    rows.append(dict(base, test="Bai-Perron-style LS segmentation (ruptures Binseg, BIC)", candidate_break="",
                     detected_break=", ".join(idx[i] for i in best[1]) if best[1] else "none", statistic=best[2],
                     note="BIC by number of breaks: " + "; ".join(f"m={m}: {bic:.1f}" for m, _, bic in path) + "; min segment 6 months"))
    pelt = rpt.Pelt(model="l2", min_size=6).fit(np.diff(y).reshape(-1, 1))
    pen = 2 * np.log(n) * np.var(np.diff(y))
    bk = pelt.predict(pen=pen)[:-1]
    rows.append(dict(base, test="PELT on monthly log-changes (mean shifts in growth, BIC-type penalty)", candidate_break="",
                     detected_break=", ".join(idx[i + 1] for i in bk) if bk else "none", note=f"penalty={pen:.4f}"))
    cu = cusum_tests(y, X, idx)
    rows.append(dict(base, test="OLS-residual CUSUM (Ploberger-Kramer)", candidate_break="", statistic=cu["ols_cusum_stat"],
                     p_value=cu["ols_cusum_p"], reject_5pct=bool(cu["ols_cusum_p"] < 0.05), note="whole-sample stability"))
    rows.append(dict(base, test="Recursive-residual CUSUM (95% bounds)", candidate_break="",
                     detected_break=cu["rec_cusum_first_cross"] or "no crossing", reject_5pct=cu["rec_cusum_crosses"],
                     note="first month where CUSUM leaves the 95% band"))
    # Segment summary for the chart
    segs = np.split(np.arange(n), best[1]) if best[1] else [np.arange(n)]
    seg_rows = []
    for sgi in segs:
        fit = sm.OLS(y[sgi], X[sgi]).fit()
        seg_rows.append(dict(start=idx[sgi[0]], end=idx[sgi[-1]], n=len(sgi), monthly_trend_pct=fit.params[1] * 100,
                             mean_index=float(np.exp(y[sgi]).mean())))
    return rows, pd.DataFrame(seg_rows)


def run_short_before_after(df):
    """Series too short for formal tests: report levels before/after only."""
    rows = []
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    na = p[p["indicator"] == "nasscom_net_additions"].set_index("panel_year")["value"]
    pre, post = na[na.index <= 2022], na[na.index >= 2023]
    rows.append(dict(series_id="nasscom_net_additions", label="NASSCOM net additions (persons; FY25 grade D)", frequency="annual",
                     n=len(na), span=f"FY{na.index.min()}-FY{na.index.max()} (gaps)", contiguous=False, model="none",
                     test="Before/after levels only (too few, gappy points for formal tests)", candidate_break="FY2023",
                     pre_mean=pre.mean(), post_mean=post.mean(), pre_n=len(pre), post_n=len(post),
                     note=f"pre FY{','.join(map(str, pre.index))}; post FY{','.join(map(str, post.index))}"))
    # Full calendar years only: the series also holds quarters and year-to-date figures.
    f = df[(df["series_id"] == "INC42_IN_FUNDING") & df["annual_label"].str.startswith("CY")
           & df["value_num"].notna() & (df["status"] != "projected")]
    f = (f.assign(y=f["annual_label"].str[2:6].astype(int)).drop_duplicates("y").set_index("y")["value_num"]
         .astype(float).sort_index())
    pre, post = f[f.index <= 2021], f[f.index >= 2023]
    contiguous = len(f) == f.index.max() - f.index.min() + 1
    rows.append(dict(series_id="INC42_IN_FUNDING", label="Indian startup funding (Inc42, USD bn)", frequency="annual", n=len(f),
                     span=f"{f.index.min()}-{f.index.max()}" + ("" if contiguous else " (gaps)"), contiguous=contiguous,
                     model="none", test=f"Before/after levels only (n={len(f)})", candidate_break="2022 (Fed tightening)",
                     pre_mean=pre.mean(), post_mean=post.mean(), pre_n=len(pre), post_n=len(post),
                     note=f"2022 is the transition year; pre {','.join(map(str, pre.index))}; post {','.join(map(str, post.index))}"))
    return rows


def main():
    df = load_long()
    rows = run_annual(df)
    mrows, segs = run_monthly(df)
    rows += mrows + run_short_before_after(df)
    out = pd.DataFrame(rows)
    out["caveat"] = POWER_NOTE
    cols = ["series_id", "label", "frequency", "n", "span", "contiguous", "model", "test", "candidate_break",
            "detected_break", "statistic", "p_value", "df", "bonferroni_alpha", "reject_5pct", "reject_bonferroni",
            "pre_mean", "post_mean", "pre_n", "post_n", "note", "caveat"]
    out = out[[c for c in cols if c in out.columns]]
    write_csv(out, OUTPUTS / "structural_breaks.csv")
    write_csv(segs, OUTPUTS / "structural_breaks_indeed_segments.csv")

    chow_tab = out[(out["test"] == "Chow") & (out["frequency"] == "annual")].pivot_table(index="label", columns="candidate_break", values="p_value")
    chow_g = out[out["test"] == "Chow (growth mean shift)"].pivot_table(index="label", columns="candidate_break", values="p_value")
    chow_m = out[(out["test"] == "Chow") & (out["frequency"] == "monthly")][["candidate_break", "statistic", "p_value", "note"]]
    seg_tab = out[out["test"].str.startswith("Bai-Perron")][["label", "n", "detected_break"]]
    cus_tab = out[out["test"].str.contains("CUSUM")][["label", "test", "statistic", "p_value", "detected_break"]]
    ba = out[out["test"].str.startswith("Before/after (Welch")][["label", "candidate_break", "pre_mean", "post_mean", "pre_n", "post_n", "p_value"]]
    md = ["# Structural-break analysis", "",
          "Generated by `analysis/python/structural_breaks.py`; full results in `structural_breaks.csv`.", "",
          "**Read this first.** " + POWER_NOTE + " Annual series here have 15-17 observations; Chow tests with a "
          "two-parameter trend leave as few as 3 points in the post-2023 regime. The monthly Indeed series (US, not "
          "India) has autocorrelated residuals, so its F-tests over-reject; the segmentation and CUSUM results are "
          "more informative there.", "",
          "## Chow tests at pre-specified dates (p-values)", "",
          md_table(chow_tab.reset_index(), floatfmt="{:.3f}"), "",
          "Bonferroni threshold for three candidate dates: p < 0.0167. For trending log levels a linear-trend "
          "Chow test rejects at almost any date when the path is curved (e.g. ICT exports accelerate after 2020) "
          "or residuals are autocorrelated, so rejection at all three dates does NOT identify a unique break year. "
          "The growth-rate version below is the more conservative check.", "",
          "### Robustness: Chow test for a shift in mean YoY growth (p-values)", "",
          md_table(chow_g.reset_index(), floatfmt="{:.3f}"), "",
          "Monthly Indeed index (US):", "", md_table(chow_m, floatfmt="{:.3g}"), "",
          "## Data-chosen breaks (least-squares segmentation, BIC)", "", md_table(seg_tab), "",
          "## CUSUM", "", md_table(cus_tab, floatfmt="{:.3f}"), "",
          "## Before/after comparisons (mean YoY growth, % or pp; levels for net additions)", "",
          md_table(ba, floatfmt="{:.2f}"), "",
          "## Indeed US software-development postings: BIC-selected regimes", "", md_table(segs, floatfmt="{:.2f}"), "",
          "## Short series (levels only)", "",
          md_table(out[out["test"].str.contains("levels only")][["label", "candidate_break", "pre_mean", "post_mean", "pre_n", "post_n", "note"]]), "",
          "## Interpretation", "",
          "- See `evaluations/model_quality/model_evaluation_report.md` for the verdicts on each candidate period. "
          "The results summarised there are statistical regime descriptions; attributing them to GenAI, Fed "
          "tightening or post-COVID over-hiring needs evidence beyond these tests (see the event-impact matrix).", ""]
    (OUTPUTS / "structural_breaks_summary.md").write_text("\n".join(md), encoding="utf-8")
    pd.set_option("display.width", 250)
    print(chow_tab.round(3)); print(chow_g.round(3))
    print(seg_tab.to_string())
    print(cus_tab.round(3).to_string())
    print(ba.round(2).to_string())
    print(segs)


if __name__ == "__main__":
    main()
