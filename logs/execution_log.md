# Execution log

Last full run: 2026-12-18T21:41:51 (local time); Python 3.15.3.

| step | description | seconds | status |
|---|---|---|---|
| `build_datasets.py` | Sync raw CSVs; build observations_long and curated panels | 0.8 | ok |
| `build_event_matrices.py` | Event-impact and global-India transmission matrices | 0.2 | ok |
| `build_registry.py` | Source registry, data dictionary, source coverage matrix | 0.9 | ok |
| `descriptive_stats.py` | CAGR, YoY, real vs nominal, distributions | 0.2 | ok |
| `structural_breaks.py` | Chow, LS segmentation, CUSUM, before/after | 1.1 | ok |
| `econometrics.py` | Exploratory HAC regressions and elasticities | 0.9 | ok |
| `forecast_2027.py` | Backtests, statistical forecasts, 2027 scenarios | 1.3 | ok |
| `build_evaluations.py` | Scorecard, data/model quality reports, contradictions register | 0.2 | ok |
| `make_charts.py` | PNG + SVG charts | 6.0 | ok |
| `pytest tests/` | Data-integrity tests | 0.4 | ok |
