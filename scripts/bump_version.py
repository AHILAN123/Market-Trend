#!/usr/bin/env python3
"""Bump the project version everywhere it is written down.

    python scripts/bump_version.py patch            # 1.0.0 -> 1.0.1
    python scripts/bump_version.py minor            # 1.0.0 -> 1.1.0 (quarterly data refresh)
    python scripts/bump_version.py major            # 1.0.0 -> 2.0.0 (method or schema change)
    python scripts/bump_version.py minor --dry-run  # show what would change

Updates VERSION, CITATION.cff (version and date-released), the dataset card
(dataset_release/README.md, plus its line in CHECKSUMS.sha256) and adds a
CHANGELOG.md stub with TODO markers. `market-trend release` refuses to run until
the TODOs are filled in. The research cut-off in analysis/python/common.py is
NOT changed here: that is a data decision, made when the new data is merged.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")


def next_version(current: str, part: str) -> str:
    m = SEMVER.match(current)
    if not m:
        raise SystemExit(f"VERSION is not MAJOR.MINOR.PATCH: {current!r}")
    major, minor, patch = map(int, m.groups())
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def sub_once(pattern: str, repl: str, text: str, where: str) -> str:
    new, n = re.subn(pattern, repl, text, flags=re.M)
    if n == 0:
        raise SystemExit(f"could not find {pattern!r} in {where}")
    return new


def changelog_stub(new: str, old: str, today: str) -> str:
    return (
        f"## [{new}] – {today} (data cut-off: TODO)\n"
        "TODO: one line on what this release is.\n"
        "- TODO: new data, corrections, new sectors or datasets\n\n"
        f"### Forecasts from v{old} scored against actuals\n"
        "TODO: see evaluations/ for the scoring table.\n\n"
        "### Forecasts frozen in this release (to be scored in later releases)\n"
        "TODO: base-case values; full bands in `data/forecasts/scenarios_2027.csv`.\n\n"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("part", choices=["major", "minor", "patch"])
    ap.add_argument("--date", default=dt.date.today().isoformat(), help="release date (default: today)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    old = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    new = next_version(old, args.part)
    files: dict[Path, str] = {ROOT / "VERSION": new + "\n"}

    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    cff = sub_once(r"^version: .*$", f"version: {new}", cff, "CITATION.cff")
    cff = sub_once(r"^date-released: .*$", f"date-released: {args.date}", cff, "CITATION.cff")
    files[ROOT / "CITATION.cff"] = cff

    card_path = ROOT / "dataset_release" / "README.md"
    card = card_path.read_text(encoding="utf-8")
    card = sub_once(r"^Version \d+\.\d+\.\d+\.", f"Version {new}.", card, "dataset card")
    card = re.sub(r"open dataset release v\d+\.\d+\.\d+", f"open dataset release v{new}", card)
    files[card_path] = card

    # The card is listed in CHECKSUMS.sha256; keep that line in step with the edit.
    sums_path = ROOT / "dataset_release" / "CHECKSUMS.sha256"
    digest = hashlib.sha256(card.encode("utf-8")).hexdigest()
    files[sums_path] = sub_once(r"^[0-9a-f]{64}  README\.md$", f"{digest}  README.md",
                                sums_path.read_text(encoding="utf-8"), "CHECKSUMS.sha256")

    log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if f"## [{new}]" in log:
        raise SystemExit(f"CHANGELOG.md already has a section for {new}")
    first = log.find("\n## [")
    if first < 0:
        raise SystemExit("CHANGELOG.md has no '## [x.y.z]' section to insert above")
    files[ROOT / "CHANGELOG.md"] = log[: first + 1] + changelog_stub(new, old, args.date) + log[first + 1:]

    print(f"{old} -> {new}")
    for path, text in files.items():
        print(f"  {'would update' if args.dry_run else 'updated'} {path.relative_to(ROOT)}")
        if not args.dry_run:
            path.write_text(text, encoding="utf-8")
    if not args.dry_run:
        print("\nNext: fill in the CHANGELOG TODOs, update CUTOFF/TODAY_STR in analysis/python/common.py if the "
              "data cut-off moved, rerun the pipeline and tests. See RELEASING.md.")


if __name__ == "__main__":
    sys.exit(main())
