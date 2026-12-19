#!/usr/bin/env python3
"""Run the whole quantitative pipeline end to end.

    .venv/bin/python analysis/python/run_all.py          # build everything
    .venv/bin/python analysis/python/run_all.py --test   # build, then run pytest

Order matters: raw sync -> long table and panels -> matrices -> registry -> stats ->
breaks -> econometrics -> forecasts -> evaluations -> charts. A record of the run is
written to logs/execution_log.md.
"""
from __future__ import annotations

import datetime as dt
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STEPS = [
    ("build_datasets.py", "Sync raw CSVs; build observations_long and curated panels"),
    ("build_event_matrices.py", "Event-impact and global-India transmission matrices"),
    ("build_registry.py", "Source registry, data dictionary, source coverage matrix"),
    ("descriptive_stats.py", "CAGR, YoY, real vs nominal, distributions"),
    ("structural_breaks.py", "Chow, LS segmentation, CUSUM, before/after"),
    ("econometrics.py", "Exploratory HAC regressions and elasticities"),
    ("forecast_2027.py", "Backtests, statistical forecasts, 2027 scenarios"),
    ("build_evaluations.py", "Scorecard, data/model quality reports, contradictions register"),
    ("make_charts.py", "PNG + SVG charts"),
    ("build_dataset_release.py", "Open-dataset release package (dataset_release/)"),
    ("build_tool_data.py", "Student tool; stops if a quoted figure has gone from its source file"),
    ("build_questions.py", "Questions page; stops if an answer uses a figure its source file does not have"),
]


def main():
    log = ["# Execution log", "", f"Last full run: {dt.datetime.now().isoformat(timespec='seconds')} (local time); "
           f"Python {sys.version.split()[0]}.", "", "| step | description | seconds | status |", "|---|---|---|---|"]
    ok = True
    for script, desc in STEPS:
        t0 = time.time()
        print(f"==> {script}: {desc}", flush=True)
        r = subprocess.run([sys.executable, str(HERE / script)], cwd=ROOT)
        status = "ok" if r.returncode == 0 else f"FAILED ({r.returncode})"
        log.append(f"| `{script}` | {desc} | {time.time() - t0:.1f} | {status} |")
        if r.returncode != 0:
            ok = False
            break
    if ok and "--test" in sys.argv:
        t0 = time.time()
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", str(ROOT / "tests")], cwd=ROOT)
        log.append(f"| `pytest tests/` | Data-integrity tests | {time.time() - t0:.1f} | {'ok' if r.returncode == 0 else 'FAILED'} |")
        ok = r.returncode == 0
    (ROOT / "logs" / "execution_log.md").write_text("\n".join(log) + "\n", encoding="utf-8")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
