"""Find and load the Market-Trend dataset release.

Where the data comes from, in order:

1. the folder named by the MARKET_TREND_DATA environment variable;
2. dataset_release/ in a source checkout (an editable install or running from src/);
3. the copy bundled inside the installed wheel (always the same version as the package);
4. a cached download of the GitHub release asset for that version
   (only when you ask for a version other than the installed one, or nothing local exists).

Every table is a flat CSV with `source_url`, `source_grade` (A-D) and `status`
(observed / estimated / projected) columns, so the same filters work everywhere.
"""
from __future__ import annotations

import hashlib
import io
import os
import re
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

from . import __version__

PACKAGE_DIR = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE_DIR.parents[1]
RELEASE_URL = ("https://github.com/AHILAN123/Market-Trend/releases/download/"
               "v{version}/market-trend-dataset-v{version}.zip")
CACHE_DIR = Path(os.environ.get("MARKET_TREND_CACHE", Path.home() / ".cache" / "market-trend"))


def _is_dataset(path: Path) -> bool:
    return (path / "observations.csv").is_file() and (path / "README.md").is_file()


def _verify(folder: Path) -> None:
    """Compare every file with the checksums shipped in the release."""
    for line in (folder / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        path = folder / name.strip()
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise RuntimeError(f"the downloaded dataset is incomplete or damaged: {name.strip()}")


def _download(version: str) -> Path:
    target = CACHE_DIR / f"v{version}"
    found = sorted(target.glob("*/dataset_release")) if target.exists() else []
    if found and _is_dataset(found[0]):
        return found[0]
    url = RELEASE_URL.format(version=version)
    print(f"market-trend: downloading dataset v{version} from {url}", file=sys.stderr)
    try:
        with urllib.request.urlopen(url, timeout=60) as resp:  # noqa: S310 - fixed https URL
            payload = resp.read()
    except OSError as exc:
        raise RuntimeError(f"could not download dataset v{version} ({exc}). Check the version number and your connection.") from exc
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    # Unpack and check in a temporary folder, so an interrupted download never looks like a finished one.
    with tempfile.TemporaryDirectory(dir=CACHE_DIR, prefix=f".v{version}-") as tmp:
        stage = Path(tmp) / "data"
        with zipfile.ZipFile(io.BytesIO(payload)) as zf:
            for name in zf.namelist():  # refuse absolute paths and ".." before extracting
                if name.startswith("/") or ".." in Path(name).parts:
                    raise ValueError(f"unsafe path in release zip: {name}")
            zf.extractall(stage)
        unpacked = sorted(stage.glob("*/dataset_release"))
        if not unpacked:
            raise FileNotFoundError(f"release zip for v{version} has no dataset_release/ folder")
        _verify(unpacked[0])
        if target.exists():  # an incomplete folder left by an older version of this tool
            shutil.rmtree(target)
        stage.replace(target)
    return sorted(target.glob("*/dataset_release"))[0]


def data_dir(version: str | None = None) -> Path:
    """Return the folder holding the dataset CSVs for `version` (default: the installed version)."""
    if version is None or version.lstrip("v") == __version__:
        env = os.environ.get("MARKET_TREND_DATA")
        if env:
            if not _is_dataset(Path(env)):
                raise FileNotFoundError(f"MARKET_TREND_DATA={env} does not look like a dataset release")
            return Path(env)
        for candidate in (REPO_ROOT / "dataset_release", PACKAGE_DIR / "dataset"):
            if _is_dataset(candidate):
                return candidate
        version = __version__
    return _download(version.lstrip("v"))


def list_tables(version: str | None = None) -> list[str]:
    """Names of every table in the release (CSV file names without .csv)."""
    return sorted(p.stem for p in data_dir(version).glob("*.csv"))


def _as_set(value) -> set[str] | None:
    if value is None:
        return None
    if isinstance(value, str):
        value = value.split(",")
    return {str(v).strip() for v in value if str(v).strip()}


def load(table: str, grades=None, status=None, version: str | None = None) -> pd.DataFrame:
    """Load one table as a DataFrame.

    grades: source grades to keep, e.g. "A,B" or ["A", "B"].
    status: statuses to keep, e.g. "observed" or ["observed", "estimated"].
    """
    path = data_dir(version) / f"{table.removesuffix('.csv')}.csv"
    if not path.is_file():
        raise KeyError(f"unknown table {table!r}; choose from: {', '.join(list_tables(version))}")
    df = pd.read_csv(path)
    keep_grades, keep_status = _as_set(grades), _as_set(status)
    if keep_grades:
        df = df[df["source_grade"].isin({g.upper() for g in keep_grades})]
    if keep_status:
        df = df[df["status"].isin({s.lower() for s in keep_status})]
    return df.reset_index(drop=True)


def sources(grades=None, version: str | None = None) -> pd.DataFrame:
    """The source registry: one row per cited source, with its grade and what it was used for."""
    return load("source_registry", grades=grades, version=version)


def contradictions(version: str | None = None) -> pd.DataFrame:
    """The register of places where credible sources disagree, and how each was treated."""
    return load("contradictory_evidence_register", version=version)


def cutoff_date(version: str | None = None) -> str | None:
    """The research cut-off stated in the dataset card (YYYY-MM-DD), if found."""
    text = (data_dir(version) / "README.md").read_text(encoding="utf-8")
    m = re.search(r"Data cutoff (\d{4}-\d{2}-\d{2})", text)
    return m.group(1) if m else None
