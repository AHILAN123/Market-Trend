#!/usr/bin/env python3
"""2027 market prediction (brief §43-44).

Part A: statistical models with rolling-origin backtests.
  Series with enough history (WDI ICT and services exports, Infosys/Wipro/Cognizant
  headcount) are forecast with naive, drift, linear trend (log), damped-trend ETS
  (log) and ARIMA(1,1,0)+drift (log). Each model is backtested from every origin
  with at least 6 training points, at horizons 1 and 2, and scored with MAE,
  RMSE, MAPE, bias and 80%-interval coverage. Tiny series (NASSCOM net additions
  FY21-26, Inc42 funding) get only naive/mean/drift backtests, flagged as tiny.
  Outputs: data/forecasts/forecast_backtesting.csv (+ _detail), statistical_forecasts.csv

Part B: scenario forecasts for indicators the data cannot forecast statistically.
  Transparent scenario arithmetic with Monte Carlo draws from triangular
  distributions. Their bounds come from cited 2026 evidence (IMF Oct 2026, RBI
  Dec 2026, Fed Dec 2026 SEP, NASSCOM FY26, Naukri 2026, company FY27 plans).
  Output: data/forecasts/scenarios_2027.csv with P10/P50/P90 (80% interval) and
  P5/P95 per scenario. Every row has status = projected.

The scenarios are this project's construction, not any cited body's forecast,
and carry no probability weights.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.exponential_smoothing.ets import ETSModel

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FORECASTS, OUTPUTS, PROCESSED, load_long, md_table, write_csv
from firm_fresher import FY28_GROWTH, INDICATOR, bottom_up  # noqa: E402
from supply_forecast import supply_forecast  # noqa: E402

warnings.filterwarnings("ignore")
RNG = np.random.default_rng(20261218)
NDRAW = 20000
Z80 = stats.norm.ppf(0.9)


# ----------------------------------------------------------------------------
# Part A: statistical models
# ----------------------------------------------------------------------------
def m_naive(y, h, log=True):
    z = np.log(y) if log else y
    d = np.diff(z)
    sig = np.std(d, ddof=1) if len(d) > 1 else np.nan
    return np.repeat(z[-1], h), sig * np.sqrt(np.arange(1, h + 1))


def m_drift(y, h, log=True):
    z = np.log(y) if log else y
    d = np.diff(z)
    sig = np.std(d, ddof=1) if len(d) > 1 else np.nan
    hh = np.arange(1, h + 1)
    return z[-1] + d.mean() * hh, sig * np.sqrt(hh * (1 + hh / len(z)))


def m_mean(y, h, log=False):
    z = np.log(y) if log else y
    sig = np.std(z, ddof=1)
    return np.repeat(z.mean(), h), np.repeat(sig * np.sqrt(1 + 1 / len(z)), h)


def m_trend(y, h, log=True):
    z = np.log(y) if log else y
    t = np.arange(len(z), dtype=float)
    res = sm.OLS(z, sm.add_constant(t)).fit()
    tf = np.arange(len(z), len(z) + h, dtype=float)
    pr = res.get_prediction(sm.add_constant(tf, has_constant="add"))
    return pr.predicted_mean, np.sqrt(pr.var_pred_mean + res.scale)


def m_ets(y, h, log=True):
    z = np.log(y) if log else y
    res = ETSModel(pd.Series(z), error="add", trend="add", damped_trend=True).fit(disp=False)
    sf = res.get_prediction(start=len(z), end=len(z) + h - 1).summary_frame(alpha=0.2)
    pt = sf["mean"].to_numpy()
    return pt, (sf["pi_upper"].to_numpy() - pt) / Z80


def m_arima(y, h, log=True):
    z = np.log(y) if log else y
    fc = ARIMA(z, order=(1, 1, 0), trend="t").fit().get_forecast(h)
    return fc.predicted_mean, np.sqrt(fc.var_pred_mean)


MODELS = {"naive": (m_naive, 2), "drift": (m_drift, 3), "linear_trend_log": (m_trend, 4),
          "ets_damped_log": (m_ets, 8), "arima110_drift_log": (m_arima, 10)}
TINY_MODELS = {"naive": (m_naive, 2), "mean": (m_mean, 2), "drift": (m_drift, 3)}

SERIES = [
    dict(key="ict_exports_wdi", sid="ict_services_exports_usd_wb", source="long", label="India ICT services exports (WDI, CY)",
         scale=1e9, unit="USD bn", log=True, prefix="CY", models=MODELS, tiny=False),
    dict(key="services_exports_wdi", sid="services_exports_usd_wb", source="long", label="India services exports (WDI, CY)",
         scale=1e9, unit="USD bn", log=True, prefix="CY", models=MODELS, tiny=False),
    dict(key="infosys_headcount", sid="headcount_Infosys", source="panel", label="Infosys headcount (FY)", scale=1,
         unit="persons", log=True, prefix="FY", models=MODELS, tiny=False),
    dict(key="wipro_headcount", sid="headcount_Wipro", source="panel", label="Wipro headcount (FY; rounded pre-FY25)", scale=1,
         unit="persons", log=True, prefix="FY", models=MODELS, tiny=False),
    dict(key="cognizant_headcount", sid="headcount_Cognizant", source="panel", label="Cognizant headcount (CY)", scale=1,
         unit="persons", log=True, prefix="CY", models=MODELS, tiny=False),
    dict(key="nasscom_net_additions", sid="nasscom_net_additions", source="panel",
         label="NASSCOM net additions FY21-FY26 (TINY; FY25 grade D)", scale=1, unit="persons", log=False, prefix="FY",
         models=TINY_MODELS, tiny=True, min_year=2021),
    dict(key="startup_funding_inc42", sid="INC42_IN_FUNDING", source="long", label="Indian startup funding, Inc42 (TINY)",
         scale=1, unit="USD bn", log=True, prefix="CY", models={"naive": (m_naive, 2), "drift": (m_drift, 3)}, tiny=True),
]


def get_series(df, spec):
    if spec["source"] == "panel":
        p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
        s = p[p["indicator"] == spec["sid"]].dropna(subset=["value"]).set_index("panel_year")["value"].astype(float).sort_index()
    else:
        s = df[(df["series_id"] == spec["sid"]) & (df["annual_label"] != "") & df["value_num"].notna() & (df["status"] != "projected")]
        s = s.assign(year=s["annual_label"].str[2:6].astype(int)).drop_duplicates("year").set_index("year")["value_num"].astype(float).sort_index()
    if spec.get("min_year"):
        s = s[s.index >= spec["min_year"]]
    s.index = s.index.astype(int)
    # The models step one position at a time, so a missing year would be read as no time passing: keep the last unbroken run.
    gap = np.flatnonzero(np.diff(s.index) != 1)
    return s.iloc[gap[-1] + 1:] if len(gap) else s


def _interval(spec, pt, se, i):
    if spec["log"]:
        return np.exp(pt[i]), np.exp(pt[i] - Z80 * se[i]), np.exp(pt[i] + Z80 * se[i])
    return pt[i], pt[i] - Z80 * se[i], pt[i] + Z80 * se[i]


def backtest(spec, y, min_train, horizons=(1, 2)):
    det = []
    years, vals = y.index.to_numpy(), y.to_numpy()
    for name, (fn, need) in spec["models"].items():
        for o in range(max(min_train, need), len(vals)):
            hmax = min(max(horizons), len(vals) - o)
            try:
                pt, se = fn(vals[:o], hmax, log=spec["log"])
            except Exception:
                continue
            for h in range(1, hmax + 1):
                f, lo, hi = _interval(spec, pt, se, h - 1)
                a = vals[o + h - 1]
                det.append(dict(series=spec["key"], label=spec["label"], model=name, origin=f"{spec['prefix']}{years[o - 1]}",
                                target=f"{spec['prefix']}{years[o + h - 1]}", horizon=h, n_train=o, forecast=f, actual=a,
                                lo80=lo, hi80=hi, error=f - a, abs_error=abs(f - a),
                                ape=abs(f - a) / abs(a) * 100 if a != 0 else np.nan,
                                covered=bool(lo <= a <= hi) if np.isfinite(lo) and np.isfinite(hi) else np.nan))
    return pd.DataFrame(det)


def summarise_bt(det, spec):
    rows = []
    for (m, h), g in det.groupby(["model", "horizon"]):
        rows.append(dict(series=spec["key"], label=spec["label"], unit=spec["unit"], model=m, horizon=h, n_forecasts=len(g),
                         origins=f"{g['origin'].iloc[0]}..{g['origin'].iloc[-1]}",
                         MAE=g["abs_error"].mean() / spec["scale"], RMSE=np.sqrt((g["error"] ** 2).mean()) / spec["scale"],
                         MAPE_pct=np.nan if spec["key"] == "nasscom_net_additions" else g["ape"].mean(),
                         bias=g["error"].mean() / spec["scale"], coverage_80=g["covered"].astype(float).mean(),
                         tiny_sample=spec["tiny"]))
    s = pd.DataFrame(rows)
    # Models that need more history start later. Compare them only on the forecasts that every model made.
    for h, d in det.groupby("horizon"):
        shared = set.intersection(*(set(g["origin"]) for _, g in d.groupby("model")))
        m = d[d["origin"].isin(shared)].groupby("model")["abs_error"].mean() / spec["scale"]
        at = s["horizon"] == h
        s.loc[at, "n_shared"] = len(shared)
        s.loc[at, "MAE_shared"] = s.loc[at, "model"].map(m)
        s.loc[at, "MAE_skill_vs_naive"] = 1 - s.loc[at, "MAE_shared"] / m["naive"]
    return s


def final_forecasts(spec, y, h=2):
    rows, vals, last = [], y.to_numpy(), int(y.index[-1])
    for name, (fn, need) in spec["models"].items():
        if len(vals) < need:
            continue
        try:
            pt, se = fn(vals, h, log=spec["log"])
        except Exception:
            continue
        for i in range(h):
            c, lo, hi = _interval(spec, pt, se, i)
            rows.append(dict(series=spec["key"], label=spec["label"], model=name, period=f"{spec['prefix']}{last + i + 1}",
                             central=c / spec["scale"], lo80=lo / spec["scale"], hi80=hi / spec["scale"], unit=spec["unit"],
                             last_observed_period=f"{spec['prefix']}{last}", last_observed=vals[-1] / spec["scale"],
                             status="projected"))
    return rows


def run_statistical(df):
    det_all, sum_all, fc_all = [], [], []
    for spec in SERIES:
        y = get_series(df, spec)
        if len(y) < 4:
            continue
        det = backtest(spec, y, 3 if spec["tiny"] else 6)
        if det.empty:
            continue
        det_all.append(det)
        sum_all.append(summarise_bt(det, spec))
        fc_all += final_forecasts(spec, y)
    det, summ, fc = pd.concat(det_all, ignore_index=True), pd.concat(sum_all, ignore_index=True), pd.DataFrame(fc_all)
    best = summ[summ["horizon"] == 1].sort_values("MAE_shared").groupby("series").head(1)[["series", "model"]]
    summ = summ.merge(best.rename(columns={"model": "best_model"}), on="series", how="left")
    summ["best_h1_by_MAE"] = summ["model"] == summ["best_model"]
    summ = summ.drop(columns="best_model")
    fc = fc.merge(best.rename(columns={"model": "best_model"}), on="series", how="left")
    fc["is_backtest_best_h1"] = fc["model"] == fc["best_model"]
    write_csv(det, FORECASTS / "forecast_backtesting_detail.csv")
    write_csv(summ, FORECASTS / "forecast_backtesting.csv")
    write_csv(fc, FORECASTS / "statistical_forecasts.csv")
    return det, summ, fc


# ----------------------------------------------------------------------------
# Part B: scenario arithmetic
# ----------------------------------------------------------------------------
def tri(lo, mode, hi, n=NDRAW):
    lo, mode, hi = float(lo), float(mode), float(hi)
    if hi == lo:
        return np.full(n, lo)
    return stats.triang.rvs((mode - lo) / (hi - lo), loc=lo, scale=hi - lo, size=n, random_state=RNG)


def q(x):
    return dict(p5=np.percentile(x, 5), p10=np.percentile(x, 10), p50=np.percentile(x, 50),
                p90=np.percentile(x, 90), p95=np.percentile(x, 95), mean=float(np.mean(x)))


SCEN = ["conservative", "base", "optimistic"]


def scenario_rows(df):
    rows = []

    def add(indicator, period, scen, draws, unit, method, assumptions, sources, confidence, baseline_note=""):
        rows.append(dict(indicator=indicator, period=period, scenario=scen, unit=unit, status="projected", **q(draws),
                         interval="P10-P90 = 80% interval of Monte Carlo over the stated assumption ranges (not a probability of the scenario)",
                         method=method, assumptions=assumptions, sources=sources, confidence=confidence,
                         baseline_comparison=baseline_note))

    def v(sid, per):
        return float(df[(df["series_id"] == sid) & (df["period"] == per)]["value_num"].iloc[0])

    # 1. NASSCOM IT-BPM net additions ------------------------------------------------------
    H26 = v("nasscom_employment", "FY2026") * 1e6
    na26 = v("nasscom_net_additions", "FY2026")
    rev27 = {"conservative": (1, 2, 3.5), "base": (3, 4.5, 6), "optimistic": (5, 6.5, 8)}
    rev28 = {"conservative": (0, 2, 4), "base": (3.5, 5, 6.5), "optimistic": (6, 7.5, 9)}
    el27 = {"conservative": (0.15, 0.25, 0.35), "base": (0.25, 0.35, 0.45), "optimistic": (0.35, 0.45, 0.6)}
    el28 = {"conservative": (0.10, 0.20, 0.30), "base": (0.20, 0.30, 0.40), "optimistic": (0.30, 0.40, 0.55)}
    src = ("NASSCOM SR2026 (FY26 5.95M, +135k, revenue +6.1%); NASSCOM FY27 ~6% (C); UnearthInsight FY27 2-4% (C); "
           "Infosys FY27 guidance 1-2% CC (B); Accenture FY27 3-6% (C); elasticities FY22-FY26 from econometrics E5b")
    for s in SCEN:
        n27 = H26 * tri(*rev27[s]) / 100 * tri(*el27[s])
        add("NASSCOM IT-BPM net headcount additions", "FY2027", s, n27, "persons",
            "net additions = FY26 headcount x revenue growth x elasticity (Monte Carlo)",
            f"USD revenue growth {rev27[s][0]}-{rev27[s][2]}% (mode {rev27[s][1]}%); headcount/revenue elasticity "
            f"{el27[s][0]}-{el27[s][2]} (mode {el27[s][1]}); FY26 base 5.95M on the GCC-restated basis",
            src, "LOW", f"Naive (FY26 repeated) = {na26:,.0f}; observed FY22-FY26 elasticities 0.31-0.73")
        n28 = (H26 + n27) * tri(*rev28[s]) / 100 * tri(*el28[s])
        add("NASSCOM IT-BPM net headcount additions", "FY2028", s, n28, "persons", "as FY2027, compounding the FY27 draw",
            f"revenue growth {rev28[s][0]}-{rev28[s][2]}%; elasticity {el28[s][0]}-{el28[s][2]} (continued decoupling assumed)",
            src + "; there is no published FY28 outlook, so these ranges are wider judgement", "LOW")

    # 2. Top-5 IT net additions ------------------------------------------------------------
    h1 = v("TOP5_NETADD_Q1", "Q1 FY27") + v("TOP5_NETADD_Q2", "Q2 FY27")
    h2 = {"conservative": (-30000, -15000, 0), "base": (-12000, 0, 12000), "optimistic": (5000, 15000, 30000)}
    f28 = {"conservative": (-40000, -15000, 5000), "base": (-10000, 10000, 30000), "optimistic": (15000, 35000, 60000)}
    ind = "Top-5 Indian IT (TCS, Infosys, HCLTech, Wipro, TechM) net additions"
    for s in SCEN:
        add(ind, "FY2027", s, h1 + tri(*h2[s]), "persons", "observed H1 FY27 plus scenario H2 FY27",
            f"H1 FY27 observed {h1:,.0f} (Q1 +5,480, Q2 +13,918; C-grade relay of filings). H2 range {h2[s][0]:,}..{h2[s][2]:,} "
            f"(mode {h2[s][1]:,}): by H1, TCS had onboarded ~24k of its ~25k FY27 offers; Infosys had ~10k of its 20k target left "
            "and HCLTech ~3-4k of 10-11k; Wipro cut 6.7k in Q2; Infosys mega-deal revenue starts in Q4 FY27",
            "Lapaas Voice/Moneycontrol (C); Business Today (B); company FY27 plans", "MODERATE",
            "FY26 derived net change for four firms ~ -5,900; FY24 ~ -62,000; FY25 ~ +14,000")
        add(ind, "FY2028", s, tri(*f28[s]), "persons", "judgemental range (no FY28 plans published)",
            f"{f28[s][0]:,}..{f28[s][2]:,} (mode {f28[s][1]:,}); conservative = AI-capex retrenchment and FY24-style cuts; "
            "optimistic = AI-services monetisation and deal ramp-ups",
            "Company history FY24-FY26 (B/C); scenario narratives in current_2026_outlook Q7", "LOW")

    # 3. Fresher hiring, two definitions kept apart -----------------------------------
    g27 = {"conservative": (-30, -20, -10), "base": (-15, -5, 5), "optimistic": (0, 8, 20)}
    g28 = {"conservative": (-25, -10, 0), "base": (-10, 0, 10), "optimistic": (0, 10, 25)}
    joined = sum(v(sid, "FY2026") for sid in ("tcs_freshers_hired_fy", "infy_freshers_hired_fy", "hcl_freshers_hired_fy"))
    planned = (v("tcs_campus_offers", "FY2027 (offers as of Apr-2026)") + v("infy_fresher_plan", "FY2027")
               + (v("hcl_fresher_plan_low", "FY2027") + v("hcl_fresher_plan_high", "FY2027")) / 2)
    for label, a26, conf in [("Xpheno definition (India IT sector, all degrees; FY26 ~120k)", 120000, "LOW"),
                             ("HAN Digital definition (IT-BPM; FY26 est. 175k, D-grade)", 175000, "INSUFFICIENT EVIDENCE")]:
        for s in SCEN:
            x27 = a26 * (1 + tri(*g27[s]) / 100)
            x28 = x27 * (1 + tri(*g28[s]) / 100)
            ass = (f"FY27 growth {g27[s][0]}..{g27[s][2]}% (mode {g27[s][1]}%): TCS, Infosys and HCLTech go from {joined:,.0f} joiners "
                   f"(FY26) to {planned:,.0f} offers and targets (FY27, {(planned / joined - 1) * 100:.0f}%). That understates TCS, which had already taken in 24,000 "
                   f"by September, and is partly offset by GCC and non-IT channels; Naukri 2026: IT flat, freshers "
                   f"(all sectors) +8%; Oct-Nov 2026 flat. FY28 growth {g28[s][0]}..{g28[s][2]}%.")
            src = "fresher_hiring_estimates.csv; Naukri JobSpeak 2026 (B); company FY27 plans (B/C); Xpheno via Business Today (C; FY25 read on the page, FY26 'same as last year' seen only in a search result)"
            name = f"IT-sector fresher hiring - {label}"
            add(name, "FY2027", s, x27, "freshers", "anchor x (1 + growth) (Monte Carlo)", ass, src, conf,
                "Quess 115-135k (FY27) is UNVERIFIED and not used as an input")
            add(name, "FY2028", s, x28, "freshers", "FY27 draw x (1 + FY28 growth)", ass, src, conf)
            add(name, "CY2027", s, 0.25 * x27 + 0.75 * x28, "freshers",
                "0.25 x FY27 + 0.75 x FY28 (even-flow calendar apportionment; real joining is seasonal, heavy in Jun-Dec)", ass, src, conf)

    # 3b. Firm by firm ---------------------------------------------------------------------
    firms, tot, plans = bottom_up(df, NDRAW)
    fy26 = firms.drop_duplicates("firm")["fy26_joined"].sum()
    done = firms.drop_duplicates("firm")["fy27_joined_so_far"].sum()
    normal = plans[plans["joined_as_pct_of_plan"] < 200]["joined_as_pct_of_plan"]
    for (per, s), x in tot.items():
        add(INDICATOR, per, s, x, "freshers",
            {"FY2027": "joined so far + range for the rest of the year, firm by firm", "FY2028": "FY27 draw x (1 + growth)",
             "CY2027": "0.25 x FY27 + 0.75 x FY28"}[per],
            f"{done:,.0f} had joined by Sep 2026 (Tech Mahindra not disclosed; LTM to June only). Firm ranges are in firm_fresher_forecast.csv. "
            f"No firm has given an FY28 number; FY28 growth {FY28_GROWTH[s][0]}..{FY28_GROWTH[s][2]}%.",
            "Company filings and calls (A/B); press (B/C); firms_it_services.md", "MODERATE" if per == "FY2027" else "LOW",
            f"FY26 actual for the same six firms: {fy26:,.0f}. Outside the FY22 boom, joiners were {normal.min()}-{normal.max()}% of plan")

    # 4. GCC headcount -----------------------------------------------------------------
    gcc26 = v("gcc_employees", "FY2026")
    gg = {"conservative": (4, 6, 8), "base": (7, 9, 11), "optimistic": (10, 12, 14)}
    for s in SCEN:
        x27 = gcc26 * (1 + tri(*gg[s]) / 100)
        x28 = x27 * (1 + tri(*gg[s]) / 100)
        ass = (f"annual growth {gg[s][0]}-{gg[s][2]}% (mode {gg[s][1]}%). FY24-FY26 CAGR 11.4% (1.9M -> 2.36M); 2030 targets of 3.0-3.5M "
               "imply 6.2-10.4% a year; Naukri GCC postings +4% (2026) and +7% (Oct-Nov); Quess GCC tech demand -3.5% (Q2 FY27)")
        src = "Zinnov-NASSCOM via Business Today (B); NASSCOM/Zinnov FY24 (B); 2030 projections (C/D)"
        add("GCC headcount in India", "FY2027", s, x27, "million persons", "FY26 x (1 + growth)", ass, src, "LOW",
            "Counting conventions differ (Quess: 3.025M across 2,500 GCCs); GCCs are inside the NASSCOM total, so do not add them")
        add("GCC headcount in India", "FY2028", s, x28, "million persons", "compounded", ass, src, "LOW")

    # 5. Startup funding -----------------------------------------------------------------
    ytd = v("TRACXN_IN_FUNDING", "2026-01-01 to 2026-09-21")
    full25 = v("XS_STARTUP_FUNDING", "2025")
    ytd25 = ytd / 1.07
    ratio = full25 / ytd25
    cy26 = ytd * tri(ratio - 0.04, ratio, ratio + 0.02)
    add("Indian startup funding (Tracxn basis)", "CY2026 (nowcast)", "base", cy26, "USD bn",
        "Jan to 21 Sep 2026 Tracxn total x the full-year/YTD ratio observed in 2025",
        f"YTD $10.3bn (+7% y/y) implies YTD 2025 of ${ytd25:.2f}bn; the 2025 full year was ${full25}bn, a ratio of {ratio:.2f} "
        "(range -0.04/+0.02 allows for a softer Q4)",
        "Tracxn via MediaBrief and TechCrunch (C/B)", "MODERATE", "Inc42 2025 = $11bn (a different tracker)")
    gf = {"conservative": (-30, -18, -5), "base": (-10, 0, 12), "optimistic": (5, 18, 35)}
    for s in SCEN:
        add("Indian startup funding (Tracxn basis)", "CY2027", s, cy26 * (1 + tri(*gf[s]) / 100), "USD bn",
            "CY2026 nowcast x (1 + growth)",
            f"growth {gf[s][0]}..{gf[s][2]}% (mode {gf[s][1]}%): Fed median +50bp in 2027; RBI repo at 6.0% after +75bp; seed -37% and "
            "rounds -38% in 2026; global VC at a record ($679bn in Q1-Q3 2026) but 64% AI and concentrated in the US; "
            "Nov-2026 AI equity repricing",
            "Fed SEP Dec 2026 (A); RBI Dec 2026 (A); Crunchbase (B); Tracxn (C)", "LOW",
            "The E1 regression (n<10) is NOT used: insufficient evidence")

    # 6. Software services exports ---------------------------------------------------------
    ict25 = v("ict_services_exports_usd_wb", "2025") / 1e9
    g26 = {"conservative": (4, 7, 9), "base": (7, 10, 13), "optimistic": (10, 12.5, 15)}
    g27x = {"conservative": (0, 3, 6), "base": (5, 8, 11), "optimistic": (9, 12, 15)}
    src6 = "World Bank WDI (A); RBI survey (A); NASSCOM (B); Gartner (B)"
    for s in SCEN:
        x26 = ict25 * (1 + tri(*g26[s]) / 100)
        x27 = x26 * (1 + tri(*g27x[s]) / 100)
        ass = (f"2026 growth {g26[s][0]}-{g26[s][2]}%; 2027 growth {g27x[s][0]}-{g27x[s][2]}%. Anchors: WDI CY2025 +12.7% and CY2021-25 CAGR "
               "13.8%; RBI survey FY26 software exports +8.2%; NASSCOM exports FY26 +5.6% and FY27 ~6%; Gartner 2027 IT spend +15% "
               "with weak pass-through; INR ~94/USD")
        add("India ICT services exports (WDI BoP basis)", "CY2026", s, x26, "USD bn", "CY2025 x growth (Monte Carlo)", ass, src6,
            "MODERATE", "statistical_forecasts.csv has the model forecasts; forecast_backtesting.csv has their accuracy")
        add("India ICT services exports (WDI BoP basis)", "CY2027", s, x27, "USD bn", "compounded", ass, src6, "MODERATE")
    nex26 = v("nasscom_exports", "FY2026")
    gx = {"conservative": (1, 2.5, 4), "base": (3.5, 5, 6.5), "optimistic": (5.5, 7, 8.5)}
    for s in SCEN:
        add("NASSCOM tech export revenue", "FY2027", s, nex26 * (1 + tri(*gx[s]) / 100), "USD bn", "FY26 x (1 + growth)",
            f"growth {gx[s][0]}-{gx[s][2]}% (mode {gx[s][1]}%): NASSCOM ~6% for FY27; Infosys 1-2% CC; Accenture 3-6%; UnearthInsight 2-4%",
            "NASSCOM SR2026 via KNN India and Kotak Neo (B); company guidance (B/C)", "LOW")

    # 7. Fresher real salary ---------------------------------------------------------------
    defl = pd.read_csv(PROCESSED / "india_cpi_deflator.csv").set_index("year")
    cpi26, cpi25 = defl.loc[2026, "cpi_2010_100"], defl.loc[2025, "cpi_2010_100"]
    nom26 = RNG.uniform(3.0, 3.4, NDRAW)
    # Base: pay at the mass recruiters has been flat for 18 years (TCS 3.1 in 2008, 3.0-3.4 in 2026).
    gn = {"conservative": (-2, 0, 1), "base": (0, 0, 2), "optimistic": (3, 6, 10)}
    pi = {"conservative": (5.0, 5.8, 6.5), "base": (4.4, 5.0, 5.8), "optimistic": (3.8, 4.4, 5.0)}
    src7 = "fresher_salary_real.csv; IMF WEO Oct 2026 (A/B); RBI MPS Dec 2026 (A)"
    for s in SCEN:
        nom27 = nom26 * (1 + tri(*gn[s]) / 100)
        p27 = tri(*pi[s]) / 100
        real27_2025 = nom27 / (cpi26 * (1 + p27)) * cpi25
        real_chg = ((nom27 / nom26) / (1 + p27) - 1) * 100
        ass = (f"2026 nominal mass-recruiter CTC drawn uniformly from 3.0-3.4 LPA (TCS 3.36, C; TCS/Infosys 3.0-3.1, B); nominal change "
               f"{gn[s][0]}..{gn[s][2]}%; CPI inflation in 2027 {pi[s][0]}-{pi[s][2]}% (IMF FY28 4.4%; RBI Q1-Q2 FY28 5.8%/5.3%). "
               "The 2026 CPI level is itself an IMF-based estimate.")
        add("Mass-recruiter fresher CTC, nominal", "CY2027", s, nom27, "INR lakh per annum", "2026 anchor x (1 + nominal change)", ass, src7, "LOW")
        add("Mass-recruiter fresher CTC, real (2025 prices)", "CY2027", s, real27_2025, "INR lakh per annum (2025 prices)",
            "nominal / CPI index", ass, src7, "LOW", "TCS's 2008 pay of 3.1 LPA = 8.97 LPA in 2025 prices")
        add("Mass-recruiter fresher CTC, real change 2026->2027", "CY2027", s, real_chg, "% change", "nominal change deflated",
            ass, src7, "LOW")
    return pd.DataFrame(rows)


def two_ways(sc) -> str:
    """Compare the sector estimate (top-down) with the six-firm sum (bottom-up)."""
    g = lambda key, s: sc[sc["indicator"].str.contains(key, regex=False) & (sc["period"] == "FY2027") & (sc["scenario"] == s)]["p50"].iloc[0]
    firms = pd.read_csv(FORECASTS / "firm_fresher_forecast.csv").drop_duplicates("firm")["fy26_joined"].sum()
    t = pd.DataFrame([dict(scenario=s, sector_top_down=g("Xpheno", s), six_firms_bottom_up=g(INDICATOR, s),
                           sector_change_pct=(g("Xpheno", s) / 120000 - 1) * 100, six_firms_change_pct=(g(INDICATOR, s) / firms - 1) * 100)
                      for s in SCEN])
    b = t.set_index("scenario").loc["base"]
    rest26, rest27 = 120000 - firms, b["sector_top_down"] - b["six_firms_bottom_up"]
    return (md_table(t, floatfmt="{:,.0f}") + f"\n\nFY26: sector about 120,000 (Xpheno), six firms {firms:,.0f}. The firm-by-firm base case is the "
            f"weaker of the two. Both can hold only if all other employers go from about {rest26:,.0f} to {rest27:,.0f} "
            f"({(rest27 / rest26 - 1) * 100:+.0f}%). If they do not, the sector figure is too high.")


def main():
    df = load_long()
    det, summ, fc = run_statistical(df)
    sc = scenario_rows(df)
    sup, test = supply_forecast(df)
    proj = sup[sup["status"] == "projected"][["academic_year", "graduates", "low", "high"]]
    cols = ["indicator", "period", "scenario", "p10", "p50", "p90", "p5", "p95", "mean", "unit", "status", "confidence",
            "method", "assumptions", "sources", "baseline_comparison", "interval"]
    sc = sc[cols]
    write_csv(sc, FORECASTS / "scenarios_2027.csv")
    show = sc[["indicator", "period", "scenario", "p10", "p50", "p90", "unit", "confidence"]]
    btc = ["label", "model", "n_forecasts", "MAE", "MAPE_pct", "bias", "coverage_80", "MAE_skill_vs_naive"]
    sf = fc[fc["is_backtest_best_h1"]][["label", "model", "period", "central", "lo80", "hi80", "unit"]]
    md = ["# 2027 forecast summary (ALL VALUES ARE PROJECTED, NOT OBSERVED)", "",
          "Generated by `analysis/python/forecast_2027.py`. Detailed rows are in `data/forecasts/scenarios_2027.csv`, "
          "`statistical_forecasts.csv` and `forecast_backtesting.csv`.", "",
          "The scenarios are this project's construction from cited 2026 evidence. They carry no probability weights. "
          "Each interval is the 10th-90th percentile of Monte Carlo draws over the stated assumption ranges. It describes "
          "the spread of assumptions within a scenario; it is not a calibrated probability.", "",
          "## Scenario results", "", md_table(show, floatfmt="{:,.3g}"), "",
          "## Fresher hiring two ways", "", two_ways(sc), "",
          "## Computer engineering graduates on the way", "", md_table(proj, floatfmt="{:,.0f}"), "",
          f"Latest actual ({sup[sup['status'] == 'observed']['academic_year'].iloc[-1]}): {sup[sup['status'] == 'observed']['graduates'].iloc[-1]:,.0f}. "
          "Method: enrolment three years earlier x the recent graduation ratio. The range uses the lowest and highest ratio on record. "
          f"Tested on past years it missed by {test['mape']:.0f}% on average, against {test['naive_mape']:.0f}% for assuming no change "
          f"(n={test['n']}, so treat this as indicative). Undergraduate Computer Engineering only: IT engineering and BCA/B.Sc. come on top. "
          "AISHE counts only colleges that responded, so part of the growth may be better coverage.", "",
          "## Statistical forecasts (model with the lowest one-step backtest MAE for each series)", "",
          md_table(sf, floatfmt="{:,.4g}"), "",
          "## Backtest, horizon 1", "", md_table(summ[summ["horizon"] == 1][btc], floatfmt="{:,.3g}"), "",
          "## Backtest, horizon 2", "", md_table(summ[summ["horizon"] == 2][btc], floatfmt="{:,.3g}"), ""]
    (OUTPUTS / "forecast_2027_summary.md").write_text("\n".join(md), encoding="utf-8")
    pd.set_option("display.width", 250)
    print(show.round(2).to_string())
    print(summ[btc + ["horizon"]].round(3).to_string())
    print(sf.round(1).to_string())


if __name__ == "__main__":
    main()
