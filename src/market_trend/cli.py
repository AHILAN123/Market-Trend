"""The `market-trend` command.

    market-trend info                       version, cut-off, tables and row counts
    market-trend list                       table names
    market-trend show <table> [--grade A,B] [--status observed] [--limit 20 | --csv]
    market-trend build [--test]             rerun the analysis pipeline (source checkout only)
    market-trend release [--out dist]       zip dataset_release/ for a GitHub Release (source checkout only)
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import zipfile

import pandas as pd

from . import __version__, data, release


def cmd_info(args) -> int:
    folder = data.data_dir(args.version)
    print(f"market-trend {__version__}")
    print(f"data folder:  {folder}")
    print(f"data cut-off: {data.cutoff_date(args.version) or 'unknown'}")
    print("tables:")
    for name in data.list_tables(args.version):
        print(f"  {name:<36} {len(pd.read_csv(folder / f'{name}.csv')):>6,} rows")
    return 0


def cmd_list(args) -> int:
    print("\n".join(data.list_tables(args.version)))
    return 0


def cmd_show(args) -> int:
    df = data.load(args.table, grades=args.grade, status=args.status, version=args.version)
    if args.csv:
        df.to_csv(sys.stdout, index=False)
        return 0
    print(df.head(args.limit).to_string(index=False, max_cols=10, max_colwidth=40))
    print(f"\n{len(df):,} rows match (showing up to {args.limit}; use --csv for all of them)")
    return 0


def cmd_build(args) -> int:
    root = release.find_repo_root()
    cmd = [sys.executable, str(root / "analysis" / "python" / "run_all.py")] + (["--test"] if args.test else [])
    return subprocess.run(cmd, cwd=root).returncode


def cmd_release(args) -> int:
    root = release.find_repo_root()
    zip_path = release.build_release(root, args.out, allow_todo=args.allow_todo)
    print(f"wrote {zip_path}")
    print(f"wrote {zip_path.parent / 'RELEASE_NOTES.md'}")
    return 0


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="market-trend", description="Evidence-graded data on the Indian CS graduate job market.")
    p.add_argument("--version", action="version", version=f"market-trend {__version__}")
    p.add_argument("--data-version", dest="version", default=None, metavar="X.Y.Z",
                   help="use another release of the dataset (downloaded from GitHub and cached)")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("info", help="version, cut-off date, tables and row counts").set_defaults(func=cmd_info)
    sub.add_parser("list", help="list the tables").set_defaults(func=cmd_list)
    s = sub.add_parser("show", help="print a table, optionally filtered")
    s.add_argument("table")
    s.add_argument("--grade", help="source grades to keep, e.g. A,B")
    s.add_argument("--status", help="statuses to keep, e.g. observed or observed,estimated")
    s.add_argument("--limit", type=int, default=20, help="rows to print (default 20)")
    s.add_argument("--csv", action="store_true", help="write every matching row to stdout as CSV")
    s.set_defaults(func=cmd_show)
    b = sub.add_parser("build", help="rerun analysis/python/run_all.py (needs a source checkout and the [analysis] extra)")
    b.add_argument("--test", action="store_true", help="run the test suite after building")
    b.set_defaults(func=cmd_build)
    r = sub.add_parser("release", help="build dist/market-trend-dataset-v<VERSION>.zip and release notes")
    r.add_argument("--out", default=None, help="output folder (default: dist/ in the checkout)")
    r.add_argument("--allow-todo", action="store_true", help="release even if the CHANGELOG section says TODO")
    r.set_defaults(func=cmd_release)
    return p


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        return args.func(args)
    except (OSError, KeyError, RuntimeError, ValueError, zipfile.BadZipFile) as exc:  # OSError covers failed downloads
        msg = exc.args[0] if isinstance(exc, KeyError) and exc.args else exc
        print(f"market-trend: error: {msg}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
