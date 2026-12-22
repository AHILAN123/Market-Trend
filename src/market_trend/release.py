"""Maintainer helpers: package dataset_release/ as a versioned zip with release notes.

These work on a source checkout (they need VERSION, CHANGELOG.md and dataset_release/).
"""
from __future__ import annotations

import hashlib
import re
import zipfile
from pathlib import Path

# Files copied next to the data inside the zip, so the download is self-describing.
EXTRA_FILES = ["CITATION.cff", "LICENSE-DATA.txt"]
FIXED_TIME = (2020, 1, 1, 0, 0, 0)  # constant zip timestamps: same input, same zip bytes


def find_repo_root(start: Path | None = None) -> Path:
    """Walk up from `start` (default: the current folder) to the Market-Trend checkout."""
    here = (start or Path.cwd()).resolve()
    for folder in (here, *here.parents):
        if (folder / "VERSION").is_file() and (folder / "analysis" / "python" / "run_all.py").is_file():
            return folder
    raise FileNotFoundError("not inside a Market-Trend checkout (no VERSION + analysis/python/run_all.py found)")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_checksums(folder: Path) -> list[str]:
    """Return a list of problems with folder/CHECKSUMS.sha256 (empty when everything matches)."""
    listed = {}
    for line in (folder / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, name = line.split("  ", 1)
            listed[name] = digest
    present = {p.name for p in folder.iterdir() if p.is_file() and p.name not in {"CHECKSUMS.sha256", ".gitattributes"}}
    problems = [f"not listed in CHECKSUMS: {n}" for n in sorted(present - set(listed))]
    problems += [f"listed but missing: {n}" for n in sorted(set(listed) - present)]
    problems += [f"checksum mismatch: {n}" for n in sorted(set(listed) & present) if sha256(folder / n) != listed[n]]
    return problems


def changelog_section(changelog: str, version: str) -> str:
    """The body of the `## [version]` section of CHANGELOG.md, heading included."""
    m = re.search(rf"^## \[{re.escape(version)}\].*?(?=^## \[|\Z)", changelog, flags=re.M | re.S)
    if not m:
        raise ValueError(f"CHANGELOG.md has no '## [{version}]' section")
    return m.group(0).strip() + "\n"


def build_release(root: Path, out_dir: Path | None = None, allow_todo: bool = False) -> Path:
    """Write <out_dir>/market-trend-dataset-v<VERSION>.zip (+ .sha256 and RELEASE_NOTES.md)."""
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    data = root / "dataset_release"
    problems = verify_checksums(data)
    if problems:
        raise RuntimeError("dataset_release/ is out of date; rerun the pipeline first:\n  " + "\n  ".join(problems))
    notes = changelog_section((root / "CHANGELOG.md").read_text(encoding="utf-8"), version)
    if "TODO" in notes and not allow_todo:
        raise RuntimeError(f"the CHANGELOG section for {version} still contains TODO; finish it before releasing")

    out_dir = Path(out_dir or root / "dist")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "RELEASE_NOTES.md").write_text(notes, encoding="utf-8")
    top = f"market-trend-dataset-v{version}"
    zip_path = out_dir / f"{top}.zip"

    def add(zf: zipfile.ZipFile, arcname: str, payload: bytes) -> None:
        info = zipfile.ZipInfo(f"{top}/{arcname}", date_time=FIXED_TIME)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        zf.writestr(info, payload)

    with zipfile.ZipFile(zip_path, "w") as zf:
        for path in sorted(p for p in data.iterdir() if p.is_file() and p.name != ".gitattributes"):
            add(zf, f"dataset_release/{path.name}", path.read_bytes())
        for name in EXTRA_FILES:
            if (root / name).is_file():
                add(zf, name, (root / name).read_bytes())
        add(zf, "RELEASE_NOTES.md", notes.encode("utf-8"))
    (out_dir / f"{zip_path.name}.sha256").write_text(f"{sha256(zip_path)}  {zip_path.name}\n", encoding="utf-8")
    return zip_path
