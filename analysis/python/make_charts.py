#!/usr/bin/env python3
"""Charts (brief §46) saved as PNG (dpi 150, ~1275-1500 px wide) and SVG in
visualizations/<subfolder>/.

Encoding conventions used in every chart:
  observed  = solid line / filled marker
  estimated = hollow marker (derived or vendor estimate)
  projected = dashed line, hollow marker and shaded band (never presented as data)
One y-axis per panel (no dual axes); missing years are left as gaps; each figure
carries a title, axis units, a source line and a status/methodology note.
Palette: the validated default categorical order from the dataviz reference
(blue, orange, aqua, yellow, magenta, green, violet, red) and a one-hue blue
ordinal ramp for ordered categories (grades, confidence).
"""
from __future__ import annotations

import sys
import textwrap
import traceback
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.path import Path as MplPath

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import event_start, CUTOFF, EVALS, FORECASTS, OUTPUTS, PROCESSED, VIS, load_long, parse_period, write_csv

S = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID, NEUTRAL = "#191919", "#666666", "#e6e6e6", "#9c9c9c"
ORD = {"700": "#0e3d7e", "600": "#1757ac", "500": "#2370cd", "400": "#338ced", "350": "#519ced", "250": "#84b9f3"}
SCEN_COL = {"conservative": S[1], "base": S[0], "optimistic": S[2]}
CONF_COL = {"HIGH": ORD["600"], "MODERATE": ORD["400"], "LOW": ORD["250"], "INSUFFICIENT EVIDENCE": "#d0d0d0"}
CASE = {"conservative": "bad case", "base": "most likely", "optimistic": "good case"}  # what readers see
CASE_KEY = "Orange = bad case, blue = most likely, green = good case."
STATUS_NOTE = "Filled = measured; hollow = estimated; dashed or shaded = forecast."
INDEX: list[dict] = []
FAILED: list[str] = []

plt.rcParams.update({
    "font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "legend.fontsize": 8, "axes.edgecolor": NEUTRAL, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "legend.frameon": False, "lines.linewidth": 2, "lines.markersize": 6, "svg.fonttype": "none",
    "svg.hashsalt": "market-trend",  # stable ids, so an unchanged chart gives an unchanged file
    "font.family": "DejaVu Sans",
})


def finish(fig, folder, name, title, source, note="", brief_no="", subtitle="", title_size=12):
    for a in fig.axes:  # year axes get integer ticks (date axes have much larger limits)
        lo, hi = a.get_xlim()
        fixed = isinstance(a.xaxis.get_major_locator(), matplotlib.ticker.FixedLocator)
        if 1990 <= lo <= 2100 and 1990 <= hi <= 2100 and not fixed:
            width = a.get_position().width * fig.get_size_inches()[0]
            a.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True, nbins=max(3, int(width / 0.5))))
    hgt = fig.get_size_inches()[1]
    fig.suptitle(title, x=0.01, ha="left", fontsize=title_size, fontweight="bold", y=1 - 0.06 / hgt, va="top")
    top = 1.0  # tight_layout already reserves room for the suptitle
    if subtitle:
        fig.text(0.01, 1 - 0.34 / hgt, subtitle, ha="left", va="top", fontsize=8.5, color=INK2)
        top = 1 - 0.22 / hgt
    foot = "Source: " + source + ("\nNote: " + note if note else "")
    wrapped = "\n".join(textwrap.fill(line, 170) for line in foot.split("\n"))
    nlines = wrapped.count("\n") + 1
    h = fig.get_size_inches()[1]
    bottom = min(0.35, (0.13 * nlines + 0.06) / h)
    fig.text(0.01, 0.005, wrapped, ha="left", va="bottom", fontsize=6.8, color=INK2)
    fig.tight_layout(rect=(0, bottom, 1, top))
    out = VIS / folder
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.png", dpi=150)
    fig.savefig(out / f"{name}.svg", metadata={"Date": None})
    plt.close(fig)
    INDEX.append(dict(path=f"visualizations/{folder}/{name}.png", svg=f"visualizations/{folder}/{name}.svg", title=title,
                      brief_chart=brief_no, source=source))


def annual(df, sid, observed_only=False, geo=None):
    s = df[(df["series_id"] == sid) & (df["annual_label"] != "") & df["value_num"].notna()]
    if geo:
        s = s[s["geography"] == geo]
    if observed_only:
        s = s[s["status"] != "projected"]
    s = s.assign(year=s["annual_label"].str[2:6].astype(int)).drop_duplicates("year").sort_values("year")
    return s.set_index("year")


def plot_status(ax, x, y, status, color, label=None, line=True, ms=5):
    x, y, status = np.asarray(x), np.asarray(y, float), np.asarray(status)
    hist = status != "projected"
    if line and hist.sum() > 1:
        ax.plot(x[hist], y[hist], color=color, lw=1.8, label=label, zorder=2)
        label = None
    for xi, yi, st in zip(x, y, status):
        if np.isnan(yi):
            continue
        face = color if st == "observed" else "white"
        ax.plot([xi], [yi], marker="o", ms=ms, mfc=face, mec=color, mew=1.5, ls="none", zorder=3, label=label)
        label = None
    proj = ~hist
    if proj.any():
        xs = np.concatenate([x[hist][-1:], x[proj]]) if hist.any() else x[proj]
        ys = np.concatenate([y[hist][-1:], y[proj]]) if hist.any() else y[proj]
        ax.plot(xs, ys, color=color, lw=1.6, ls="--", zorder=2)


def reindex_years(s: pd.Series, a=None, b=None):
    a = a or int(s.index.min())
    b = b or int(s.index.max())
    return s.reindex(range(a, b + 1))


def status_legend(ax, loc="upper left", extra=None):
    h = [Line2D([], [], marker="o", color=INK2, mfc=INK2, ls="none", label="measured"),
         Line2D([], [], marker="o", color=INK2, mfc="white", ls="none", label="estimated"),
         Line2D([], [], color=INK2, ls="--", label="forecast")]
    if extra:
        h = extra + h
    ax.legend(handles=h, loc=loc, ncol=1)


def end_labels(ax, ends, gap):
    """Name each line at its last point; ends = [(name, x, y)], gap = smallest distance between two labels."""
    at = None
    for name, x, y in sorted(ends, key=lambda e: e[2]):
        at = y if at is None else max(y, at + gap)
        ax.text(x, at, name, fontsize=7.5, va="center", color=INK)


def shade_forecast(ax, x0, x1, label="Forecast"):
    ax.axvspan(x0, x1, color="#f2f2f2", zorder=0)
    ax.text(x0, 1.0, " " + label, transform=ax.get_xaxis_transform(), ha="left", va="top", fontsize=7, color=INK2)


# ---------------------------------------------------------------------------------------------
# Global charts
# ---------------------------------------------------------------------------------------------
def ch_global_macro(df):
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.5, 7.2), sharex=True)
    for sid, lab, c in [("FRED_DFEDTARU_CHANGE", "US (Federal Reserve)", S[0]), ("FRED_ECBDFR_CHANGE", "Euro area (ECB)", S[1])]:
        ch = df[df["series_id"] == sid].copy()
        ch["d"] = pd.to_datetime(ch["period_start"])
        ch = ch.sort_values("d")
        xs = list(ch["d"]) + [CUTOFF]
        ys = list(ch["value_num"]) + [ch["value_num"].iloc[-1]]
        a1.step(xs, ys, where="post", color=c, lw=1.8, label=lab)
    r = df[df["series_id"] == "repo_rate_eom"].copy()
    r["d"] = pd.to_datetime(r["period_end"])
    a1.plot(r["d"], r["value_num"], "o", mfc="white", mec=S[2], mew=1.5, ms=5, label="India (RBI), each March")
    rr = df[(df["series_id"] == "RBI_REPO")].copy()
    rr["d"] = pd.to_datetime(rr["period_start"])
    rr = rr.sort_values("d").drop_duplicates("d")
    a1.step(list(rr["d"]) + [CUTOFF], list(rr["value_num"]) + [rr["value_num"].iloc[-1]], where="post", color=S[2], lw=1.8,
            label="India (RBI), after each decision (2025-26)")
    a1.axvspan(pd.Timestamp("2022-04-01"), pd.Timestamp("2025-01-31"), color="#f6f6f6", zorder=0)
    a1.text(pd.Timestamp("2023-08-01"), 8.6, "India: no figures here\nApr 2022-Jan 2025", ha="center", fontsize=7, color=INK2)
    a1.set_ylabel("% a year")
    a1.set_title("Interest rates set by central banks", loc="left")
    a1.set_ylim(-1, 12)
    a1.legend(loc="upper left", fontsize=7, ncol=2)
    for sid, lab, c in [("IMF_NGDP_RPCH_WEOWORLD", "World", S[0]), ("IMF_NGDP_RPCH_USA", "United States", S[1]),
                        ("IMF_NGDP_RPCH_IND", "India", S[2])]:
        s = annual(df, sid)
        x = pd.to_datetime([f"{y}-07-01" for y in s.index])
        plot_status(a2, x, s["value_num"], s["status"], c, lab)
    a2.axhline(0, color=NEUTRAL, lw=0.8)
    a2.set_ylabel("% a year")
    a2.set_title("Economic growth after inflation (IMF, October 2026; 2025 is an estimate, 2026-27 a forecast)", loc="left")
    shade_forecast(a2, CUTOFF, pd.Timestamp("2027-12-31"))
    status_legend(a2, "lower left", extra=[Line2D([], [], color=c, label=l) for l, c in [("World", S[0]), ("United States", S[1]), ("India", S[2])]])
    a2.xaxis.set_major_locator(mdates.YearLocator(2))
    a2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    finish(fig, "global", "global_macro_timeline", "Interest rates and economic growth, India and the world, 2010-2027",
           "FRED (DFEDTARU, ECBDFR, INTDSRINM193N), RBI MPS Dec 2026, Business Standard (2025 RBI moves, C), IMF WEO Oct 2026 via DataMapper.",
           "A rate stays the same until the next decision. India's March figures are worked out from the RBI's Bank Rate. India's growth is for years starting in April. "
           + STATUS_NOTE, "1")


def ch_vc(df):
    vc = annual(df, "CB_GLOBAL_VC")["value_num"]
    ai = annual(df, "CB_GLOBAL_AI_VC")["value_num"]
    both = vc.index.intersection(ai.index)  # AI share needs both series
    vc, ai = vc[both], ai[both]
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    yrs = vc.index
    ax.bar(yrs, ai, color=S[0], width=0.6, label="AI companies", edgecolor="white", linewidth=2)
    ax.bar(yrs, vc - ai, bottom=ai, color=S[1], width=0.6, label="All other", edgecolor="white", linewidth=2)
    for y in yrs:
        ax.text(y, vc[y] + 8, f"${vc[y]:.0f}bn\nAI {ai[y] / vc[y] * 100:.0f}%", ha="center", fontsize=8)
    ax.set_ylabel("Billion US dollars")
    ax.set_xticks(yrs)
    ax.set_ylim(0, vc.max() * 1.2)
    ax.legend(loc="upper center", ncol=2)
    finish(fig, "global", "global_vc_ai_share", f"Startup funding worldwide, and how much of it went to AI, {yrs[0]}-{yrs[-1]}",
           "Crunchbase News (B). 2026 Q1-Q3: $679bn, 64% AI in Q3 (not shown; partial year).",
           "Crunchbase updates its totals over time. Indian startup funding did not join the worldwide recovery of 2024-25 (see the chart startup_funding_vs_fed).", "8")


def ch_layoffs(df):
    s = annual(df, "CB_US_TECH_LAYOFFS")["value_num"] / 1000
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    ax.bar(s.index, s, color=S[0], width=0.6)
    for y, v in s.items():
        ax.text(y, v + 3, f"{v:.0f}k", ha="center", fontsize=8)
    ax.set_xticks(s.index)
    ax.set_ylabel("People laid off, thousands")
    finish(fig, "global", "us_tech_layoffs", "Layoffs at US-based tech companies, 2022-2025",
           "Crunchbase News tech layoffs tracker (B), page updated 4 Nov 2026.", "US-based companies only. Some figures were published as 'more than' or 'around'.", "3")


def ch_indeed(df):
    s = df[(df["series_id"] == "US_INDEED_SWDEV_IDX")].sort_values("period_start").drop_duplicates("period").set_index("period")["value_num"]
    x = pd.to_datetime(s.index + "-01")
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    ax.plot(x, s, color=S[0], lw=2)
    peak, before, low, last = s.idxmax(), "2022-11", s["2023-01":].idxmin(), s.index[-1]
    for per, dx, dy, ha in ((peak, 0, 8, "center"), (before, 9, 2, "left"), (low, 0, -17, "center"), (last, -4, 9, "center")):
        ax.plot(pd.Timestamp(per + "-01"), s[per], "o", color=S[0], ms=6, mec="white", mew=1)
        ax.annotate(f"{s[per]:.0f} in {pd.Timestamp(per + '-01'):%b %Y}", (pd.Timestamp(per + "-01"), s[per]), xytext=(dx, dy), textcoords="offset points", ha=ha, fontsize=8.5)
    for d, lab in [("2022-03-16", "US rates start rising"), ("2022-11-30", "ChatGPT comes out")]:
        ax.axvline(pd.Timestamp(d), color=NEUTRAL, lw=1, ls=":")
        ax.text(pd.Timestamp(d), 6, " " + lab, rotation=90, fontsize=7.5, color=INK2, va="bottom", ha="right")
    ax.axhline(100, color=NEUTRAL, lw=0.8)
    ax.set_ylim(0, 255)
    ax.set_xlim(pd.Timestamp("2019-12-15"), pd.Timestamp("2027-03-15"))
    ax.set_ylabel("Job ads, 1 February 2020 = 100")
    fall = (1 - s[before] / s[peak]) * 100
    finish(fig, "global", "us_indeed_software_postings", "US software job ads were already falling when ChatGPT came out",
           "Indeed Hiring Lab, Software Development postings index (B), monthly averages.",
           f"By November 2022 ads were down {fall:.0f}% from their peak. ChatGPT came out on the 30th, so AI did not start this fall. It may have added to it later. "
           "US data, not India.", "12")


EU_NAMES = {"EU27_2020": "EU", "DE": "Germany", "FR": "France", "NL": "Netherlands", "SE": "Sweden", "FI": "Finland", "IE": "Ireland", "PL": "Poland"}


def ch_eu_ict(df):
    s = df[(df["series_id"] == "EU_ICT_SPEC_SHARE") & df["value_num"].notna()].copy()
    if s.empty:
        return
    s["year"] = pd.to_numeric(s["period"], errors="coerce")
    geos = [g for g in ["EU27_2020", "DE", "FR", "NL", "SE", "FI", "IE", "PL"] if g in set(s["geography"])][:6]
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    ends = []
    for i, g in enumerate(geos):
        t = s[s["geography"] == g].sort_values("year")
        ax.plot(t["year"], t["value_num"], color=S[i], lw=1.6)
        ends.append((EU_NAMES[g], t["year"].iloc[-1] + 0.15, t["value_num"].iloc[-1]))
    end_labels(ax, ends, 0.22)
    ax.axvline(2020.5, color=NEUTRAL, ls=":", lw=1)
    ax.text(2020.55, ax.get_ylim()[1], " counted differently\n from 2021", fontsize=7, va="top", color=INK2)
    ax.set_ylabel("Tech workers, % of all jobs")
    ax.set_xlim(s["year"].min() - 0.3, s["year"].max() + 1.6)
    finish(fig, "global", "eu_ict_specialists_share", "Tech workers as a share of all jobs, selected EU countries",
           "Eurostat isoc_sks_itspt (A), via international_comparisons.csv.", "A wide definition of tech workers (ISCO-08). The survey changed in 2021.", "3")


# ---------------------------------------------------------------------------------------------
# India charts
# ---------------------------------------------------------------------------------------------
def ch_india_macro(df):
    fig, axs = plt.subplots(2, 2, figsize=(8.5, 6.4))
    s = annual(df, "IMF_NGDP_RPCH_IND")
    plot_status(axs[0, 0], s.index, s["value_num"], s["status"], S[0])
    axs[0, 0].set_title("Economic growth after inflation, % (IMF)", loc="left")
    axs[0, 0].axhline(0, color=NEUTRAL, lw=0.8)
    w = annual(df, "cpi_inflation_wb")
    plot_status(axs[0, 1], w.index, w["value_num"], w["status"], S[0], "World Bank")
    m = annual(df, "IMF_PCPIPCH_IND")
    m = m[m["status"] == "projected"]
    axs[0, 1].plot(m.index, m["value_num"], "o--", color=S[1], mfc="white", label="IMF forecast")
    axs[0, 1].axhspan(2, 6, color="#f2f2f2", zorder=0)
    axs[0, 1].text(2010.2, 5.6, "RBI target, 2-6%", fontsize=7, color=INK2)
    axs[0, 1].set_title("Rise in prices, %", loc="left")
    axs[0, 1].legend(fontsize=7)
    f = annual(df, "FRED_DEXINUS_AVG")
    plot_status(axs[1, 0], f.index, f["value_num"], f["status"], S[0])
    axs[1, 0].set_title("Rupees for one US dollar (2026: to 11 December)", loc="left")
    x = annual(df, "ict_services_exports_usd_wb")
    plot_status(axs[1, 1], x.index, x["value_num"] / 1e9, x["status"], S[0])
    axs[1, 1].set_title("Tech services sold abroad, billion US dollars", loc="left")
    axs[1, 1].set_ylim(0, None)
    for a in axs.flat:
        a.set_xlim(2009.5, 2027.5)
    finish(fig, "india", "india_macro_timeline", "India's economy in four charts, 2010-2027",
           "IMF WEO Oct 2026 (A); World Bank WDI (A); FRED DEXINUS (A).",
           "IMF years for India start in April (2025 = 2025-26). India changed its price index in 2026, so the World Bank line stops at 2025. " + STATUS_NOTE, "2")


def ch_nasscom(df):
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    emp = p[p["indicator"] == "nasscom_direct_employment"].set_index("panel_year")
    na = p[p["indicator"] == "nasscom_net_additions"].set_index("panel_year")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.5, 4.6))
    for y, r in emp.iterrows():
        restated = "restated" in str(r["basis"])
        a1.bar(y, r["value"], color=S[1] if restated else S[0], width=0.7, hatch="//" if r["status"] == "estimated" else None,
               edgecolor="white", linewidth=0.5)
    a1.axvline(2024.5, color=INK2, ls=":", lw=1)
    a1.text(2024.6, 6.3, "now counts\nGCCs too", fontsize=7, color=INK2)
    a1.set_ylabel("Million people")
    a1.set_ylim(0, 7)
    a1.set_title("People employed", loc="left")
    a1.legend(handles=[Patch(color=S[0], label="old way of counting"), Patch(color=S[1], label="new way, with GCCs"),
                       Patch(facecolor="white", edgecolor=INK2, hatch="//", label="estimate")], loc="upper left", fontsize=7)
    for y, r in na.iterrows():
        d = r["source_grade"] == "D"
        a2.bar(y, r["value"] / 1000, color="white" if d else S[0], edgecolor=S[0], linewidth=1.5, width=0.7,
               hatch="xx" if d else None)
        a2.text(y, r["value"] / 1000 + 8, f"{r['value'] / 1000:.0f}", ha="center", fontsize=7)
    a2.set_ylabel("Thousand people")
    a2.set_title("Jobs added in the year (gap = no figure found)", loc="left")
    a2.legend(handles=[Patch(color=S[0], label="sources graded B or C"), Patch(facecolor="white", edgecolor=S[0], hatch="xx", label="weak source, graded D")],
              loc="upper left", fontsize=7)
    for a in (a1, a2):
        a.set_xlim(2010, 2027)
    finish(fig, "india", "nasscom_employment_net_additions", "Jobs in India's tech industry, FY2011-FY2026",
           "NASSCOM releases and reviews (B); copies and reports of older reviews (C), MediaVault (D).",
           "NASSCOM started counting GCCs (global companies' India offices) in FY25, so the jump from FY24 to FY25 is not hiring. Years without a figure are left blank.", "6")


def ch_company(df):
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    comps = [("TCS", S[0]), ("Infosys", S[1]), ("Wipro", S[2]), ("Cognizant", S[3]), ("HCLTech", S[4]), ("LTIMindtree", S[5])]
    fig, ax = plt.subplots(figsize=(8.5, 5.0))
    ends = []
    for name, c in comps:
        s = p[p["indicator"] == f"headcount_{name}"].set_index("panel_year").sort_index()
        if s.empty:
            continue
        full = reindex_years(s["value"] / 1000)
        ax.plot(full.index, full.values, color=c, lw=1.6)
        for y, r in s.iterrows():
            ax.plot(y, r["value"] / 1000, "o", ms=4, mec=c, mfc=c if r["status"] == "observed" else "white", mew=1.3)
        ends.append((name, s.index[-1] + 0.25, s["value"].iloc[-1] / 1000))
    end_labels(ax, ends, 19)
    ax.axvspan(2023.5, 2024.5, color="#f3f3f3", zorder=0)
    ax.text(2024, 20, "FY24:\nmost firms shrank", ha="center", fontsize=7, color=INK2)
    ax.set_ylabel("Staff worldwide, thousands")
    ax.set_xlim(2009.5, 2027.8)
    ax.set_ylim(0, None)
    finish(fig, "india", "company_headcounts", "Staff at large Indian IT services firms, FY2010-FY2026",
           "Company filings via StockAnalysis, Dazeinfo, Business Today, People Matters (B/C).",
           "All staff worldwide, not only in India. Cognizant's years run January to December. Wipro's figures are rounded before FY25. Tech Mahindra is left out because "
           "its counts use different definitions. Years without a figure are left blank. " + STATUS_NOTE, "6")


def ch_rev_vs_hc(ax=None, save=True):
    el = pd.read_csv(OUTPUTS / "revenue_headcount_elasticity.csv")
    own = ax is None
    if own:
        fig, ax = plt.subplots(figsize=(8.5, 4.4))
    x = np.arange(len(el))
    ax.bar(x - 0.19, el["revenue_growth_pct"], 0.36, color=S[0], label="Revenue growth", edgecolor="white", linewidth=1.5)
    ax.bar(x + 0.19, el["headcount_growth_pct"], 0.36, color=S[1], label="Staff growth", edgecolor="white", linewidth=1.5)
    for i, r in el.iterrows():
        ax.text(i, max(r["revenue_growth_pct"], r["headcount_growth_pct"]) + 0.6, f"ratio {r['elasticity']:.2f}", ha="center", fontsize=7)
    ax.set_xticks(x, [f"FY{int(y)}" for y in el["fiscal_year"]])
    ax.set_ylabel("Growth in the year, %")
    ax.set_ylim(0, el[["revenue_growth_pct", "headcount_growth_pct"]].max().max() * 1.25)
    ax.legend(loc="upper right")
    if own:
        finish(fig, "india", "revenue_vs_headcount_growth", "Indian tech: revenue grows faster than staff",
               "NASSCOM via Business Standard, YourStory, Kotak Neo, Business Insider (B). Computed in econometrics.py (E5b).",
               "Ratio = staff growth divided by revenue growth: 0.38 means that 1% more revenue came with 0.38% more staff. "
               "FY25 is left out because NASSCOM changed how it counts that year.", "6")


def _fresher_dots(ax, add_forecast=True):
    f = pd.read_csv(PROCESSED / "fresher_hiring_estimates.csv")
    groups = [("Xpheno", "Xpheno (IT sector, all degrees)", S[0], "o"), ("TeamLease", "TeamLease (engineering)", S[1], "s"),
              ("HAN Digital", "HAN Digital (weak source)", S[4], "D"), ("Bottom-up", "Added up from 3-5 companies", S[2], "^"),
              ("Quess", "Quess (not verified)", NEUTRAL, "v")]
    offs = np.linspace(-0.24, 0.24, len(groups))
    for (key, lab, c, mk), off in zip(groups, offs):
        g = f[f["estimator"].str.contains(key)]
        first = True
        for _, r in g.iterrows():
            x = r["fiscal_year"] + off
            lo, hi = r["value_low"], r["value_high"]
            proj = r["status"] == "projected"
            if pd.notna(lo) and pd.notna(hi) and hi != lo:
                ax.plot([x, x], [lo / 1000, hi / 1000], color=c, lw=2, ls="--" if proj else "-")
            v = r["value"] if pd.notna(r["value"]) else (lo + hi) / 2 if pd.notna(hi) else lo
            if pd.isna(v):
                continue
            ax.plot(x, v / 1000, mk, color=c, mfc="white" if (proj or r["status"] == "estimated") else c, mew=1.5, ms=6,
                    label=lab if first else None)
            first = False
    if add_forecast:
        sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
        sc = sc[sc["indicator"].str.contains("Xpheno") & (sc["period"] == "FY2027")]
        for i, (_, r) in enumerate(sc.iterrows()):
            x = 2027.42 + i * 0.09
            ax.plot([x, x], [r["p10"] / 1000, r["p90"] / 1000], color=SCEN_COL[r["scenario"]], lw=3, alpha=0.9)
            ax.plot(x, r["p50"] / 1000, "o", mfc="white", mec=SCEN_COL[r["scenario"]], ms=5)
        ax.axvspan(2026.6, 2027.8, color="#f2f2f2", zorder=0)
    ax.set_ylabel("Freshers, thousands")
    ax.set_xlim(2021.4, 2027.8)
    ax.set_ylim(0, 640)
    ax.set_xticks(range(2022, 2028), [f"FY{y % 100}" for y in range(2022, 2028)])


def ch_fresher(df):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.8), gridspec_kw=dict(width_ratios=[1, 1.4]))
    g = pd.read_csv(PROCESSED / "graduate_supply_annual.csv")
    for ind, lab, c in [("AICTE_ENGG_DD_PASSED", "Graduated", S[0]), ("AICTE_ENGG_DD_PLACED", "Placed on campus", S[1])]:
        t = g[g["indicator"] == ind].dropna(subset=["value"]).sort_values("ay_end_year")
        a1.plot(t["ay_end_year"], t["value"] / 1000, "o-", color=c, label=lab, ms=4)
    a1.set_ylabel("Students, thousands")
    a1.set_title("Engineering degree and diploma students (AICTE)", loc="left", fontsize=9)
    a1.set_ylim(0, None)
    a1.legend(loc="lower right")
    a1.set_xticks(range(2013, 2020), [f"{y - 1}-{y % 100:02d}" for y in range(2013, 2020)], rotation=30)
    _fresher_dots(a2)
    g26 = pd.read_csv(FORECASTS / "cs_graduate_supply_forecast.csv").set_index("year_ending").loc[2026]
    a2.axhspan(g26["low"] / 1000, g26["high"] / 1000, color="#eaf2fc", zorder=0)
    a2.text(2021.5, (g26["low"] + g26["high"]) / 2000, f"Computer engineering graduates in 2025-26,\nour forecast: {g26['low'] / 1000:.0f}-{g26['high'] / 1000:.0f}k", fontsize=7, color=ORD["600"], va="center")
    a2.set_title("Freshers hired by IT in a year: the counts disagree", loc="left", fontsize=9)
    a2.legend(loc="upper right", fontsize=6.8)
    finish(fig, "india", "graduate_supply_vs_fresher_hiring", "Graduates and fresher jobs, by who is counting",
           "AICTE statistics via AIU (A); Xpheno, TeamLease via Business Today/AIM (C); HAN Digital (D); company disclosures (B/C); fresher_hiring_estimates.csv.",
           "Each source counts something different, so do not join the dots. Vertical lines show ranges; hollow = estimate or plan. "
           "The coloured bars at FY27 are our forecast. " + CASE_KEY, "5, 20")


def _salary(ax):
    s = pd.read_csv(PROCESSED / "fresher_salary_real.csv")
    s = s[s["concept"].str.startswith("mass-recruiter")]
    for _, r in s.iterrows():
        mk = {"TCS": "o", "Infosys": "s", "TCS/Infosys": "D"}[r["employer"]]
        ax.plot([r["year"], r["year"]], [r["nominal_low"], r["nominal_high"]], color=S[0], lw=2)
        ax.plot(r["year"], r["nominal_high"], mk, color=S[0], ms=6)
        ax.plot([r["year"], r["year"]], [r["real_lpa_2025_prices"], r["real_lpa_2025_prices_high"]], color=S[1], lw=2)
        ax.plot(r["year"], r["real_lpa_2025_prices_high"], mk, color=S[1], mfc="white", mew=1.5, ms=6)
    ax.set_ylabel("Lakh rupees a year")
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.set_ylim(0, 11)
    ax.set_xlim(2005.5, 2027.5)
    ax.legend(handles=[Line2D([], [], color=S[0], marker="o", ls="none", label="On paper"),
                       Line2D([], [], color=S[1], marker="o", mfc="white", ls="none", label="After inflation, in 2025 prices"),
                       Line2D([], [], color=INK2, marker="o", ls="none", label="TCS"), Line2D([], [], color=INK2, marker="s", ls="none", label="Infosys"),
                       Line2D([], [], color=INK2, marker="D", ls="none", label="TCS and Infosys, range")], loc="upper right", fontsize=6.8, ncol=2)


def ch_salary(df):
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    _salary(ax)
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    sc = sc[sc["indicator"].str.startswith("Mass-recruiter fresher CTC, real (2025")]
    for i, (_, r) in enumerate(sc.iterrows()):
        x = 2026.85 + i * 0.2
        ax.plot([x, x], [r["p10"], r["p90"]], color=SCEN_COL[r["scenario"]], lw=3)
        ax.plot(x, r["p50"], "o", mfc="white", mec=SCEN_COL[r["scenario"]], ms=5)
    shade_forecast(ax, 2026.6, 2027.5, "Forecast")
    finish(fig, "india", "fresher_salary_real_vs_nominal", "First salary at the big IT firms, on paper and after inflation, 2007-2027",
           "Infosys filings (A, B); Business Today, People Matters, Analytics India Magazine (B/C; TCS 2007 traces to a Reddit post); World Bank CPI (A); IMF WEO Oct 2026 (CPI 2026-27).",
           "Each point comes from a separate source, so no line joins them. Hollow points show what the salary would buy in 2025 prices. "
           "The coloured bars at 2027 are our forecast after inflation. " + CASE_KEY, "10, 11")


def ch_gcc(df):
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    g = annual(df, "gcc_employees")
    ax.plot(g.index, g["value_num"], "o", color=S[0], ms=7, label="Counted by Zinnov and NASSCOM")
    for y, v in g["value_num"].items():
        ax.text(y, v + 0.08, f"{v:.2f}M", ha="center", fontsize=8)
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    sc = sc[sc["indicator"] == "GCC headcount in India"]
    for s, c in SCEN_COL.items():
        t = sc[sc["scenario"] == s]
        xs = [2026] + [int(p[2:]) for p in t["period"]]
        ax.plot(xs, [g["value_num"].iloc[-1]] + list(t["p50"]), "--", color=c, lw=1.5)
        ax.fill_between(xs, [g["value_num"].iloc[-1]] + list(t["p10"]), [g["value_num"].iloc[-1]] + list(t["p90"]), color=c, alpha=0.18)
        ax.text(2028.1, t["p50"].iloc[-1], CASE[s], color=INK, fontsize=7.5, va="center")
    for v, lab in [(3.0, "Others' forecast for 2030: 3.0M"), (3.5, "Others' forecast for 2030: 3.5M")]:
        ax.plot(2030, v, "D", mfc="white", mec=NEUTRAL, ms=6)
        ax.text(2030.12, v + 0.14, lab, fontsize=7, ha="right", va="center", color=INK2)
    shade_forecast(ax, 2026.2, 2030.4)
    ax.set_xlim(2023.5, 2030.5)
    ax.set_ylim(0, 4)
    ax.set_ylabel("Million people")
    ax.legend(loc="upper left")
    finish(fig, "india", "gcc_growth", "People working in global companies' India offices (GCCs)",
           "Zinnov-NASSCOM GCC landscape via Business Today and NASSCOM (B); 2030 projections via Careers360/PTI (C) and a NewsBytes headline (D); scenarios_2027.csv.",
           "NASSCOM's industry total includes GCCs from FY25, so do not add the two. Quess counts more offices and gets 3.025 million. "
           "Shaded bands show the middle 80% of our model runs for each case.", "7")


def ch_funding(df):
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.5, 6.2), sharex=True, gridspec_kw=dict(height_ratios=[2, 1]))
    inc = annual(df, "INC42_IN_FUNDING")["value_num"]
    trx = annual(df, "XS_STARTUP_FUNDING")["value_num"]
    a1.bar(inc.index - 0.18, inc, 0.34, color=S[0], label="Inc42", edgecolor="white", linewidth=1.5)
    a1.bar(trx.index + 0.18, trx, 0.34, color=S[1], label="Tracxn", edgecolor="white", linewidth=1.5)
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    now = sc[sc["period"] == "CY2026 (nowcast)"].iloc[0]
    a1.bar(2026 + 0.18, now["p50"], 0.34, color="white", edgecolor=S[1], hatch="//", linewidth=1.2, label="Tracxn, our estimate for all of 2026")
    f27 = sc[(sc["indicator"].str.startswith("Indian startup funding")) & (sc["period"] == "CY2027")]
    for i, (_, r) in enumerate(f27.iterrows()):
        x = 2026.85 + i * 0.15
        a1.plot([x, x], [r["p10"], r["p90"]], color=SCEN_COL[r["scenario"]], lw=3)
        a1.plot(x, r["p50"], "o", mfc="white", mec=SCEN_COL[r["scenario"]], ms=5)
    a1.axvspan(2025.6, 2027.5, color="#f2f2f2", zorder=0)
    a1.set_ylabel("Billion US dollars")
    a1.set_title("Money raised by Indian startups, from two trackers", loc="left")
    a1.legend(loc="upper right", fontsize=7)
    ff = annual(df, "FRED_FEDFUNDS_AVG")
    ff = ff[ff.index >= inc.index.min()]
    plot_status(a2, ff.index, ff["value_num"], ff["status"], S[0], "Effective fed funds, annual avg")
    a2.plot([2026, 2027], [ff["value_num"].iloc[-1], 4.6], "--", color=S[0])
    a2.plot(2027, 4.6, "o", mfc="white", mec=S[0])
    a2.text(2027, 4.75, "Fed's own forecast\nfor end-2027: 4.6%", fontsize=7, ha="center")
    a2.set_ylabel("% a year")
    a2.set_ylim(0, 6.5)
    a2.set_title("US interest rate (Federal Reserve)", loc="left")
    a2.set_xlim(inc.index.min() - 0.6, 2027.5)
    finish(fig, "india", "startup_funding_vs_fed", f"Indian startup funding and US interest rates, {inc.index.min()}-2027",
           "Inc42 (C); Tracxn via TechCrunch, MediaBrief (B/C); FRED FEDFUNDS (A); Fed SEP 9 Dec 2026 (A); scenarios_2027.csv.",
           "Gaps are years with no Inc42 figure, not zero. Across the nine years with figures the two barely move together, so this does not show that US rates drive "
           "Indian funding. The coloured bars at 2027 are our forecast. " + CASE_KEY, "8")


def ch_exports(df):
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    w = annual(df, "ict_services_exports_usd_wb")
    ax.plot(w.index, w["value_num"] / 1e9, "o-", color=S[0], ms=4, label="World Bank: tech and telecom services")
    n = annual(df, "nasscom_exports")
    n = n[~n["period"].str.contains("revised")]
    for y, r in n.iterrows():
        ax.plot(y, r["value_num"], "s", color=S[1], mfc=S[1] if r["status"] == "observed" else "white", mew=1.5, ms=5)
    ax.plot([], [], "s", color=S[1], mfc="white", label="NASSCOM: tech industry exports")
    rb = df[df["series_id"] == "sw_exports_total"]
    for _, r in rb.iterrows():
        ax.plot(int(r["period_end"][:4]), r["value_num"], "D", color=S[2], ms=5)
    ax.plot([], [], "D", color=S[2], label="RBI survey: software and IT-enabled services")
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    sc = sc[sc["indicator"].str.startswith("India ICT services exports")]
    last = w["value_num"].iloc[-1] / 1e9
    for s, c in SCEN_COL.items():
        t = sc[sc["scenario"] == s]
        xs = [2025, 2026, 2027]
        ax.plot(xs, [last] + list(t["p50"]), "--", color=c, lw=1.5)
        ax.fill_between(xs, [last] + list(t["p10"]), [last] + list(t["p90"]), color=c, alpha=0.18)
        ax.text(2027.1, t["p50"].iloc[-1], CASE[s], fontsize=7, va="center")
    shade_forecast(ax, 2025.5, 2027.9)
    ax.set_xlim(2009.5, 2028)
    ax.set_ylim(0, 290)
    ax.set_ylabel("Billion US dollars")
    ax.legend(loc="upper left", fontsize=7.5)
    finish(fig, "india", "software_exports", "Software and tech services India sells abroad, 2010-2027",
           "World Bank WDI BX.GSR.CCIS.CD (A); NASSCOM via IBEF/YourStory (B/C); RBI software exports survey (A); scenarios_2027.csv.",
           "Three ways of counting, shown separately. Fiscal years sit at the year they end. Hollow squares are NASSCOM's estimates. "
           "Shaded bands show the middle 80% of our model runs for each case.", "6")


def ch_unemployment(df):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.6), gridspec_kw=dict(width_ratios=[1.6, 1]))
    ilo = annual(df, "youth_ur_15_24_ilo_model")
    a1.plot(ilo.index, ilo["value_num"], color=S[0], lw=1.8, label="Ages 15-24, ILO estimate")
    for sid, lab, c in [("plfs_ur_youth_us_rural_urban_total", "Ages 15-29, government survey, all India", S[1]),
                        ("plfs_ur_youth_us_urban_total", "Ages 15-29, government survey, cities", S[2])]:
        t = df[df["series_id"] == sid].sort_values("period_end")
        a1.plot(pd.to_datetime(t["period_end"]).dt.year + 0.5 - 1 + 0.5, t["value_num"], "o-", color=c, ms=4, lw=1.4, label=lab)
    m = df[df["series_id"] == "plfs_monthly_ur_cws_youth_15_29_urban_person"].sort_values("period_start")
    xm = pd.to_datetime(m["period_start"]).dt.year + (pd.to_datetime(m["period_start"]).dt.month - 0.5) / 12
    a1.plot(xm, m["value_num"], "s", color=S[3], ms=4, label="Ages 15-29, cities, monthly survey (2026)")
    a1.set_ylabel("Unemployment rate, %")
    a1.set_ylim(0, max(30, float(ilo["value_num"].max()) * 1.1))
    a1.set_xlim(2009.5, 2027.2)
    a1.legend(loc="lower left", fontsize=6.8)
    a1.set_title("Young people (compare each line only with itself)", loc="left", fontsize=9)
    e = df[df["series_id"] == "PLFS_ENGG_UR_AGE"].reset_index(drop=True)
    labels = [n.split("age")[-1].strip(" ,") if "age" in n.lower() else n[-12:] for n in e["series_name"]]
    a2.barh(range(len(e)), e["value_num"], color=S[0], height=0.6)
    a2.set_yticks(range(len(e)), [textwrap.shorten(lab, 22) for lab in labels])
    for i, v in enumerate(e["value_num"]):
        a2.text(v + 0.5, i, f"{v:.1f}%", va="center", fontsize=7)
    a2.set_xlabel("Unemployment rate, %")
    a2.set_title("People with an engineering degree, by age, 2025", loc="left", fontsize=9)
    a2.invert_yaxis()
    finish(fig, "india", "youth_graduate_unemployment", "Unemployment among young people and engineers in India",
           "World Bank WDI / ILO modelled (A); MoSPI PLFS annual reports (A) and monthly bulletins (A); PLFS CY2025 unit-data tabulation by Avanti Fellows (B).",
           "The yearly survey asks about the past year and the monthly one about the past week, so their rates differ. The survey before 2017 was a different one. "
           "The engineering bars rest on small samples.", "9, 20")


def ch_naukri(df):
    rows = [("All office jobs", "NJS_ALL_2026", "NJS_ALL_OCTNOV26"), ("AI/ML roles", "NJS_AIML_2026", "NJS_AIML_OCTNOV26"),
            ("AI/ML roles within IT", "NJS_AIML_IT_2026", None), ("IT services", "NJS_IT_2026", "NJS_IT_OCTNOV26"),
            ("Freshers (0-3 years, all sectors)", "NJS_FRESH_2026", "NJS_FRESH_OCTNOV26"), ("Global companies' offices (GCCs)", "NJS_GCC_2026", "NJS_GCC_OCTNOV26"),
            ("13+ years experience", None, "NJS_SENIOR_OCTNOV26")]
    val = lambda sid: float(df[df["series_id"] == sid]["value_num"].iloc[0]) if sid and (df["series_id"] == sid).any() else np.nan
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    y = np.arange(len(rows))
    a = [val(r[1]) for r in rows]
    b = [val(r[2]) for r in rows]
    ax.barh(y - 0.19, a, 0.36, color=S[0], label="Jan-Nov 2026 vs 2025", edgecolor="white", linewidth=1.5)
    ax.barh(y + 0.19, b, 0.36, color=S[1], label="Oct-Nov 2026 vs 2025", edgecolor="white", linewidth=1.5)
    for yi, (va, vb) in enumerate(zip(a, b)):
        for v, off in ((va, -0.19), (vb, 0.19)):
            if not np.isnan(v):
                ax.text(v + (0.6 if v >= 0 else -0.6), yi + off, f"{v:+.0f}%" if v else "0%", va="center", ha="left" if v >= 0 else "right", fontsize=7)
    ax.axvline(0, color=INK2, lw=0.8)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(-8.5, 32)
    ax.set_xlabel("Change in job ads from a year earlier, %")
    ax.legend(loc="lower right")
    finish(fig, "india", "ai_ml_vs_it_postings", "Job ads in India in 2026: AI is rising, IT services are flat",
           "Naukri JobSpeak via NewKerala/ANI (B) and The Morning Voice (C).",
           "Ads and recruiter activity on one website (Naukri), not people hired. Campus hiring is not included. 'Flat' and 'largely unchanged' are drawn as 0%.", "12, 22")


def ch_geo(df):
    rows = [("Bengaluru (share of offices)", 34, 39), ("Hyderabad (share of staff)", 20, 20), ("Pune (share of space rented)", 15, 20)]
    fig, ax = plt.subplots(figsize=(8.5, 3.4))
    for i, (lab, lo, hi) in enumerate(rows):
        ax.barh(i, hi, color=S[0], height=0.5, alpha=0.35)
        ax.barh(i, lo, color=S[0], height=0.5)
        ax.text(hi + 0.6, i, f"{lo}-{hi}%" if lo != hi else f"{lo}%", va="center", fontsize=8)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 50)
    ax.set_xlabel("% (the lighter part is the top of a reported range)")
    finish(fig, "india", "gcc_geographic_distribution", "Where global companies put their India offices (GCCs)",
           "JLL India, Telangana Socio-Economic Outlook 2026, Govt of Karnataka, all via Flexiple (C).",
           "The three shares measure different things, so do not add them up. From a weaker source (graded C): a rough guide only.", "21")


def sector_level(rating: str) -> int:
    """'Medium-high: big campus drives still run' -> 5, on a scale from 1 (very low) to 6 (high)."""
    r = rating.lower()
    for words, level in ((("high",), 6), (("medium-high",), 5), (("medium-low", "low-medium", "low to moderate", "moderate to low"), 3),
                         (("very low",), 1), (("low",), 2), (("medium", "moderate"), 4)):
        if r.startswith(words):
            return level
    raise ValueError(rating)


def ch_sector_chances():
    """Our rating of how easily a fresher gets in, read from the table in sectors/README.md ("Medium: the one thing to know")."""
    rows = [[c.strip() for c in l.strip("|\n").split("|")] for l in (VIS.parent / "sectors" / "README.md").read_text(encoding="utf-8").splitlines()
            if l.startswith("|") and "README.md)" in l]
    d = sorted(((sector_level(r[1]), r[0], r[1].split(": ", 1)[1]) for r in rows), key=lambda t: -t[0])
    fig, ax = plt.subplots(figsize=(9, 7.2))
    for i, (level, _, note) in enumerate(d):
        ax.barh(i, level, 0.62, color=S[0])
        ax.text(level + 0.12, i, note, va="center", fontsize=9, color=INK2, bbox=dict(fc="white", ec="none", pad=1.5))
    ax.set_yticks(range(len(d)), [t[1] for t in d], fontsize=9.5, color=INK)
    ax.set_xticks(range(1, 7), ["very low", "low", "low to\nmedium", "medium", "medium\nto high", "high"], fontsize=9)
    ax.set_xlim(0, 8.5)
    ax.set_ylim(len(d) - 0.4, -0.6)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    finish(fig, "sectoral", "sector_chances", "Where can a fresher get in? Our judgement, sector by sector",
           "sectors/README.md, where each sector has a page with its evidence.",
           "For a typical new BTech computer science graduate. These are ratings based on evidence, not measurements.", "9")


# ---------------------------------------------------------------------------------------------
# Structural breaks and events
# ---------------------------------------------------------------------------------------------
PLAIN_EVENT = {
    "GE01": "US interest rates cut to zero", "GE03": "US hints at less easy money; rupee falls", "GE05": "US interest rates start to rise", "GE06": "US tightens work visas",
    "GE08": "US interest rates cut", "GE09": "COVID-19", "GE10": "Easy money and a tech boom", "GE12": "US interest rates rise fast", "GE13": "US limits exports of advanced chips",
    "GE14": "ChatGPT comes out", "GE16": "Big Tech layoffs", "GE17": "Rates cut in the US, Europe and India", "GE18": "US tariffs on India, up to 50%", "GE19": "US asks $100,000 for new H-1B visas",
    "GE20": "Proposed US tax on outsourcing (HIRE Act)", "GE21": "US Supreme Court tariff ruling; India-US interim deal", "GE22": "Middle East war closes the Strait of Hormuz",
    "GE23": "Rates rise again in the US, Europe and India", "GE24": "Building boom in AI data centres", "GE25": "Rupee keeps falling", "GE30": "AI coding tools become agents",
    "IE01": "Indian IT firms shrink (FY24)", "IE02": "Indian IT hiring boom", "IE03": "Firms grow without hiring much", "IE04": "NASSCOM starts counting GCCs", "IE06": "Ban on real-money games",
    "IE07": "Global companies' offices (GCCs) expand", "IE09": "India's interest rates rise", "IE10": "Jobs survey goes monthly; new GDP and price series", "IE11": "H-1B lottery favours higher pay",
    "IE13": "Digital public services (Aadhaar, UPI)", "IE17": "IL&FS default; loans dry up", "IP03": "Startup India", "IP05": "Rs 500 and 1,000 notes withdrawn", "IP08": "Incentives for making IT hardware (PLI 2.0)",
    "IP12": "Rules for the privacy law (DPDP)", "IP14": "Research and innovation fund (RDI)", "IP16": "Union Budget 2026-27: tech measures", "IP17": "Union Budget 2025-26: plan for GCCs", "IP18": "States' GCC policies",
    "IP19": "Jobs survey: monthly and quarterly results", "IP20": "New GDP series", "IP21": "New price index", "F01": "US central bank expects higher rates", "F02": "Privacy law fully in force",
    "F03": "Strait of Hormuz reopens (IMF's assumption)"}


def ch_event_timeline():
    ev = pd.read_csv(PROCESSED / "event_impact_matrix.csv")
    ev["start"] = ev["date"].map(event_start)
    ev = ev.dropna(subset=["start"])
    ev = ev[ev["start"] >= pd.Timestamp("2008-01-01")]
    # keep all global/India/forecast events; of the policy timeline keep verified-date policies and data breaks
    keep_ip = ev["event_id"].str.startswith("IP") & (ev["confidence"] != "INSUFFICIENT EVIDENCE")
    ev = ev[~ev["event_id"].str.startswith("IP") | keep_ip]

    def lane(r):
        if r["event_scope"] == "forecast":
            return "Assumed for 2027"
        if "Measurement" in str(r["event_category"]):
            return "Changes in how things are counted"
        if r["event_scope"] in ("indian", "sectoral"):
            return "India: policy, companies, sectors"
        return "Global events"
    ev["lane"] = ev.apply(lane, axis=1)
    lanes = ["Global events", "India: policy, companies, sectors", "Changes in how things are counted", "Assumed for 2027"]
    rows = []
    for ln in lanes:
        rows.append(("lane", ln, None))
        for _, r in ev[ev["lane"] == ln].sort_values("start").iterrows():
            rows.append(("ev", ln, r))
    fig, ax = plt.subplots(figsize=(10, 0.15 * len(rows) + 1.6))
    ax.axvspan(CUTOFF + pd.Timedelta(days=1), pd.Timestamp("2028-12-31"), color="#f2f2f2", zorder=0)
    for i, (kind, ln, r) in enumerate(rows):
        if kind == "lane":
            ax.text(pd.Timestamp("2008-02-01"), i, ln.upper(), fontsize=7.5, fontweight="bold", va="center", color=INK)
            ax.axhline(i - 0.6, color=GRID, lw=0.8)
            continue
        c = CONF_COL.get(r["confidence"], "#d0d0d0")
        ax.plot(r["start"], i, "o", ms=5.5, color=c, mec=INK2 if r["confidence"] == "INSUFFICIENT EVIDENCE" else c)
        lab = textwrap.shorten(f"{r['event_id']}  {PLAIN_EVENT.get(r['event_id'], r['event'])}", 70)
        right = r["start"] < pd.Timestamp("2017-01-01")
        ax.text(r["start"] + pd.Timedelta(days=75 if right else -75), i, lab, fontsize=6.3, va="center",
                ha="left" if right else "right", color=INK)
    ax.set_ylim(len(rows) - 0.4, -1.2)
    ax.set_yticks([])
    ax.text(pd.Timestamp("2027-01-20"), -0.9, "Forecast", fontsize=7, color=INK2)
    ax.set_xlim(pd.Timestamp("2008-01-01"), pd.Timestamp("2028-12-31"))
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.legend(handles=[Line2D([], [], marker="o", ls="none", color=c, mec=INK2 if k.startswith("INSUFF") else c, label="not enough evidence" if k.startswith("INSUFF") else k.lower())
                       for k, c in CONF_COL.items()], loc="lower left", ncol=4, fontsize=7, title="How sure we are that it affected jobs",
              title_fontsize=7, bbox_to_anchor=(0, -0.08 - 2.5 / len(rows)))
    finish(fig, "structural_breaks", "event_timeline", "World events, Indian policy and changes in the data, 2008-2027",
           "data/processed/event_impact_matrix.csv (global_events.csv, india_policy_timeline.csv, research notes).",
           "Each dot marks when an event started. The colour shows how sure we are that it affected jobs for CS graduates, not whether it happened. "
           "Indian policies with unverified dates or effects are left out here. Look up the code of any event in the data file for its full name, evidence and source.", "16, 17")


PLAIN_SERIES = {"India ICT services exports": "Tech services exports", "India services exports": "All services exports", "Infosys headcount": "Infosys staff",
                "Cognizant headcount": "Cognizant staff", "Wipro headcount": "Wipro staff", "Computer engineering enrolment": "Computer engineering students",
                "Computer engineering graduates": "Computer engineering graduates", "India venture funding": "Startup funding (Bain)",
                "India venture deals": "Number of startup deals (Bain)", "NASSCOM net additions": "Jobs added by the industry",
                "Indian startup funding": "Startup funding (Inc42)"}


def plain_series(label: str) -> str:
    return next(v for k, v in PLAIN_SERIES.items() if label.startswith(k))


def ch_before_after():
    sb = pd.read_csv(OUTPUTS / "structural_breaks.csv")
    t = sb[(sb["test"].str.startswith("Before/after (Welch")) & (sb["candidate_break"].astype(str) == "2023")]
    t = t[t["label"].str.contains("log")]
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    y = np.arange(len(t))
    ax.barh(y - 0.19, t["pre_mean"], 0.36, color=S[0], label="4 years before 2023", edgecolor="white", linewidth=1.5)
    ax.barh(y + 0.19, t["post_mean"], 0.36, color=S[1], label="2023 onward", edgecolor="white", linewidth=1.5)
    for yi, (_, r) in enumerate(t.iterrows()):
        ax.text(max(r["pre_mean"], r["post_mean"]) + 0.4, yi, f"p = {r['p_value']:.2f}" if pd.notna(r["p_value"]) else "one year only", va="center", fontsize=7, color=INK2)
    ax.axvline(0, color=INK2, lw=0.8)
    ax.set_yticks(y, [plain_series(l) for l in t["label"]])
    ax.invert_yaxis()
    ax.set_xlabel("Average growth a year, % (approximate)")
    ax.set_xlim(min(0, t["post_mean"].min()) - 1, max(t["pre_mean"].max(), t["post_mean"].max()) + 4)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2)
    finish(fig, "structural_breaks", "before_after_2023", "Before and after 2023: exports kept growing, staff numbers stalled",
           "World Bank WDI (A); company headcounts via StockAnalysis/Business Today (B/C); structural_breaks.csv.",
           "p is how often a gap this big would turn up by luck alone. With only 3 or 4 years after 2023 (one for students and graduates), none of these gaps passes "
           "our strict test. A gap does not show what caused it.", "18")


# ---------------------------------------------------------------------------------------------
# Forecasts
# ---------------------------------------------------------------------------------------------
def _fan(ax, hist_x, hist_y, hist_status, sc, xmap, unit_div=1.0, color_hist=S[0], hist_line=True):
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(nbins=5, integer=True))
    plot_status(ax, hist_x, np.asarray(hist_y) / unit_div, hist_status, color_hist, line=hist_line)
    lastx, lasty = hist_x[-1], hist_y[-1] / unit_div
    # spread end labels so they never overlap
    ends = {s: sc[sc["scenario"] == s]["p50"].iloc[-1] / unit_div for s in SCEN_COL if (sc["scenario"] == s).any()}
    allv = list(np.asarray(hist_y, float) / unit_div) + list(sc["p10"] / unit_div) + list(sc["p90"] / unit_div)
    gap = 0.07 * (np.nanmax(allv) - np.nanmin(allv) + 1e-9)
    order = sorted(ends, key=ends.get)
    pos = {}
    for k, sname in enumerate(order):
        pos[sname] = ends[sname] if k == 0 else max(ends[sname], pos[order[k - 1]] + gap)
    for s, c in SCEN_COL.items():
        t = sc[sc["scenario"] == s]
        if t.empty:
            continue
        xs = [lastx] + [xmap(p) for p in t["period"]]
        ax.plot(xs, [lasty] + list(t["p50"] / unit_div), "--", color=c, lw=1.5)
        ax.fill_between(xs, [lasty] + list(t["p10"] / unit_div), [lasty] + list(t["p90"] / unit_div), color=c, alpha=0.18)
        ax.text(xs[-1] + 0.1, pos[s], CASE[s], fontsize=7, va="center")


def ch_fans(df):
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    fy = lambda per: int(per[2:6])
    specs = []
    na = p[(p["indicator"] == "nasscom_net_additions") & (p["panel_year"] >= 2021)].sort_values("panel_year")
    specs.append(("fan_nasscom_net_additions", "Jobs added by India's tech industry: past years and our forecast", na["panel_year"].tolist(),
                  na["value"].tolist(), na["status"].tolist(), sc[sc["indicator"] == "NASSCOM IT-BPM net headcount additions"], fy, 1000,
                  "Thousand people", "NASSCOM via press (B; FY25 graded D). Forecast = FY26 staff x revenue growth x staff growth per 1% of revenue."))
    top = sc[sc["indicator"].str.startswith("Top-5")]
    hist = {2024: -62222, 2025: 14117, 2026: -5873}
    specs.append(("fan_top5_net_additions", "Jobs added by the largest Indian IT firms: past years and our forecast", list(hist), list(hist.values()),
                  ["estimated"] * 3, top, fy, 1000, "Thousand people (below zero = fewer staff)",
                  "Past years add up what TCS, Infosys, Wipro and HCLTech reported. FY27 = the first half as reported (19,398, with Tech Mahindra) plus our forecast for the second half."))
    xp = sc[sc["indicator"].str.contains("Xpheno") & sc["period"].str.startswith("FY")]
    specs.append(("fan_fresher_hiring_xpheno", "Freshers hired by the IT sector, as counted by Xpheno, and our forecast", [2022, 2025, 2026],
                  [600000, 120000, 120000], ["estimated", "estimated", "projected"], xp, fy, 1000, "Thousand freshers",
                  "Xpheno via Business Today (B/C); it has not published its method. FY26 is Xpheno's own forecast."))
    g = annual(df, "gcc_employees")
    specs.append(("fan_gcc_headcount", "People working in global companies' India offices (GCCs), and our forecast", g.index.tolist(), g["value_num"].tolist(), g["status"].tolist(),
                  sc[sc["indicator"] == "GCC headcount in India"], fy, 1, "Million people", "Zinnov-NASSCOM via Business Today (B)."))
    trx = annual(df, "XS_STARTUP_FUNDING")
    now = sc[sc["period"] == "CY2026 (nowcast)"].iloc[0]
    specs.append(("fan_startup_funding", "Money raised by Indian startups, as counted by Tracxn, and our forecast", trx.index.tolist() + [2026],
                  trx["value_num"].tolist() + [now["p50"]], trx["status"].tolist() + ["projected"],
                  sc[sc["indicator"].str.startswith("Indian startup funding") & (sc["period"] == "CY2027")], lambda per: 2027, 1, "Billion US dollars",
                  "Tracxn via TechCrunch (B); 2026 is our estimate from January-September data."))
    w = annual(df, "ict_services_exports_usd_wb")
    w = w[w.index >= 2016]
    specs.append(("fan_ict_exports", "Tech services India sells abroad: past years and our forecast", w.index.tolist(), (w["value_num"] / 1e9).tolist(),
                  w["status"].tolist(), sc[sc["indicator"].str.startswith("India ICT services exports")], lambda per: int(per[2:]), 1, "Billion US dollars",
                  "World Bank (A)."))
    sal = pd.read_csv(PROCESSED / "fresher_salary_real.csv")
    sal = sal[sal["employer"] == "TCS"].sort_values("year")
    specs.append(("fan_fresher_real_salary", "First salary at TCS after inflation: past years and our forecast", sal["year"].tolist(),
                  sal["real_lpa_2025_prices"].tolist(), sal["status"].tolist(),
                  sc[sc["indicator"].str.startswith("Mass-recruiter fresher CTC, real (2025")], lambda per: 2027, 1, "Lakh rupees a year, 2025 prices",
                  "Business Today, People Matters (B/C); prices from the World Bank and IMF. Points come from separate reports, so no line joins them."))
    for name, title, hx, hy, hs, t, xmap, div, ylab, src in specs:
        fig, ax = plt.subplots(figsize=(8.5, 4.4))
        _fan(ax, hx, hy, hs, t, xmap, div, hist_line=name not in ("fan_fresher_real_salary", "fan_fresher_hiring_xpheno"))
        x0 = max(hx) + 0.5 if name not in ("fan_startup_funding",) else 2026.5
        shade_forecast(ax, max(hx) + 0.3, max([xmap(p_) for p_ in t["period"]]) + 0.9)
        ax.axhline(0, color=NEUTRAL, lw=0.8)
        ax.set_ylabel(ylab)
        ax.set_xlim(min(hx) - 0.5, max([xmap(p_) for p_ in t["period"]]) + 1.0)
        status_legend(ax, "best")
        finish(fig, "forecasts", name, title, src + " Forecast: data/forecasts/scenarios_2027.csv.",
               "Each band shows the middle 80% of our model runs for that case: how much our assumptions matter, not how likely the case is. " + STATUS_NOTE, "19")


def _overview_axes(axs, sc):
    items = [("NASSCOM IT-BPM net headcount additions", "FY2027", 1000, "Jobs added by the industry, FY27 (thousand)"),
             ("Top-5 Indian IT", "FY2027", 1000, "Jobs added by the top five IT firms, FY27 (thousand)"),
             ("IT-sector fresher hiring - Xpheno", "FY2027", 1000, "Freshers hired by the IT sector, FY27 (thousand)"),
             ("GCC headcount in India", "FY2027", 1, "People in GCCs, FY27 (million)"),
             ("Indian startup funding", "CY2027", 1, "Startup funding, 2027 (billion US dollars)"),
             ("India ICT services exports", "CY2027", 1, "Tech services sold abroad, 2027 (billion US dollars)"),
             ("NASSCOM tech export revenue", "FY2027", 1, "Tech industry exports, FY27 (billion US dollars)"),
             ("Mass-recruiter fresher CTC, real change", "CY2027", 1, "First salary after inflation, change in 2027 (%)")]
    for ax, (ind, per, div, lab) in zip(axs.flat, items):
        t = sc[sc["indicator"].str.startswith(ind) & (sc["period"] == per)]
        for i, s in enumerate(["conservative", "base", "optimistic"]):
            r = t[t["scenario"] == s]
            if r.empty:
                continue
            r = r.iloc[0]
            ax.plot([r["p10"] / div, r["p90"] / div], [i, i], color=SCEN_COL[s], lw=4, solid_capstyle="round")
            ax.plot(r["p50"] / div, i, "o", mfc="white", mec=SCEN_COL[s], mew=1.8, ms=7)
            ax.text(r["p50"] / div, i + 0.32, f"{r['p50'] / div:,.3g}", ha="center", fontsize=7)
        ax.set_yticks([0, 1, 2], list(CASE.values()))
        ax.set_ylim(-0.6, 2.7)
        ax.set_title(lab, loc="left", fontsize=8.5)
        ax.grid(axis="y", visible=False)
        if "change" in lab:
            ax.axvline(0, color=NEUTRAL, lw=0.8)
        conf = t["confidence"].iloc[0] if len(t) else ""
        ax.text(1.0, -0.55, f"how sure we are: {conf.lower()}", transform=ax.get_yaxis_transform(), ha="right", fontsize=6.5, color=INK2)


def ch_overview():
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    fig, axs = plt.subplots(4, 2, figsize=(9.2, 9.0))
    _overview_axes(axs, sc)
    finish(fig, "forecasts", "scenarios_2027_overview", "Three ways 2027 could go (our forecast)",
           "data/forecasts/scenarios_2027.csv. Assumptions come from the IMF (Oct 2026), the RBI and the US Fed (Dec 2026), NASSCOM, Naukri and company plans for FY27.",
           "Dot = middle result; bar = middle 80% of 20,000 model runs for each case. This is our own work, not any institution's forecast.", "19",
           subtitle=CASE_KEY + " FY27 runs from April 2026 to March 2027.")


# ---------------------------------------------------------------------------------------------
# Evaluation charts
# ---------------------------------------------------------------------------------------------
def ch_eval_scorecard():
    sc = pd.read_csv(EVALS / "research_quality" / "scorecard_scores.csv")
    dims = list(dict.fromkeys(sc["dimension"]))
    fig, ax = plt.subplots(figsize=(8.5, 3.8))
    means = sc.groupby("dimension")["score_1_to_5"].mean()
    for i, d in enumerate(dims):
        ax.barh(i, means[d], color=S[0], height=0.55)
        pts = sc[sc["dimension"] == d]["score_1_to_5"]
        jitter = np.linspace(-0.18, 0.18, len(pts))
        ax.plot(pts.values + 0, i + jitter, "o", ms=3.5, mfc="white", mec=INK2, mew=0.8)
        ax.text(5.08, i, f"{means[d]:.2f}", va="center", fontsize=9, fontweight="bold")
    ax.set_yticks(range(len(dims)), dims)
    ax.invert_yaxis()
    ax.set_xlim(0, 5.4)
    ax.set_xticks([1, 2, 3, 4, 5], ["1 poor", "2 weak", "3 adequate", "4 good", "5 fully met"])
    ax.set_xlabel("Average score (bar) and the score for each question (dots)")
    finish(fig, "evals", "research_quality_scorecard", f"How good is this research? We give it {sc['score_1_to_5'].mean():.2f} out of 5",
           "evaluations/research_quality/research_quality_scorecard.md (scorecard_scores.csv).",
           "We scored ourselves on 38 questions and tried to be strict. How we report things scores higher than the evidence behind them.")


def ch_eval_grades():
    cov = pd.read_csv(EVALS / "source_quality" / "source_coverage_matrix.csv")
    cov = cov[cov["topic"] != "ALL (distinct URLs)"].sort_values("total_sources")
    grades = [("grade_A_sources", "A: official data, company filings", "#0e3d7e"), ("grade_B_sources", "B: research, major newspapers", "#1b64be"),
              ("grade_C_sources", "C: second-hand", "#338ced"), ("grade_D_sources", "D: not verified", "#84b9f3")]
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    left = np.zeros(len(cov))
    for col, lab, c in grades:
        v = cov[col].fillna(0).to_numpy() if col in cov else np.zeros(len(cov))
        ax.barh(cov["topic"], v, left=left, color=c, label=lab, edgecolor="white", linewidth=2, height=0.65)
        left += v
    for i, t in enumerate(left):
        ax.text(t + 1, i, f"{int(t)}", va="center", fontsize=7.5)
    ax.set_xlabel("Number of sources (one source can count for several topics)")
    ax.legend(loc="lower right", fontsize=7.5)
    tot = pd.read_csv(EVALS / "source_quality" / "source_coverage_matrix.csv").set_index("topic").loc["ALL (distinct URLs)"]
    finish(fig, "evals", "source_grade_mix", "How good are the sources, topic by topic?",
           "evaluations/source_quality/source_coverage_matrix.csv (built from research/source_registry/source_registry.csv).",
           f"{int(tot['total_sources'])} different sources: A {int(tot.get('grade_A_sources', 0))}, B {int(tot.get('grade_B_sources', 0))}, "
           f"C {int(tot.get('grade_C_sources', 0))}, D {int(tot.get('grade_D_sources', 0))}. Some sources in the event and policy lists have no grade.")


def ch_eval_backtest():
    bt = pd.read_csv(FORECASTS / "forecast_backtesting.csv")
    bt = bt[bt["horizon"] == 1]
    models = ["naive", "drift", "linear_trend_log", "ets_damped_log", "arima110_drift_log", "mean"]
    mcol = {"naive": NEUTRAL, "drift": S[0], "linear_trend_log": S[1], "ets_damped_log": S[2], "arima110_drift_log": S[3], "mean": S[6]}
    series = list(dict.fromkeys(bt["label"]))
    called = {"naive": "same as last year", "drift": "usual yearly change", "linear_trend_log": "straight line", "ets_damped_log": "fading trend",
              "arima110_drift_log": "ARIMA", "mean": "long-run average"}
    fig, axs = plt.subplots(2, 4, figsize=(11, 5.8))
    for ax, lab in zip(axs.flat, series):
        t = bt[bt["label"] == lab].set_index("model")
        ms = [m for m in models if m in t.index]
        metric = "MAPE_pct" if t["MAPE_pct"].notna().any() else "MAE"
        vals = [t.loc[m, metric] / (1000 if metric == "MAE" else 1) for m in ms]
        ax.barh(range(len(ms)), vals, color=[mcol[m] for m in ms], height=0.6)
        nv = t.loc["naive", metric] / (1000 if metric == "MAE" else 1)
        ax.axvline(nv, color=INK, lw=1, ls=":")
        for i, v in enumerate(vals):
            ax.text(v, i, f" {v:.1f}", va="center", fontsize=6.5)
        ax.set_yticks(range(len(ms)), [called[m] for m in ms], fontsize=7)
        ax.invert_yaxis()
        ax.set_title(plain_series(lab) + ("\n(very few years)" if "TINY" in lab else ""), loc="left", fontsize=8.5)
        ax.set_xlabel("Average miss, %" if metric == "MAPE_pct" else "Average miss, thousand people", fontsize=7)
        ax.set_xlim(0, max(vals) * 1.3)
    for ax in axs.flat[len(series):]:
        ax.axis("off")
    axs.flat[-1].text(0, 0.5, "Dotted line: the simplest\nguess, that next year will\nbe the same as this year.\n\nA shorter bar beats it.\n\nEach test predicts one\nyear ahead, using only\nthe years before it.",
                      fontsize=8, color=INK2, va="center")
    finish(fig, "evals", "forecast_backtest_vs_baseline", "Do clever models beat a simple guess? Rarely, with so few years of data",
           "data/forecasts/forecast_backtesting.csv. Each test uses at least 6 earlier years (3 where there are very few).",
           "Shorter bars are better. The two charts marked 'very few years' rest on only 2 or 3 tests each, so treat them as examples.")


def ch_eval_confidence():
    fd = pd.read_csv(EVALS / "research_quality" / "key_findings_confidence.csv")
    lvl = {"HIGH": 4, "MODERATE": 3, "LOW": 2, "INSUFFICIENT EVIDENCE": 1}
    fd = fd.assign(level=fd["confidence"].map(lvl)).sort_values("level", ascending=False, kind="stable").reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(10, 7.4))
    for i, r in fd.iterrows():
        unknown = r["level"] == 1
        ax.barh(i, r["level"], 0.62, color="white" if unknown else CONF_COL[r["confidence"]], edgecolor=NEUTRAL if unknown else CONF_COL[r["confidence"]],
                hatch="//" if unknown else None)
    ax.set_yticks(range(len(fd)), fd["in_plain_words"], fontsize=9.5, color=INK)
    ax.set_ylim(len(fd) - 0.4, -0.6)
    ax.set_xlim(0, 4.15)
    ax.set_xticks([1, 2, 3, 4], ["we can't tell", "low", "moderate", "high"], fontsize=9.5)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    finish(fig, "evals", "confidence_by_finding", "How sure are we of each finding?",
           "key_findings_confidence.csv, which has the exact wording and the reason for each rating.",
           "A rating is about the strength of the evidence. The last two are claims people make that the data can't show.")


# ---------------------------------------------------------------------------------------------
# README dashboard
# ---------------------------------------------------------------------------------------------
def ch_dashboard_detailed(df):
    fig, axs = plt.subplots(2, 3, figsize=(10, 6.4))
    ch_rev_vs_hc(axs[0, 0])
    axs[0, 0].set_title("1. Revenue grows faster than staff", loc="left", fontsize=8.5)
    axs[0, 0].legend(fontsize=6.5, loc="upper right")
    _fresher_dots(axs[0, 1], add_forecast=True)
    axs[0, 1].set_title("2. Freshers hired by IT: the counts disagree", loc="left", fontsize=8.5)
    axs[0, 1].legend(fontsize=5.8, loc="upper center", bbox_to_anchor=(0.55, 1.0))
    _salary(axs[0, 2])
    axs[0, 2].set_title("3. First salary: flat, but worth less", loc="left", fontsize=8.5)
    axs[0, 2].legend(handles=[Line2D([], [], color=S[0], marker="o", ls="none", label="on paper"),
                              Line2D([], [], color=S[1], marker="o", mfc="white", ls="none", label="after inflation, 2025 prices")], fontsize=6.5)
    ax = axs[1, 0]
    f = pd.read_csv(PROCESSED / "fresher_hiring_estimates.csv")
    sup = pd.read_csv(FORECASTS / "cs_graduate_supply_forecast.csv")
    now, nxt = sup[sup["status"] == "observed"].iloc[-1], sup.iloc[-1]
    six = pd.read_csv(FORECASTS / "firm_fresher_forecast.csv").drop_duplicates("firm")["fy26_joined"].sum() / 1000
    bars = [(f"CS engineering graduates\n{now['academic_year']}", now["graduates"] / 1000, now["graduates"] / 1000, S[0]),
            (f"CS engineering graduates\n{nxt['academic_year']} (forecast)", nxt["low"] / 1000, nxt["high"] / 1000, S[0]),
            ("Freshers hired by IT, FY26\n(two counts)", 120, 175, S[1]), ("At the six largest\nIndian IT firms, FY26", six, six, S[1])]
    for i, (lab, lo, hi, c) in enumerate(bars):
        ax.barh(i, lo, color=c, height=0.55)
        if hi > lo:
            ax.barh(i, hi - lo, left=lo, color=c, alpha=0.35, height=0.55)
        ax.text(hi + 5, i, f"{lo:.0f}" + (f"-{hi:.0f}k" if hi > lo else "k"), va="center", fontsize=7)
    ax.set_yticks(range(len(bars)), [b[0] for b in bars], fontsize=6.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 580)
    ax.set_xlabel("thousands (hiring covers all degrees)", fontsize=7)
    ax.set_title("4. CS graduates and fresher jobs", loc="left", fontsize=8.5)
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    na = p[(p["indicator"] == "nasscom_net_additions") & (p["panel_year"] >= 2021)].sort_values("panel_year")
    _fan(axs[1, 1], na["panel_year"].tolist(), na["value"].tolist(), na["status"].tolist(),
         sc[sc["indicator"] == "NASSCOM IT-BPM net headcount additions"], lambda per: int(per[2:6]), 1000)
    axs[1, 1].axvspan(2026.3, 2029, color="#f2f2f2", zorder=0)
    axs[1, 1].set_xlim(2020.5, 2029)
    axs[1, 1].set_ylabel("thousand", fontsize=7)
    axs[1, 1].set_title("5. Jobs added, with our forecast", loc="left", fontsize=8.5)
    w = annual(df, "ict_services_exports_usd_wb")
    w = w[w.index >= 2016]
    _fan(axs[1, 2], w.index.tolist(), (w["value_num"] / 1e9).tolist(), w["status"].tolist(),
         sc[sc["indicator"].str.startswith("India ICT services exports")], lambda per: int(per[2:]), 1)
    axs[1, 2].axvspan(2025.3, 2028.2, color="#f2f2f2", zorder=0)
    axs[1, 2].set_xlim(2015.5, 2028.4)
    axs[1, 2].set_ylabel("billion US dollars", fontsize=7)
    axs[1, 2].set_title("6. Tech exports, with our forecast", loc="left", fontsize=8.5)
    finish(fig, "summary", "detailed_dashboard", "Jobs for CS graduates in six charts: the industry grows, fresher hiring does not",
           "NASSCOM, Xpheno, TeamLease, HAN Digital, company filings, AISHE, World Bank WDI, IMF, RBI (graded A to D). Every figure is in data/processed/ with its source.",
           "Grey areas are our forecast. " + CASE_KEY + " In charts 2 and 4 each source counts something different.")


def person():
    """A small figure (head and shoulders) to use as a plot marker."""
    circle = MplPath.unit_circle()
    head = MplPath(circle.vertices * 0.27 + [0, 0.52], circle.codes)
    arc = MplPath.arc(0, 180)
    v = np.vstack([[[0.5, -0.8]], arc.vertices * [0.5, 0.62] + [0, -0.46], [[-0.5, -0.8]], [[0.5, -0.8]]])
    return MplPath.make_compound_path(head, MplPath(v, [MplPath.MOVETO, MplPath.LINETO, *arc.codes[1:], MplPath.LINETO, MplPath.CLOSEPOLY]))


def hero():
    """The picture at the top of the README, for light and dark pages, and a card for sharing the link. Not counted among the charts."""
    d = pd.read_csv(PROCESSED / "jobs_per_100_graduates.csv").set_index("fiscal_year")["jobs_per_100_graduates"].round().astype(int)
    looks = {"hero_light": ("#ffffff", INK, "#57606a", S[0], "#d3d9e1"), "hero_dark": ("#0d1117", "#e6edf3", "#9198a1", "#4c9bf5", "#363e4a")}
    for name, (bg, ink, soft, blue, grey) in [*looks.items(), ("social_card", looks["hero_light"])]:
        card = name == "social_card"  # 1280 x 640, the size GitHub asks for
        fig = plt.figure(figsize=(12.8, 6.4), facecolor=bg)
        fig.text(0.035, 0.93, "For every 100 new computer engineers in India,", fontsize=21, color=soft, va="center")
        fig.text(0.035, 0.862, "fresher jobs at the four biggest Indian IT firms", fontsize=27, color=ink, va="center", fontweight="bold")
        for k, (fy, what) in enumerate((("FY2022", "in 2021-22, the boom"), ("FY2026", "in 2025-26"), ("FY2027", "in 2026-27, our forecast"))):
            ax = fig.add_axes((0.03 + k * 0.327, 0.125, 0.3, 0.5), facecolor=bg)
            n, guess = d[fy], fy == "FY2027"
            for i in range(max(100, n)):
                row, col = divmod(i, 10) if i < 100 else (i - 100, 10.45)
                job = i < n
                ax.plot(col, 9 - row, marker=person(), ms=15.5, mfc=(bg if guess else blue) if job else grey, mec=blue if job else grey, mew=1.5 if job and guess else 0, ls="none")
            ax.set_xlim(-0.6, 11.2)
            ax.set_ylim(-0.6, 9.6)
            ax.axis("off")
            x = 0.034 + k * 0.327
            fig.text(x, 0.715, str(n), fontsize=50, fontweight="bold", color=ink, va="center")
            fig.text(x + 0.036 * len(str(n)) + 0.012, 0.69, what, fontsize=14.5, color=soft, va="center")
        fig.text(0.035, 0.068, "Blue = a fresher job at TCS, Infosys, Wipro or HCLTech. They hire from every branch and other firms hire too, so this shows crowding, not your chance.",
                 fontsize=10.5, color=soft, va="center")
        fig.text(0.035, 0.032, "Sources: company figures; AISHE, Ministry of Education. Graduates after 2023-24 are our estimate.", fontsize=10.5, color=soft, va="center")
        if card:
            fig.text(0.965, 0.032, "github.com/AHILAN123/Market-Trend", fontsize=11.5, color=ink, va="center", ha="right", fontweight="bold")
        fig.savefig(VIS / "summary" / f"{name}.png", dpi=100 if card else 150, facecolor=bg)
        plt.close(fig)


def ch_dashboard(df):
    """The first picture in the README: four plain panels, every bar labelled."""
    up, down = S[0], S[1]
    val = lambda sid, per: df[(df["series_id"] == sid) & (df["period"] == per) & df["value_num"].notna()]["value_num"].iloc[0]
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    p = p[p["indicator"] == "nasscom_revenue"].set_index("period")["value"]
    pay = pd.read_csv(PROCESSED / "fresher_salary_real.csv")
    then = pay[(pay["year"] == 2008) & (pay["employer"] == "TCS")].iloc[0]
    now = pay[(pay["year"] == 2026) & (pay["employer"] == "TCS")].iloc[0]
    sup = pd.read_csv(FORECASTS / "cs_graduate_supply_forecast.csv")
    sup = sup[sup["year_ending"] >= 2020]
    jobs = pd.read_csv(PROCESSED / "jobs_per_100_graduates.csv").set_index("fiscal_year")["freshers_hired_top4"]
    fig, axs = plt.subplots(2, 2, figsize=(10, 7))

    def panel(ax, title, sub, ys, labels, colour, text, striped=()):
        top = max(y for y in ys if y)
        for i, y in enumerate(ys):
            if y:
                f = i in striped
                ax.bar(i, y, 0.62, color="white" if f else colour, edgecolor=colour, hatch="//" if f else None, linewidth=1)
                ax.text(i, y + top * 0.03, text(y), ha="center", fontsize=11, fontweight="bold")
            else:
                ax.text(i, top * 0.04, "TCS did\nnot say", ha="center", fontsize=8.5, color=INK2)
        ax.set_xticks(range(len(ys)), labels, fontsize=10)
        ax.set_yticks([])
        ax.set_ylim(0, top * 1.14)
        ax.grid(False)
        ax.spines["left"].set_visible(False)
        ax.set_title(f"{title}\n", loc="left", fontsize=12, fontweight="bold")
        ax.text(0, 1.03, sub, transform=ax.transAxes, fontsize=9.5, color=INK2)

    panel(axs[0, 0], "The industry earns more", "Revenue, billion US dollars",
          [p["FY2022"], p["FY2023"], p["FY2024"], p["FY2025 (revised)"], p["FY2026"]], [f"FY{y}" for y in range(22, 27)], up, lambda v: f"{v:.0f}")
    panel(axs[0, 1], "Its biggest firms hire fewer freshers", "TCS, Infosys, Wipro and HCLTech together, thousands",
          [jobs[f"FY20{y}"] / 1000 if f"FY20{y}" in jobs else None for y in range(21, 27)], [f"FY{y}" for y in range(21, 27)], down, lambda v: f"{v:.0f}")
    panel(axs[1, 0], "More computer engineers graduate", "Lakh a year. Striped bars are our forecast",
          (sup["graduates"] / 1e5).tolist(), [f"{y - 1}-{y - 2000}" for y in sup["year_ending"]], up, lambda v: f"{v:.1f}",
          [i for i, s in enumerate(sup["status"]) if s == "projected"])
    axs[1, 0].tick_params(axis="x", labelsize=8.5)
    panel(axs[1, 1], "Starting pay buys less than half as much", "At TCS, lakh a year in 2025 prices",
          [then["real_lpa_2025_prices"], now["real_lpa_2025_prices"]],
          [f"2008\non paper: {then['nominal_lpa']:.2f}", f"2026\non paper: {now['nominal_lpa']:.2f}"], down, lambda v: f"{v:.1f}")
    axs[1, 1].set_xlim(-0.9, 1.9)
    finish(fig, "summary", "readme_dashboard", "More money, more graduates, fewer seats",
           "NASSCOM (B); company filings and press (A-C); AISHE, Ministry of Education (A); pay from People Matters and Business Today (C), prices from the World Bank and IMF.",
           "NASSCOM changed how it counts the industry in FY25. Fresher counts are for all degrees, worldwide. Pay is TCS in both years.", title_size=16)


def ch_top_firms(df):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.6), gridspec_kw=dict(width_ratios=[1, 1.25]))
    val = lambda sid, per: df[(df["series_id"] == sid) & (df["period"] == per) & df["value_num"].notna()]["value_num"].iloc[0]
    four = ["tcs_freshers_hired_fy", "infy_freshers_hired_fy", "hcl_freshers_hired_fy", "wipro_freshers_hired_fy"]
    top4 = {2021: val("top4_freshers_hired_fy", "FY2021"), 2022: val("top4_freshers_hired_fy", "FY2022")}
    for y in (2023, 2025, 2026):
        top4[y] = sum(val(f, f"FY{y}") for f in four)
    for y, v in top4.items():
        a1.bar(y, v / 1000, 0.62, color=S[0])
        a1.text(y, v / 1000 + 4, f"{v / 1000:.0f}k", ha="center", fontsize=8)
    a1.text(2024, 6, "FY24\nTCS did\nnot say", ha="center", fontsize=7.5, color=INK2)
    a1.set_xticks(range(2021, 2027), [f"FY{y - 2000}" for y in range(2021, 2027)])
    a1.set_xlim(2020.4, 2026.6001)
    a1.set_ylim(0, 255)
    a1.set_ylabel("Freshers joined, thousands")
    a1.set_title(f"TCS, Infosys, Wipro and HCLTech: down {(1 - top4[2026] / top4[2022]) * 100:.0f}% since FY22", loc="left", fontsize=9)
    f = pd.read_csv(FORECASTS / "firm_fresher_forecast.csv")
    tot = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    tot = tot[tot["indicator"].str.contains("bottom-up") & (tot["period"] == "FY2027")].set_index("scenario")
    one = f.drop_duplicates("firm")
    pos = {"FY26": 0, "conservative": 1.3, "base": 2.3, "optimistic": 3.3}
    b = 0
    cols = dict(zip(one["firm"], [S[0], S[1], S[2], S[4], NEUTRAL, "#b9b9b9"]))
    for _, r in one.iterrows():
        a2.bar(pos["FY26"], r["fy26_joined"] / 1000, 0.7, bottom=b, color=cols[r["firm"]], label=r["firm"], edgecolor="white", linewidth=0.8)
        b += r["fy26_joined"] / 1000
    a2.text(0, b + 2, f"{b:.0f}k\njoined", ha="center", fontsize=8)
    for s in ("conservative", "base", "optimistic"):
        b = 0
        for _, r in f[f["scenario"] == s].iterrows():
            a2.bar(pos[s], r["fy27_p50"] / 1000, 0.7, bottom=b, color=cols[r["firm"]], alpha=0.5, edgecolor="white", linewidth=0.8)
            b += r["fy27_p50"] / 1000
        lo, hi, m = (tot.loc[s, k] / 1000 for k in ("p10", "p90", "p50"))
        a2.plot([pos[s]] * 2, [lo, hi], color=INK, lw=1.4)
        a2.text(pos[s], hi + 2, f"{m:.0f}k", ha="center", fontsize=8)
    a2.axvspan(0.72, 3.8, color="#f2f2f2", zorder=0)
    done = one["fy27_joined_so_far"].sum() / 1000
    a2.plot([0.45, 3.75], [done] * 2, color=INK2, ls=":", lw=1.2)
    a2.text(0.65, done, f"{done:.0f}k joined\nby Sep 2026", ha="center", va="bottom", fontsize=7, color=INK2)
    a2.set_xticks(list(pos.values()), ["FY26\nactual"] + [f"FY27\n{c}" for c in CASE.values()])
    a2.set_xlim(-0.5, 3.8)
    a2.set_ylim(0, 135)
    a2.set_title("Six firms: FY26, and our forecast for FY27", loc="left", fontsize=9)
    a2.legend(loc="upper left", fontsize=6.8, ncol=3)
    finish(fig, "india", "top_firms_fresher_hiring", "Freshers hired by India's largest IT firms, from company figures",
           "Company filings, earnings calls and press (A-C); firms_it_services.csv; firm_fresher_forecast.csv.",
           "The right side adds Tech Mahindra and LTM. Black lines show the middle 80% of our model runs. Counts cover all degrees, not only CS.", "5, 19")


def ch_plans():
    p = pd.read_csv(FORECASTS / "company_plans_vs_actual.csv")
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    lab = [f"{r['firm']}, FY{r['fiscal_year'][-2:]}" for _, r in p.iterrows()]
    ax.barh(lab, p["joined_as_pct_of_plan"], color=[S[0] if v >= 100 else S[1] for v in p["joined_as_pct_of_plan"]], height=0.6)
    for i, r in p.iterrows():
        ax.text(max(r["joined_as_pct_of_plan"], 100) + 4, i, f"{r['joined_as_pct_of_plan']:.0f}%  ({r['planned']:,.0f} planned, {r['joined']:,.0f} joined)", va="center", fontsize=7.5)
    ax.axvline(100, color=INK, lw=1)
    ax.invert_yaxis()
    ax.set_xlim(0, 520)
    ax.set_xlabel("Freshers who joined, as % of the company's plan")
    finish(fig, "evals", "company_plans_vs_actual", "Do IT firms hire the freshers they say they will?",
           "Company statements and filings; company_plans_vs_actual.csv.",
           "Eight cases with both a plan and an outcome. Wipro's plan was 10,000-12,000 (midpoint used). Infosys FY22 was the hiring boom.", "")


def ch_campus(df):
    val = lambda sid, per: df[(df["series_id"] == sid) & df["period"].str.startswith(per) & df["value_num"].notna()]["value_num"].iloc[0]
    ratio = lambda sid: (val(sid, "2026-27") / val(sid, "2025-26") - 1) * 100
    d = [("Poornima, Jaipur: students placed", ratio("POORNIMA_PLACED")), ("VIT: all offers", val("VIT_OFFERS_CHANGE", "2026-27")),
         ("Anna University: software and product roles", ratio("ANNA_SOFTWARE_PLACED")),
         ("IIT Kharagpur: offers from 20 software recruiters", ratio("IITKGP_SDE20")),
         ("IIT Bombay: software developer offers", val("IITB_SDE_CHANGE", "2026-27")),
         ("RIT Kottayam: IT services offers", ratio("RITK_OFFERS")), ("NIT Durgapur: software and frontend roles", val("NITDGP_SDE_CHANGE", "2026-27"))]
    fig, ax = plt.subplots(figsize=(8.5, 4))
    ax.barh([a for a, _ in d], [b for _, b in d], color=[S[0] if b > 0 else S[1] for _, b in d], height=0.6)
    for i, (_, b) in enumerate(d):
        ax.text(b + (2 if b > 0 else -2), i, f"{b:+.0f}%", va="center", ha="left" if b > 0 else "right", fontsize=8)
    ax.axvline(0, color=INK, lw=1)
    ax.invert_yaxis()
    ax.set_xlim(-65, 60)
    ax.set_xlabel("Change from the same point last season")
    finish(fig, "india", "campus_2026_27", "2026-27 placements so far: software roles are down at most campuses that report",
           "Placement offices and officials via the press, Nov-Dec 2026 (B); media_sweep_2026.csv.",
           "Only campuses that gave a comparison; not a national sample. The measures differ, so compare direction, not size. Poornima's rise came from core-sector hiring.", "")


def ch_layoff_patterns(df):
    val = lambda sid, per: df[(df["series_id"] == sid) & (df["period"] == per) & df["value_num"].notna()]["value_num"].iloc[0] / 1000
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.9))
    sets = [("Tech layoffs worldwide (layoffs.fyi)", "LFYI_TECH_LAYOFFS_EMP",
             [("2022", "2022"), ("2023", "2023"), ("2024", "2024"), ("2025", "2025"), ("2026\nto Aug", "2026-01-01 to ~2026-08-13")]),
            ("Indian startup layoffs (Inc42)", "INC42_IN_STARTUP_LAYOFFS",
             [("2022", "2022 (to 2022-12-08)"), ("2023", "2023"), ("2024", "2024"), ("2025", "2025"), ("2026\nto 7 Dec", "2026 (to 2026-12-07)")]),
            ("US job cuts blamed on AI (Challenger)", "CHALLENGER_US_AI_CITED",
             [("2023-24\ncombined", "2023-2024 combined"), ("2025", "2025"), ("2026\nto Nov", "2026-01 to 2026-11")])]
    for ax, (t, sid, pts) in zip(axs, sets):
        v = [val(sid, p) for _, p in pts]
        ax.bar([a for a, _ in pts], v, color=[S[1] if "to" in a else S[0] for a, _ in pts], width=0.62)
        for i, x in enumerate(v):
            ax.text(i, x + max(v) * 0.02, f"{x:,.0f}k", ha="center", fontsize=8)
        ax.set_title(t, loc="left", fontsize=8.5)
        ax.set_ylim(0, max(v) * 1.15)
    axs[0].set_ylabel("People, thousands")
    finish(fig, "global", "layoff_patterns", "Layoffs: worldwide tech, Indian startups, and cuts blamed on AI",
           "layoffs.fyi via press (C), Inc42 (B/C), Challenger, Gray & Christmas (B); layoffs_aggregates.csv.",
           "Orange = part-year. Scales differ. Indian IT firms rarely announce layoffs, so these charts understate the effect on freshers. 'Blamed on AI' is the employer's stated reason, not proof.", "3")


def ch_vc_deals(df):
    usd, n = (annual(df, s)["value_num"] for s in ("BAIN_IN_VC_USD", "BAIN_IN_VC_DEALS"))
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.5, 5), sharex=True)
    for ax, s, c, lab, fmt in [(a1, usd, S[0], "Billion US dollars", "{:.0f}"), (a2, n, S[1], "Deals", "{:,.0f}")]:
        ax.bar(s.index, s, color=c, width=0.62)
        for y, v in s.items():
            ax.text(y, v + s.max() * 0.02, fmt.format(v), ha="center", fontsize=7.5)
        ax.set_ylabel(lab)
        ax.set_ylim(0, s.max() * 1.15)
    a1.set_title("Money invested", loc="left", fontsize=9)
    a2.set_title("Number of deals", loc="left", fontsize=9)
    finish(fig, "india", "vc_value_and_deals", f"Venture and growth funding in India, {usd.index.min()}-{usd.index.max()}", "Bain-IVCA India Venture Capital Reports (B).",
           "Bain's definition is wider than Inc42's or Tracxn's. Those two show 2025 falling while Bain shows it rising.", "8")


def ch_supply_wave():
    s = pd.read_csv(FORECASTS / "cs_graduate_supply_forecast.csv")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw=dict(width_ratios=[1, 1.35]))
    e = s.dropna(subset=["enrolment"])
    a1.plot(e["year_ending"], e["enrolment"] / 1e5, "o-", color=S[0], ms=4)
    for i in (0, len(e) - 1):
        a1.annotate(f"{e['enrolment'].iloc[i] / 1e5:.1f}", (e["year_ending"].iloc[i], e["enrolment"].iloc[i] / 1e5), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8)
    a1.set_ylim(0, 20)
    a1.set_ylabel("Students, lakh")
    a1.set_title("Enrolled in computer engineering", loc="left", fontsize=9)
    a1.set_xticks(e["year_ending"][::3], e["academic_year"][::3])
    for _, r in s.iterrows():
        p = r["status"] == "projected"
        a2.bar(r["year_ending"], r["graduates"] / 1e5, 0.66, color="white" if p else S[0], edgecolor=S[0], hatch="//" if p else None, linewidth=1)
        if p:
            a2.plot([r["year_ending"]] * 2, [r["low"] / 1e5, r["high"] / 1e5], color=INK, lw=1.4)
        a2.text(r["year_ending"], r["high"] / 1e5 + 0.08, f"{r['graduates'] / 1e5:.1f}", ha="center", fontsize=8)
    a2.axvspan(s.loc[s["status"] == "projected", "year_ending"].min() - 0.5, s["year_ending"].max() + 0.5, color="#f2f2f2", zorder=0)
    a2.set_ylim(0, 5.2)
    a2.set_xlim(s["year_ending"].min() - 0.6, s["year_ending"].max() + 0.5001)
    a2.set_title("Graduating each year (striped = our forecast)", loc="left", fontsize=9)
    a2.set_xticks(s["year_ending"][::2], s["academic_year"][::2])
    finish(fig, "india", "cs_supply_wave", "Many more computer engineering students, so many more graduates to come",
           "AISHE, Ministry of Education (A); cs_graduate_supply_forecast.csv.",
           "Bachelor's degrees in computer engineering only. IT engineering (about 44,000 graduates in 2023-24) and BCA/BSc come on top. Covers colleges that answered the survey. "
           "Forecast = students enrolled three years earlier x the share who usually graduate; the black lines show how much that share has varied.", "4")


def ch_india_world(df):
    adv, every = (df[(df["series_id"] == f"INTL_ILO_UR_EDU_Y15PLUS_{k}") & df["value_num"].notna()] for k in ("ADV", "ALLEDU"))
    a, e = (d[d["period"] == "2024"].set_index("geography")["value_num"] for d in (adv, every))
    both = a.index.intersection(e.index)
    a, e = a[both].sort_values(), e[both]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.5), gridspec_kw=dict(width_ratios=[1.3, 1]))
    y = np.arange(len(a))
    a1.barh(y + 0.19, a, 0.36, color=S[1], label="Degree or other advanced education")
    a1.barh(y - 0.19, e[a.index], 0.36, color=S[0], label="Everyone")
    for i, c in enumerate(a.index):
        a1.text(a[c] + 0.15, i + 0.19, f"{a[c]:.1f}", va="center", fontsize=7.5)
        a1.text(e[c] + 0.15, i - 0.19, f"{e[c]:.1f}", va="center", fontsize=7.5)
    a1.set_yticks(y, a.index)
    a1.set_xlim(0, 15.5)
    a1.set_xlabel("Unemployment rate, %, age 15 and over")
    a1.set_title("2024, same ILO definition for every country", loc="left", fontsize=9)
    a1.legend(loc="lower right", fontsize=7.5)
    for c, col in [("India", S[1]), ("Indonesia", S[2]), ("United States", S[0]), ("United Kingdom", S[4])]:
        s = adv[adv["geography"] == c].assign(y=lambda d: d["period"].astype(int)).sort_values("y")
        s = s[s["y"] >= 2018]
        a2.plot(s["y"], s["value_num"], "o-", color=col, ms=4, label=c)
    a2.set_ylim(0, 20)
    a2.set_title("Unemployment with advanced education, %", loc="left", fontsize=9)
    a2.legend(loc="center right", fontsize=7.5)
    finish(fig, "global", "india_vs_world_unemployment", "India's jobs problem is concentrated among its educated workers",
           "ILOSTAT, harmonised labour-force surveys (A); india_world_panel.csv.",
           "All degrees and diplomas, not CS only. Counts people in the labour force who want work, not all graduates. India's survey design changed in January 2025, so read 2025 with care.", "")


def ch_iit_placements(df):
    """How many IIT students sign up for placement, and how many of them get a job."""
    val = lambda sid, y: df[(df["series_id"] == sid) & (df["period"] == y)]["value_num"].iloc[0]
    years = ["2020-21", "2021-22", "2022-23", "2023-24", "2024-25"]
    reg, placed = ([val(f"iit_all23_{k}", y) for y in years] for k in ("reg", "placed"))
    fig, ax = plt.subplots(figsize=(8.5, 4.3))
    x = range(len(years))
    for ys, col, lab, dy in ((reg, S[0], "Signed up for placement", 9), (placed, S[1], "Got a job", -15)):
        ax.plot(x, ys, "o-", color=col, ms=6, mec="white", mew=1)
        ax.annotate(lab, (x[-1], ys[-1]), xytext=(12, 0), textcoords="offset points", va="center", fontsize=8.5)
        for i in (0, 1, len(years) - 1):
            ax.annotate(f"{ys[i]:,.0f}", (x[i], ys[i]), xytext=(0, dy), textcoords="offset points", ha="center", fontsize=8)
    for i, (r, d) in enumerate(zip(reg, placed)):
        ax.text(i, 1500, f"{r - d:,.0f}\nwithout a job", ha="center", va="center", fontsize=8, color=INK2, bbox=dict(fc="white", ec="none", pad=2))
    ax.set_xticks(list(x), years)
    ax.set_xlim(-0.35, 5.1)
    ax.set_ylim(0, 21000)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_ylabel("Students")
    finish(fig, "india", "iit_registered_vs_placed", "At the IITs, more students sign up for placement each year than get placed",
           "Replies of the 23 IITs to a Rajya Sabha question, via IIT Delhi's RTI page (B); totals added up by this project.",
           "All degrees and branches. Each IIT counts in its own way, so read the direction, not the exact level. Some of those without a job through campus found one elsewhere or went on to study.", "")


def ch_ai_by_experience(df):
    """World Bank estimate of what happened to exposed job ads after ChatGPT, by experience asked for."""
    rows = [("0 to 5 years", "wb_ai_did_0_5y", 0.058), ("5 to 10 years", "wb_ai_did_5_10y", 0.048), ("10 to 15 years", "wb_ai_did_10_15y", 0.052)]
    fig, ax = plt.subplots(figsize=(8.5, 3.4))
    for i, (lab, sid, se) in enumerate(rows):
        r = df[df["series_id"] == sid].iloc[0]
        assert f"standard error {se}" in r["notes"], sid
        b, lo, hi = r["value_num"], r["value_num"] - 1.96 * se, r["value_num"] + 1.96 * se
        clear = lo > 0 or hi < 0
        ax.plot([lo, hi], [i, i], color=S[0], lw=2, solid_capstyle="round")
        ax.plot([b], [i], "o", ms=9, mfc=S[0] if clear else "white", mec=S[0], mew=1.8)
        ax.text(0.24, i, "Clear fall" if clear else "No clear change", va="center", fontsize=8.5, bbox=dict(fc="white", ec="none", pad=2))
    ax.axvline(0, color=INK, lw=1)
    ax.set_yticks(range(3), [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_ylim(2.6, -0.6)
    ax.set_xlim(-0.46, 0.42)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Estimated effect on the number of job ads (log points; left of zero = fewer ads)")
    ax.set_ylabel("Experience asked for")
    finish(fig, "india", "ai_effect_by_experience", "After ChatGPT, beginner job ads fell in work AI can do. Senior ads held steady",
           "World Bank, South Asia Development Update, October 2025, annex table A2.12 (A).",
           "28 million job ads from South Asia, most of them Indian, 2022-2025. Dot = estimate, line = 95% range; hollow dot = could be zero. These are ads, not people hired.", "")


def ch_github(df):
    """Our own sample: visible GitHub activity of students and software engineers in India, 2026."""
    fig, axs = plt.subplots(1, 2, figsize=(8.5, 3.2), sharey=True)
    for ax, key, title in zip(axs, ("active", "100plus"), ("Any visible activity", "100 or more contributions")):
        for i, (g, lab) in enumerate((("student", "Students"), ("engineer", "Software engineers"))):
            r = df[(df["series_id"] == f"gh_{g}_{key}") & (df["period"] == "2026-01 to 2026-11")].iloc[0]
            lo, hi = map(float, r["notes"].split("range ")[1].split(";")[0].split("-"))
            ax.barh(i, r["value_num"], 0.5, color=S[i])
            ax.plot([lo, hi], [i, i], color=INK, lw=1.4)
            ax.text(hi + 2, i, f"{int(r['value_num'] + 0.5)}%", va="center", fontsize=10, fontweight="bold")
        ax.set_title(title, loc="left", fontsize=9.5)
        ax.set_xlim(0, 100)
        ax.set_xlabel("Percent of accounts")
        ax.grid(axis="y", visible=False)
    axs[0].set_yticks([0, 1], ["Say they are\nstudents", "Say they are\nsoftware engineers"])
    axs[0].invert_yaxis()
    finish(fig, "india", "github_activity", "GitHub activity of Indian accounts, January to November 2026",
           "Our random sample of public accounts opened in 2021-2023 (C): 93 students, 148 software engineers.",
           "Thin lines show the 95% range. People describe themselves, and private work is hidden. This does not show that GitHub got anyone a job.", "")


def ch_jobs_per_100(df):
    """Freshers hired by the four biggest Indian IT firms for every 100 new computer engineering graduates."""
    val = lambda sid, per: df[(df["series_id"] == sid) & (df["period"] == per) & df["value_num"].notna()]["value_num"].iloc[0]
    four = ["tcs_freshers_hired_fy", "infy_freshers_hired_fy", "hcl_freshers_hired_fy", "wipro_freshers_hired_fy"]
    hired = {2021: val("top4_freshers_hired_fy", "FY2021"), 2022: val("top4_freshers_hired_fy", "FY2022"),
             **{y: sum(val(f, f"FY{y}") for f in four) for y in (2023, 2025, 2026)}}
    ff = pd.read_csv(FORECASTS / "firm_fresher_forecast.csv")
    ff = ff[(ff["scenario"] == "base") & ff["firm"].isin(["TCS", "Infosys", "HCLTech", "Wipro"])]
    hired[2027] = ff["fy27_p50"].sum()
    g = pd.read_csv(FORECASTS / "cs_graduate_supply_forecast.csv").set_index("year_ending")["graduates"]
    out = pd.DataFrame([dict(fiscal_year=f"FY{y}", freshers_hired_top4=round(h), graduating_class=y - 1, computer_engineering_graduates=round(g[y - 1]),
                             jobs_per_100_graduates=round(h / g[y - 1] * 100, 2), status="projected" if y == 2027 else ("estimated" if y == 2026 else "observed"))
                        for y, h in hired.items()])
    write_csv(out, PROCESSED / "jobs_per_100_graduates.csv")
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    for _, r in out.iterrows():
        y, v, proj = int(r["fiscal_year"][2:]), r["jobs_per_100_graduates"], r["status"] != "observed"
        ax.bar(y, v, 0.56, color="white" if proj else S[0], edgecolor=S[0], hatch="//" if proj else None, linewidth=1)
        ax.text(y, v + 2.5, f"{v:.0f}", ha="center", fontsize=10, fontweight="bold")
    ax.text(2024, 4, "FY24\nTCS did\nnot say", ha="center", fontsize=7.5, color=INK2)
    ax.set_xticks(range(2021, 2028), [f"FY{y - 2000}\nclass of {y - 1}" for y in range(2021, 2028)])
    ax.set_xlim(2020.4, 2027.6001)
    ax.set_ylim(0, 128)
    ax.set_ylabel("Jobs per 100 graduates")
    finish(fig, "india", "jobs_per_100_graduates", "Fresher jobs at the four biggest Indian IT firms for every 100 new computer engineers",
           "Company filings and press (A-C); AISHE, Ministry of Education (A); our forecast.",
           "TCS, Infosys, Wipro and HCLTech. This measures crowding, not your chance of a job: these firms also hire from other branches and degrees, and there are other employers. "
           "Striped = uses our forecast: of graduates for FY26, and of both graduates and jobs for FY27.", "")


def ch_breaks(df):
    """Four series on one calendar, with the points where the pattern changes. x is the date: 2022.25 is 1 April 2022."""
    fig, axs = plt.subplots(4, 1, figsize=(10, 8.4), sharex=True)
    FISCAL, CALENDAR, SESSION = -0.25, 0.5, 0.75  # middle of April-March, middle of January-December, autumn (start of the academic year)
    p = pd.read_csv(PROCESSED / "india_it_employment_annual.csv")
    na = p[p["indicator"] == "nasscom_net_additions"].set_index("panel_year")["value"] / 1000
    axs[0].bar(na.index + FISCAL, na, 0.86, color=S[0])
    for y, v in na.items():
        axs[0].text(y + FISCAL, v + 10, f"{v:.0f}", ha="center", fontsize=7)
    axs[0].set_title("Net jobs added by India's tech industry, thousands (years with no bar have no figure)", loc="left", fontsize=9, pad=30)
    axs[0].set_ylim(0, 560)
    tcs = p[(p["indicator"] == "net_additions_TCS") & (p["panel_year"] == 2018)]["value"].iloc[0]
    axs[0].text(2018 + FISCAL, 25, f"No industry figure.\nTCS added {tcs:,.0f},\ndown from 33,380", ha="center", fontsize=6.6, color=INK2)
    vc = annual(df, "BAIN_IN_VC_USD")["value_num"]
    axs[1].bar(vc.index + CALENDAR, vc, 0.86, color=S[2])
    axs[1].set_title("Startup funding in India, billion US dollars (Bain)", loc="left", fontsize=9)
    ads = df[df["series_id"] == "US_INDEED_SWDEV_IDX"].sort_values("period_start").drop_duplicates("period")
    t = pd.to_datetime(ads["period_start"])
    axs[2].plot(t.dt.year + (t.dt.month - 0.5) / 12, ads["value_num"], color=S[1], lw=1.8)
    axs[2].set_title("US software job ads, February 2020 = 100 (Indeed)", loc="left", fontsize=9)
    axs[2].set_ylim(0, 260)
    e = pd.read_csv(FORECASTS / "cs_graduate_supply_forecast.csv").dropna(subset=["enrolment"])
    axs[3].plot(e["year_ending"] - 1 + SESSION, e["enrolment"] / 1e5, "o-", color=S[4], ms=4)
    axs[3].set_title("Students enrolled in computer engineering, lakh (by year the session starts)", loc="left", fontsize=9)
    axs[3].set_ylim(0, 21)
    marks = [(2008.7, 2010, "Global crisis,\nSatyam"), (2017, 2018.25, "IT hiring\nslump"), (2020.2, 2020.75, "COVID"),
             (2020.75, 2022.25, "Boom"), (2022.25, 2024.25, "Reversal"), (2025, 2027, "Growth without\nhiring, AI agents")]
    for i, (a, b, lab) in enumerate(marks):
        for ax in axs:
            ax.axvspan(a, b, color="#eef3fb" if i % 2 else "#f6f1ea", zorder=0, lw=0)
        axs[0].text((a + b) / 2, 572, lab, ha="center", va="bottom", fontsize=7.2, color=INK)
    axs[3].set_xlim(2008, 2027)
    axs[3].set_xticks(range(2008, 2028), [])
    axs[3].set_xticks([y + 0.5 for y in range(2008, 2027)], [str(y) for y in range(2008, 2027)], minor=True, fontsize=8)
    for ax in axs:
        ax.tick_params(axis="x", which="minor", length=0)
    finish(fig, "structural_breaks", "timeline_breaks", "Where the timeline breaks, 2008-2026",
           "NASSCOM (B), Bain-IVCA (B), Indeed Hiring Lab (B), AISHE (A), The Wire (TCS, B).",
           "Everything sits at its true date: a tech industry bar runs from April to March. Shading marks periods, not causes. Among the Indian series, only the enrolment break passes the strict statistical test.", "17", subtitle=" ")


def main():
    df = load_long()
    charts = [ch_global_macro, ch_vc, ch_layoffs, ch_indeed, ch_eu_ict, ch_india_macro, ch_nasscom, ch_company,
              lambda d: ch_rev_vs_hc(), ch_fresher, ch_salary, ch_gcc, ch_funding, ch_exports, ch_unemployment, ch_naukri, ch_geo,
              lambda d: ch_sector_chances(), lambda d: ch_event_timeline(), lambda d: ch_before_after(), ch_fans,
              lambda d: ch_overview(), lambda d: ch_eval_scorecard(), lambda d: ch_eval_grades(), lambda d: ch_eval_backtest(),
              lambda d: ch_eval_confidence(), ch_top_firms, lambda d: ch_plans(), ch_campus, ch_layoff_patterns, ch_vc_deals, lambda d: ch_supply_wave(), ch_india_world, ch_iit_placements,
              ch_ai_by_experience, ch_github, ch_jobs_per_100, ch_breaks, ch_dashboard, ch_dashboard_detailed]
    for fn in charts:
        try:
            fn(df)
        except Exception:
            FAILED.append(traceback.format_exc())
            plt.close("all")
    hero()
    idx = pd.DataFrame(INDEX)
    write_csv(idx, VIS / "chart_index.csv")
    print(f"{len(idx)} charts written; {len(FAILED)} failed")
    for f in FAILED:
        print(f)
    if FAILED:
        sys.exit(1)


if __name__ == "__main__":
    main()
