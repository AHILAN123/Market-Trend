# How to judge this project

This page explains every measure we use to check our own work, in plain words. You don't need statistics to read it.

**Short version:** the project scores **3.1 out of 5**. Trust the direction of the trends more than the exact numbers, and treat the 2027 figures as informed estimates.

## 1. The overall score

We scored the project on 38 criteria, from 1 (poor) to 5 (does everything the brief asked).

| Part | Score | The question it answers |
|---|---|---|
| Source quality | 2.7 / 5 | Are the numbers from good places, and do separate sources agree? |
| Data quality | 3.2 / 5 | Is the data complete, consistent and fairly comparable over time? |
| Analytical quality | 2.7 / 5 | Are the methods suitable, and are the claims no stronger than the evidence? |
| Reporting quality | 3.8 / 5 | Is everything labelled, sourced, open about its gaps and repeatable? |

![Scorecard](../visualizations/evals/research_quality_scorecard.png)

These are our own scores, so be sceptical of them. The reason for each one is in the [full scorecard](research_quality/research_quality_scorecard.md), so you can disagree with specifics.

## 2. Source grades: where did a number come from?

| Grade | Meaning | Share of data points |
|---|---|---|
| A | Official: government data, regulators, and companies' own filings and results | 80% |
| B | Industry bodies, job portals, research firms and papers that publish their own counts or explain their method, or good newspapers reporting what a company or government said | 14% |
| C | Recruitment firms' estimates, data aggregators, smaller news sites, press reports that don't say where a number comes from, one person's account | 5% |
| D | Could not be checked: blogs, social posts, and figures seen only in a search result. Never used alone for a main finding | 0% |

There are 16,270 data points from 1,018 sources. One catch: most grade A data is about the economy (GDP, prices, exports). The numbers about **fresher hiring** are mostly B and C, because nobody publishes an official count.

![Source grades by topic](../visualizations/evals/source_grade_mix.png)

## 3. Confidence: how sure are we of each finding?

| Rating | What it means | Findings |
|---|---|---|
| HIGH | Several good sources agree | 6 |
| MODERATE | The direction is clear, the exact size is not | 10 |
| LOW | A reasonable estimate that could easily be wrong. Most 2027 numbers are here | 2 |
| INSUFFICIENT EVIDENCE | People say it, but the data can't show it | 2 |

![Confidence by finding](../visualizations/evals/confidence_by_finding.png)

## 4. Observed, estimated or projected?

Every data point carries one of three labels. **Observed** means it happened and someone reported it. **Estimated** means it was worked out from other numbers. **Projected** means it is a forecast. Nothing dated after 22 December 2026 can be labelled observed, and an automatic test enforces that.

## 5. How we tested the forecasts

We hid the recent years, asked each model to predict them, and compared its answers with what really happened. India's ICT exports, one year ahead, as the example:

| Measure | In plain words | Example |
|---|---|---|
| Average miss (MAE) | How far off, in real units | $5.9bn |
| Average miss in % (MAPE) | The same, as a share of the true value | 4.9% |
| Versus a simple guess (naive) | Does it beat assuming next year equals this year? | Yes: 4.9% against 9.0% |
| Bias | Does it keep missing in the same direction? | Too low by $4.1bn on average |
| Coverage | An 80% range should contain the truth 8 times in 10 | It did 7 times in 10 |

On most series, simple models did as well as or better than complicated ones, so we rely on the simple ones. **Fresher hiring can't be tested this way** because there isn't enough history. Its 2027 range comes from stated assumptions instead.

We did check one thing: whether IT firms keep their hiring promises. In 8 cases with both a plan and a result, firms hired between 68% and 340% of plan. So a company's plan is a useful hint, not a guarantee.

![Plans against results](../visualizations/evals/company_plans_vs_actual.png)

![Forecast tests](../visualizations/evals/forecast_backtest_vs_baseline.png)

More detail: [model evaluation](model_quality/model_evaluation_report.md).

## 6. When sources disagree

We found 23 important conflicts. Each one is written down with both claims, why they differ and what we did: [contradictions register](contradictory_evidence_register.csv). The best known is the claim that fresher hiring fell from 600,000 to 120,000. It comes from one staffing firm that has not published its method, so we report a range instead.

## 7. Check a number yourself

1. Find it in `dataset_release/observations.csv` (search the series name).
2. Read `source_grade` and `status` in that row.
3. Open `source_url` and compare.
4. Wrong or out of date? Open a **Dispute a figure** issue.

## All the files

| File | What's in it |
|---|---|
| [research_quality_scorecard.md](research_quality/research_quality_scorecard.md) | Every score, with its reason |
| [data_quality_report.md](data_quality/data_quality_report.md) | Gaps, odd values and breaks in the data |
| [model_evaluation_report.md](model_quality/model_evaluation_report.md) | Full forecast tests |
| [source_coverage_matrix.csv](source_quality/source_coverage_matrix.csv) | Sources by topic and type |
| [contradictory_evidence_register.csv](contradictory_evidence_register.csv) | Conflicting claims and how each was handled |
| [research_limitations.md](research_limitations.md) | What this project can't tell you |
| [unresolved_questions.md](unresolved_questions.md) | What we still don't know, and what would settle it |

*Built by `analysis/python/build_evaluations.py`, so the numbers here always match the data.*
