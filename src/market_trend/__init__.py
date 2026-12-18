"""Market-Trend: evidence-graded open data on the Indian CS graduate job market.

    import market_trend as mt
    mt.list_tables()
    mt.load("fresher_hiring_estimates", grades="A,B", status="observed")
"""
from __future__ import annotations

from pathlib import Path


def _read_version() -> str:
    here = Path(__file__).resolve().parent
    # 1. a wheel carries VERSION inside the package; 2. a source checkout keeps it at the repo root.
    for candidate in (here / "VERSION", here.parents[1] / "VERSION"):
        if candidate.is_file():
            return candidate.read_text(encoding="utf-8").strip()
    try:
        from importlib.metadata import version

        return version("market-trend-india")
    except Exception:  # pragma: no cover - only when nothing is installed at all
        return "0.0.0"


__version__ = _read_version()

from .data import contradictions, cutoff_date, data_dir, list_tables, load, sources  # noqa: E402

__all__ = ["__version__", "contradictions", "cutoff_date", "data_dir", "list_tables", "load", "sources"]
