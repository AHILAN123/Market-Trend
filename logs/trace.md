# Project trace

A running, append-only record of everything done on this project: what was asked, what was decided, which research and build tasks ran, what they found or failed on, and what was committed. Newest entries are at the bottom. Times are IST.

Related logs: `logs/execution_log.md` (pipeline runs), `logs/data_collection_log.md` (data transformations), `CHANGELOG.md` (releases).

---

## 2026-12-17 to 2026-12-18 (before this trace)
- The repo started with a README, `summary.md` and a draft PDF ("Indian CS undergrad career funnel"). These are now in `archive/`.
- The owner wrote the research brief (`prompt.md`, now `docs/research_brief.md`): a multidisciplinary investigation of the Indian CS undergraduate job market, 2010–2027.

## 2026-12-18: phase 1, repository audit
- Inspected the repo, branches and remote. `gh` CLI not authenticated; git credential helper available, so pushes work over HTTPS.
- Environment: Python 3 without pandas (a venv was created later); R not installed, so the R deliverables are deferred.
- Decision: run the brief as a coordinated deep-research project. Parallel research streams write notes and sourced CSVs; a writer synthesises; build agents produce data, models, charts and evals.

## 2026-12-18: phase 2, research round 1 (9 parallel streams)
Every stream wrote a notes file in `research/notes/` and a graded CSV in `data/raw/collection/`.

| Stream | Result |
|---|---|
| Global macro, finance and transmission | Done. 687 rows, 25 events. Found the 2026 Hormuz oil shock and the Fed/ECB/RBI re-tightening. |
| International labour markets | First attempt crashed (network error, nothing saved). The rerun finished: 891 rows. |
| India macro, policy and labour | Done. 430 rows plus a 21-policy timeline. |
| Indian IT, GCCs and startups | Done. 283 rows. Traced "600k→120k freshers" to a single source (Xpheno) with no published method; conflicts with company filings. |
| Graduate supply and outcomes | Done. 255 rows. CS-family graduates estimated at 2.5–3.2 lakh a year; real starting pay down about 55% since 2010. |
| AI and entry-level employment | Done. 155 rows. US junior hiring −9% at AI-adopting firms; no causal study for India. |
| Industrial and deep-tech sectors | Done. 114 rows. |
| Consumer, public and AI sectors | Done. 173 rows. |
| 2026 status and 2027 outlook | Done. 147 rows. |

- Problem: the shared web-search budget (about 200 calls) ran out partway through. Later streams fell back to direct fetches and APIs, and the 2010–2015 baselines are thin.
- Verification: the claim that Nvidia's CEO resigned appeared in only one stream. It is logged as single-source and kept out of the conclusions. The RBI hike and the Hormuz shock were confirmed independently by two streams.

## 2026-12-18: phase 3, synthesis and build
- The report writer produced `reports/full_report_2010_2027.md`. It reconciles the fresher-hiring range, avoids double counting GCC and NASSCOM headcount, and labels everything after the cutoff as a forecast.
- The build agent produced:
  - a venv pipeline (`analysis/python/run_all.py`): 3,135 observations and 532 graded sources
  - event and transmission matrices
  - structural-break tests and exploratory econometrics
  - 2027 scenarios with rolling-origin backtests
  - 33 charts (PNG and SVG), evaluation files and 23 tests (all pass)
- The writer agent produced 21 sector one-pagers (five-part structure), 7 companion reports and a blog plan.

## 2026-12-18: owner instructions (in order)
1. Push to GitHub after each chunk. Commits go to `main` and to the `ultraresearch-2010-2027` branch. The owner had already merged PR #1, and main was fast-forwarded to match the branch.
2. Make the README visual, with charts and eval images. Nobody reads the long report, so add a short README and `explanation.md`.
3. Restructure the repo into the proper layout. Done: notes to `research/notes/`, raw data to `data/raw/collection/`, brief to `docs/`, drafts to `archive/`. The pipeline was rerun after the move and the tests pass.
4. Make the project usable by others: an open dataset, a student explainer tool, and contributions (CONTRIBUTING plus issue templates).
5. Open source with versioned releases: MIT for code, CC BY 4.0 for data, CITATION.cff, CHANGELOG and VERSION 1.0.0.
6. No emojis anywhere. Removed and committed.

## 2026-12-18 to 19: phase 4 (in progress)
- The student tool and dataset release agents hit the 5-hour usage limit. Both were resumed after the reset.
- Owner asked for an audit: does the data cover all VC/startup funding, layoff patterns, and GoI statistics combined with world data? Audit result: no, all three were thin.
  - VC: about 5 annual India points and 4 global.
  - Layoffs: about 20 scattered events, no panel.
  - GoI statistics: not joined to world data.
- Launched gap-fill research:
  - VC and startup funding panel, 2010–2026
  - layoff patterns: an event panel plus annual aggregates
  - GoI official statistics joined with ILO and World Bank data into a country-year panel
  - prior art (does similar data or research exist?)
  - the student-side impact
- Owner asked for an ultrareview at the end. It must be started by the owner (`/code-review ultra`). Claude does its own review and verification pass first.
- Planned next: rerun the pipeline with the new data; add charts; write `blog.md` in a human voice with images; expand the README into a full guide; add a plain-language guide to the eval metrics; check every one of the brief's 50 questions for coverage; review; tag v1.0.0.

## Commit history (this project)
```
7a86375 Add research notes and sourced datasets from 8 research streams
0dc8f9e Add international labour market notes and comparison dataset
065bf66 Add main research report (2010-2027) with 2027 scenarios
eda0a41 Add sector reports and companion period reports
66796cb Add data pipeline, processed datasets and evaluation scaffolding
92915a5 Add evaluation artifacts
f5ae4e4 Add full quantitative layer: pipeline, forecasts, backtests, breaks, 33 charts, evals
7d02df8 Restructure repo layout and update all path references
b818720 Open the repo to contributions: CONTRIBUTING rules and issue templates
b9617d4 Add visual README, plain-language explanation, licences and release scaffolding
cf4fd46 Remove emojis from README, CONTRIBUTING and issue templates
```

## 2026-12-19: student explainer tool
- Finished `tool/index.html`: self-contained, no network calls, no emojis. The build script checks every figure against a verbatim repo snippet. Checked at 360px and desktop widths, in dark and light themes.
- Open item: the base-case real pay change differs between the report (about −5%) and the scenario CSV (−1 to −4%). It will be reconciled in the review pass.
- Commit: tool + build_tool_data.py
- Created a private claude.ai artifact of the tool (owner-only until the owner shares it): https://claude.ai/artifact/C7FFFLbMJnaE5uAnT5ZQQT

## 2026-12-19: open dataset release package
- Built `dataset_release/`: 15 CSVs, 5,699 rows, 3.0 MB, a Hugging Face dataset card and USING_THIS_DATA.md (5 tested pandas examples).
- Licensing filter: excluded the Indeed bulk index (158 points), the StockAnalysis headcount histories (128) and the Nasdaq series (34); pointer rows are in excluded_series.csv. Side effect: company headcount history should be re-sourced from 20-F/annual-report filings.
- Not published to Hugging Face yet; that waits until the gap-fill data is merged, for v1.0.0.
- Note: one raw-sync test fails temporarily while the student-impact stream is still writing its CSV. Expected to clear on the next pipeline run.

## 2026-12-19: blog and prior art
- The prior-art search found no CS-specific open dataset or graded timeline. Closest work: Avanti Fellows (open PLFS/AICTE/NIRF pipelines, all disciplines, no licence file), SWI 2023/2026, ILO–IHD 2024, ICRIER 2026 (AI and IT entry-level hiring), Stanford Canaries (US). Recommendation: cite them and contact Avanti; do not claim to be first.
- Wrote `blog.md` in the owner's voice, modelled on PersonalLog and their messages: first person, casual, direct, short bullets. It follows the owner's framework (data used, motivation, past, present, positives, negatives, conclusion, why believe it, biases, how it works) with 3 charts and a numbered reference table. About 1,100 words of prose. Counts (3,100+ points, 530+ sources) will be refreshed after the gap-fill merge.
- Owner asked for a properly packaged, versioned project. A packaging agent is building pyproject, the `market_trend` module and CLI, CI and release workflows, a version bump script and RELEASING.md.

## 2026-12-19: owner asked for up-to-date, every-firm, every-channel coverage, with forecasting
- Launched 4 more streams:
  - IT services and ER&D firm panel (about 30 firms; headcount re-sourced from filings to replace the excluded aggregator series)
  - Big Tech, product and GCC firm panel (about 45 firms, plus GCC fresher-share estimates)
  - startups, unicorns, quant/HFT and consulting firm panel (about 50 firms)
  - exhaustive media sweep for Jul–Dec 2026 (national, startup and international press, PIB and Parliament answers, the 2026-27 placement season across IITs/NITs/IIITs/private/tier-2/3, and community sentiment as grade D)
- Forecast plan: after the merge, add a bottom-up firm-level fresher forecast (FY27/FY28 guidance by firm) and reconcile it with the top-down scenarios.
- Streams running in parallel: VC and funding, layoffs, GoI vs world panel, student impact, the 3 firm panels, the media sweep, and packaging.

## 2026-12-19: layoff patterns stream done
- 55 aggregate rows and 99 event rows (Big Tech 26, Indian IT 13, Indian startups 45, GCC 8, other 7).
- Findings:
  - Indian IT cuts quietly: unreplaced attrition, deferred onboarding, assessment exits. So net headcount and fresher intake are better measures than layoff trackers.
  - The share of cuts citing AI is rising (Challenger: 21% of US cuts in Jan–Nov 2026), but AI-washing is flagged.
  - Fresher harm events logged: onboarding deferrals in 2022 and 2024, the Wipro 452 terminations (2023), the Infosys Mysuru trainees (2025), the Wipro offer downgrade (2023).
- Gap: no December 2026 layoffs.fyi total (its page renders numbers by script).

## 2026-12-19: student impact stream done
- 92 rows covering internships and PPOs, national tests and AI interviews, skills, alternative paths (GATE, going abroad, UPSC), waiting and underemployment, debt, equity and student surveys.
- Key findings:
  - IIT PPOs up 10–20%.
  - In Sep 2026 the IITs gave 22 firms, including Oracle, a two-year non-cooperation penalty for 150+ revoked offers.
  - Indian graduate students in the US down 34%; F-1 visas down 53%.
  - About 2,000 Infosys recruits waited 2+ years (union complaint).
  - Education loans outstanding up from Rs 0.99 to Rs 1.37 lakh crore.
- Caveat: the Unstop "83–85% no offer" figures are self-selected mid-year snapshots. Do not use them as headline numbers.

## 2026-12-19: VC and startup funding stream done
- 650 rows across 117 series. Each tracker keeps its own prefix: Bain-IVCA 2014–25, EY-IVCA, KPMG/PitchBook quarterly 2020–Q3 2026 by region, NVCA 2015–25, CB Insights, Crunchbase, Inc42, Tracxn, unicorns 2011–25, IPOs, SIDBI FFS, DPIIT, Xpheno startup headcount.
- Key findings:
  - Trackers disagree on the *direction* of India funding in 2025 because their definitions differ.
  - Deal counts are the better hiring signal: rounds −38% and seed −37% in Jan–Sep 2026 point to weaker early-stage hiring in 2027.
  - India's share of global VC fell from about 5% to 1.4%.
- Build scripts were copied from the scratchpad to data/raw/collection/vc_build/. The downloaded PDFs are not kept, for licensing reasons.

## 2026-12-19: packaging done
- Package `market-trend-india` (import `market_trend`). The CLI covers info/list/show/build/release, and the wheel bundles the dataset. Versions are bumped with scripts/bump_version.py.
- CI runs on push and PR (Python 3.11 and latest 3.x). The release workflow runs on v*.*.* tags; it checks the tag matches VERSION, rebuilds, zips the dataset and creates the GitHub Release.
- Changed CI from 3.11 alone to a matrix because local development is on Python 3.15.
- Known: CI on main may fail until the next full pipeline run syncs the new raw CSVs (layoffs, VC, student impact). That run happens after the remaining streams finish.
- To decide before v1.0.0: the CHANGELOG says 3,135 observations but the release has 2,875 (the excluded series). This is reconciled in the final pass.

## 2026-12-19: usage-limit restart, CI failure diagnosed and fixed
- Five streams (GoI vs world, 3 firm panels, media sweep) stopped at the 5-hour limit and were resumed at 09:30 IST.
- Correction: an earlier entry said CI would recover with a pipeline rerun. That was wrong. There were two separate causes:
  - Most failed runs never checked out the code: GitHub returned 503 or connection errors. Nothing in the repo caused that.
  - The pipeline crashed on the new VC data, because `structural_breaks.py` and one chart assumed plain-year periods and matching year ranges.
- Fixed both, replaced typed-in sample sizes with computed ones, and added a test that fails if two source files disagree on the same series and period. Checked 5 shared series: no conflicting values. Verified in a clean clone on Python 3.11 and the latest version.
- Result overturned: the correlation between Indian startup funding and the US Fed funds rate was -0.98 on 5 points (2021-2025) and is -0.20 on 9 points (2014-2025). The early figure was driven by the 2021 spike. 2023-2025 funding is close to the 2017-2020 level, so 2021-22 was the anomaly.
- To do: the README, blog and explanation still word the rate hikes as the cause of the funding fall. Reword in the next text pass.

## 2026-12-19: evaluation guide, GCC panel merged, CI green
- GitHub CI passed on main and the branch (6ede0e0, fb149b4), on Python 3.11 and the latest version.
- Event matrix: confidence that the Fed tightening affected CS hiring lowered from HIGH to MODERATE. Wording corrected in the README, blog, explanation and two reports.
- Added `evaluations/README.md`, a plain-language guide to every measure. It is generated from the data, as are the scorecard counts that used to be typed in (they had gone stale: 532 sources against an actual 634).
- Charts no longer change on rebuild unless their data changes (fixed SVG ids, no timestamp).
- Merged the Big Tech and GCC panel (116 rows). It fills the biggest gap: GCC fresher hiring is roughly 0.6-1.5 lakh a year, all degrees. Estimates conflict, so this is now contradiction C18. Five "announced plan" rows are labelled projected.
- Open: 2027 real starting pay. The report assumes flat nominal pay (about -5% real). The model's base case assumes 0-5% nominal growth (-2.7% real), but pay has grown only about 0.3% a year since 2007. To be settled with the firm panel's pay data before v1.0.0 is tagged.
- Still running: GoI vs world data, IT services panel, startups/quant/consulting panel, media sweep.

## 2026-12-19: all research merged, forecast rebuilt, docs rewritten
- All ten gap-fill streams are finished and merged. The data went from 3,135 to 15,614 points and from 532 to 932 sources. About 11,000 points are official India-and-world comparison statistics.
- Not merged as first written: several agents used status labels the rules don't allow ("plan", "reported", "derived"); these were converted to observed, estimated or projected, with the original meaning kept in the notes.
- New forecasts:
  - Bottom-up, firm by firm: the six largest IT firms hire 64,000 / 80,000 / 92,000 freshers in FY27 (FY26: 90,894). This is weaker than the sector estimate, and the forecast report says what would have to be true for both to hold.
  - Graduate supply from official enrolment: computer engineering graduates go from 2.62 lakh (2023-24) to about 4.4 lakh (2026-27). Tested on past years: 11% average miss against 21% for no change, 5 tests.
  - Company plans against results, 8 cases: firms hired 68% to 340% of plan.
- Corrections:
  - Graduate supply: the earlier 2.5-3.2 lakh estimate was too low. Replaced, and marked superseded in the data.
  - 2027 real starting pay: base case changed from -2.7% to -4.2%. The old assumption (0-5% raises) did not fit 18 years of flat pay.
  - The 2007 TCS pay figure traces to a Reddit post. Text now uses the 2008 figure from a better source.
  - H1 FY27 net hiring at the top five IT firms: three figures were circulating. Company headcounts confirm 19,398 (contradiction C12, resolved).
  - The blog's Motivation section had personal details the owner never gave. Replaced with the question from the owner's original summary.md.
- Added: 7 charts, `docs/COVERAGE_50_QUESTIONS.md` (all 50 brief questions, including what could not be answered), and tests for internal links and README numbers. The README, blog and explanation were rewritten or updated. The README and blog now say that AI agents did the research.
- Self-score moved from 3.0 to 3.1: Indian sources, time coverage and international coverage each went up one point.
- Next: the owner runs `/code-review ultra`; then tag v1.0.0 and publish the dataset to Hugging Face.

## 2026-12-19: tested as an outside user
- Installed the package from GitHub into an empty environment, ran the README commands, all 5 data-guide examples and the release build (checksums match).
- That showed the two new headline forecasts were missing from the public dataset. Added `cs_graduate_supply_forecast`, `firm_fresher_forecast` and `company_plans_vs_actual`.
- Updated the private claude.ai copy of the student tool with the new figures.

## 2026-12-19: every number cited, events checked, timeline breaks explained
- Owner asked three things: cite every figure, confirm all big events were considered, and explain how the timelines broke.
- Events: 62 to 75, and every one now has a source and a checked date (a test enforces this). Added the 2008 crisis and Satyam, Brexit, Jio, the FY18 hiring slump, IL&FS, the chip shortage, remote-work rules, the college ban and its lifting, the EU AI Act, AI coding agents, the labour codes and the TCS job cuts.
- Finding: fresher hiring had been cut before, in 2009 and 2017-18, and recovered both times.
- Break tests extended to enrolment, graduates and venture funding. Only computer engineering enrolment from 2020-21 passes the strict test (p = 0.001).
- Correction: the full report said two breaks were "proven" and that no formal tests could be run. Both statements were wrong and are fixed.
- Added docs/TIMELINE_AND_BREAKS.md, docs/SOURCES.md (generated) and a break chart. Source links added beside figures in the README, explanation and blog.
- Outside links checked by machine. Two dead links and the failing World Bank API links were replaced. Some official sites block automated checks (403), so those links were not confirmed this way.

## 2026-12-19: full review and fixes
- Owner tried to start the cloud ultrareview. It did not start (the session was in another folder) and Claude cannot start it. Claude ran its own deep review of all the code instead, plus a check of sources, links and leaked information.
- Claims: 26 headline figures checked against the page each one cites. 24 confirmed; 2 pages would not load. No dead links in the 268 links of the sector pages, reports and guides. No passwords or keys in the repo or its history.
- The code review found 24 problems. All are fixed, most with a test so they cannot return. The ones that mattered to readers:
  - The public source list repeated an unverified claim about Nvidia's chief executive as if it were fact. It is now marked unverified everywhere.
  - The event chart drew several events at the wrong date (ChatGPT in January 2022 instead of November).
  - The scorecard said all 15,614 rows were in conflict. The real number is 6.
  - Forecast models were scored on different years. Scored fairly, a more complex model wins on Infosys headcount, so the claim that simple models always win was wrong.
  - Two tables gave different FY26 totals for the same firms, and some yearly tables listed a figure twice.
  - News articles were counted as official sources when a company or agency name appeared in their address.
  - Regression p-values were too small for such small samples.
  - The student page did not really check its numbers against the sources. It does now, and four were corrected.
  - Releases could have shipped outdated data; failed builds or downloads could leave broken files behind.
- The headline forecasts did not change.
- Wording: the 34% fall is in US master's programmes; the four-firm fresher counts include hiring abroad and all degrees.
- Note for the owner: a personal email address is visible in the history of commits. Not changed, because removing it means rewriting history.
- The new release check failed on GitHub at first. Cause: two forecasting models are fitted by a search that stops at slightly different points on Linux and macOS, so their test scores differ by less than 0.04%. The check now allows 0.1% for that one file and stays strict for everything else. The forecasts themselves are identical.

## 2026-12-19: Questions folder
- Owner asked for a folder of the questions people ask online about CS jobs, each with a 1-2 line answer from our data.
- Collected 132 questions with 239 links, in 19 topics. 39 have no direct answer in our data and the page says so.
- Reddit, X and LinkedIn refused access, so none of the links go there. 83 of the 132 questions rest on Quora alone. Only titles were read, not replies.
- The page is built from `Questions/questions.csv`. The build stops if an answer uses a number its source file does not have. About 40 of the riskier answers were also compared with the source text by Claude.
- Found while checking: one job site lists higher starting pay (Rs 4.2-4.9 lakh) than the press reports we use (Rs 3.0-3.4 lakh). The difference is now explained in the notes.
- Dataset page: added a plain-words section at the top saying what one row is, what is inside by subject, what is not inside, and which file to open. It also says openly that 11,053 of the 14,958 rows are official statistics comparing countries. The counts are calculated from the data.

## 2026-12-19: blog rewritten for the website
- Owner asked for a stronger blog in their own style, with links to the repo inside the text, room for their photos, and a page for their website.
- Their website has no posts yet, so the style comes from their notes, earlier blog draft and messages.
- Added facts that a careful reader would raise: FY22 was a record year and FY21 was about 82,000; NASSCOM changed its counting around FY25; the hiring counts include all degrees and hiring abroad.
- Owner suggested saying the questions came from X and Reddit. They did not (neither could be read), so the blog says "mostly on Quora".
- Blog made fuller at the owner's request: five parts (story, now, good and bad, 2027, trust), a short-version table, sector chances, college pay, India against the US, 2027 scenarios and five common questions.
- New script `scripts/build_blog.py` checks the blog against the data and builds the website page. It is also a test, so the blog cannot go out of date unnoticed.
- Mistake found while checking: the repo said starting pay is "about 55% lower since 2010". That compared 2010 with 2025. The repo's own table gives 58 to 62% by 2026. The main pages now say "less than half".

## 2026-12-22: second research pass, and three corrections
- Owner asked for another deep search, more questions, and our own thinking added.
- **Mistake corrected.** The project said in 15 places that no study of AI and Indian hiring existed. The World Bank published one in October 2025: 28 million job ads, mostly Indian. It finds fewer entry-level ads in jobs exposed to AI and no change for senior ones. Every page now says so, and says that ads are not hires.
- **Mistake corrected.** TCS's best-paid track was listed at Rs 11 lakh from a press report. TCS's own page says Rs 9.09-9.30 lakh for BTech and Rs 11.59-11.80 lakh for postgraduates.
- **Better number.** "38% of IIT students unplaced in 2024" was a mid-season count. All 23 IITs have since told Parliament their figures: about 29% not placed in 2023-24. The share placed fell from 80.5% to 72.7% in three years because more students registered.
- Added 597 data points in six files named by theme: AI and Indian jobs, job ads, company rules and pay, student outcomes, IIT placements, and AI use and moving abroad. Two new research notes hold the sources.
- Three new entries in the list of conflicts between sources (now 23).
- The 2027 forecasts were made on 18 December and have not been changed.
- Some pages refuse automated reading (TCS, Accenture, HCLTech). Their rules were read through a search engine's copy, and the notes say so.

## 2026-12-22: more questions, our own opinions, and a simpler front page
- Owner asked for work to be pushed to GitHub as it is finished, and for everything to be polished and easy for anyone to follow.
- Questions grew from 132 to 189, now one page per topic. 30 of the 39 that used to say "no data" have an answer. 52 of the first 132 answers changed because of new or corrected data. 12 still have no answer, and the page says so.
- Each question now has one line called "Our view". It is opinion, kept apart from the answer. The build checks the numbers in both.
- **Mistake corrected.** The project said women are 49% of junior hires. The source says something else: 49% of the job ads aimed at women ask for 0 to 3 years of experience. Two notes, one data row and one answer were fixed, and two rows with an unclear meaning were removed.
- **Mistake corrected.** A note said IIT registrations grew faster than placements since 2020-21. The right starting year is 2021-22: registrations rose 33% and placements 20%.
- **Better source.** The note on overtime now uses the labour ministry's own FAQ of 25 October 2026.
- Added data on fresher job ads by city and pay (foundit), what employers look for (Gi Group), and the age of staff at TCS and Infosys.
- New page `thinking.md`: opinions, claims people repeat that the data does not back, and eight dated predictions with odds. A test checks its sums against the data.
- New charts: fresher jobs per 100 new computer engineers, IIT students signed up against placed, and the World Bank's AI estimate by experience.
- Four old charts were hard to read. The first picture on the front page is now four plain panels (the old one is kept as the detailed version). The sector chart had left out IT services, the largest employer of freshers; it is now built from the sector pages. The confidence chart is in plain words.
- Left out because they could not be checked: the share of TCS staff over 40, typical bond amounts, fresher pay at startups, and how many people move from service to product companies.

## 2026-12-22: the open dataset, and pages that had gone out of date
- Four tables added to the open dataset: placements at every IIT by year, fresher jobs per 100 graduates, the 189 answered questions, and our eight predictions. Our answers are graded C and our predictions D, so nobody mistakes them for evidence. The wording people used online is left out, only our own is published.
- The dataset page on GitHub opened with a long block of settings that only Hugging Face needs. The block is now added by a script when the dataset is prepared for Hugging Face.
- The dataset guide still gave 18 December as the cut-off. It says 22 December now, and a test checks the date. Another test runs all six worked examples.
- The 5-minute explanation was rewritten in plainer words, with a word list and two charts.
- Four sector pages listed gaps we had already filled: startup funding for 2014-2020, startup layoffs for 2025 and 2026, the fresher share of GCC hiring, and pay on the premium IT tracks. They now give the numbers.
- The limitations page said no weights are given to the 2027 scenarios. The forecast report does give them (30, 55 and 15%), so the page now says they are our judgement.

## 2026-12-22: sector pages and a one-page summary in plain words
- All 21 sector pages now open with a short box: what is going on, whether a fresher can get in, and our view. The words avoid the industry's abbreviations. A test checks that every number in a box is also on its page, that the rating matches the index, and that the jargon stays out.
- The sector index was rewritten as one table in plain words, easiest sectors first. The sector chart and the student tool now read their wording from it, so the three cannot disagree. No rating changed.
- `reports/executive_synthesis.md` is now a one-page summary. Each long report says at the top where the short versions are.
- **Mistake corrected.** The limitations page pointed to a file that does not exist (`data/processed/india_world_panel.csv`). The file is `data/raw/india/india_world_panel.csv`. A test now checks that files named on the main pages exist.

## 2026-12-22: the student tool in plain words, and stale lines in the long reports
- Every label and sentence in the student tool was rewritten for a student: no "bimodal", "P10-P90" or "experience-weighted". The sector picker now sits next to the results it controls, the 2027 numbers are in one table, and overlapping pay labels are fixed. A browser test clicked through all 60 combinations of college, branch and buttons with no errors.
- The three 2027 cases are now called bad case, most likely and good case everywhere. The data files keep the old names (conservative, base, optimistic). The wording of the forecast was made simpler; a script compared every number before and after, and none changed.
- **Mistakes corrected in the long reports.** One still called the 2025-26 change a "verified break", which we had already withdrawn elsewhere. One said there was no break in 2010-2020 and later described the 2017-18 slump. One listed startup funding for 2014-2020 as missing, though we have four of those years. One said tech hiring "followed" global finance, but our own test found almost no link with US interest rates. The main report still said supply is heading for 3 lakh graduates, where our forecast says 4.4 lakh.
- **Mistake corrected.** The tool said the forecasts were made on the data cut-off date (22 December). They were made on 18 December.

## 2026-12-22: a new front page, plain charts, and two mistakes in how we showed time
- **Mistake corrected.** The timeline page said the steepest fall in US software job ads began in November 2022, the month ChatGPT came out. It did not. Ads peaked in February 2022 and were already 36% lower by that November. The old "207 to 69" compared the averages of two separate periods. Fixed on the timeline page, in the list of findings and in the model report. The explanation, the blog and "What we think" now give the right order of events.
- **Mistake corrected.** The timeline chart mixed calendar years, financial years and months on one axis without lining them up, so some points sat up to nine months away from their true date. Everything now sits at its true date.
- **Mistake corrected.** The front page said a degree lowers unemployment "in most countries". Our own chart shows that is true of the rich countries we compared, but not of Indonesia, Vietnam or the Philippines. The sentence now says so.
- **Gap closed.** Our forecast pages did not say that others expect a rise in fresher hiring in FY27. The forecast report now has a table of who expects what, and the front page and the explanation say so too. Ours is the lowest. None of our own numbers changed.
- All 45 charts now have titles, labels and notes in plain words. No plotted number changed.
- The front page has a new top: real badges for tests, licences and counts, a picture of 100 graduates and the jobs waiting for them, a link that opens the student tool, and a licence section. A test checks the counts, the licences, the Python version and the picture links. There is no "trending" badge, because the project is not trending.
- We searched again for similar projects and closed a gap from 19 December, when Kaggle could not be searched properly. Nothing with the same scope turned up. The closest ones are listed in `research/notes/prior_art_and_existing_data.md`.
- `notebooks/start_here.ipynb` lets anyone try the data in a browser. A test runs it.
- The package now asks for Python 3.11 or newer. It said 3.10, which we had never tested.
- The notes for version 1.0.0 (`CHANGELOG.md`) are rewritten in plain words, because GitHub shows them on the release page. A test compares their forecast table with the front page. A trial run of the release worked; nothing has been released yet.
- **Mistake corrected.** Many pages called TCS, Infosys, Wipro and HCLTech "the four biggest IT firms". They are the four biggest *Indian* IT firms: Cognizant, a US company, has 256,900 people in India, more than Wipro or HCLTech. The wording is fixed on every page and chart. No number changed.
- Two charts had a label cut off at the edge of the picture ("How sure are we of each finding?" and "Where can a fresher get in?"). Both are fixed, and a new test looks at the outermost pixels of every chart.
- GitHub showed our licence as "Other", because both licence files had notes of our own in them. `LICENSE` is now the MIT text and `LICENSE-DATA.txt` the CC BY 4.0 text, word for word, and a test keeps them so. What each one covers is explained in the README. The code of conduct moved from `CONTRIBUTING.md` to its own file, where GitHub looks for it.

## 23 December 2026: source audit before version 1.0.0

- Opened about 130 pages to check every figure whose note said it had only been seen in a search result (about 150 rows). Most were on the page they cite. 68 now point to a different page where the figure was read. 22 rows went down to grade D because no page could be opened, and D is never used alone.
- NASSCOM, KPMG, Bain, CB Insights, Naukri, universities and similar bodies were marked A in places. They are not official, so they are B now. Recruiters' own estimates (Xpheno, TeamLease, Quess, HAN Digital) are C, because they do not say how they count.
- Every change, with the old and new grade and link: `logs/source_audit_2026-12.csv` (851 lines).
- Mistake found: "starting pay is worth less than half of 2010" rested on one Infosys figure from a page that no longer exists. It now compares TCS with TCS: ₹3.1 lakh in 2008 and ₹3.36 lakh in 2026, about 64% less after inflation. Added what Infosys itself said in October 2015: ₹3.25 lakh.
- The forecast starts from Xpheno's 120,000 freshers in FY26. That "same as last year" was seen only in a search result, and the forecast now says so. No forecast number changed.
- New tests: search-only figures must be D, grade A must be official or the company itself, recruiters' estimates cannot be above C.
- New section on GitHub, AI and hiring (`research/notes/github_and_hiring.md`), with our own random sample of public Indian accounts, a chart and two questions. Group totals only: no accounts were saved, and no LinkedIn profiles were opened. A first pilot run was thrown away because it was too small and leaned towards popular accounts.
