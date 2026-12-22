# Releasing a new version

Every release is a frozen, citable snapshot: a version number, a data cut-off date, a dataset zip on GitHub and a set of forecasts that later releases score. The version is written in one place, `VERSION`. Everything else is checked against it by `tests/test_package.py`.

Which number to bump (see [CHANGELOG.md](CHANGELOG.md)):

- **patch** (1.0.0 to 1.0.1): corrections to individual figures, links or charts
- **minor** (1.0.0 to 1.1.0): the quarterly data refresh, new sectors or datasets
- **major** (1.0.0 to 2.0.0): method or schema changes

## Steps

1. **Merge the new data** into `data/raw/collection/`. If the research cut-off moved, update `CUTOFF` and `TODAY_STR` in `analysis/python/common.py`. The pages, charts, tests and citation take the date from there. Check the dates written in README.md, blog.md, explanation.md and the reports by hand.

2. **Bump the version.**

   ```bash
   python scripts/bump_version.py minor      # or patch / major; add --dry-run to preview
   ```

   This updates `VERSION`, `CITATION.cff` (version and date-released), the dataset card version (and its checksum), and adds a `CHANGELOG.md` stub marked TODO.

3. **Fill in the CHANGELOG section.** Replace every TODO: the data cut-off date, what changed, how the forecasts frozen in the previous release scored against actuals (and which predictions in `data/forecasts/bets_2027.csv` came true), and the new forecasts frozen in this release. `market-trend release` refuses to run while a TODO is left.

4. **Rebuild and test.**

   ```bash
   pip install -e ".[analysis,dev]"
   market-trend build --test          # same as: python analysis/python/run_all.py --test
   market-trend release               # optional local preview: writes dist/
   ```

5. **Commit, tag and push the tag.**

   ```bash
   git add -A && git commit -m "Release vX.Y.Z"
   git tag -a vX.Y.Z -m "Market-Trend vX.Y.Z"
   git push origin main
   git push origin vX.Y.Z
   ```

6. **CI creates the GitHub Release.** `.github/workflows/release.yml` checks the tag matches `VERSION`, reruns the pipeline and tests, builds `market-trend-dataset-vX.Y.Z.zip` (plus a `.sha256`) and publishes the Release with the CHANGELOG section as its notes. If the tag and `VERSION` disagree, the job stops before publishing anything.

7. **Optional: push the dataset to Hugging Face** (replace `<user>`). The first command makes a copy with the settings block the Hub needs at the top of its page:

   ```bash
   python scripts/huggingface_folder.py <user>/market-trend-india
   hf upload <user>/market-trend-india dist/huggingface . --repo-type dataset --commit-message "vX.Y.Z"
   hf repos tag create <user>/market-trend-india vX.Y.Z --repo-type dataset
   ```

## Rules

- Never move or delete a pushed tag. If a release is wrong, fix it and release a patch.
- Never edit a forecast after its release. Add a new one in the next release and score the old one.
- The release zip contains exactly the `dataset_release/` committed at the tag, its `CHECKSUMS.sha256`, `CITATION.cff`, `LICENSE-DATA.txt` and `RELEASE_NOTES.md`.
