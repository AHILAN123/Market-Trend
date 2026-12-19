"""Bottom-up fresher forecast: what six large IT firms have done and said, firm by firm.

FY27 (Apr 2026-Mar 2027) = freshers already onboarded in the first half + a range for the rest of the year.
The ranges are this project's judgement; each one states the company evidence behind it. No firm has given an
FY28 number, so FY28 is a growth range on the total.

Also compares past company hiring plans with what the companies then did.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from common import FORECASTS, write_csv

SCEN = ["conservative", "base", "optimistic"]
INDICATOR = "Fresher hiring, six large Indian IT firms (bottom-up)"
FY28_GROWTH = {"conservative": (-25, -10, 0), "base": (-10, 0, 10), "optimistic": (0, 10, 25)}

# fy26 / done = (series_id, period) of observed joiners; rest = (low, most likely, high) still to come in FY27
FIRMS = {
    "TCS": dict(fy26=("tcs_freshers_hired_fy", "FY2026"),
                done=[("tcs_freshers_hired_q", "Q1FY27 (Jun-2026)"), ("tcs_freshers_hired_q", "Q2FY27 (Sep-2026)")],
                rest=dict(conservative=(3000, 5000, 8000), base=(8000, 13000, 18000), optimistic=(16000, 18000, 20000)),
                why="25,000 offers made by Apr 2026 and 24,000 already joined; press report in Oct 2026 says FY27 will be similar to FY26; no firm target"),
    "Infosys": dict(fy26=("infy_freshers_hired_fy", "FY2026"),
                    done=[("infy_freshers_hired_q", "Q1FY27 (Jun-2026)"), ("infy_freshers_hired_q", "Q2FY27 (Sep-2026)")],
                    rest=dict(conservative=(4000, 6000, 8000), base=(7000, 8000, 9000), optimistic=(8000, 10000, 12000)),
                    why="Target of about 20,000, repeated by the CEO in Oct 2026"),
    "HCLTech": dict(fy26=("hcl_freshers_hired_fy", "FY2026"),
                    done=[("hcl_freshers_hired_q", "Q1FY27 (Jun-2026)"), ("hcl_freshers_hired_q", "Q2FY27 (Sep-2026)")],
                    rest=dict(conservative=(1000, 2000, 3000), base=(2800, 3300, 3800), optimistic=(3500, 4000, 5000)),
                    why="10,000-11,000 expected, Oct 2026"),
    "Wipro": dict(fy26=("wipro_freshers_hired_fy", "FY2026"), done=[("wipro_freshers_hired_h1", "H1FY27 (Apr-Sep 2026)")],
                  rest=dict(conservative=(500, 1500, 2500), base=(2000, 4000, 6500), optimistic=(5500, 6500, 7500)),
                  why="Intent of 7,500 a year but only about 1,000 joined in H1; FY26 was back-loaded (over 3,000 in Q4)"),
    "LTM (LTIMindtree)": dict(fy26=("ltm_freshers_hired_fy", "FY2026"), done=[("ltm_freshers_hired_q", "Q1FY27 (Jun-2026)")],
                              rest=dict(conservative=(2400, 3000, 3300), base=(3000, 4000, 5100), optimistic=(4500, 5000, 5700)),
                              why="CEO: more than 1,000 a quarter; three quarters to come"),
    "Tech Mahindra": dict(fy26=("techm_freshers_hired_fy", "FY2026"), done=[],
                          rest=dict(conservative=(900, 1000, 1200), base=(1000, 1500, 3000), optimistic=(2000, 3000, 5000)),
                          why="'Higher' than about 950 in FY26, no number given; full year shown because no H1 figure was disclosed"),
}

# (firm, year, plan source, joiners source). A number instead of a series is quoted in the notes of the joiners row.
PLANS = [
    ("Infosys", "FY2022", "infy_fresher_plan", "infy_freshers_hired_fy"),
    ("Infosys", "FY2023", "infy_fresher_plan", "infy_freshers_hired_fy"),
    ("HCLTech", "FY2024", 15000, "hcl_freshers_hired_fy"),
    ("HCLTech", "FY2025", "hcl_fresher_plan_low", "hcl_freshers_hired_fy"),
    ("TCS", "FY2026", "tcs_fresher_plan", "tcs_freshers_hired_fy"),
    ("Infosys", "FY2026", "infy_fresher_plan", "infy_freshers_hired_fy"),
    ("Wipro", "FY2026", 11000, "wipro_freshers_hired_fy"),  # plan was 10,000-12,000
    ("LTM (LTIMindtree)", "FY2026", "ltm_fresher_plan", "ltm_freshers_hired_fy"),
]


def _v(df, sid, per):
    s = df[(df["series_id"] == sid) & (df["period"] == per) & df["value_num"].notna()]
    assert len(s) and s["value_num"].nunique() == 1, f"expected one value for {sid} {per}, found {len(s)}"
    return float(s["value_num"].iloc[0])


def plans_vs_actual(df) -> pd.DataFrame:
    rows = []
    for firm, fy, plan, act in PLANS:
        p = float(plan) if isinstance(plan, (int, float)) else _v(df, plan, fy)
        a = _v(df, act, fy)
        rows.append(dict(firm=firm, fiscal_year=fy, planned=p, joined=a, joined_as_pct_of_plan=round(a / p * 100)))
    return pd.DataFrame(rows)


def bottom_up(df, n) -> tuple[pd.DataFrame, dict, pd.DataFrame]:
    """Firm table, {(period, scenario): draws of the total} and the plans table. Writes both tables."""
    rng = np.random.default_rng(20261219)  # separate stream, so the other scenarios keep their draws
    rows, draws = [], {}
    for s in SCEN:
        # One shared draw for every firm: they sell to the same clients, so good and bad years come together.
        u = rng.uniform(size=n)
        total = np.zeros(n)
        for firm, f in FIRMS.items():
            lo, mode, hi = f["rest"][s]
            done = sum(_v(df, *k) for k in f["done"])
            x = done + stats.triang.ppf(u, (mode - lo) / (hi - lo), loc=lo, scale=hi - lo)
            total += x
            rows.append(dict(firm=firm, scenario=s, fy26_joined=_v(df, *f["fy26"]), fy27_joined_so_far=done,
                             rest_low=lo, rest_mode=mode, rest_high=hi, fy27_p10=np.percentile(x, 10),
                             fy27_p50=np.percentile(x, 50), fy27_p90=np.percentile(x, 90), status="projected", basis=f["why"]))
        lo, mode, hi = FY28_GROWTH[s]
        nxt = total * (1 + rng.triangular(lo, mode, hi, n) / 100)
        draws[("FY2027", s)], draws[("FY2028", s)], draws[("CY2027", s)] = total, nxt, 0.25 * total + 0.75 * nxt
    firms, plans = pd.DataFrame(rows), plans_vs_actual(df)
    write_csv(firms, FORECASTS / "firm_fresher_forecast.csv")
    write_csv(plans, FORECASTS / "company_plans_vs_actual.csv")
    return firms, draws, plans
