# Using this data

This folder is a set of CSV files about one question: what happened to jobs for Indian computer-science
graduates between 2010 and 2026, and what 2027 might look like. You can use it without reading the research
behind it. This page shows you how.

**No Python?** Every file opens in Excel or Google Sheets. On GitHub, open a file and press the download button. Good
ones to start with are [iit_placements.csv](iit_placements.csv), [jobs_per_100_graduates.csv](jobs_per_100_graduates.csv)
and [questions_answered.csv](questions_answered.csv). They are small, so GitHub also shows them as a table you can search.

**Nothing installed?** [Open the notebook in Google Colab](https://colab.research.google.com/github/AHILAN123/Market-Trend/blob/main/notebooks/start_here.ipynb). It loads the files, draws charts and lets you
search, all in your browser. You need a Google account to run it.

**With Python** you need pandas (and matplotlib if you want charts). Every example below runs from inside this
folder.

```bash
pip install pandas matplotlib
```

## Three columns to understand first

Every row in every file has these three columns. Check them before you quote a number.

- `source_url` is where the number came from. Open it if a number surprises you. A link to the GitHub
  repository means the number was calculated by the project, not published by someone else.
- `source_grade` says how far to trust it. A is official statistics or a company filing. B is a reputable secondary
  source. C is a weaker one, such as a blog quoting a filing. D is unverified. If people will rely on what you write,
  stick to A and B.
- `status` says what kind of number it is. `observed` was published for a period that has happened. `estimated` was
  worked out or approximated, often by us. `projected` is about the future.
  Nothing dated after 22 December 2026 is labelled observed.

The number you hear most often is "fresher hiring fell from 600,000 to 120,000". It comes from one staffing
firm that does not publish its method. Company disclosures put the six largest Indian IT firms at 85,529
freshers in FY25. Both numbers are in `fresher_hiring_estimates.csv`, next to each other, and neither is
treated as the answer. If you use one, say whose it is.

## Who this is for

**Students.** The fresher salary, graduate supply and scenario files give you a realistic picture of the
market you are entering. Read the numbers as ranges, not as your personal odds. Pay figures for mass
recruiters are typical offers, not the top-campus packages that make the news.

**Journalists.** Use `contradictory_evidence_register.csv` before you quote a headline figure. It lists 23
cases where sources disagree, and explains why. Use only grade A and B rows for claims, and link to
`source_url`.

**Placement cells.** The biggest gap in this data is college-level outcomes: how many students were placed,
where, and at what pay. If you add your college's numbers (example 5), you can compare them with the national
picture. You can also send them to the project so others can do the same.

**Researchers.** `observations.csv` is the full long-format table. The annual panels are tidy subsets with
the definitional breaks already marked. `data_dictionary.csv` describes every variable. The comparability
breaks are listed in the dataset card (README.md). Read that section before running a regression across
2017-18 (survey change) or FY25 (NASSCOM restatement).

## Example 1: how many students does each IIT place?

The 23 IITs reported these numbers for a question in Parliament. There is one row per IIT per year.

```python
import pandas as pd

iit = pd.read_csv("iit_placements.csv")

# All 23 together: how the share placed has moved
total = iit[iit["institute"] == "All 23 IITs"]
print(total[["academic_year", "students_registered", "students_placed", "placed_pct"]].to_string(index=False))

# One IIT over the years
one = iit[iit["institute"] == "IIT Kharagpur"]
print(one[["academic_year", "placed_pct"]].to_string(index=False))
```

Compare one IIT with itself over the years, not with another IIT. Each one counts "registered" in its own way, so a
league table made from this file would be wrong. These are students of all branches, not only CS.

## Example 2: fresher pay in real terms

The headline starting salary at the big IT services firms has barely moved in nominal terms since 2008. Once
you adjust for inflation, it has fallen a lot.

```python
import pandas as pd

pay = pd.read_csv("fresher_salary_real.csv")
pay = pay[["year", "employer", "nominal_lpa", "real_lpa_2025_prices", "source_grade", "source_url"]]
print(pay.to_string(index=False))

# TCS: 2008 vs 2026, in 2025 rupees (lakh per annum)
tcs = pay[pay["employer"] == "TCS"].set_index("year")["real_lpa_2025_prices"]
change = tcs[2026] / tcs[2008] - 1
print(f"TCS starting pay in 2025 rupees: {tcs[2008]:.1f} LPA (2008) -> {tcs[2026]:.1f} LPA (2026), {change:.0%}")
```

Two cautions. Some of these rows are grade C. Avoid the 2007 row for conclusions: it traces back to a Reddit post. The
2026 deflator uses IMF projections for the last stretch. The direction of the change is solid. Treat the exact
percentage as approximate.

## Example 3: India vs the world on youth unemployment

There is no single world series in the data that matches India's definition. So this chart puts India's
modelled youth (15-24) unemployment rate next to the US rate for young workers (22-27, from the New York Fed),
with the ILO world figure for 2023 as a reference point. The age bands differ, so compare the trends, not the
levels.

```python
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

obs = pd.read_csv("observations.csv")

india = obs[obs["series_id"] == "youth_ur_15_24_ilo_model"].copy()
india["year"] = india["period"].astype(int)

us = obs[obs["series_id"] == "US_NYFED_UR_YOUNG_WORKERS"].copy()
us["year"] = us["period"].str[:4].astype(int)
us = us.groupby("year", as_index=False)["value_num"].mean()   # average of the monthly points in each year

world = obs[obs["series_id"] == "ILO_YOUTH_UR"].iloc[0]

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(india["year"], india["value_num"], marker="o", label="India, ages 15-24 (World Bank / ILO model)")
ax.plot(us["year"], us["value_num"], marker="o", label="United States, ages 22-27 (NY Fed)")
ax.scatter([2023], [world["value_num"]], color="black", zorder=3, label="World, ages 15-24, 2023 (ILO)")
ax.set_ylabel("Unemployment rate, %")
ax.set_title("Youth unemployment: India vs other references")
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig("youth_unemployment_india_vs_world.png", dpi=150)
```

For Indian graduates specifically, look at the `plfs_ur_youth_*` series in `macro_india_annual.csv`. Those
come from the Periodic Labour Force Survey (official, 2017-18 onward). Do not join them to the older EUS
numbers: the surveys are not comparable.

## Example 4: keep only grade A and B evidence

This is the filter to apply before you use the data for anything serious.

```python
import pandas as pd

obs = pd.read_csv("observations.csv")
solid = obs[obs["source_grade"].isin(["A", "B"])]
print(f"{len(solid):,} of {len(obs):,} rows are grade A or B")

# Further restrict to published past values, not estimates or projections
solid_observed = solid[solid["status"] == "observed"]

# The same filter works on every file, because they all share the columns
fresher = pd.read_csv("fresher_hiring_estimates.csv")
print(fresher[fresher["source_grade"].isin(["A", "B"])][
    ["fiscal_year", "estimator", "measure", "value", "value_low", "value_high", "status"]].to_string(index=False))
```

Grade D rows also carry `grade_D_not_for_major_conclusions` in the `qa_flags` column of `observations.csv`.

## Example 5: add your own college's data point

Say your placement cell knows that 412 of 540 CS graduates from the 2025-26 batch were placed, at a median
offer of 4.2 LPA. Here is how to add that to your copy of the data with the same columns, so it sits
alongside everything else.

```python
import pandas as pd

obs = pd.read_csv("observations.csv")

mine = pd.DataFrame([
    dict(series_id="COLLEGE_X_CS_PLACED_SHARE", series_name="College X: share of CS graduates placed",
         geography="India", period="AY2025-26", value="76.3", value_num=76.3, unit="percent",
         status="observed", source_title="College X placement report 2025-26", source_org="College X placement cell",
         source_url="https://example.edu/placements-2025-26.pdf", source_grade="B",
         access_date="2026-12-19", notes="412 of 540 graduates; offers accepted, not just made"),
    dict(series_id="COLLEGE_X_CS_MEDIAN_CTC", series_name="College X: median CS offer",
         geography="India", period="AY2025-26", value="4.2", value_num=4.2, unit="lakh INR per annum",
         status="observed", source_title="College X placement report 2025-26", source_org="College X placement cell",
         source_url="https://example.edu/placements-2025-26.pdf", source_grade="B",
         access_date="2026-12-19", notes="median of accepted offers"),
])

combined = pd.concat([obs, mine], ignore_index=True)
combined.to_csv("observations_with_my_college.csv", index=False)

# Compare with the national picture: PLFS median pay for recent engineering graduates
print(obs[obs["series_id"].str.startswith("PLFS_ENGG_WAGE")][["series_id", "period", "value", "unit", "source_grade"]])
```

Some rules make a data point useful to others:

- Give a real link (a published placement report, an NIRF filing or a press release).
- Say whether the numbers are offers or joiners.
- Grade it honestly. An official NIRF filing is A. Your own placement report is B. A number someone told you
  is D.

To contribute it back, see CONTRIBUTING.md in the GitHub repository. It explains the grading rules and has an
issue template for new data points.

## Example 6: re-run a forecast with your own assumptions

The 2027 scenarios are simple on purpose. NASSCOM net hiring for FY27 is modelled as:

> FY26 headcount x revenue growth x how strongly headcount follows revenue (the elasticity)

Each input is drawn from a range. The project's base case uses revenue growth of 3-6% and an elasticity of
0.25-0.45. If you think AI will keep weakening the link between revenue and hiring, lower the elasticity and
see what happens.

```python
import numpy as np
import pandas as pd

panel = pd.read_csv("india_it_employment_annual.csv")
fy26 = panel[(panel["indicator"] == "nasscom_direct_employment") & (panel["period"] == "FY2026")]
headcount = fy26["value"].iloc[0] * 1e6          # 5.95 million, GCC-inclusive basis
print(f"FY26 headcount: {headcount:,.0f} ({fy26['source_grade'].iloc[0]}-grade, {fy26['source_url'].iloc[0]})")

rng = np.random.default_rng(1)
n = 20_000

def net_additions(growth_low, growth_mode, growth_high, el_low, el_mode, el_high):
    growth = rng.triangular(growth_low, growth_mode, growth_high, n) / 100
    elasticity = rng.triangular(el_low, el_mode, el_high, n)
    return headcount * growth * elasticity

mine = net_additions(3, 4.5, 6, 0.10, 0.20, 0.30)   # same revenue view as the base case, weaker hiring link
p10, p50, p90 = np.percentile(mine, [10, 50, 90])
print(f"My FY27 net additions: {p50:,.0f} (80% range {p10:,.0f} to {p90:,.0f})")

scen = pd.read_csv("scenarios_2027.csv")
ref = scen[scen["indicator"].str.startswith("NASSCOM IT-BPM") & (scen["period"] == "FY2027")]
print(ref[["scenario", "p10", "p50", "p90"]].round(-3).to_string(index=False))
```

For comparison, FY26 net additions were about 135,000. The ranges come only from the assumptions you put in.
They say nothing about the chance that your assumptions are right. That is also true of the project's own
scenarios.

The full forecasting code is in `analysis/python/forecast_2027.py` in the GitHub repository. It also covers
the statistical models and their backtests, which are summarised in `forecast_backtesting.csv`.

## What is not in here, and why

Some series were left out because their owners do not allow bulk redistribution:

- the Indeed job-postings index;
- company headcount histories copied from StockAnalysis.com;
- the NASDAQ index.

`excluded_series.csv` lists each one, with the link and how to get it yourself. The company headcounts are
public in annual reports, so re-sourcing them from the filings is a good first contribution.

## Checking your copy

```bash
sha256sum -c CHECKSUMS.sha256        # on macOS: shasum -a 256 -c CHECKSUMS.sha256
```

## Credit

The compilation is CC BY 4.0. Cite it as:

> Ahilan Bhattacharya, Market-Trend: the Indian CS graduate job market, 2010-2027,
> https://github.com/AHILAN123/Market-Trend

Each original source keeps its own terms.
