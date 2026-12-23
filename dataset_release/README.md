# Market-Trend: India CS Graduate Job Market Evidence, 2010-2027

Version 1.0.0. Data cutoff 2026-12-22. Compiled by Ahilan Bhattacharya and Market-Trend contributors.
Source repository (code, research notes, charts): https://github.com/AHILAN123/Market-Trend

## What this dataset is, in plain words

**A collection of published numbers about jobs for computer science graduates in India, 2010 to 2026, with forecasts for
2027.** We gathered the numbers from company filings, government statistics, research and news, put them in one
format, and marked how far each can be trusted.

**One row is one published number.** For example:

| What | Where | When | Number | Trust | Link |
|---|---|---|---|---|---|
| TCS freshers (trainees) onboarded | Global (company-wide) | FY2026 | 44,000 | Grade B, observed | [source](https://www.businesstoday.in/technology/story/tcs-sees-23000-drop-in-staff-hr-clarifies-reasons-behind-the-decline-525764-2026-04-15) |

Trust grades: A is an official source or company filing, B a reputable secondary source, C a weaker one, D unverified.

**What is inside** (`observations.csv`, 15,614 rows)

| Subject | Examples | Rows |
|---|---|---:|
| Freshers and IT companies | Fresher hiring, headcount, attrition and starting pay at TCS, Infosys, Wipro, HCLTech and others | 438 |
| Big Tech, GCCs (India offices of global companies), startups and trading firms | Campus offers, pay, share of jobs open to freshers, layoffs at each company | 309 |
| Students and colleges | Enrolment, graduates, campus placements, unemployment by age, internships, joining delays, exams, study abroad | 389 |
| Placements at every IIT | How many students registered and how many were placed at each of the 23 IITs, by year, as they told Parliament | 451 |
| Company rules and pay tracks | Minimum marks, backlog and gap rules, TCS pay by track, pay rises, bench and notice periods, bonds | 35 |
| What job ads ask for | Share of ads open to freshers, applicants per ad, skills named, remote jobs | 40 |
| AI and jobs | AI use at work, exposure of jobs, measured effects on junior hiring and on Indian job ads | 182 |
| GitHub, AI and hiring | Visible GitHub activity of students and engineers in India (group totals), AI-written code, AI skills on LinkedIn | 38 |
| Other industries in India | Chips, cars, telecom, health, e-commerce, data centres, space, government | 286 |
| Startup funding and layoffs | Yearly funding by stage, unicorns, layoffs in India and worldwide | 310 |
| Latest news and 2027 plans | Figures reported from July to December 2026, hiring plans, other people's forecasts | 246 |
| The economy | Interest rates, inflation, growth, the rupee, software exports, jobs surveys | 1,083 |
| Software jobs in other countries | Pay, employment, visas and graduates in the US, UK, Germany and others | 754 |
| India compared with other countries | Official jobs, education and growth statistics from the World Bank, the ILO, UNESCO and the Indian government | 11,053 |

Most rows (11,053) are official statistics that compare India with other countries. The other 4,561 were
collected for this study, and they are the part you won't easily find in one place elsewhere. 7,305 rows are about India.
46 rows are from before 2010 and 87 are about years after 2026.

The other files are built from this one or written by us: yearly tables, 75 events
and how they affected jobs, forecasts for 2027, 191 answered questions, and a list of places where sources disagree.

**What is not inside**

- No data about individual people: no students, salaries of named persons, or CVs.
- No job adverts and no survey of our own. We collected numbers that others published.
- No full count of freshers hired in India. Nobody publishes one.
- Very little on tier-3 colleges, and nothing that can predict one person's chances.

**Which file to open**

| You want | Open |
|---|---|
| How many freshers were hired, and who says so | `fresher_hiring_estimates.csv` |
| What freshers are paid, before and after inflation | `fresher_salary_real.csv` |
| How many CS students and graduates there are | `graduate_supply_annual.csv`, `cs_graduate_supply_forecast.csv` |
| How many fresher jobs there are for every 100 graduates | `jobs_per_100_graduates.csv` |
| How many students each IIT placed, year by year | `iit_placements.csv` |
| Short answers to questions students ask | `questions_answered.csv` |
| How the IT industry grew | `india_it_employment_annual.csv` |
| What 2027 could look like | `scenarios_2027.csv`, `firm_fresher_forecast.csv`, `bets_2027.csv` |
| What happened when, and why it mattered | `event_impact_matrix.csv` |
| Where the sources contradict each other | `contradictory_evidence_register.csv` |
| Everything | `observations.csv` |

New to this? [USING_THIS_DATA.md](USING_THIS_DATA.md) has examples you can copy, or [try the data in your browser](https://colab.research.google.com/github/AHILAN123/Market-Trend/blob/main/notebooks/start_here.ipynb).

## Summary for researchers

An evidence-graded, reconciled dataset on how the global and Indian economy changed the job market for Indian
computer-science undergraduates between 2010 and 2026, with scenario projections for 2027. It brings together
15,614 sourced data points (IT industry revenue and headcount, fresher hiring, graduate supply, starting
salaries, macro and finance indicators, AI-and-jobs signals, international comparisons), annual panels built
from them, an event-impact matrix, 2027 scenarios and forecast backtests.

Every row carries three provenance fields:

- `source_url`: where the figure comes from;
- `source_grade` (A-D): how much to trust it;
- `status` (observed, estimated or projected): what kind of number it is.

The release has 22 CSV files and 20,693 rows in total.

Headline pattern in the data: the industry kept growing, but it stopped hiring at the bottom.
NASSCOM industry revenue rose from about US$227bn (FY22) to US$315bn (FY26), while net hiring fell from about
450k (FY22) to about 135k (FY26). Mass-recruiter starting pay has been roughly flat in nominal terms since about
2010, which means a large real-terms decline.

## What is unique: the reconciliation work

Most public discussion of this topic recycles a few headline numbers. This dataset keeps the competing numbers
side by side and records why they differ.

- **The disputed "600k to 120k" fresher figure.** Xpheno, a staffing firm, estimated Indian IT fresher hiring at
  about 600,000 in FY22 and about 120,000 in FY25 (-80%). It does not disclose its method or scope.
  Our bottom-up count of disclosed joiners at six large firms (TCS, Infosys, HCLTech, Wipro, Tech Mahindra, LTIMindtree)
  is 85,529 for FY25 and 90,894 for FY26. TeamLease estimates about 230,000 engineering freshers in FY23 and about 160,000
  for FY26. NASSCOM's FY22 net hiring for *all* roles was 450,000, below Xpheno's 600,000 fresher figure.
  No single series is chosen: `fresher_hiring_estimates.csv` keeps each estimator, scope and measure (joiners,
  offers, plans, estimates) separate. The bottom-up row is explicitly labelled as partial. See register row C01.
- **GCC headcount is inside the NASSCOM totals and is never added to them.** From FY25, NASSCOM's industry headcount
  is on a base restated to include Global Capability Centres. GCC headcount (Zinnov-NASSCOM: 1.9M in FY24, 2.36M in
  FY26) is carried for context with the basis "INSIDE NASSCOM total from FY25 - do not add", which prevents
  double counting.
- **NASSCOM's FY25 restatement.** FY25 revenue was first published as US$282.6bn and revised to US$297bn in the
  2026 Strategic Review, and headcount moved to the GCC-inclusive base (5.8M FY25, 5.95M FY26). Both vintages are
  kept, labelled "as first published" and "revised". Growth rates are never computed across the break. FY25 net
  additions (133k) come from a D-grade source and are flagged.
- **One unverified claim left out.** One research stream reported a leadership change at Nvidia in
  November 2026. We did not verify it and nothing else supports it. It is not
  released as an observation: it is listed in `excluded_series.csv` (rule V1) and documented in the
  contradictions register (C10). The project only names it as a risk in the conservative scenario.
- In total, `contradictory_evidence_register.csv` documents 23 such conflicts, with treatment and confidence.
  Other examples are the Inc42 vs Tracxn startup-funding trackers, the IMF fiscal-year vs calendar-year growth
  figures, the Wheebox "employability" scores, and AICTE placement data where more students are placed than
  graduate.

## Files

| File | Rows | Size | Description |
|---|---:|---:|---|
| `observations.csv` | 15,614 | 10,289 KB | Every sourced data point in long format (one row per series x period), including ranges and non-numeric values. The master table. |
| `india_it_employment_annual.csv` | 75 | 24 KB | Annual India IT / IT-BPM panel: NASSCOM revenue, headcount and net additions (original vs GCC-restated basis), GCC headcount, company headcounts from public disclosures, derived net additions. |
| `fresher_hiring_estimates.csv` | 30 | 11 KB | All competing estimates of Indian IT fresher (entry-level) hiring, side by side, with estimator, scope and measure. The bottom-up company sum is a separate, explicitly partial row. |
| `graduate_supply_annual.csv` | 117 | 55 KB | Engineering / CS graduate supply (AISHE, AICTE, NIRF, PLFS-based) by academic year and definition family. Families are never spliced. |
| `fresher_salary_real.csv` | 9 | 4 KB | Mass-recruiter fresher CTC (nominal) deflated to 2010 and 2025 prices with the World Bank CPI. |
| `macro_global_annual.csv` | 421 | 122 KB | Annual global macro-finance panel (policy rates, yields, oil, FX, VC funding, US labour) from FRED, IMF, ECB and cited sources. |
| `macro_india_annual.csv` | 381 | 117 KB | Annual India macro panel (GDP, inflation, rates, trade, labour force) from World Bank, IMF, RBI, MoSPI. |
| `event_impact_matrix.csv` | 75 | 55 KB | Global and Indian events / policies (2008-2027) with mechanism, affected sectors, evidence and confidence. |
| `global_india_transmission_matrix.csv` | 34 | 24 KB | How each global event transmitted to Indian sectors, companies, policy and CS-graduate employment. |
| `scenarios_2027.csv` | 67 | 61 KB | Conservative / base / optimistic 2027 scenarios with P5-P95 Monte Carlo intervals. Projections, not data. |
| `firm_fresher_forecast.csv` | 18 | 7 KB | Freshers hired by six large Indian IT firms: FY26 actual, joined so far in FY27, and FY27 scenarios, with the evidence for each range. |
| `company_plans_vs_actual.csv` | 8 | 2 KB | Eight cases where a firm's fresher-hiring plan can be compared with how many actually joined. |
| `cs_graduate_supply_forecast.csv` | 15 | 3 KB | Computer engineering enrolment and graduates (AISHE, 2012-13 to 2023-24) and projected graduates to 2026-27. |
| `iit_placements.csv` | 223 | 52 KB | Students registered and placed at each of the 23 IITs, 2014-15 to 2024-25, one row per IIT per year, as each IIT told Parliament. |
| `jobs_per_100_graduates.csv` | 6 | 1 KB | Freshers hired by TCS, Infosys, Wipro and HCLTech for every 100 computer engineering graduates of the year before, FY2021 to FY2027 (projected). |
| `questions_answered.csv` | 191 | 132 KB | Questions students asked online, each with a short answer, our own view, how sure we are and the evidence page. Our words, not data. |
| `bets_2027.csv` | 8 | 3 KB | Eight dated predictions with the odds we give them, and empty columns to score them in 2027. Opinion, not evidence. |
| `forecast_backtesting.csv` | 60 | 20 KB | Rolling-origin backtest metrics (MAE, RMSE, MAPE, bias, 80% coverage) for the statistical forecast models. |
| `source_registry.csv` | 1,018 | 797 KB | One row per source: publisher, date, topic, grade, methodology, limitations, verification status. |
| `data_dictionary.csv` | 2,237 | 1,426 KB | One row per variable (series_id): definition, unit, coverage, methodology, reliability and the URLs behind it. |
| `contradictory_evidence_register.csv` | 23 | 18 KB | Documented conflicts between sources (claim A vs claim B), why they differ, and how the project treats them. |
| `excluded_series.csv` | 63 | 33 KB | Pointer rows for series NOT redistributed (licensing or verification), with reason, URL and how to obtain them. |

Plus `README.md` (this card), `USING_THIS_DATA.md` (a plain-language guide with worked pandas examples for
students, journalists, placement cells and researchers) and `CHECKSUMS.sha256` (SHA-256 of every file,
`sha256sum -c` compatible).

### Common columns

- `source_url`: Link to the page the figure was taken from. `source_url_type=project` means the row is derived by this project and the link points to the code or research note in the GitHub repository.
- `source_url_type`: `external` (original publisher) or `project` (derived here; link to repo code / notes).
- `source_grade`: Evidence grade A-D (see Grading scheme).
- `status`: observed / estimated / projected (see Status labels).
- `access_class`: open_statistics, cited_public_source, restricted_platform_summary or project_derived (see Third-party terms).
- `platform`: Name of the restricted platform the figure originates from, if any.
- `obs_id`: Stable 12-character id of the observation; joins panels to observations.csv.
- `series_id`: Variable id; documented in data_dictionary.csv.
- `value`: Value as recorded (text; may be a range or a word).
- `value_num`: Strict numeric value (empty for ranges and words).
- `value_low`: Lower bound for ranges (never averaged with value_high).
- `value_high`: Upper bound for ranges.
- `period`: Period label as published (e.g. FY2026 = Apr 2025-Mar 2026, CY2025, 2026-10).
- `period_start`: ISO start date of the period.
- `period_end`: ISO end date of the period.
- `qa_flags`: Semicolon list of quality flags (grade_D_not_for_major_conclusions, range_value, ...).
- `conflict_group`: Shared id for rows with the same series and period but different values.
- `status_source`: Status exactly as recorded by the research stream (before cutoff checks).
- `basis`: Definition / basis of the value (e.g. restated incl. GCCs; global company headcount).
- `derived`: True when computed by this project (differences, sums, ratios).
- `grade_basis`: How source_grade was assigned for this table.
- `resolution_status`: Whether the contradiction is explained, partially resolved or unresolved.
- `source_url_b`: Link for claim B (empty when claim B is an absence of corroboration).
- `underlying_series_in_release`: False when the backtested series itself is excluded from the release (metrics only).
- `in_release`: False when the source's bulk series is excluded (see excluded_series.csv).
- `status_mix`: Counts of statuses among released rows that cite this source.
- `n_obs_in_release`: Number of rows for this variable in observations.csv.
- `p50`: Median of the scenario's Monte Carlo draws.
- `placed_pct`: Students placed as a share of students registered. Each IIT counts 'registered' in its own way, so compare one IIT over the years, not one IIT with another.
- `graduates_status`: Whether the number of graduates is published, estimated or projected.
- `our_view`: Our opinion on the question. Separate from `answer`, which sticks to the evidence.
- `chance_pct`: The odds we give a prediction, in percent.
- `exclusion_rule`: X0-X3 licensing rules, V1 verification rule.

### Schemas

Every data table has `source_url`, `source_grade` and `status`. Full variable definitions are in
`data_dictionary.csv`. Column lists:

`observations.csv`: `obs_id`, `source_file`, `raw_path`, `series_id`, `series_name`, `geography`, `period`, `value`, `unit`, `status`, `source_title`, `source_org`, `source_url`, `source_grade`, `access_date`, `notes`, `status_source`, `value_num`, `value_low`, `value_high`, `period_type`, `period_start`, `period_end`, `year_key`, `annual_label`, `parse_flag`, `conflict_group`, `qa_flags`, `platform`, `source_url_type`, `access_class`

`india_it_employment_annual.csv`: `panel_year`, `fiscal_year`, `calendar_year`, `period`, `indicator`, `value`, `value_low`, `value_high`, `unit`, `status`, `source_grade`, `source_org`, `source_url`, `basis`, `derived`, `note`, `obs_id`, `source_url_type`, `platform`, `access_class`

`fresher_hiring_estimates.csv`: `fiscal_year`, `estimator`, `scope`, `measure`, `value`, `value_low`, `value_high`, `status`, `source_grade`, `source_org`, `source_url`, `in_bottom_up`, `derived`, `comparability_note`, `source_url_type`, `platform`, `access_class`

`graduate_supply_annual.csv`: `academic_year`, `ay_end_year`, `indicator`, `series_name`, `definition_family`, `value`, `value_low`, `value_high`, `unit`, `status`, `source_grade`, `source_org`, `source_url`, `note`, `obs_id`, `comparability`, `source_url_type`, `platform`, `access_class`

`fresher_salary_real.csv`: `year`, `employer`, `concept`, `nominal_lpa`, `nominal_low`, `nominal_high`, `status`, `source_grade`, `source_org`, `source_url`, `note`, `obs_id`, `cpi_2010_100`, `cpi_status`, `real_lpa_2010_prices`, `real_lpa_2010_prices_high`, `real_lpa_2025_prices`, `real_lpa_2025_prices_high`, `source_url_type`, `platform`, `access_class`

`macro_global_annual.csv`: `panel_year`, `fiscal_year`, `calendar_year`, `period`, `indicator`, `value`, `value_low`, `value_high`, `unit`, `status`, `source_grade`, `source_org`, `source_url`, `basis`, `derived`, `note`, `obs_id`, `geography`, `source_url_type`, `platform`, `access_class`

`macro_india_annual.csv`: `panel_year`, `fiscal_year`, `calendar_year`, `period`, `indicator`, `value`, `value_low`, `value_high`, `unit`, `status`, `source_grade`, `source_org`, `source_url`, `basis`, `derived`, `note`, `obs_id`, `geography`, `source_url_type`, `platform`, `access_class`

`event_impact_matrix.csv`: `event_id`, `event`, `date`, `country_or_region`, `event_category`, `event_scope`, `global_mechanism`, `indian_mechanism`, `affected_sectors`, `affected_occupations`, `positive_effects`, `negative_effects`, `observed_employment_impact`, `estimated_impact`, `evidence`, `source_url`, `evidence_quality`, `confidence`, `short_term_impact`, `long_term_impact`, `alternative_explanations`, `source_grade`, `grade_basis`, `status`, `source_url_type`

`global_india_transmission_matrix.csv`: `event_id`, `global_event`, `country_or_region_of_origin`, `event_period`, `international_economic_mechanism`, `international_sectors_affected`, `multinational_response`, `indian_sectors_affected`, `indian_policy_response`, `indian_corporate_response`, `employment_mechanism`, `undergraduate_cs_relevance`, `positive_effects`, `negative_effects`, `evidence`, `source_url`, `confidence`, `alternative_explanations`, `source_grade`, `status`, `source_url_type`

`scenarios_2027.csv`: `indicator`, `period`, `scenario`, `p10`, `p50`, `p90`, `p5`, `p95`, `mean`, `unit`, `status`, `confidence`, `method`, `assumptions`, `sources`, `baseline_comparison`, `interval`, `source_grade`, `grade_basis`, `source_url`, `source_url_type`

`firm_fresher_forecast.csv`: `firm`, `scenario`, `fy26_joined`, `fy27_joined_so_far`, `rest_low`, `rest_mode`, `rest_high`, `fy27_p10`, `fy27_p50`, `fy27_p90`, `status`, `basis`, `source_grade`, `source_url`, `source_url_type`, `grade_basis`

`company_plans_vs_actual.csv`: `firm`, `fiscal_year`, `planned`, `joined`, `joined_as_pct_of_plan`, `status`, `source_grade`, `source_url`, `source_url_type`, `grade_basis`

`cs_graduate_supply_forecast.csv`: `year_ending`, `academic_year`, `enrolment`, `graduates`, `low`, `high`, `status`, `source_grade`, `source_url`, `source_url_type`, `grade_basis`

`iit_placements.csv`: `institute`, `academic_year`, `students_registered`, `students_placed`, `placed_pct`, `status`, `source_grade`, `source_url`, `source_url_type`, `notes`

`jobs_per_100_graduates.csv`: `fiscal_year`, `freshers_hired_top4`, `graduating_class`, `computer_engineering_graduates`, `jobs_per_100_graduates`, `graduates_status`, `status`, `source_grade`, `grade_basis`, `source_url`, `source_url_type`

`questions_answered.csv`: `id`, `topic`, `question`, `answer`, `our_view`, `confidence`, `asked_on`, `evidence_pages`, `status`, `source_grade`, `grade_basis`, `source_url`, `source_url_type`

`bets_2027.csv`: `id`, `prediction`, `chance_pct`, `basis`, `model_chance_pct`, `check_with`, `check_when`, `made_on`, `result`, `scored_on`, `status`, `source_grade`, `grade_basis`, `source_url`, `source_url_type`

`forecast_backtesting.csv`: `series`, `label`, `unit`, `model`, `horizon`, `n_forecasts`, `origins`, `MAE`, `RMSE`, `MAPE_pct`, `bias`, `coverage_80`, `tiny_sample`, `n_shared`, `MAE_shared`, `MAE_skill_vs_naive`, `best_h1_by_MAE`, `underlying_series_id`, `source_url`, `source_grade`, `status`, `underlying_series_in_release`, `source_url_type`

`source_registry.csv`: `source_id`, `title`, `author`, `organisation`, `publication_date`, `observation_period`, `country`, `sector`, `topic`, `source_url`, `access_date`, `source_type`, `source_grade`, `grade_mix`, `methodology`, `key_findings`, `limitations`, `verification_status`, `n_observations`, `status`, `status_mix`, `status_basis`, `in_release`, `platform`, `access_class`, `source_url_type`

`data_dictionary.csv`: `variable`, `description`, `unit`, `country`, `sector`, `population`, `observation_period`, `n_obs`, `n_numeric`, `source`, `publication_date`, `methodology`, `missing_value_handling`, `reliability`, `limitations`, `source_file`, `n_obs_in_release`, `source_url`, `source_grade`, `status`, `n_urls`

`contradictory_evidence_register.csv`: `id`, `topic`, `claim_a`, `source_a`, `grade_a`, `claim_b`, `source_b`, `grade_b`, `nature`, `explanation`, `resolution_status`, `treatment`, `confidence`, `source_grade`, `status`, `source_url`, `source_url_b`, `source_url_type`

`excluded_series.csv`: `series_id`, `series_name`, `geography`, `unit`, `n_points_excluded`, `period_first`, `period_last`, `platform`, `source_org`, `source_url`, `source_grade`, `status`, `exclusion_rule`, `exclusion_category`, `reason`, `how_to_obtain`, `found_in`

## Grading scheme (A-D)

| Grade | Meaning | Examples | Use |
|---|---|---|---|
| A | Official: government data, regulators, and companies' own filings and results | MoSPI/PLFS, RBI, IMF, World Bank, FRED, company filings | Main conclusions |
| B | Industry bodies, job portals, research firms and papers that publish their own counts or explain their method, or good newspapers reporting what a company or government said | NASSCOM, Naukri JobSpeak, Business Standard | Main conclusions, with care |
| C | Recruitment firms' estimates, data aggregators, smaller news sites, press reports that don't say where a number comes from, one person's account | Xpheno, TeamLease, Quess, StockAnalysis | Supporting evidence, ranges |
| D | Could not be checked: blogs, social posts, and figures seen only in a search result. Never used alone for a main finding | Unattributed figures, social posts, search snippets | Never used for major conclusions (`qa_flags` marks them) |

Grade mix in `observations.csv`: A 13,057, B 1,714, C 770, D 73.
In tables without a single source per row, the grade is assigned as follows (documented in the `grade_basis`
column):

- `event_impact_matrix.csv`: the weakest grade listed in `evidence_quality`, or D when no graded evidence was
  collected.
- `scenarios_2027.csv`: the weakest grade cited among the scenario's inputs.
- `contradictory_evidence_register.csv`: the weakest grade of the two claims.
- `forecast_backtesting.csv`: the weakest grade of the backtested series.
- `data_dictionary.csv`: the most common grade of the variable's rows.
- `jobs_per_100_graduates.csv`: C, the weakest grade of the company figures behind it.
- `questions_answered.csv`: C for the whole table, because these are our own short answers.
- `bets_2027.csv`: D, because it is opinion.

## Status labels and the 2026-12-22 cutoff

- **observed**: reported for a period that has already happened, as published.
- **estimated**: a modelled, derived, approximate or third-party estimate of a past period. This includes
  differences and sums computed by this project, staffing-firm estimates and chart reads.
- **projected**: refers to the future, or is a forecast, target, plan or guidance.

The research cutoff is **2026-12-22**. No row dated after the cutoff is labelled `observed`. The pipeline
reclassifies future-dated "observed" rows to `projected`, and this release is validated for it. Status counts in
`observations.csv`: observed 13,496, estimated 1,785, projected
333.

Period conventions:

- Indian fiscal year FYyyyy runs from April of yyyy-1 to March of yyyy (FY2026 = Apr 2025-Mar 2026).
- CY is the calendar year.
- AY is the academic year.

## Forecast caveats

- Everything in `scenarios_2027.csv` is a **projection** (`status = projected`), not data.
- The scenarios come from Monte Carlo draws over stated assumption ranges. The intervals reflect only those
  ranges and are narrower than the statistical uncertainty.
- The scenario indicators themselves cannot be backtested.
- `forecast_backtesting.csv` shows that simple baselines (naive, drift) are hard to beat at these sample sizes.
  Nominal 80% intervals under-cover in backtests.
- Some series are tiny (5-6 annual points) and are flagged `tiny_sample`.
- Three backtested series are company headcounts that are not themselves redistributed. Only their metrics are
  included (`underlying_series_in_release = False`).
- Treat the 2027 numbers as scenario ranges for planning and discussion, not point predictions. Confidence labels
  (HIGH, MODERATE, LOW, INSUFFICIENT EVIDENCE) are given for each scenario row.

## Known limitations and comparability breaks

- **EUS to PLFS.** The NSSO/Labour Bureau Employment-Unemployment Surveys (to 2015-16) and the Periodic Labour
  Force Survey (2017-18 on) are not comparable. The PLFS monthly current-weekly-status series from January 2025
  is not comparable with the annual usual-status series. They are kept as separate series and never spliced.
- **GDP base change.** India's GDP moved to base year 2022-23 in 2026, from 2011-12. History uses World Bank and
  IMF series, and new-base points are kept separate.
- **CPI base change.** CPI moved to 2024=100 in late 2026, from 2012=100. Real salaries use the World Bank CPI
  (2010=100) to 2025, extended with IMF projections (see `cpi_status`).
- **NASSCOM GCC restatement** from FY25 (see above). Growth rates never cross the break.
- **Company headcounts** are global, period-end totals, not India-only. Cognizant reports on a calendar year.
- **IMF India growth** is published on a fiscal-year basis for India but on a calendar-year basis in some
  coverage.
- **Graduate supply definitions.** AICTE, AISHE and Careers360 "BTech" families differ. They are tagged
  `definition_family` and never combined.
- **Coverage gaps.** There is no official, regular series of Indian IT fresher hiring, and college-level
  placement outcomes are largely missing. Several 2026 values come from press relays (grade B/C) because primary
  releases were not yet available or were inaccessible (403).
- **Bulk series excluded for licensing** (see below). Users who need them must obtain them from the original
  platform.
- Collection was done by an AI-assisted research process with human review, and some dates in the policy
  timeline are flagged "NOT VERIFIED". Check `qa_flags`, the `evidence` text and the grade before relying on any
  single row.

## Third-party terms and what was excluded

The **CC BY 4.0 licence applies to this compilation and its annotations**:

- the selection and arrangement;
- the grades, status labels, reconciliations, derived values, matrices, scenarios and documentation.

It does not apply to the underlying facts or publications. **Each original source keeps its own terms.**
Consult them before reusing a figure outside this compilation.

Every row is tagged with an `access_class`. Counts in `observations.csv`:

- `open_statistics` (12,825 rows): official and intergovernmental statistics (IMF,
  World Bank, FRED-hosted public series, RBI, MoSPI, PIB, Eurostat, NY Fed, BLS and others), reused with
  attribution under their terms.
- `cited_public_source` (2,418 rows): individual figures quoted from public
  articles, reports and company statements, each with its link.
- `restricted_platform_summary` (351 rows): figures that originate from
  scraped, paywalled or ToS-restricted platforms (for example Levels.fyi, Naukri JobSpeak, Indeed Hiring Lab
  posts, Crunchbase News, Tracxn, Moneycontrol, Bloomberg, layoffs.fyi). Only individual summary figures as cited
  publicly are kept, each with its link, never bulk series.
- `project_derived` (20 rows): computed by this project, with a link to the code or
  research note.

No raw API caches and no bulk third-party data are included. A restricted platform that contributes more than
about 20 points from one proprietary table is dropped from the release. `excluded_series.csv` keeps one
pointer row for each dropped series, with the reason and URL:

| Rule | Platform | Series | Points excluded |
|---|---|---:|---:|
| V1 | - | 1 | 1 |
| X0 | CB Insights | 35 | 391 |
| X1 | Indeed / Hiring Lab | 6 | 158 |
| X2 | StockAnalysis.com | 19 | 137 |
| X3 | Nasdaq index data (copyrighted, hosted on FRED) | 2 | 34 |

- **X1:** the Indeed Job Postings Index monthly series (6 countries).
- **X2:** company headcount histories read from StockAnalysis.com, plus the net additions derived from them. The
  underlying figures are public in company filings and can be re-sourced from them.
- **X3:** the NASDAQ Composite, which is copyrighted and hosted on FRED.
- **V1:** the single-source Nvidia claim, excluded for verification reasons, not licensing.

62 licensing pointers and 1 verification pointer(s) in total. If you are a rights holder
and believe a figure here should not be redistributed, open an issue in the GitHub repository.

## Citation

```bibtex
@misc{bhattacharya2026markettrend,
  author       = {Ahilan Bhattacharya},
  title        = {Market-Trend: the Indian CS graduate job market, 2010--2027 (open dataset release v1.0.0)},
  year         = {2026},
  month        = Dec,
  howpublished = {\url{https://github.com/AHILAN123/Market-Trend}},
  note         = {Evidence-graded dataset, data cutoff 2026-12-22. Compilation licensed CC BY 4.0}
}
```

## How to load

With pandas, straight from GitHub (or from your own copy, with just the file name):

```python
import pandas as pd

folder = "https://raw.githubusercontent.com/AHILAN123/Market-Trend/main/dataset_release/"
obs = pd.read_csv(folder + "observations.csv")
# Main conclusions should rest on A/B-graded, observed rows:
solid = obs[obs["source_grade"].isin(["A", "B"]) & (obs["status"] == "observed")]

fresher = pd.read_csv(folder + "fresher_hiring_estimates.csv")
print(fresher[["fiscal_year", "estimator", "measure", "value", "value_low", "value_high", "source_grade"]])
```

Those links always give the newest version. For work you will cite, download a tagged release and check the files with
`sha256sum -c CHECKSUMS.sha256`.

## Versioning and contributions

Releases are versioned (`MAJOR.MINOR.PATCH`, see `CHANGELOG.md` in the repository):

- MAJOR versions change the method or schema;
- MINOR versions are data refreshes;
- PATCH versions are corrections.

The release is rebuilt from the repository with `analysis/python/build_dataset_release.py`.

Contributions of new data points are welcome, especially college-level placement outcomes. Each one needs a
source, URL, grade and an observed/projected label. See `CONTRIBUTING.md` in the repository.
