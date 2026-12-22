# Install and use

The `market-trend-india` package gives you the dataset as pandas tables, plus a small `market-trend` command. The loader needs only pandas. The full analysis pipeline needs the `analysis` extra.

## Install

From a clone of the repository:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e .                    # loader and CLI only
pip install -e ".[analysis,dev]"    # plus the pipeline and the tests
```

Without a clone (straight from GitHub, a tag pins the data version):

```bash
pip install "git+https://github.com/AHILAN123/Market-Trend@v1.0.0"
```

## Use it from Python

```python
import market_trend as mt

mt.__version__                 # "1.0.0"
mt.cutoff_date()               # "2026-12-22": nothing after this is labelled observed
mt.list_tables()               # every table in the release

hiring = mt.load("fresher_hiring_estimates", grades="A,B", status="observed")
obs = mt.load("observations", grades=["A"])
mt.sources(grades="A")         # the source registry, one row per cited source
mt.contradictions()            # where credible sources disagree, and what we did about it
mt.load("observations", version="1.0.0")   # an older release, downloaded once and cached
```

Every table has `source_url`, `source_grade` (A to D) and `status` (observed, estimated, projected), so the `grades` and `status` filters work on all of them.

## Use it from the command line

```bash
market-trend info                                         # version, cut-off, tables, row counts
market-trend list
market-trend show fresher_hiring_estimates --grade A,B --status observed
market-trend show observations --grade A --csv > grade_a.csv
```

Maintainers also get `market-trend build [--test]` (reruns the pipeline) and `market-trend release` (builds the release zip). See [RELEASING.md](../RELEASING.md).

## Where the data comes from

The loader looks in this order and uses the first match:

1. the folder in the `MARKET_TREND_DATA` environment variable;
2. `dataset_release/` in your clone (with `pip install -e .`);
3. the copy inside the installed package. Each package version carries the dataset of the same version, so it works offline;
4. for any other version (`version="..."` or `market-trend --data-version X.Y.Z ...`), the GitHub release asset
   `https://github.com/AHILAN123/Market-Trend/releases/download/vX.Y.Z/market-trend-dataset-vX.Y.Z.zip`,
   downloaded once into `~/.cache/market-trend/` (change it with `MARKET_TREND_CACHE`).

The code is MIT licensed. The data is CC BY 4.0: use it for anything, as long as you give credit (full text in `LICENSE-DATA.txt`). Each original source keeps its own terms.
