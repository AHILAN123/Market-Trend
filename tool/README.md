# Fresher market explainer

A single-page tool for Indian CS-family students graduating into 2027. It is an **explainer, not a predictor**.

A student picks:
- a college tier: IIT or top NIT; other NIT, IIIT or top private; tier-2 private or state; or tier-3;
- a branch: CSE/IT, AI/ML/DS, ECE, other engineering, or BCA/BSc;
- the sectors they are interested in.

The page then shows, from this repo's research only:

| Section | What it shows | Where the data comes from |
|---|---|---|
| Pay readout | The median pay band for colleges like yours, on a log-scale ladder from mass-recruiter offers (₹3–3.6 lakh) to quant/HFT outliers (₹1–2.4 crore, flagged as under 3% of offers even at IIT Kharagpur) | `research/notes/graduate_supply_outcomes.md`, `research/notes/india_it_gcc_startups.md`, `reports/full_report_2010_2027.md` |
| Limits of the data | Why there are no placement odds, plus the five biggest evidence gaps | `reports/`, `sectors/`, `evaluations/research_limitations.md` |
| Sectors | Fresher accessibility rating (analyst judgement), a one-line reason, the 2026 direction, the 2027 base case and confidence for each sector, with campus-tier notes where the sector file gives one | `sectors/README.md` and `sectors/<name>/README.md` |
| Pay | Median salary by NIRF rank band, and mass-recruiter pay in nominal and real (2025-price) terms | `research/notes/graduate_supply_outcomes.md`, `data/processed/fresher_salary_real.csv` |
| 2027 forecast | Conservative, base and optimistic scenarios, read for your tier and your sectors, with P10–P90 model intervals | `reports/forecast_report_2027.md`, `data/forecasts/scenarios_2027.csv`, sector files |
| What helps | Evidence-backed levers (proof of real work, AI fluency, internships and PPOs, GCC, BFSI and cyber routes, location, mass recruiters as a fallback, the narrowing of routes abroad), each with sources and an evidence-strength label | research notes and reports |

Every figure links to its original source (where one exists), to the repo file it was taken from, and to its source grade (A–D).

## What it deliberately does not do

- **No placement probabilities.** No dataset links individual students to outcomes, college "placed" figures are self-reported, and sector-wide fresher levels are uncertain by about ±50%. The page shows bands and ratings only.
- **No invented numbers.** The build script checks every quoted figure against a verbatim snippet in its repo file and fails if one is missing.
- **No network requests.** The page is self-contained: inline CSS and JS, with the data embedded as JSON. It uses system fonts.

## Files

| File | Role |
|---|---|
| `tool/template.html` | Page source: layout, styles and rendering code. Edit this, not `index.html`. |
| `tool/tool_data.json` | The extracted data (generated). |
| `tool/index.html` | The finished page: the template with the JSON inlined (generated). Open it in any browser. |
| `analysis/python/build_tool_data.py` | Generator: parses the repo files, verifies every snippet, and writes the two generated files. |

## Rebuild

From the repo root:

```bash
.venv/bin/python analysis/python/build_tool_data.py
```

The script uses only the Python standard library. Rebuild after any change to the sector files, research notes, reports, `data/processed/fresher_salary_real.csv` or `data/forecasts/scenarios_2027.csv`. If a quoted figure has changed or moved, the build stops and lists the missing snippet. Update the claim in `build_tool_data.py` to match the source, rather than editing the page.

To add a lever or a figure, add an entry in `build_tool_data.py` with `src(label, url, repo_file, verbatim_snippet, grade)`. The snippet must appear word for word in the repo file.

## Limitations

- **Tier mapping is an approximation.** The four college tiers are matched to NIRF rank bands (1–25, 26–100 and 101–200). Tier-3 colleges are not in NIRF data at all: only 263 of 2,897 AICTE engineering colleges publish outcomes. For them the page uses mass-recruiter pay and the PLFS median.
- **NIRF salaries are self-reported** CTC medians of institute medians, not audited outcomes.
- **Ratings are for a median fresh BTech CS graduate.** The repo has no ratings or outcome data for BCA/BSc or non-CS branches. The branch notes say so, and BCA/BSc students should read every rating as an upper bound.
- **Sector ratings and most sector scenarios are analyst judgement** from cited evidence, and are labelled that way on the page. The six-step meter only orders the rating words; it is not a measurement.
- **Forecasts were made on 18 December 2026.** Scenario weights (about 30/55/15%) are analyst judgement about the economy, not anyone's chance of a job. Where the forecast report and the scenario CSV disagree (the base-case real pay fall is about 5% in the report and 1–4% in the Monte Carlo), the page shows both.
- **Known evidence gaps:** there is no CS-specific PLFS data, no GCC fresher counts, and no verified tier-2/3 outcomes for the 2026-27 season. Fresher-hiring totals are disputed (Xpheno's 600k to 120k against a bottom-up 83–88k for five firms). There is also no causal study of AI and Indian fresher hiring.
- Choices are remembered only in the viewer's own browser (localStorage). Nothing is sent anywhere.
