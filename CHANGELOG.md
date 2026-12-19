# Changelog

Versions follow `MAJOR.MINOR.PATCH`:
- **MAJOR**: methodology or schema changes (column changes, new grading rules, a re-based forecast model)
- **MINOR**: scheduled data refreshes (planned quarterly, after Indian IT results season) and new sectors or datasets
- **PATCH**: corrections to individual figures, links or charts

Every release states its **data cut-off date**. Each forecast is frozen at release and scored against actuals in later releases.

## [1.0.0] – 2026-12-18 (data cut-off: 18 Dec 2026)
First public release.
- 3,135 sourced observations (1,032 series, 532 sources graded A–D) covering 2010–2026
- 9 research-stream notes, a full report and 7 companion reports (history 2010–20, present 2020–26, 2027 forecast, global context, transmission, international comparison, executive synthesis)
- 21 sector one-pagers in a five-part structure, with fresher-accessibility ratings
- Reproducible Python pipeline: datasets, structural-break tests, exploratory econometrics, 2027 scenarios with rolling-origin backtests, 33 charts, 23+ tests
- Evaluations: quality scorecard (3.0/5), source coverage, data and model quality, contradictions register (18 items), limitations, open questions
- Open dataset release (`dataset_release/`), student explainer tool (`tool/`), contribution templates

### Forecasts frozen in this release (to be scored in later releases)
Base case: NASSCOM FY27 net additions ~93k; top-5 IT FY27 net +19k; IT fresher hiring FY27 ~114k (Xpheno basis); GCC headcount FY27 2.57M; 2027 startup funding $11.2bn; 2027 ICT exports $238bn; real fresher pay −2.7%. Full bands: `data/forecasts/scenarios_2027.csv`.
