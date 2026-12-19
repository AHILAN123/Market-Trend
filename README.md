# Market-Trend: the Indian CS graduate job market, 2010 → 2027

**What this repo is:** an evidence-graded investigation into how the global and Indian economy changed the job market for Indian computer-science undergraduates, with a tested forecast for 2027. It covers 3,135 sourced data points (each graded A–D), 21 sector analyses, statistical tests and an honest self-evaluation.

> **The situation in one line:** India's tech industry kept growing, but it stopped hiring at the bottom. Revenue is up, entry-level hiring is down, and pay for the typical graduate has fallen in real terms.

*Data current to 18 Dec 2026. Everything after that date is a forecast.*

---

## The story at a glance

![Dashboard](visualizations/summary/readme_dashboard.png)

| What happened | Number | Confidence |
|---|---|---|
| Industry revenue kept rising | US$227bn (FY22) → **US$315bn** (FY26) | HIGH |
| …but net hiring collapsed | ~450k/yr (FY22) → **~135k/yr** (FY26) | HIGH |
| IT-services fresher intake | **−60 to −80%** from the FY22 peak, flat since | MODERATE* |
| Mass-recruiter starting pay | ~₹3.3 LPA, unchanged since ~2010 = **~55% real pay cut** | MODERATE |
| CS graduates produced each year | **2.5–3.2 lakh**, still rising | MODERATE |
| Unemployment, engineering grads aged 22–24 | **29–36%** | MODERATE |
| Where the growth went | GCCs (1.9M → 2.36M), AI/ML postings (+29% in 2026), mostly for **experienced** hires | MODERATE |

\*The widely quoted "600k → 120k" fresher figure comes from one staffing firm that doesn't publish its method, and company filings contradict it. We report the range, not that figure ([why](evaluations/contradictory_evidence_register.csv)).

**Why it happened, in order:** a funding and hiring boom (2020–22) → clients cut budgets and firms had over-hired, as interest rates rose (2022–24) → IT firms learned to grow revenue without headcount (FY23 onward) → AI started removing routine junior work (2025 onward). This is the order things happened in, not proof of cause. Whether AI *caused* the Indian decline is rated **insufficient evidence**: the fall started before enterprise AI adoption. So is the role of US interest rates: their correlation with Indian startup funding is only −0.20 across the nine years with data.

![Timeline](visualizations/structural_breaks/event_timeline.png)

---

## 2027 prediction (forecast, not data)

![Scenarios](visualizations/forecasts/scenarios_2027_overview.png)

| Indicator | Conservative | **Base** | Optimistic |
|---|---|---|---|
| NASSCOM net hiring, FY27 (FY26: 135k) | 31k | **93k** | 179k |
| Top-5 IT firms' net hiring, FY27 | +4k | **+19k** | +36k |
| IT fresher hiring, FY27 (Xpheno basis, FY26 ≈120k) | 96k | **114k** | 131k |
| GCC headcount, FY27 (FY26: 2.36M) | 2.50M | **2.57M** | 2.64M |
| Indian startup funding, 2027 | $9.2bn | **$11.2bn** | $13.3bn |
| ICT services exports, 2027 | $220bn | **$238bn** | $252bn |
| Real change in fresher pay, 2027 | −4.9% | **−2.7%** | +1.8% |

**Base case:** fresher volumes stay roughly flat at today's low level, with no return to 2022. Growth goes to GCCs, BFSI tech, AI/data and cybersecurity, which favour graduates with real projects and AI fluency. Supply keeps rising, so competition gets harder for the median graduate. Even the optimistic case doesn't bring back mass hiring. → [Full forecast and what to watch in 2027](reports/forecast_report_2027.md)

---

## Which sectors actually hire freshers?

![Sector accessibility](visualizations/sectoral/sector_accessibility_matrix.png)

The fastest-growing sectors (semiconductors, manufacturing under PLI, energy, data centres) mostly create ECE, mechanical or assembly jobs. The realistic routes for a CS fresher are **IT services, BFSI GCCs, consulting, cybersecurity (SOC) and auto engineering**. → [All 21 sectors](sectors/README.md)

---

## How much should you trust this? (evals)

New to this? Start with the [plain-language guide to every measure](evaluations/README.md).

| | |
|---|---|
| ![Scorecard](visualizations/evals/research_quality_scorecard.png) | ![Confidence](visualizations/evals/confidence_by_finding.png) |
| ![Source grades](visualizations/evals/source_grade_mix.png) | ![Backtests](visualizations/evals/forecast_backtest_vs_baseline.png) |

- **Overall quality score: 3.0 / 5**, self-assessed and deliberately strict. The reporting is solid, but the evidence base is thin in places: little 2010–15 sector data, no official CS-only outcomes data, and no agreed count of how many freshers GCCs hire (estimates run from 0.6 to 1.5 lakh a year, all degrees).
- **Directions are reliable; levels are uncertain.** Trends rated HIGH or MODERATE have several sources behind them. The 2027 numbers are rated LOW.
- **Forecasts were backtested.** Simple models (drift) beat complex ones on these short series, so the forecasts rely on simple models plus transparent scenario arithmetic.
- 18 conflicting figures are logged and explained → [contradictions register](evaluations/contradictory_evidence_register.csv) · [limitations](evaluations/research_limitations.md) · [open questions](evaluations/unresolved_questions.md)

---

## Use it

| If you are… | Go to |
|---|---|
| Anyone who wants the short human version | [blog.md](blog.md): the whole story in about two pages |
| A student deciding what to do | [explanation.md](explanation.md): the plain-language story and what it means for you · [student explainer tool](tool/) |
| A researcher or journalist | [Open dataset](dataset_release/) (CSV, CC-BY-4.0) · [full report](reports/full_report_2010_2027.md) |
| Someone who wants to add data | [CONTRIBUTING.md](CONTRIBUTING.md): submit a data point or your college's placement numbers |

## What's where

```
explanation.md     plain-language story          reports/        full report + history / present / 2027 / global
sectors/           21 sector one-pagers          evaluations/    scorecard, data & model quality, contradictions
visualizations/    33 charts (PNG+SVG)           data/           raw (sourced) → processed → forecasts
analysis/python/   the whole pipeline            research/notes/ the 9 research-stream notes + source registry
dataset_release/   open dataset                  tool/           student explainer
docs/              research brief                archive/        earlier drafts
```

**Reproduce everything** (about 15 seconds): `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python analysis/python/run_all.py --test`
