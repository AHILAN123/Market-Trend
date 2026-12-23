# Contributing

This project tracks the job market for Indian CS undergraduates. Its value depends on every number being traceable, so contributions follow a few rules.

## The fastest ways to help

| You have… | Do this |
|---|---|
| A new data point (a report, a filing, a government release) | Open an **Add a data point** issue |
| Your college's placement outcomes (from a placement cell or an alumni survey) | Open a **College placement outcome** issue. This is the biggest gap in the data. |
| A number in the repo you think is wrong | Open a **Dispute a figure** issue |
| A question students keep asking, or a better answer | Add a row to [Questions/questions.csv](Questions/questions.csv), with a link to where it was asked. Keep the answer to 1-2 lines from the data. An opinion goes in the `our_take` column |
| A different opinion | Tell us where [what we think](thinking.md) is wrong, with a source if you have one |
| Code or chart fixes | Open a pull request (see below) |

## Rules for any number

1. **Link the original source.** Prefer the primary document (a company filing, a MOSPI/PLFS table, an RBI release) over a news article about it.
2. **Grade the source:**
   - **A**: official: government data, regulators, and companies' own filings and results
   - **B**: industry bodies, job portals, research firms and papers that publish their own counts or explain their method, or good newspapers reporting what a company or government said
   - **C**: recruitment firms' estimates, data aggregators, smaller news sites, press reports that don't say where a number comes from, one person's account
   - **D**: could not be checked: blogs, social posts, and figures seen only in a search result. Never used alone for a main finding.
3. **Label the status:** `observed` (it happened), `estimated` (derived or modelled), or `projected` (a forecast). Anything dated after the research cut-off can't be `observed`.
4. **State the definition.** Freshers *offered*, *onboarded* or *net added*? FY (Apr–Mar) or calendar year? All degrees or BTech CS only? Most "contradictions" in this field turn out to be definition mismatches.
5. **Don't add things together across definitions.** For example, GCC headcount is already inside NASSCOM's industry total.
6. **No bulk scraped or paywalled data.** Cite single figures as they appear in public articles, with a link.

College placement submissions are published only as aggregates: offers, students placed, students registered, and median and lowest CTC. **Never include student names, roll numbers or individual offer letters.**

## Pull requests

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python analysis/python/run_all.py --test   # rebuilds everything; all tests must pass
```

- New raw observations go in `data/raw/collection/*.csv` using the 13-column schema (`series_id,series_name,geography,period,value,unit,status,source_title,source_org,source_url,source_grade,access_date,notes`). The pipeline does the rest.
- Keep pull requests focused: one dataset or one fix each.
- If you change a headline finding, update `evaluations/contradictory_evidence_register.csv` or `evaluations/research_limitations.md` too.

## Releases and versioning

- Versions follow `MAJOR.MINOR.PATCH` (see [CHANGELOG.md](CHANGELOG.md)). The current version is in `VERSION` and `CITATION.cff`.
- **The quarterly refresh is a MINOR release.** After each Indian IT results season (Jan, Apr, Jul, Oct), merge the new data points, rerun the pipeline, and **score the frozen forecasts against the actuals** in `evaluations/`.
- To release, follow [RELEASING.md](RELEASING.md): `python scripts/bump_version.py {major|minor|patch}`, fill in the CHANGELOG section, make sure `run_all.py --test` passes, then tag and push the tag. CI checks the tag against `VERSION` and publishes the GitHub Release with the dataset zip attached.
- Never edit a released forecast after the fact. Add a new forecast in the next release instead.

## Code of conduct

Be respectful, argue with evidence, and never post personal data about students. The full text is in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
