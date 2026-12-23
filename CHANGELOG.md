# Changelog

Versions are numbered `MAJOR.MINOR.PATCH`:
- **MAJOR**: the method or the columns change
- **MINOR**: new data (planned every quarter, after the Indian IT firms report results), new sectors or new tables
- **PATCH**: corrections to single figures, links or charts

Every release says how recent its data is. A forecast is never edited after its release: later releases score it instead.

## [1.0.0] – 2026-12-22 (data cut-off: 22 Dec 2026)

First public release: an open record of computer science jobs in India from 2010 to 2026, with a forecast for 2027. Every number has a source, a date and a grade from A (official) to D (could not be checked).

**The dataset: 22 tables, 15,614 numbers.** They are CSV files, so they open in Excel or Google Sheets. Good ones to start with:

| File | What it tells you |
|---|---|
| `jobs_per_100_graduates.csv` | Fresher jobs at the four biggest Indian IT firms for every 100 new computer engineers |
| `iit_placements.csv` | How many students each of the 23 IITs placed, year by year |
| `fresher_salary_real.csv` | Starting pay since 2008, before and after inflation |
| `questions_answered.csv` | 191 questions people ask online, with short answers |
| `observations.csv` | Everything, one number per row |

**Also in the project**

- [A student tool](https://htmlpreview.github.io/?https://github.com/AHILAN123/Market-Trend/blob/main/tool/index.html) that opens in your browser: pick a college, a branch and sectors to see pay, chances and 2027
- [A notebook](https://colab.research.google.com/github/AHILAN123/Market-Trend/blob/main/notebooks/start_here.ipynb) to try the data with nothing to install
- [191 questions and answers](https://github.com/AHILAN123/Market-Trend/blob/main/Questions/README.md), [21 sector pages](https://github.com/AHILAN123/Market-Trend/blob/main/sectors/README.md), [a timeline of 75 events](https://github.com/AHILAN123/Market-Trend/blob/main/docs/TIMELINE_AND_BREAKS.md), [a 5-minute version](https://github.com/AHILAN123/Market-Trend/blob/main/explanation.md) and [a one-page summary](https://github.com/AHILAN123/Market-Trend/blob/main/reports/executive_synthesis.md)
- [What we think](https://github.com/AHILAN123/Market-Trend/blob/main/thinking.md), kept apart from the facts, with eight predictions and their odds
- 46 charts, and the code that rebuilds and tests everything

**How far to trust it.** We score ourselves 3.1 out of 5. Trust the direction of the trends more than the exact figures: nobody publishes an official count of the freshers hired in India. The 23 cases where sources disagree are [written down](https://github.com/AHILAN123/Market-Trend/blob/main/evaluations/contradictory_evidence_register.csv).

**The forecasts in this release** were made on 18 December 2026. The rest are in `scenarios_2027.csv`. [Others expect more hiring than we do](https://github.com/AHILAN123/Market-Trend/blob/main/reports/forecast_report_2027.md#2c-what-others-expect-added-22-december-2026).

| | Bad case | Most likely | Good case |
|---|---|---|---|
| Freshers hired by the six largest Indian IT firms, FY27 | 64,000 | 80,000 | 92,000 |
| IT fresher hiring, whole sector, FY27 | 96,000 | 114,000 | 131,000 |
| Net jobs added by the tech industry, FY27 | 31,000 | 93,000 | 179,000 |
| Starting pay after inflation, 2027 | −5.7% | −4.2% | +1.8% |

FY27 runs from April 2026 to March 2027. A fresher is a new graduate in a first job.

**Free to use.** Data, charts and text are under CC BY 4.0: share them, change them, even sell them, as long as you give credit. The code is under MIT and needs Python 3.11 or newer.
