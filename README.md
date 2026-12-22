# Market-Trend: jobs for CS graduates in India, 2010 to 2027

**India's tech industry kept growing, but it stopped hiring at the bottom.** The money went up. Jobs for new graduates went down. Starting pay has barely moved in 18 years, and far more CS students are on the way.

This is an open study of what happened, why, and what 2027 is likely to look like. Every number links to its source, and the data is free for anyone to use.

| If you are | Start here |
|---|---|
| **A student or a parent** | [189 questions people ask online](Questions/), each with a short answer, or the [student tool](tool/) for options that fit your college and branch |
| **In a hurry** | [The 5-minute version](explanation.md) |
| **Here for the story** | [The blog post](blog.md), about 10 minutes |
| **After an opinion** | [What we think](thinking.md), with eight dated predictions you can hold us to |
| **Here for the data** | [The open dataset](#the-open-dataset) |
| **Not convinced** | [How far to trust this](evaluations/README.md), explained without jargon |

*Based on 16,230 data points from 998 sources, current to 22 December 2026. About 11,000 of those points are official statistics comparing India with other countries. Anything about 2027 is a forecast.*

**New to the words?** A *fresher* is a new graduate in a first job. A *lakh* is 100,000. *LPA* is lakhs of rupees a year. *FY26* runs from April 2025 to March 2026. A *GCC* is a global company's own office in India. *Net jobs* means people hired minus people who left.

---

## The story in one picture

![Four charts: industry revenue is up, fresher hiring at the biggest firms is down, more computer engineers graduate, and starting pay buys less than half as much as in 2010](visualizations/summary/readme_dashboard.png)

[A more detailed version, with the forecasts](visualizations/summary/detailed_dashboard.png).

## Then and now

| | At the peak (FY22) | Latest (FY26) | Change | Source |
|---|---|---|---|---|
| Indian tech industry revenue | $227bn | $315bn | **+39%** | [NASSCOM, FY22](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html), [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) |
| Net jobs added by the industry in the year | about 450,000 | about 135,000 | **−70%** | [NASSCOM, FY22](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html), [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) |
| Freshers hired by TCS, Infosys, Wipro and HCLTech | 227,000 | 83,244 | **−63%** | [FY22](https://www.businesstoday.in/technology/story/the-top-4-tech-firms-hired-22-lakh-freshers-in-fy22-how-do-they-plan-to-tackle-attrition-332031-2022-05-02); FY26: [TCS](https://www.businesstoday.in/technology/story/tcs-sees-23000-drop-in-staff-hr-clarifies-reasons-behind-the-decline-525764-2026-04-15), [Infosys](https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w05.htm), [HCLTech](https://informistmedia.com/EquityWire/48836/HCL-Tech-mgmt-says-hiring-of-freshers-in-FY27-to-be-similar-to-FY26), [Wipro](https://www.deccanherald.com/business/companies/ai-impact-wipros-campus-hiring-gradually-comes-down-in-4-years-3970729) |
| Indian startup funding (calendar 2021 and 2025, Inc42) | $42bn | $11bn | **−74%**, back to its 2017–2020 level | [Inc42](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/) |
| Starting pay at the big recruiters | ₹3.6 lakh (Infosys) | ₹3.0–3.4 lakh | Flat for 18 years, so worth **less than half of 2010** after inflation | [People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362), [World Bank prices](https://data.worldbank.org/indicator/FP.CPI.TOTL?locations=IN) |
| Computer engineering graduates a year | 2.17 lakh (2021-22) | 2.62 lakh (2023-24, latest official) | **+21%**, and rising fast | [AISHE, Ministry of Education](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf) |

FY22 was a record year: the same four firms hired about 82,000 in FY21. Their counts cover everyone they hired, in India and abroad, from all degrees. NASSCOM changed how it counts the industry around FY25, so treat the 39% and 70% as approximate.

You may have seen "fresher hiring fell from 600,000 to 120,000". That comes from [one staffing firm](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21) that has not published its method. The 63% above comes from the companies' own figures.

## More graduates for each job

![Fresher jobs at the four biggest IT firms for every 100 new computer engineers](visualizations/india/jobs_per_100_graduates.png)

Since FY25 the biggest firms have hired about a third as many freshers a year as in FY22, while the number of graduates keeps growing. Students enrolled in computer engineering nearly doubled in four years, from 9.4 lakh to 17.9 lakh ([AISHE, Ministry of Education](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf)), and most of them have not graduated yet. On past patterns, about **4.4 lakh will graduate in 2026-27** (range 3.7 to 4.5 lakh). [See the graduate numbers](visualizations/india/cs_supply_wave.png).

## How students are affected

- **Waiting.** Firms delay joining dates instead of announcing cuts. In 2024 a union complaint counted about 2,000 Infosys recruits still waiting, some for two years ([People Matters](https://www.peoplematters.in/news/strategic-hr/tech-mahindra-delays-onboarding-of-1000-freshers-amid-hiring-slowdown-48782)).
- **Offers that disappear.** IITs penalised 22 companies ([Business Today](https://www.businesstoday.in/jobs/story/oracle-among-22-firms-facing-2-year-ban-from-iit-campus-placements-over-revoked-offers-report-558027-2026-09-26)) after more than 150 offers to the 2026 batch were not honoured ([Times of India](https://timesofindia.indiatimes.com/city/hyderabad/iit-hyderabad-accounted-for-15-of-150-unhonoured-offers-two-firms-barred-for-two-years/articleshow/134525248.cms)).
- **Fewer software roles on campus.** At most campuses that gave a comparison, software offers are down this season ([Economic Times](https://m.economictimes.com/jobs/hr-policies-trends/ai-reshapes-iit-placements-cuts-traditional-software-jobs/articleshow/136487686.cms) and others; [chart](visualizations/india/campus_2026_27.png)).
- **No job yet.** Among engineering graduates aged 22 to 24, 29–36% of those in the job market had no work in 2025 ([Avanti Fellows, from the government labour survey](https://docs.avantifellows.org/analyses/plfs/entry/engineering/)).
- **Crowded openings.** Tech ads on Naukri open to people with no experience drew a typical 1,788 applicants each in December 2026, against 279 for the rest ([notes](research/notes/refresh_dec_2026.md)).
- **Fewer exits abroad.** Indian enrolment in US master's programmes fell 34% in 2025-26 ([Telangana Today, from Open Doors](https://telanganatoday.com/indian-enrolment-in-us-masters-programmes-drops-34-4)), and Canadian study permits for Indians halved in 2025 ([Tribune](https://www.tribuneindia.com/news/diaspora/indian-students-see-50-per-cent-drop-in-canadian-study-permits-in-2025/)).

Even the IITs feel it. More of their students sign up for placement every year, and about 5,000 of those who signed up in 2024-25 did not get a job through campus.

![IIT students who signed up for placement and those who got a job](visualizations/india/iit_registered_vs_placed.png)

## Why it happened

1. **2020–22, the boom.** Cheap money and the rush online. Firms took on far more people than usual.
2. **2022–24, the hangover.** Clients cut budgets and the over-hiring was reversed, while interest rates rose.
3. **2023 onward, growth without hiring.** Firms learned to earn more without adding many people. A 1% rise in revenue now brings about 0.4% more staff, down from about 0.7% ([calculated](analysis/outputs/revenue_headcount_elasticity.csv) from [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) figures).
4. **2025 onward, AI.** It started taking over routine junior work. US firms that adopted AI employ about 9% fewer juniors than similar firms ([Hosseini and Lichtinger](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf)).

![Effect of AI on job ads by experience asked for](visualizations/india/ai_effect_by_experience.png)

The best evidence with Indian data is a World Bank study of 28 million job ads. After ChatGPT came out, entry-level ads for work AI can do a lot of, such as software development, grew 21% more slowly than ads for work it barely touches, such as an electrician's. Senior roles saw no change ([World Bank](https://documents1.worldbank.org/curated/en/099520310212533663/pdf/IDU-1bf9cfe2-ce51-4c62-b46e-613807362ae4.pdf)).

**That is the order of events, not proof of cause.** India's fall in fresher hiring began before companies used AI widely. Job ads are not hires, and nobody has measured hires. Nor can the data blame US interest rates: across nine years they barely move with Indian startup funding (correlation −0.20, [calculated](analysis/outputs/econometrics_summary.md) from Inc42 and US Federal Reserve data).

## What 2027 could look like (forecast)

| | Conservative | **Most likely** | Optimistic | FY26 actual | Source |
|---|---|---|---|---|---|
| Freshers hired by the six largest IT firms, FY27 | 64,000 | **80,000** | 92,000 | 90,894 | [our forecast](data/forecasts/firm_fresher_forecast.csv); FY26: [TCS](https://www.businesstoday.in/technology/story/tcs-sees-23000-drop-in-staff-hr-clarifies-reasons-behind-the-decline-525764-2026-04-15), [Infosys](https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w05.htm), [others](research/notes/firms_it_services.md) |
| IT fresher hiring, whole sector, FY27 | 96,000 | **114,000** | 131,000 | about 120,000 | [our forecast](data/forecasts/scenarios_2027.csv); FY26: [Xpheno](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21) |
| Net jobs added by the tech industry, FY27 | 31,000 | **93,000** | 179,000 | 135,000 | [our forecast](data/forecasts/scenarios_2027.csv); FY26: [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) |
| People working in GCCs, FY27 | 2.50M | **2.57M** | 2.64M | 2.36M | [our forecast](data/forecasts/scenarios_2027.csv); FY26: [NASSCOM-Zinnov via Business Today](https://www.businesstoday.in/technology/news/story/the-big-boom-how-indias-gcc-story-hits-2030-target-4-years-early-530265-2026-05-07) |
| Indian startup funding, 2027 | $9.2bn | **$11.2bn** | $13.3bn | $10.5bn (2025) | [our forecast](data/forecasts/scenarios_2027.csv); 2025: [Tracxn](https://cxotoday.com/others/tracxn-9m-2026-report-india-tech-funding-rises-7-to-10-3b-despite-38-drop-in-deal-volume/) |
| Starting pay after inflation, 2027 | −5.7% | **−4.2%** | +1.8% | | [our forecast](data/forecasts/scenarios_2027.csv) |
| Computer engineering graduates, 2026-27 | | **4.4 lakh** | | 2.6 lakh (2023-24) | [our forecast](data/forecasts/cs_graduate_supply_forecast.csv); 2023-24: [AISHE, Ministry of Education](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf) |

**No scenario brings back 2022.** The firm-by-firm forecast (first row) is the gloomier of the two. Both can be right only if smaller employers hire about 18% more freshers than last year. We rate our confidence in these numbers LOW to MODERATE.

![Freshers hired by the largest firms, and three scenarios for FY27](visualizations/india/top_firms_fresher_hiring.png)

[Full forecast, with triggers and dates to watch](reports/forecast_report_2027.md). [Our eight predictions, with odds](thinking.md#9-our-bets-for-2027).

## Where freshers can realistically get hired

![How easily a fresher gets in, by sector](visualizations/sectoral/sector_chances.png)

GCCs hire somewhere between 0.6 and 1.5 lakh freshers a year, depending on who counts as a fresher ([HAN Digital](https://businessnewsweek.in/technology/ai-skills-could-nearly-double-fresher-pay-in-some-tech-roles-han-digital-study/), [TeamLease](https://gigantum.net/article/news/business/a047922cc9e888)). Chips, electronics and energy are growing fast but mostly hire other branches. [All 21 sectors, with the evidence](sectors/README.md).

## India compared with the world

![India and the world](visualizations/global/india_vs_world_unemployment.png)

In most countries a degree lowers your chance of being unemployed. In India it raises it: **13.5%** of people with advanced education are unemployed, against 4.2% of everyone. In the US it is 2.6% against 4.0%. These are all degrees, not only CS, for 2024 ([ILO](https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_EDU_RT_A&ref_area=IND+USA+CHN+GBR+DEU+JPN+KOR+BRA+IDN+VNM+PHL&timefrom=2010&format=.csv&sex=SEX_T)).

## When the timeline broke

![Where the timeline breaks](visualizations/structural_breaks/timeline_breaks.png)

Fresher hiring has been cut three times: in 2009, in 2017–18 and from 2022. It recovered the first two times. This time companies are growing without hiring much, and far more graduates are coming. Of all the breaks we tested in Indian data, only the surge in CS enrolment passes a strict statistical test. [All 75 events and each break, with sources](docs/TIMELINE_AND_BREAKS.md).

## The open dataset

**15,574 published numbers about CS jobs in India and the world, in plain CSV files.** One row is one number, with its source, its date, and a grade from A (official) to D (unverified). You can use it, change it and share it, even commercially, as long as you give credit ([CC BY 4.0](LICENSE-DATA.md)).

| Open this file | To find out |
|---|---|
| [fresher_hiring_estimates.csv](dataset_release/fresher_hiring_estimates.csv) | How many freshers were hired, and by whose count |
| [fresher_salary_real.csv](dataset_release/fresher_salary_real.csv) | Starting pay since 2008, before and after inflation |
| [graduate_supply_annual.csv](dataset_release/graduate_supply_annual.csv) | How many students enrol and graduate |
| [iit_placements.csv](dataset_release/iit_placements.csv) | How many students each of the 23 IITs placed, year by year |
| [scenarios_2027.csv](dataset_release/scenarios_2027.csv), [firm_fresher_forecast.csv](dataset_release/firm_fresher_forecast.csv) | Our 2027 forecast, sector by sector and firm by firm |
| [questions_answered.csv](dataset_release/questions_answered.csv) | The 189 questions and answers, ready to reuse |
| [observations.csv](dataset_release/observations.csv) | Everything, one number per row |
| [source_registry.csv](dataset_release/source_registry.csv) | Every source and its grade |

Download the [dataset_release](dataset_release/) folder, or load it in Python:

```bash
pip install "git+https://github.com/AHILAN123/Market-Trend"
```

```python
from market_trend import load
good = load("observations", grades="A,B")   # only the stronger sources
```

- [What the dataset contains, in plain words](dataset_release/README.md#what-this-dataset-is-in-plain-words)
- [How to use it, with worked examples](dataset_release/USING_THIS_DATA.md). No coding needed: every file opens in Excel or Google Sheets.
- [How to cite it](CITATION.cff). A few outside series can't be shared again, so they are [listed but left out](dataset_release/excluded_series.csv).

**What we need most is your college's placement numbers**, as totals with no names. [How to add them](CONTRIBUTING.md).

## Can you trust this?

![How sure we are of each finding](visualizations/evals/confidence_by_finding.png)

- We score ourselves **3.1 out of 5** ([the scorecard](visualizations/evals/research_quality_scorecard.png)). The sourcing and labelling are good. The evidence on fresher hiring is patchy, because nobody publishes an official count.
- Trust the **direction** of the trends more than exact figures.
- 23 conflicts between sources are [written down](evaluations/contradictory_evidence_register.csv), with how each was handled.
- Our own mistakes are written down too, in the [running log](logs/trace.md).
- The research, the writing and the code were produced with AI agents, so every figure links to its source for you to check. [Here is how, in four steps](evaluations/README.md).

## What's in the repo

| Folder | Contents |
|---|---|
| [Questions/](Questions/) | 189 real questions in 19 topics, short answers, and links to where each was asked |
| [dataset_release/](dataset_release/) | The open dataset |
| [reports/](reports/) | [One-page summary](reports/executive_synthesis.md), [full report](reports/full_report_2010_2027.md), history, present, 2027 forecast, global context |
| [sectors/](sectors/README.md) | One page for each of 21 sectors |
| [evaluations/](evaluations/README.md) | Quality scores, forecast tests, conflicts, limitations |
| [visualizations/](visualizations/) | 45 charts as PNG and SVG |
| [research/](research/) | Detailed research notes and the list of sources |
| [data/](data/), [analysis/](analysis/) | Raw data and the code that builds everything |
| [docs/](docs/) | [Events and breaks](docs/TIMELINE_AND_BREAKS.md), [credible sources used](docs/SOURCES.md), [answers to the 50 research questions](docs/COVERAGE_50_QUESTIONS.md), original brief, package guide |
| [logs/trace.md](logs/trace.md) | A running record of how this was made, including mistakes and corrections |

Rebuild everything (about a minute): `python3 -m venv .venv && .venv/bin/pip install ".[analysis,dev]" && .venv/bin/python analysis/python/run_all.py --test`

Code is MIT. Data and text are CC BY 4.0. Releases are versioned: see [CHANGELOG.md](CHANGELOG.md).
