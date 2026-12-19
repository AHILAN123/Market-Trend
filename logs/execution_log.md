# Execution log

Last full run: 2026-12-19T23:22:18 (local time); Python 3.15.3.

| step | description | seconds | status |
|---|---|---|---|
| `build_datasets.py` | Sync raw CSVs; build observations_long and curated panels | 3.3 | ok |
| `build_event_matrices.py` | Event-impact and global-India transmission matrices | 0.3 | ok |
| `build_registry.py` | Source registry, data dictionary, source coverage matrix | 1.8 | ok |
| `descriptive_stats.py` | CAGR, YoY, real vs nominal, distributions | 0.4 | ok |
| `structural_breaks.py` | Chow, LS segmentation, CUSUM, before/after | 1.4 | ok |
| `econometrics.py` | Exploratory HAC regressions and elasticities | 1.1 | ok |
| `forecast_2027.py` | Backtests, statistical forecasts, 2027 scenarios | 1.6 | ok |
| `build_evaluations.py` | Scorecard, data/model quality reports, contradictions register | 0.4 | ok |
| `make_charts.py` | PNG + SVG charts | 8.2 | ok |
| `build_dataset_release.py` | Open-dataset release package (dataset_release/) | 3.1 | ok |
| `build_tool_data.py` | Student tool; stops if a quoted figure has gone from its source file | 0.3 | ok |
| `build_questions.py` | Questions page; stops if an answer uses a figure its source file does not have | 0.4 | ok |
