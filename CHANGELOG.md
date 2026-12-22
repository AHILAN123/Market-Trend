# Changelog

Versions follow `MAJOR.MINOR.PATCH`:
- **MAJOR**: methodology or schema changes (column changes, new grading rules, a re-based forecast model)
- **MINOR**: scheduled data refreshes (planned quarterly, after Indian IT results season) and new sectors or datasets
- **PATCH**: corrections to individual figures, links or charts

Every release states its **data cut-off date**. Each forecast is frozen at release and scored against actuals in later releases.

## [1.0.0] – 2026-12-22 (data cut-off: 22 Dec 2026)
First public release.
- 16,230 sourced observations (2,274 series, 998 sources graded A–D) covering 2010–2026; about 11,000 are official India-and-world comparison statistics. The public dataset holds 15,574, because some third-party series cannot be redistributed
- 20 research notes, a full report and 7 companion reports (history 2010–20, present 2020–26, 2027 forecast, global context, transmission, international comparison, one-page summary)
- 21 sector pages, each opening with a short box in plain words: what is going on, whether a fresher can get in, and our view
- Reproducible Python pipeline: datasets, structural-break tests, exploratory econometrics, 2027 scenarios with rolling-origin backtests, 45 charts, about 300 tests
- Evaluations: a plain-language guide, quality scorecard (3.1/5), source coverage, data and model quality, contradictions register (23 items), limitations, open questions
- Questions folder: 189 questions people ask online, in 19 topics, each with a 1-2 line answer from the data and one line of opinion
- What we think (`thinking.md`): opinions kept apart from the facts, with eight dated predictions to be scored in 2027 (`data/forecasts/bets_2027.csv`)
- Open dataset (`dataset_release/`): 22 CSV files, among them placements at every IIT, fresher jobs per 100 graduates, the answered questions and our dated predictions
- Student tool in plain words (`tool/`): pick a college, a branch and sectors to see pay, chances and 2027. It opens in the browser from the front page. Contribution templates
- Notebook (`notebooks/start_here.ipynb`): try the data in Google Colab with nothing to install
- A comparison of our FY27 forecast with those of HAN Digital, TeamLease and recruitment firms
- Python 3.11 or newer. Code under MIT; data, charts and text under CC BY 4.0

### Forecasts frozen in this release (made on 18 December 2026, to be scored in later releases)
Base case: NASSCOM FY27 net additions ~93k; top-5 IT FY27 net +19k; IT fresher hiring FY27 ~114k (Xpheno basis); freshers at the six largest IT firms FY27 ~80k; computer engineering graduates 2026-27 ~4.4 lakh; GCC headcount FY27 2.57M; 2027 startup funding $11.2bn; 2027 ICT exports $238bn; real fresher pay −4.2%. Full bands: `data/forecasts/scenarios_2027.csv`.
