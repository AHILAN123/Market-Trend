"""Tests for the market_trend package: versions agree, the loader filters, the CLI runs,
the release zip builds, and the bump script keeps every version string in step.

Works with the package installed (`pip install -e .[dev]`) or straight from src/.
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
REL = ROOT / "dataset_release"
try:
    import market_trend as mt
except ImportError:  # not installed: use the source tree
    sys.path.insert(0, str(ROOT / "src"))
    import market_trend as mt
from market_trend import cli, release  # noqa: E402

VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def versions_in(root: Path) -> dict[str, str | None]:
    cff = re.search(r"^version: (\S+)", (root / "CITATION.cff").read_text(encoding="utf-8"), re.M)
    log = re.search(r"^## \[(\d+\.\d+\.\d+)\]", (root / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    card_text = (root / "dataset_release" / "README.md").read_text(encoding="utf-8")
    card = re.search(r"^Version (\d+\.\d+\.\d+)\.", card_text, re.M)
    bib = re.search(r"open dataset release v(\d+\.\d+\.\d+)", card_text)
    return {
        "VERSION": (root / "VERSION").read_text(encoding="utf-8").strip(),
        "CITATION.cff": cff and cff.group(1),
        "CHANGELOG.md (top entry)": log and log.group(1),
        "dataset card": card and card.group(1),
        "dataset card citation": bib and bib.group(1),
    }


@pytest.fixture(autouse=True)
def repo_data(monkeypatch):
    """Point the loader at this checkout's dataset_release/, whatever is installed."""
    monkeypatch.setenv("MARKET_TREND_DATA", str(REL))


# ---------------------------------------------------------------- versions
def test_versions_agree():
    found = versions_in(ROOT)
    assert re.fullmatch(r"\d+\.\d+\.\d+", VERSION)
    assert mt.__version__ == VERSION, "reinstall the package (pip install -e .) after a version bump"
    assert all(v == VERSION for v in found.values()), found


# ---------------------------------------------------------------- loader
def test_default_data_dir_is_a_dataset(monkeypatch):
    monkeypatch.delenv("MARKET_TREND_DATA")
    folder = mt.data_dir()  # source checkout or the copy bundled in the wheel; never a download
    assert (folder / "observations.csv").is_file() and (folder / "CHECKSUMS.sha256").is_file()


def test_list_tables():
    tables = mt.list_tables()
    assert tables == sorted(p.stem for p in REL.glob("*.csv"))
    for name in ("observations", "fresher_hiring_estimates", "source_registry", "contradictory_evidence_register"):
        assert name in tables


def test_load_and_filters():
    full = mt.load("observations")
    assert len(full) == len(pd.read_csv(REL / "observations.csv")) > 0
    ab = mt.load("observations", grades="A,B")
    assert 0 < len(ab) < len(full) and set(ab["source_grade"]) <= {"A", "B"}
    obs = mt.load("observations.csv", status=["observed"])
    assert 0 < len(obs) < len(full) and set(obs["status"]) == {"observed"}
    both = mt.load("observations", grades=["a"], status="observed")
    assert set(both["source_grade"]) == {"A"} and set(both["status"]) == {"observed"}
    assert list(both.index) == list(range(len(both)))


def test_unknown_table():
    with pytest.raises(KeyError):
        mt.load("no_such_table")


def test_sources_contradictions_cutoff():
    assert len(mt.sources()) == len(pd.read_csv(REL / "source_registry.csv"))
    assert set(mt.sources(grades="A")["source_grade"]) == {"A"}
    assert len(mt.contradictions()) >= 17
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", mt.cutoff_date())


# ---------------------------------------------------------------- CLI
def test_cli_info_subprocess():
    env = {**os.environ, "MARKET_TREND_DATA": str(REL),
           "PYTHONPATH": os.pathsep.join(filter(None, [str(ROOT / "src"), os.environ.get("PYTHONPATH")]))}
    out = subprocess.run([sys.executable, "-m", "market_trend", "info"], capture_output=True, text=True, env=env,
                         check=True).stdout
    assert f"market-trend {VERSION}" in out
    assert f"data cut-off: {mt.cutoff_date()}" in out
    assert re.search(r"observations\s+[\d,]+ rows", out)


def test_cli_list_and_show(capsys):
    assert cli.main(["list"]) == 0
    assert "observations" in capsys.readouterr().out.split()
    assert cli.main(["show", "fresher_hiring_estimates", "--grade", "A,B", "--status", "observed", "--csv"]) == 0
    out = capsys.readouterr().out
    expected = mt.load("fresher_hiring_estimates", grades="A,B", status="observed")
    assert len(out.strip().splitlines()) == len(expected) + 1  # header + rows
    assert cli.main(["show", "no_such_table"]) == 1


# ---------------------------------------------------------------- release
def test_release_zip(tmp_path):
    zip_path = release.build_release(ROOT, tmp_path, allow_todo=True)
    top = f"market-trend-dataset-v{VERSION}"
    assert zip_path.name == f"{top}.zip"
    sums = (tmp_path / f"{zip_path.name}.sha256").read_text().split()
    assert sums == [hashlib.sha256(zip_path.read_bytes()).hexdigest(), zip_path.name]
    notes = (tmp_path / "RELEASE_NOTES.md").read_text(encoding="utf-8")
    assert notes.startswith(f"## [{VERSION}]")

    with zipfile.ZipFile(zip_path) as zf:
        names = set(zf.namelist())
        assert all(n.startswith(f"{top}/") for n in names)
        assert {f"{top}/RELEASE_NOTES.md", f"{top}/CITATION.cff", f"{top}/LICENSE-DATA.txt"} <= names
        lines = zf.read(f"{top}/dataset_release/CHECKSUMS.sha256").decode().splitlines()
        listed = {name: digest for digest, name in (line.split("  ", 1) for line in lines if line.strip())}
        data_files = {n.rsplit("/", 1)[1] for n in names if "/dataset_release/" in n} - {"CHECKSUMS.sha256"}
        assert set(listed) == data_files
        for name, digest in listed.items():
            assert hashlib.sha256(zf.read(f"{top}/dataset_release/{name}")).hexdigest() == digest, name

    again = release.build_release(ROOT, tmp_path / "again", allow_todo=True)
    assert again.read_bytes() == zip_path.read_bytes(), "the release zip should be reproducible"


def test_changelog_section():
    log = "# Changelog\n\n## [2.0.0] – x\nnew\n\n## [1.0.0] – y\nold\n"
    assert release.changelog_section(log, "2.0.0") == "## [2.0.0] – x\nnew\n"
    assert release.changelog_section(log, "1.0.0") == "## [1.0.0] – y\nold\n"
    with pytest.raises(ValueError):
        release.changelog_section(log, "3.0.0")


# ---------------------------------------------------------------- bump script
def test_bump_version_on_a_copy(tmp_path):
    for rel in ("VERSION", "CITATION.cff", "CHANGELOG.md", "LICENSE-DATA.txt", "scripts/bump_version.py"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, tmp_path / rel)
    shutil.copytree(REL, tmp_path / "dataset_release")
    major, minor, _ = map(int, VERSION.split("."))
    new = f"{major}.{minor + 1}.0"

    subprocess.run([sys.executable, str(tmp_path / "scripts" / "bump_version.py"), "minor", "--date", "2027-04-30"],
                   check=True, capture_output=True)
    found = versions_in(tmp_path)
    assert all(v == new for v in found.values()), found
    assert "date-released: 2027-04-30" in (tmp_path / "CITATION.cff").read_text()
    assert release.verify_checksums(tmp_path / "dataset_release") == []
    assert f"## [{VERSION}]" in (tmp_path / "CHANGELOG.md").read_text(encoding="utf-8"), "old entry kept"
    with pytest.raises(RuntimeError, match="TODO"):  # the stub must be filled in before releasing
        release.build_release(tmp_path, tmp_path / "dist")


def _fake_release(tmp_path, monkeypatch, damage=False):
    import hashlib, io, zipfile
    from market_trend import data
    files = {"README.md": b"card", "observations.csv": b"a\n1\n", "source_registry.csv": b"a\n1\n"}
    sums = "".join(f"{hashlib.sha256(v).hexdigest()}  {k}\n" for k, v in files.items()).encode()
    if damage:
        files.pop("source_registry.csv")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for k, v in {**files, "CHECKSUMS.sha256": sums}.items():
            z.writestr(f"market-trend-dataset-v9.9.9/dataset_release/{k}", v)
    monkeypatch.setattr(data, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(data.urllib.request, "urlopen", lambda *a, **k: io.BytesIO(buf.getvalue()))
    return data


def test_download_is_checked_and_complete(tmp_path, monkeypatch):
    assert "source_registry" in _fake_release(tmp_path, monkeypatch).list_tables("9.9.9")


def test_damaged_download_is_refused_and_not_cached(tmp_path, monkeypatch):
    data = _fake_release(tmp_path, monkeypatch, damage=True)
    with pytest.raises(RuntimeError, match="incomplete or damaged"):
        data.list_tables("9.9.9")
    assert not list(tmp_path.iterdir())


def test_missing_version_gives_a_message_not_a_traceback(tmp_path, monkeypatch, capsys):
    import urllib.error
    from market_trend import cli, data
    def fail(*a, **k):
        raise urllib.error.HTTPError("https://example.org", 404, "Not Found", None, None)
    monkeypatch.setattr(data, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(data.urllib.request, "urlopen", fail)
    assert cli.main(["--data-version", "9.9.9", "list"]) == 1
    assert "market-trend: error: could not download" in capsys.readouterr().err


def test_release_comparison(tmp_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("compare_release", Path(__file__).resolve().parents[1] / "scripts" / "compare_release.py")
    cmp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cmp)
    a, b = tmp_path / "a", tmp_path / "b"
    for d, v in ((a, "1.0000000001"), (b, "1.0")):
        d.mkdir()
        (d / "t.csv").write_text(f"x,y\n{v},text\n")
    assert cmp.differences(a, b) == []
    (b / "t.csv").write_text("x,y\n1.1,text\n")
    assert cmp.differences(a, b)
    (b / "t.csv").write_text("x,y\n1.0,other\n")
    assert cmp.differences(a, b)
    for name, same in (("t.csv", False), ("forecast_backtesting.csv", True)):  # only the model scores get the wider margin
        for d, v in ((a, "1.0002"), (b, "1.0")):
            for old in d.iterdir():
                old.unlink()
            (d / name).write_text(f"x\n{v}\n")
        assert (cmp.differences(a, b) == []) is same, name
