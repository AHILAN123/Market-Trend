# R ports: deferred

The brief (section 45) lists an R stack (tidyverse, ggplot2, forecast, tseries, urca, fixest, broom).
R was not installed in the build environment on 2026-12-18, so no R deliverables were written.
Untested R code was not committed.

The Python pipeline in `analysis/python/` is the reference implementation. A future port should
reproduce, at minimum:

- `structural_breaks.py` with `strucchange` (Chow / `breakpoints()` Bai-Perron / `efp()` CUSUM)
- `forecast_2027.py` backtests with `forecast` (`rwf(drift=TRUE)`, `ets(damped=TRUE)`, `Arima(c(1,1,0), include.drift=TRUE)`) and `tsCV()`
- `econometrics.py` with `sandwich::NeweyWest` standard errors

It should then compare its results with `data/forecasts/forecast_backtesting.csv` and `analysis/outputs/structural_breaks.csv`.
