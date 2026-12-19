# Market-Trend: the Indian CS graduate job market, 2010 to 2027

**India's tech industry kept growing, but it stopped hiring at the bottom.** Revenue is up, entry-level hiring is down, starting pay has fallen in real terms, and far more CS graduates are on the way.

This repo is an open, source-graded study of what happened to jobs for Indian computer science undergraduates, why, and what 2027 is likely to look like.

| Read this | If you want |
|---|---|
| [blog.md](blog.md) | The whole story in about two pages |
| [explanation.md](explanation.md) | A 5-minute plain-language version, with advice for students |
| [Student tool](tool/) | Realistic options for your college tier, branch and sectors |
| [How to judge this project](evaluations/README.md) | How far to trust the numbers, explained without jargon |
| [Open dataset](dataset_release/) | The data, and [how to use and change it](dataset_release/USING_THIS_DATA.md) |

*Based on 15,614 data points from 932 sources, current to 18 December 2026. About 11,000 of those points are official statistics comparing India with other countries. Anything about 2027 is a forecast.*

---

## The story in one picture

![Dashboard](visualizations/summary/readme_dashboard.png)

## Then and now

| | At the peak (FY22) | Latest (FY26) | Change |
|---|---|---|---|
| Indian tech industry revenue | $227bn | $315bn | **+39%** |
| Net jobs added by the industry in the year | about 450,000 | about 135,000 | **−70%** |
| Freshers hired by TCS, Infosys, Wipro and HCLTech | 227,000 | 83,244 | **−63%** |
| Indian startup funding (calendar 2021 and 2025, Inc42) | $42bn | $11bn | **−74%**, back to its 2017–2020 level |
| Starting pay at the big recruiters | ₹3.6 lakh (Infosys) | ₹3.0–3.4 lakh | Flat for 18 years, about **−55% after inflation since 2010** |
| Computer engineering graduates a year | 2.17 lakh (2021-22) | 2.62 lakh (2023-24, latest official) | **+21%**, and rising fast |

You may have seen "fresher hiring fell from 600,000 to 120,000". That comes from one staffing firm that has not published its method. The 63% above comes from the companies' own figures.

## More graduates, fewer openings

![Supply wave](visualizations/india/cs_supply_wave.png)

The number of students enrolled in computer engineering nearly doubled in four years, from 9.4 lakh to 17.9 lakh. Most of them have not graduated yet. On past patterns, about **4.4 lakh will graduate in 2026-27** (range 3.7 to 4.5 lakh).

![Freshers hired by the largest firms](visualizations/india/top_firms_fresher_hiring.png)

## How students are affected

- **Waiting.** Firms delay joining dates instead of announcing cuts. In 2024 a union complaint counted about 2,000 Infosys recruits still waiting, some for two years.
- **Offers that disappear.** IITs penalised 22 companies after more than 150 offers to the 2026 batch were not honoured.
- **Fewer software roles on campus.** At most campuses that gave a comparison, software offers are down this season.
- **Unemployment.** Among engineering graduates aged 22 to 24, 29–36% are looking for work (household survey, 2025).
- **Fewer exits abroad.** Indian graduate students in the US fell 34% in 2025-26, and Canadian study permits for Indians halved in 2025.

![Campus season](visualizations/india/campus_2026_27.png)

## India compared with the world

![India and the world](visualizations/global/india_vs_world_unemployment.png)

In most countries a degree lowers your chance of being unemployed. In India it raises it: **13.5%** of people with advanced education are unemployed, against 4.2% of everyone. In the US it is 2.6% against 4.0%. These are all degrees, not only CS.

## What 2027 could look like (forecast)

| | Conservative | **Most likely** | Optimistic | FY26 actual |
|---|---|---|---|---|
| Freshers hired by the six largest IT firms, FY27 | 64,000 | **80,000** | 92,000 | 90,894 |
| IT fresher hiring, whole sector, FY27 | 96,000 | **114,000** | 131,000 | about 120,000 |
| Net jobs added by the tech industry, FY27 | 31,000 | **93,000** | 179,000 | 135,000 |
| People working in GCCs, FY27 | 2.50M | **2.57M** | 2.64M | 2.36M |
| Indian startup funding, 2027 | $9.2bn | **$11.2bn** | $13.3bn | $10.5bn (2025) |
| Starting pay after inflation, 2027 | −5.7% | **−4.2%** | +1.8% | |
| Computer engineering graduates, 2026-27 | | **4.4 lakh** | | 2.6 lakh (2023-24) |

**No scenario brings back 2022.** The firm-by-firm forecast (first row) is the gloomier of the two. Both can be right only if smaller employers hire about 18% more freshers than last year. These forecasts are rated LOW to MODERATE confidence. [Full forecast, triggers and dates to watch](reports/forecast_report_2027.md).

## Where freshers can realistically get hired

![Sector accessibility](visualizations/sectoral/sector_accessibility_matrix.png)

The best odds are in IT services, banks' tech centres (GCCs), consulting, entry-level security roles and automotive software. GCCs hire somewhere between 0.6 and 1.5 lakh freshers a year, depending on who counts as a fresher. Semiconductors, electronics and energy are growing fast but mostly hire other branches. [All 21 sectors](sectors/README.md).

## Why it happened

1. **2020–22:** a funding and hiring boom. Firms took on far more people than usual.
2. **2022–24:** clients cut budgets and the over-hiring was reversed, while interest rates rose.
3. **2023 onward:** firms learned to grow revenue without adding many people. A 1% rise in revenue now brings about 0.4% more staff, down from about 0.7%.
4. **2025 onward:** AI started taking over routine junior work.

That is the order of events, not proof of cause. **The data cannot show that AI caused India's decline**, which began before companies used AI widely. It cannot show that US interest rates did either: across nine years of data, they barely move with Indian startup funding (correlation −0.20).

## Can you trust this?

| | |
|---|---|
| ![Scorecard](visualizations/evals/research_quality_scorecard.png) | ![Confidence](visualizations/evals/confidence_by_finding.png) |
| ![Source grades](visualizations/evals/source_grade_mix.png) | ![Company plans](visualizations/evals/company_plans_vs_actual.png) |

- We score ourselves **3.1 out of 5**. The sourcing and labelling are good. The evidence on fresher hiring is patchy, because nobody publishes an official count.
- Trust the **direction** of the trends more than exact figures.
- 20 conflicts between sources are [written down](evaluations/contradictory_evidence_register.csv), with how each was handled.
- The research and code were produced with AI agents, so every figure links to its source for you to check. [How to judge this project](evaluations/README.md) shows how to do that in four steps.

## Use the data

```bash
pip install "git+https://github.com/AHILAN123/Market-Trend"
market-trend list
market-trend show scenarios_2027
```

```python
from market_trend import load
good = load("observations", grades="A,B")   # only the stronger sources
```

Add your college's placement numbers, change the forecast assumptions, or build something new: [USING_THIS_DATA.md](dataset_release/USING_THIS_DATA.md) has worked examples. To contribute, see [CONTRIBUTING.md](CONTRIBUTING.md). College placement figures (totals only, no names) are what we need most.

## What's in the repo

| Folder | Contents |
|---|---|
| [reports/](reports/) | [Full report](reports/full_report_2010_2027.md), one-page summary, history, present, 2027 forecast, global context |
| [sectors/](sectors/README.md) | One page for each of 21 sectors |
| [evaluations/](evaluations/README.md) | Quality scores, forecast tests, conflicts, limitations |
| [visualizations/](visualizations/) | 40 charts as PNG and SVG |
| [dataset_release/](dataset_release/) | Clean CSVs with a source link and grade on every row |
| [data/](data/), [analysis/](analysis/) | Raw data and the code that builds everything |
| [research/](research/) | Detailed research notes and the list of sources |
| [docs/](docs/) | [Answers to the 50 research questions](docs/COVERAGE_50_QUESTIONS.md), original brief, package guide |
| [logs/trace.md](logs/trace.md) | A running record of how this was made, including mistakes and corrections |

Rebuild everything (under a minute): `python3 -m venv .venv && .venv/bin/pip install ".[analysis,dev]" && .venv/bin/python analysis/python/run_all.py --test`

Code is MIT. Data and text are CC BY 4.0. Releases are versioned: see [CHANGELOG.md](CHANGELOG.md).
