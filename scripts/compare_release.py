#!/usr/bin/env python3
"""Compare two copies of dataset_release/ and fail if the data differs.

    python scripts/compare_release.py <committed folder> <rebuilt folder>

Different machines round the last digits of a calculation differently, so numbers may differ by one part in a million.
Anything else (a missing file, column or row, a changed value or text) is an error.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

TOLERANCE = 1e-6


def differences(a: Path, b: Path) -> list[str]:
    out = []
    names = sorted({p.name for p in a.glob("*.csv")} | {p.name for p in b.glob("*.csv")})
    for name in names:
        if not (a / name).exists() or not (b / name).exists():
            out.append(f"{name}: only in one copy")
            continue
        x, y = (pd.read_csv(d / name, dtype=str, keep_default_na=False) for d in (a, b))
        if list(x.columns) != list(y.columns) or len(x) != len(y):
            out.append(f"{name}: {len(x)} rows x {len(x.columns)} columns against {len(y)} x {len(y.columns)}")
            continue
        for c in x.columns:
            diff = x[c] != y[c]
            if diff.any():
                p, q = (pd.to_numeric(d.loc[diff, c], errors="coerce").to_numpy(float) for d in (x, y))
                real = ~np.isclose(p, q, rtol=TOLERANCE, atol=1e-12)  # text becomes NaN, which never counts as close
                if real.any():
                    i = np.flatnonzero(diff)[np.flatnonzero(real)[0]]
                    with np.errstate(all="ignore"):
                        gap = np.nanmax(np.append(np.abs(p - q) / np.maximum(np.abs(p), np.abs(q)), 0))
                    out.append(f"{name}, {c}: {int(real.sum())} cells differ (largest gap {gap:.2g}), e.g. row {i + 2}: "
                               f"{x[c].iloc[i][:60]!r} against {y[c].iloc[i][:60]!r}")
    return out


if __name__ == "__main__":
    found = differences(Path(sys.argv[1]), Path(sys.argv[2]))
    print("\n".join(found) or "The two copies hold the same data.")
    if found and os.environ.get("GITHUB_ACTIONS"):  # also show the result on the run's public summary page
        print("::error title=Committed dataset is out of date::" + "%0A".join(found[:40]).replace("\r", ""))
    sys.exit(bool(found))
