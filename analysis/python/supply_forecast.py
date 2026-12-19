"""How many computer engineering graduates are on the way?

Students enrolled today graduate over the next few years, so graduates in year t are forecast as
    enrolment in year t-3  x  the recent ratio of graduates to enrolment three years earlier.
The ratio is the mean of the last three known values; the range uses the lowest and highest ratio on record.
Source: AISHE (Ministry of Education), undergraduate Computer Engineering. IT engineering and BCA/B.Sc. are extra.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import FORECASTS, write_csv

LAG = 3


def series(df, sid) -> pd.Series:
    """AISHE academic-year series indexed by the year it ends (2023-24 -> 2024)."""
    s = df[(df["series_id"] == sid) & (df["geography"] == "India") & df["value_num"].notna()]
    return pd.Series(s["value_num"].to_numpy(float), index=s["period"].str[:4].astype(int) + 1).sort_index()


def supply_forecast(df) -> tuple[pd.DataFrame, dict]:
    enrol, grads = series(df, "GOI_AISHE_UG_COMPENG_ENROL"), series(df, "GOI_AISHE_UG_COMPENG_OUTTURN")
    ratio = pd.Series({y: grads[y] / enrol[y - LAG] for y in grads.index if y - LAG in enrol.index})
    # Backtest: stand in year y-3, use only ratios known by then, and predict year y.
    err, naive = [], []
    for y in ratio.index:
        known = ratio[ratio.index <= y - LAG].tail(3)
        if len(known) >= 2:
            err.append(abs(known.mean() * enrol[y - LAG] / grads[y] - 1) * 100)
            naive.append(abs(grads[y - LAG] / grads[y] - 1) * 100)
    test = dict(n=len(err), mape=float(np.mean(err)), naive_mape=float(np.mean(naive)))
    rows = [dict(year_ending=y, academic_year=f"{y - 1}-{y % 100:02d}", enrolment=enrol.get(y), graduates=g, low=g, high=g, status="observed")
            for y, g in grads.items()]
    last, r = int(grads.index.max()), ratio.tail(3).mean()
    for y in range(last + 1, last + LAG + 1):
        e = enrol[y - LAG]
        rows.append(dict(year_ending=y, academic_year=f"{y - 1}-{y % 100:02d}", enrolment=np.nan, graduates=round(e * r, -3),
                         low=round(e * ratio.min(), -3), high=round(e * ratio.max(), -3), status="projected"))
    out = pd.DataFrame(rows)
    write_csv(out, FORECASTS / "cs_graduate_supply_forecast.csv")
    return out, test
