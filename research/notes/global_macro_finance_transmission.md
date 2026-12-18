# Global macro and financial environment 2010 to 18 Dec 2026, and how it reached India's tech employment market

Researcher notes. Access date for every source: 2026-12-18. Time labels used throughout: **historical** = 2010–2020, **contemporary** = 2020 to 18 Dec 2026, **projection** = anything for 2027, plus IMF figures for 2026, which the Oct 2026 WEO still labels as projections. Source grades: A = primary/official, B = transparent institutional/data vendor, C = credible secondary/press, D = blog/wiki/anecdote.

Machine-readable outputs (same folder):
- `data/global_macro_finance.csv`: 687 quantitative observations. 605 are labelled observed, 41 estimated and 41 projected. It is rebuilt by `data/build_global_macro_finance.py`, which pulls IMF and FRED automatically and merges the hand-transcribed rows in `data/global_macro_finance_manual.csv`.
- `data/global_events.csv`: 25 candidate global events for the event-impact and transmission matrices.

**Important correction to the brief's framing.** The brief describes "the 2024–26 cuts". The data do not support that. The easing cycle ran from Sep 2024 to Dec 2025. In **2026 the Fed, ECB and RBI all raised rates again** after a Middle East war and the Strait of Hormuz closure caused an oil and inflation shock (details in Q1 and Q6). Any synthesis must treat 2026 as a re-tightening year, not an easing year.

**Tool limitation disclosure.** The session-wide web-search budget ran out partway through this task. After that point the research relied on direct fetches of known primary URLs and on machine downloads from the IMF DataMapper API and FRED. The World Bank API timed out. Gartner, congress.gov and MediaBrief returned HTTP 403. layoffs.fyi is not machine-readable. Several items are therefore flagged as gaps.

---

## Q1. Global and Indian macro cycle 2010–2026: growth, inflation and policy rates (Fed, ECB, BoJ, RBI)

### Takeaway
Three monetary regimes stand out:
- **2009–2021 (historical/contemporary boundary):** near-zero rates in advanced economies. Fed at 0–0.25% in 2008–15 and again in 2020–22. ECB negative from 2014 to 2022. Japan negative from 2016 to 2023.
- **2022–23:** the sharpest synchronized tightening in decades. Fed +525bp. ECB deposit rate from −0.50% to 4.00%.
- **Sep 2024–Dec 2025:** easing. Fed down to 3.50–3.75%. ECB down to 2.00%. RBI repo down to 5.25%.

This was followed by an **unexpected 2026 re-tightening**. The Fed reached 4.00–4.25%, the ECB 2.50% and the RBI repo 6.00%. It was driven by an oil shock tied to the Hormuz closure (Brent averaged about $96 in 2026) and by tariff-related inflation. Through all of this, India's growth (about 7–8% in most years since 2014, except 2019–20) was far less volatile than global financial conditions.

### Cited Findings
**Annual macro panel.** IMF columns come from the WEO October 2026 database via the DataMapper API ([IMF](https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH); [IMF CPI](https://www.imf.org/external/datamapper/api/v1/PCPIPCH)). The API metadata reads "source: World Economic Outlook (October 2026)", last-modified 2026-10-08. India figures are on a fiscal-year basis. Rate, FX, oil, Nasdaq and yield columns come from FRED ([FEDFUNDS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=FEDFUNDS), [DFEDTARU](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU), [ECBDFR](https://fred.stlouisfed.org/graph/fredgraph.csv?id=ECBDFR), [Japan call rate](https://fred.stlouisfed.org/graph/fredgraph.csv?id=IRSTCI01JPM156N), [India discount rate](https://fred.stlouisfed.org/graph/fredgraph.csv?id=INTDSRINM193N), [INR/USD](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXINUS), [Brent](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU), [NASDAQ](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM), [10y](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10)). Grade A.

Table notes:
- (e) = estimate and (p) = projection, per the WEO.
- FRED 2026 values are partial-year: through Nov 2026 for monthly series and through mid-Dec for daily series.
- *The "India Bank Rate" column is IMF IFS series INTDSRINM193N. It tracks the RBI Bank Rate/MSF, which equals the repo rate plus 100bp before Apr 2016 and plus 25bp after. It is **not** the repo rate, and the series ends in Jul 2022.

| Year | World GDP % | AE GDP % | EMDE GDP % | US GDP % | India GDP % (FY) | World CPI % | US CPI % | India CPI % | Fed funds eff. avg | Fed upper bound, year-end | ECB DFR, year-end | Japan call rate avg | India Bank Rate avg* | INR/USD avg | Brent $ avg | Nasdaq year-end | US 10y avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2010 | 5.3 | 3.1 | 7.3 | 2.7 | 8.5 | 3.6 | 1.6 | 9.4 | 0.17 | 0.25 | 0.25 | 0.09 | 6.0 | 45.65 | 79.6 | 2,653 | 3.21 |
| 2011 | 4.1 | 1.7 | 6.2 | 1.6 | 5.2 | 4.9 | 3.1 | 8.1 | 0.10 | 0.25 | 0.25 | 0.08 | 6.0 | 46.58 | 111.3 | 2,605 | 2.78 |
| 2012 | 3.4 | 1.2 | 5.3 | 2.3 | 5.5 | 4.0 | 2.1 | 10.0 | 0.14 | 0.25 | 0.00 | 0.08 | 8.83 | 53.37 | 111.6 | 3,020 | 1.80 |
| 2013 | 3.4 | 1.5 | 5.0 | 2.1 | 6.4 | 3.6 | 1.5 | 9.8 | 0.11 | 0.25 | 0.00 | 0.07 | 8.96 | 58.52 | 108.6 | 4,177 | 2.35 |
| 2014 | 3.6 | 2.2 | 4.7 | 2.5 | 7.4 | 3.2 | 1.6 | 5.9 | 0.09 | 0.25 | −0.20 | 0.07 | 9.00 | 60.99 | 99.0 | 4,736 | 2.54 |
| 2015 | 3.5 | 2.4 | 4.3 | 2.9 | 8.0 | 2.7 | 0.1 | 4.9 | 0.13 | 0.50 | −0.30 | 0.07 | 8.27 | 64.11 | 52.3 | 5,007 | 2.14 |
| 2016 | 3.2 | 1.8 | 4.3 | 1.8 | 8.3 | 2.7 | 1.3 | 4.5 | 0.40 | 0.75 | −0.40 | −0.03 | 7.12 | 67.16 | 43.6 | 5,383 | 1.84 |
| 2017 | 3.9 | 2.6 | 4.8 | 2.5 | 6.8 | 3.3 | 2.1 | 3.6 | 1.00 | 1.50 | −0.40 | −0.05 | 6.46 | 65.07 | 54.1 | 6,903 | 2.33 |
| 2018 | 3.6 | 2.3 | 4.6 | 3.0 | 6.5 | 3.6 | 2.4 | 3.4 | 1.83 | 2.50 | −0.40 | −0.06 | 6.50 | 68.37 | 71.3 | 6,635 | 2.91 |
| 2019 | 3.0 | 1.9 | 3.8 | 2.6 | 3.9 | 3.6 | 1.8 | 4.8 | 2.16 | 1.75 | −0.50 | −0.05 | 5.98 | 70.38 | 64.3 | 8,973 | 2.14 |
| 2020 | −2.7 | −3.9 | −1.8 | −2.1 | −5.8 | 3.3 | 1.3 | 6.2 | 0.38 | 0.25 | −0.50 | −0.04 | 4.51 | 74.14 | 42.0 | 12,888 | 0.89 |
| 2021 | 6.7 | 6.2 | 7.0 | 6.3 | 9.7 | 4.7 | 4.7 | 5.5 | 0.08 | 0.25 | −0.50 | −0.02 | 4.25 | 73.94 | 70.9 | 15,645 | 1.45 |
| 2022 | 3.8 | 3.0 | 4.3 | 2.4 | 7.6 | 8.7 | 8.0 | 6.6 | 1.68 | 4.50 | 2.00 | −0.03 | 4.56 (to Jul) | 78.58 | 100.9 | 10,466 | 2.95 |
| 2023 | 3.3 | 1.7 | 4.5 | 2.9 | 7.3 | 6.7 | 4.1 | 5.4 | 5.02 | 5.50 | 4.00 | −0.03 | – | 82.57 | 82.5 | 15,011 | 3.96 |
| 2024 | 3.5 | 2.0 | 4.5 | 3.0 | 7.2 | 5.8 | 3.0 | 4.6 | 5.14 | 4.50 | 3.00 | 0.12 | – | 83.66 | 80.5 | 19,311 | 4.21 |
| 2025 (e) | 3.5 | 2.0 | 4.5 | 2.3 | 7.8 | 4.1 | 2.7 | 2.0 | 4.21 | 3.75 | 2.00 | 0.47 | – | 87.15 | 69.1 | 23,242 | 4.29 |
| 2026 (p) | 3.1 | 2.1 | 3.7 | 2.3 | 7.0 | 4.7 | 3.6 | 5.0 | 3.69 | 4.25 | 2.50 | 0.90 | – | 94.02 | 96.2 | 24,420 (17 Dec) | 4.59 |
| 2027 (p) | 3.4 | 1.8 | 4.4 | 2.3 | 7.0 | 4.1 | 2.8 | 4.4 | – | – | – | – | – | – | – | – | – |

**Fed target path (upper bound, FRED DFEDTARU change dates; [FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU), grade A)**
- **ZIRP:** 0.25% from 16 Dec 2008 to 16 Dec 2015.
- **2015–18 hikes, nine steps to 2.50%:** Dec 2015, Dec 2016, Mar/Jun/Dec 2017, Mar/Jun/Sep/Dec 2018.
- **2019 cuts to 1.75%:** Aug, Sep and Oct 2019.
- **COVID:** 1.25% on 4 Mar 2020, then 0.25% on 16 Mar 2020.
- **2022–23 tightening, 0.25% to 5.50%:** 17 Mar 2022 to 27 Jul 2023, 11 moves, +525bp.
- **2024 cuts:** 5.00% (19 Sep 2024), 4.75% (Nov), 4.50% (Dec).
- **2025 cuts:** 4.25% (18 Sep 2025), 4.00% (30 Oct), 3.75% (11 Dec 2025).
- **2026 re-tightening:** 4.00% (17 Sep 2026), then **4.25% (10 Dec 2026)**.

**Other policy-rate findings**
- **FOMC, 9 Dec 2026:** "decided to raise the target range for the federal funds rate by 1/4 percentage point to 4 to 4-1/4 percent"; vote 12-0; "Inflation remains elevated"; "Economic activity is expanding at a strong pace" — [Federal Reserve](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm) (A).
- **Fed projections and Dec 2026 context (projection):** the median projected fed funds rate for end-2027 is 4.6%, up from 4.1% in the September projections. Coverage also reports PCE inflation of 3.8% in Oct 2026 and a November 2026 payroll change of −6,000. It names Fed Chair Kevin Warsh — [StockAnalysis news summary](https://stockanalysis.com/news/fed-raises-rates-december-2026/) (C; not checked against the SEP PDF).
- **US CPI-U inflation, computed from FRED CPIAUCSL:**
  - Annual averages: 8.0% (2022), 4.1% (2023), 3.0% (2024), 2.6% (2025, 11 months), 3.4% (2026, Jan–Nov).
  - Year on year: 3.73% in Nov 2026. The Oct 2025 observation is missing (US government shutdown).
  - Source: [FRED CPIAUCSL](https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL) (A, researcher calculation).
- **US unemployment:** annual average 3.6% (2022–23), 4.0% (2024), 4.3% (2025), 4.0% in Nov 2026 — [FRED UNRATE](https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE) (A).
- **ECB deposit facility rate:**
  - Zero from Jul 2012. Negative from 11 Jun 2014 (−0.10%), reaching a low of −0.50% (Sep 2019).
  - Hiked to 4.00% between Jul 2022 and Sep 2023.
  - Cut to 2.00% between Jun 2024 and Jun 2025.
  - **Hiked to 2.25% (17 Jun 2026) and 2.50% (16 Sep 2026)**.
  - Source: [FRED ECBDFR](https://fred.stlouisfed.org/graph/fredgraph.csv?id=ECBDFR) (A).
- **Japan:** the call money rate turned negative in 2016 and stayed so through 2023. It averaged 0.12% in 2024, 0.47% in 2025 and 0.90% in 2026, and was 1.23% in Nov 2026. This is consistent with the BoJ exiting negative rates and hiking — [FRED IRSTCI01JPM156N](https://fred.stlouisfed.org/graph/fredgraph.csv?id=IRSTCI01JPM156N) (A; this is a market rate used as a proxy, not the BoJ's published policy-rate series).
- **RBI 2025 easing:** repo 6.50% → 6.25% (Feb 2025) → 6.00% (Apr) → 5.50% (Jun, −50bp) → 5.25% (Dec 2025), 125bp in total — [Business Standard](https://www.business-standard.com/finance/news/rbi-s-mpc-delivers-again-takes-2025-rate-cut-tally-to-125-basis-points-125120501302_1.html) (C). Held at 5.25% in Feb 2026 (same coverage).
- **RBI hike, Oct 2026:** +25bp to 5.50%, the first hike since Feb 2023 — [Outlook Business](https://www.outlookbusiness.com/economy-and-policy/rbi-ends-rate-cut-era-repo-rate-raised-to-55-as-inflation-risks-rise) (C).
- **RBI hike, 4 Dec 2026:**
  - Repo raised 50bp to **6.00%**; SDF 5.75%; MSF/Bank Rate 6.25%. Vote 5-1 (one member wanted +25bp). Stance "calibrated tightening".
  - CPI was 6.1% in Oct 2026, up from 5.5% in Sep. Core CPI was 4.5%.
  - Projections: FY27 CPI 5.3% and FY27 GDP 7.5%. Q2 FY27 GDP was 7.9%.
  - The statement cites "heightened tariff uncertainty" and a "conflict" affecting markets. It does not mention IT or services exports.
  - Source: [RBI press release](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116) (A).
- **IMF WEO, Oct 2026** ("Resilience Under Strain, Urgent Choices"; data cutoff 1 Oct 2026):
  - World growth 3.1% (2026) and 3.4% (2027). Global inflation 4.7% (2026) and 4.1% (2027).
  - Downside risks: escalating conflicts, "a reassessment of AI expectations", renewed trade tensions and fiscal vulnerabilities. Upside: stronger AI investment and AI productivity gains.
  - Source: [IMF WEO landing page](https://www.imf.org/en/Publications/WEO/Issues/2026/10/13/world-economic-outlook-october-2026) (A).
  - Press coverage adds that the WEO assumes oil at about $96/bbl in 2026 and $87 in 2027, and a Hormuz reopening in March 2027 — [CGTN](https://news.cgtn.com/news/2026-10-13/IMF-raises-2026-global-growth-forecast-to-3-1--1RcEPm28WWI/index.html) (C).
- **India in the WEO:** the DataMapper series puts India at 7.0% in both 2026 and 2027 (projection). One press item quoted 6.4%/6.7%, which is probably an earlier vintage. **Conflict noted; use the API value** — [IMF API](https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH) (A).

### Inferences
- From an Indian CS graduate's point of view, the global financial cycle (rates, liquidity, valuations) swung far more than India's real growth did. That suggests a hypothesis: **financial-channel shocks** (VC, client budgets, valuations) mattered more for tech hiring volatility than Indian GDP did. Q7 tests this.
- 2026 is a structural break in the narrative. AI investment kept global growth and VC strong (Q2) at the same time as an energy shock forced central banks to tighten. Late-2026 conditions for Indian startups (higher RBI repo, weak rupee, high oil) are tighter than in 2025. Any 2027 outlook must start from tightening, not easing.
- Rupee depreciation (INR/USD average 73.9 in 2021 → 94.0 in 2026) is a consistent offsetting tailwind for India-based export delivery and GCC cost arbitrage.

### Gaps
- BoJ's published policy-rate series was not downloaded; a call-rate proxy is used.
- RBI repo history for 2010–2024 (from RBI DBIE) was not retrieved. Only the FRED Bank Rate proxy is available, and it ends Jul 2022. The 2022–23 RBI hikes (4.00% → 6.50%) are not sourced in this session.
- The Fed SEP PDF and the BEA/BLS releases for the Oct–Nov 2026 data were not fetched directly.
- The exact start date of the 2026 Middle East conflict is not confirmed from a primary source (see Q6).

---

## Q2. Global and US venture capital, tech valuations and IPOs; AI's share 2024–26

### Takeaway
Global VC peaked in 2021–22, then fell 38% to $285bn in 2023. It recovered to $328bn (2024) and $425bn (2025, the third-highest year on record). 2026 is on course for a record: $679bn in Q1–Q3 alone. The recovery is **almost entirely AI- and megadeal-driven**:
- AI took about 50% of global VC in 2025 and 64% in Q3 2026.
- The US share of global VC jumped from about 47–48% in 2019–23 to 64% in 2025.

So 2026 VC *rose* despite Fed hikes. Concentration, not the price of money, is the dominant 2024–26 dynamic.

### Cited Findings
- **2022–23 (Crunchbase):** 2023 global venture funding was $285bn, down 38% from $462bn in 2022. US startups took $138bn in 2023 (−37%). AI funding was about $50bn in 2023, up from $45.8bn in 2022 — [Crunchbase News 2023 recap](https://news.crunchbase.com/venture/global-funding-data-analysis-ai-eoy-2023/) (B).
- **2024–25 (Crunchbase):**
  - 2025: $425bn into more than 24,000 companies, +30% from $328bn in 2024. The "third-highest venture financing year on record", after 2021 and 2022.
  - AI: $211bn in 2025 (+85% from $114bn in 2024), about 50% of the total.
  - US: $274bn in 2025, 64% of global (56% in 2024; about 47–48% in 2019–2023).
  - Five companies (OpenAI, Scale AI, Anthropic, Project Prometheus, xAI) raised $84bn, about 20% of all 2025 VC.
  - Source: [Crunchbase News](https://news.crunchbase.com/venture/funding-data-third-largest-year-2025/) (B).
- **2026 (Crunchbase):**
  - Q3 2026 global VC was $159bn (−25% q/q, +53% y/y). Q2 2026 was $212bn and Q3 2025 was $104bn.
  - **Q1–Q3 2026 totalled $679bn, the highest first-three-quarters total of any year.**
  - AI took $102bn in Q3 (64%), with a record 27 rounds of $1bn or more.
  - US share was 57% in Q3. Seed was $13bn, early stage $40.6bn and late stage $105bn.
  - IPOs included CXMT (a $85.5bn valuation), Shein ($26.3bn, versus a $100bn peak in 2022) and Enflame.
  - Source: [Crunchbase News](https://news.crunchbase.com/venture/q3-2026-global-startup-funding-ai-billion-dollar-rounds-exits-data/) (B).
- **CB Insights measures Q3 2026 global VC differently, at $187.2bn** — [letsdatascience summary of CB Insights](https://letsdatascience.com/news/cb-insights-reports-q3-2026-vc-funding-surge-driven-by-ai-ed964a42) (C). Vendor totals are not interchangeable.
- **Valuation proxy (Nasdaq Composite year-end):** 12,888 (2020), 15,645 (2021), 10,466 (2022, −33%), 15,011 (2023), 19,311 (2024), 23,242 (2025), 24,420 (17 Dec 2026, +5% YTD) — [FRED NASDAQCOM](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM) (A).
- **US 10-year yield average:** 0.89% (2020), 3.96% (2023), 4.59% (2026), and 4.90% on 16 Dec 2026 — [FRED DGS10](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10) (A).

### Inferences
- The 2022–23 VC contraction coincided with the Fed tightening and the Nasdaq drawdown, which fits a discount-rate channel. The 2026 record VC year, *during* Fed hikes and with 10y yields near 4.9%, shows the rate channel can be swamped by a technology-driven capital-concentration channel (AI). Even US-only and AI-only allocations are concentrated in a few companies.
- For India, the relevant variable is therefore not "global VC" but **global VC excluding AI megadeals**, and how much of it reaches India. The Crunchbase global articles give no India figures.

### Gaps
- Crunchbase's 2021 global total and the 2010–2020 annual series were not retrieved; the 2021 recap page was not fetched. PitchBook-NVCA Venture Monitor and KPMG Venture Pulse figures were not retrieved (the search budget was exhausted).
- The global IPO count/proceeds series (Renaissance, EY) was not retrieved.

---

## Q3. Indian startup funding 2014–2026 and Indian startup layoffs

### Takeaway
Indian startup funding rose and fell with the 2021 liquidity boom: about $42bn (2021) → $25bn (2022) → about $10bn (2023), per Inc42. It then **flatlined at about $11–12bn in 2024–25 despite global easing and the global VC rebound**. In 2026, dollar value rose modestly (+7% in Jan–Sep), but deal counts collapsed (−38%) and seed funding fell 37%. Capital is concentrating in fewer, later-stage companies, which matters because early-stage startups are the more fresher-intensive employers. Indian startup layoffs reached at least 37,264 at 130+ startups between 2022 and Mar 2024.

### Cited Findings
- **Inc42 annual funding:**
  - 2021: $42bn, 1,584 deals. 2022: $25bn, 1,517 deals. 2023: $10bn. 2024: $12bn, 993 deals. 2025: $11bn, 936+ deals (−8%).
  - 2025 by stage: seed/early $793mn (−12%), growth $4bn (+14%), late $6bn (−14%).
  - SoftBank and Tiger Global made zero India investments in 2025. 18 startups listed on public markets in 2025.
  - Source: [Inc42](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/) (C).
- **Tracxn FY26 (Apr 2025–Mar 2026):** $11.7bn, −18% y/y; India ranked fourth globally — [Analytics Insight summarising Tracxn](https://www.analyticsinsight.net/news/indian-startup-funding-falls-18-to-117b-in-fy26-tracxn-report) (C). Another outlet reported $10.9bn (−23%), so the figure is in conflict. FY26 seed was $1.3bn (−15%) — [Deccan Herald](https://www.deccanherald.com/india/karnataka/bengaluru/bengaluru-accounts-for-33-of-total-startup-funding-in-fy26-3960896) (C).
- **Tracxn 2026 YTD:**
  - H1 2026: $7.2bn (+12% y/y), but rounds fell 43% to 652 — [Business Standard](https://business-standard.com/industry/news/india-tech-startup-funding-rises-12-per-cent-in-h1-2026-126062500605_1.html) (C).
  - 1 Jan–21 Sep 2026: $10.3bn (+7%), with rounds down 38% to 1,134 — [MediaBrief](https://mediabrief.com/india-tech-funding-rises-7-to-10-3b-as-deal-volume-falls-38-tracxn/) (C; the page returned 403 on direct fetch, so figures come from search snippets).
  - Seed funding was $698mn, −37% — [Analytics India Magazine](https://analyticsindiamag.com/ai-news/indias-seed-funding-falls-37-to-698-mn-as-investors-favour-proven-bets-tracxn-report) (C).
- **Startup layoffs (Inc42 tracker):** "an estimated 37,264 employees have been laid off by at least 130 Indian startups" since 2022. Edtech accounts for about 25 startups and 14,816 layoffs. The tracker was last dated 5 Mar 2024 — [Inc42](https://inc42.com/features/indian-startup-layoffs-tracker/) (C).

### Inferences
- **2022–23:** the collapse in Indian funding was larger in proportion (2021→2023: −76%) than the fall in global VC (2022→2023: −38%). That is consistent with India's late-stage market depending on global crossover/growth investors (SoftBank, Tiger) who were most exposed to US rates and public-market valuations.
- **2024–26:** Indian funding has **decoupled from the global rebound** because the rebound is AI-infrastructure-centric and US-centric. When rates fell in 2024–25, Indian funding did not recover. This is evidence *against* a simple "lower Fed rates → more Indian startup hiring" model for this period.
- The 2026 pattern (value up, deals and seed down) points to fewer new startups hiring at scale. That is a negative signal for startup-route fresher hiring, though it is inferred, not measured.

### Gaps
- Annual Indian funding for 2014–2020 was not retrieved (Tracxn/Venture Intelligence/Bain India VC Reports). Bain India Venture Capital Report figures were not retrieved.
- Indian startup layoffs for 2024 H2–2026 have no source here; the Inc42 tracker stops in Mar 2024.
- Inc42 and Tracxn use different scopes (calendar vs fiscal year; "startup" vs "tech"), so their series should not be spliced.

---

## Q4. Global tech layoffs 2022–2026

### Takeaway
Layoffs came in two waves:
- 2022–23 was the post-boom/rate-shock correction.
- 2025–26 is a second wave explicitly linked by firms and the press to reallocating spending toward AI. By August 2026, 2026 layoffs had already exceeded the full 2025 total, which is notable because it happened in a strong-VC, strong-GDP year.

### Cited Findings
- **US-based tech layoffs (Crunchbase tracker):**
  - 2022: "more than 93,000". 2023: "more than 191,000" (its FAQ says about 200,000, an internal inconsistency). 2024: "at least 95,667". 2025: "around 127,000".
  - A Sept 2026 headline reads "Tech Layoffs Outpace 2025 As Big Companies Shift Spending To AI". The page was last updated 4 Nov 2026.
  - Source: [Crunchbase News](https://news.crunchbase.com/tech/tech-layoffs/) (B; US-only scope).
- **layoffs.fyi:** 125,759 tech employees at 264 companies between 1 Jan and 6 Aug 2026. Coverage states that 2026 already surpassed 2025, whose full-year total is quoted as about 122.5k–124.2k by different sources — [Salesforce Ben citing layoffs.fyi](https://www.salesforceben.com/2026-tech-layoffs-already-exceed-the-2025-total/) (C). TrueUp's broader tracker logged 174,721 people in 520 events by early August 2026 — [IBTimes UK](https://www.ibtimes.co.uk/tech-industry-record-job-cuts-2026-1813332) (C).
- **Direct fetch of layoffs.fyi:** the page content was not machine-readable (an Airtable embed), so the annual totals for 2022–2025 and the 2026 year-end total could not be read — [layoffs.fyi](https://layoffs.fyi/) (attempted).

### Inferences
- The 2025–26 wave separates layoffs from the monetary cycle. They happened during the 2025 easing and continued through 2026 alongside record VC. That points to a **capex-substitution channel**: Big Tech budgets shifting from headcount to AI infrastructure. Indian IT services clients and India-based Big Tech R&D centres are both exposed to it.

### Gaps
- layoffs.fyi's official annual totals for 2022, 2023, 2024 and 2025, and its 2026 year-end figure, could not be verified directly. The widely quoted values (about 165k, 264k and 152k for 2022–2024) are **not** included in the CSV because they could not be verified this session.
- India-specific 2025–26 layoff totals (startup and IT services) were not found.

---

## Q5. Enterprise IT spending (Gartner) vs Indian IT revenue (NASSCOM): relationship and elasticity

### Takeaway
Gartner forecasts 2026 worldwide IT spending growth of about 14% (to about $6.37–6.39tn) and 2027 growth of 15% (to $7.35tn, a projection), led by data-centre and AI infrastructure. Indian tech industry revenue grew only 6.1% in FY26 ($315bn), and headcount grew 2.3%. **Headline IT spending growth is currently a poor proxy for Indian IT services demand**, and even more so for fresher hiring, because the spending boom is concentrated in hardware, chips and hyperscaler capex.

### Cited Findings
- **Gartner's successive 2026 forecasts:**
  - +9.8% (Oct 2025 vintage; "exceeding $6 trillion") — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-10-22-gartner-forecasts-worldwide-it-spending-to-grow-9-point-8-percent-in-2026-exceeding-6-trillion-dollars-for-the-first-time) (B).
  - +10.8% to $6.15tn (Feb 2026) — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-02-03-gartner-forecasts-worldwide-it-spending-to-grow-10-point-8-percent-in-2026-totaling-6-point-15-trillion-dollars) (B).
  - +13.5% to $6.31tn (Apr 2026) — [Gartner](https://gartner.com/en/newsroom/press-releases/2026-04-22-gartner-forecasts-worldwide-it-spending-to-grow-13-point-5-percent-in-2026-totaling-6-point-31-trillion-dollars) (B).
  - +14.2% to $6.37tn (Jul 2026), with data-centre systems the main driver — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-07-27-gartner-forecasts-worldwide-it-spending-to-grow-14-point-2-percent-in-2026-totaling-6-point-37-trillion) (B).
- **Gartner Oct 2026 release:** 2026 at $6,391bn (+14.5%) and 2027 at $7.35tn (+15%, a projection). The release flags "memory-related inflation" in hardware — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion) (B; direct fetch returned 403, so figures come from search snippets of the release).
- **NASSCOM Strategic Review 2026 (24 Feb 2026):**
  - Revenue was $315bn in FY26(E), +6.1% from a revised $297bn in FY25(E). By segment: IT services $149bn, BPM $59bn, ER&D $63bn, software products $23bn, hardware $21bn.
  - Exports were $246bn. AI revenue was "upwards of $10–12 bn".
  - Workforce: "net hirer, with net employee growth ~2.3%"; 2M+ professionals upskilled in AI.
  - GCCs and ER&D are the "growth engines"; APAC and the Middle East led export growth.
  - Source: [NASSCOM press release PDF](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) (A; text extracted locally).
- **NASSCOM headcount and earlier figures:** a net addition of about 135,000 in FY26 to about 5.95mn, against about 133,000 in FY25 — [Business Today](https://www.businesstoday.in/amp/latest/corporate/story/it-industry-likely-to-hire-135000-employees-in-fy26-projects-nasscom-517760-2026-02-24) (C). FY25 total revenue was earlier published as $282.6bn, with exports of $224.4bn, before the base revision to $297bn — [Wikipedia citing NASSCOM 2025](https://en.wikipedia.org/wiki/Information_technology_in_India) (D). **The series breaks at FY25 because of the revision.**
- **NASSCOM CXO survey:** 86% of global CXOs expect demand to be stable or higher in CY26, and 90% are increasing AI's share of digital budgets — [NASSCOM PDF](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) (A).

### Inferences
- **Implied revenue elasticity of employment:** FY26 headcount growth of 2.3% against revenue growth of 6.1% gives about 0.38, using NASSCOM figures and a researcher calculation. In other words, each 1% of revenue growth now brings well under 1% headcount growth. This decoupling is the central mechanism linking global demand to fewer entry-level hires.
- **Implied FY26 ratio of Indian tech export growth to global IT spending growth:** about 5.6% (the export growth figure reported in coverage of the $233bn → $246bn move) divided by about 14% (Gartner 2026) ≈ 0.4. This is illustrative only: the fiscal and calendar years differ, and Gartner includes hardware.

### Gaps
- **No published econometric elasticity or correlation of NASSCOM exports to Gartner IT spending or US GDP was found or verified this session.** The search budget was exhausted before RBI working papers or academic studies could be located. This needs follow-up with RBI DBIE software-exports data and the Gartner historical series.
- Gartner annual figures for 2010–2025 and NASSCOM revenue, export and headcount figures for FY2010–FY2024 were not retrieved. A correlation therefore could not be computed.

---

## Q6. Trade and geopolitics: US–China, export controls, COVID, Russia–Ukraine, 2025–26 US tariffs on India, the H-1B fee, the HIRE Act, and the 2026 Hormuz shock

### Takeaway
The most consequential 2025–26 geopolitical shocks for India's tech labour market have been **services-mobility measures**, not goods tariffs:
- The H-1B $100k fee was followed by a 92% collapse in H-1B registrations by the six largest Indian IT firms.
- The proposed outsourcing tax (the HIRE Act) has an unverified status.

The 50% goods tariff (Aug 2025) did not apply to IT services. It was cut in Feb 2026, weakened by the Supreme Court's IEEPA ruling, and capped at 17% in a 14 Dec 2026 interim deal that is not yet in force. The 2026 Hormuz closure is the main 2026 macro shock. It reached India through inflation, rate hikes and the rupee, and through the Gulf, a growth market for Indian IT.

### Cited Findings
- **US–India tariff timeline:**
  - 26% "Liberation Day" reciprocal tariff (2 Apr 2025), paused to a 10% baseline (9 Apr).
  - 25% announced 31 Jul 2025, effective 7 Aug.
  - An additional 25% Russian-oil penalty announced 6 Aug 2025, making a **50% headline rate**.
  - 2 Feb 2026: reciprocal rate cut to 18% (later 17%) and the oil penalty removed. 6 Feb: interim framework.
  - **20 Feb 2026: the Supreme Court struck down the IEEPA emergency tariffs**, and a temporary 10% was substituted.
  - 25 Nov 2026: the US threatened 25% if there was no deal.
  - **14 Dec 2026: interim BTA "substantially concluded", with tariffs capped at 17%.** India is to buy $500bn of US goods over five years. The deal needs signing and domestic approval.
  - Source: [Al Jazeera](https://aljazeera.com/features/2026/12/15/india-to-buy-500bn-of-us-goods-under-trade-deal-how-did-they-get-here) (C). The article says nothing about services or H-1B, and coverage notes the deal gives no H-1B relief.
  - Conflict: a law-firm note says the 25% rate stayed in effect in customs messaging after the Feb announcement — [KPMG tax news flash](https://kpmg.com/us/en/taxnewsflash/news/2026/02/united-states-removes-tariffs-imports-india.html) (C; not fetched).
- **H-1B fee:**
  - H-1B registrations by the top six Indian IT firms (TCS, Infosys, HCLTech, Wipro, LTM, Tech Mahindra) fell **92%, from 21,919 to 1,763**, for FY2027. Microsoft alone filed 2,481.
  - Indians hold 71% of H-1B visas. Visa processing was suspended for Cognizant and Cloudera, and Infosys and TCS face LCA audits.
  - Source: [Business Today, citing an Economic Times analysis](https://businesstoday.in/nri/visa/story/h-1b-visa-registrations-plunge-92-percent-as-top-six-indian-it-firms-cut-down-filing-report-558420-2026-09-29) (C).
  - DHS data show lottery entries "fell this year by 85 to 100%" at the firms most affected by the proclamation — [Bloomberg Law, 8 Sep 2026](https://news.bloomberglaw.com/daily-labor-report/h-1b-demand-plummeted-in-fallout-from-trumps-first-100-000-fee) (B/C, paywalled excerpt).
  - Search snippets (not verified) say a federal court struck the first fee down in June 2026 and the administration re-proposed it through rulemaking. Another headline says the fee was "extended till Sept 2027". **Legal status: unresolved conflict.**
- **2026 Middle East war and Hormuz shock:**
  - The World Bank (7 May 2026) describes a "near-total disruption of shipping through the Strait of Hormuz" by the end of March. Brent rose about 65% (+$46/bbl) in March, the "highest monthly rise ever", and supply fell 10.1 mb/d.
  - World Bank baseline Brent: $86 (2026) and $70 (2027), projections. Upside scenario: $95–115.
  - Source: [World Bank Data Blog](https://blogs.worldbank.org/en/opendata/strait-of-hormuz-disruption-sends-oil-prices-surging) (B).
  - Press reports place the onset at coordinated US–Israel strikes on Iran around 1–2 Mar 2026, and report rival US/Iran blockades in July 2026 — [Al Jazeera](https://www.aljazeera.com/news/2026/3/1/how-us-israel-attacks-on-iran-threaten-the-strait-of-hormuz-oil-markets); [Fortune](https://fortune.com/2026/03/02/oil-prices-soar-strait-of-hormuz-attacked-global-recession/) (C; from search results, not fetched).
  - Brent averaged $96.2 in 2026 through 15 Dec, and was $83.3 on 15 Dec — [FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU) (A).
- **Earlier shocks visible in the data:**
  - Russia–Ukraine 2022: Brent averaged $100.9 and world inflation was 8.7% ([FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU); [IMF](https://www.imf.org/external/datamapper/api/v1/PCPIPCH)).
  - COVID: world GDP −2.7% in 2020, and the Fed cut to 0.25% on 16 Mar 2020 ([IMF](https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH); [FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU)).
- **NASSCOM (Feb 2026):** APAC and the Middle East were "leading growth" in exports — [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) (A). This makes the 2026 Gulf conflict directly relevant to Indian IT growth.

### Inferences
- The H-1B fee cuts the **onsite** pathway for Indian graduates. It may *raise* offshore India-based work: if clients keep work but staff it from India, the net effect on India-based fresher hiring could be neutral or positive. Analysts (Forrester and Motilal Oswal, per search snippets) expect more offshore delivery and US local hiring. The net effect on Indian fresher demand is not yet measurable.
- Goods tariffs mainly matter for CS graduates indirectly, through uncertainty and through the IT budgets of manufacturing exporters.

### Gaps
- **HIRE Act (Halting International Relocation of Employment Act):** the bill number, sponsor, 25% rate and legislative status could not be verified. congress.gov returned 403, and the Wikipedia "HIRE Act" page covers an unrelated 2010 law. Treat it as an unverified proposal.
- Primary sources (BIS Federal Register notices; USTR tariff lists) for the US–China trade war (2018–) and the semiconductor export controls (7 Oct 2022) were not fetched. Those events appear in `global_events.csv` as LOW/INSUFFICIENT evidence.
- No primary data were found on how the 2026 Gulf conflict affected Indian IT revenue from the Middle East.
- The share of Indian software-services exports going to the US (a snippet said 54.1% in 2025-26) was not verified, because the source page was not identified.

---

## Q7. Transmission evidence: did US rates or Fed tightening reduce Indian startup funding, fresher hiring or IT services growth?

### Takeaway
The evidence supports a **conditional and asymmetric** transmission:
- **Tightening from very low rates in 2022–23 coincided with large drops** in global VC (−38%), Indian startup funding (about −76% from 2021 to 2023) and Nasdaq (−33% in 2022), along with startup layoffs. The lag from the first hike (Mar 2022) to the funding trough (2023) was about 12–18 months.
- **Easing in 2024–25 did not restore Indian funding.** Re-tightening in 2026 did not stop record global VC.
- After 2023, AI capital concentration, investor selectivity and client capex substitution explain more of the variation than policy rates do.

No econometric estimate of the size of the effect was found. The inference rests on co-movement and timing (n = 5–6 annual points), so causal confidence is MODERATE for 2022–23 and LOW for the other periods.

### Cited Findings
- **Timing:**
  - The first Fed hike came on 17 Mar 2022, and the Fed reached 5.50% on 27 Jul 2023 ([FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU)).
  - Nasdaq ended 2022 at 10,466, down from 15,645 ([FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM)).
  - Global VC: $462bn (2022) → $285bn (2023) ([Crunchbase](https://news.crunchbase.com/venture/global-funding-data-analysis-ai-eoy-2023/)).
  - Indian funding: $42bn (2021) → $25bn (2022) → $10bn (2023) ([Inc42](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/)).
  - Indian startup layoffs from 2022 to Mar 2024 totalled 37,264 ([Inc42](https://inc42.com/features/indian-startup-layoffs-tracker/)).
- **Counter-evidence, easing period:** the Fed cut 175bp (Sep 2024–Dec 2025) and the RBI cut 125bp in 2025. Indian funding stayed at about $12bn (2024) and $11bn (2025). SoftBank and Tiger made zero India deals in 2025 ([FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU); [Business Standard](https://www.business-standard.com/finance/news/rbi-s-mpc-delivers-again-takes-2025-rate-cut-tally-to-125-basis-points-125120501302_1.html); [Inc42](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/)).
- **Counter-evidence, tightening period:** the Fed hiked in Sep and Dec 2026, yet global VC reached a record $679bn in Q1–Q3 2026 (64% AI in Q3) ([Crunchbase](https://news.crunchbase.com/venture/q3-2026-global-startup-funding-ai-billion-dollar-rounds-exits-data/)). Indian funding rose 7% in value while deals fell 38% ([MediaBrief/Tracxn](https://mediabrief.com/india-tech-funding-rises-7-to-10-3b-as-deal-volume-falls-38-tracxn/)).
- **IT services channel:** in FY26, revenue grew +6.1% and headcount +2.3% ([NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf)). Gartner global IT spending growth was about 14% ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-07-27-gartner-forecasts-worldwide-it-spending-to-grow-14-point-2-percent-in-2026-totaling-6-point-37-trillion)). Demand is being met with less labour.
- **Currency channel:** INR/USD averaged 73.9 (2021), 82.6 (2023), 87.2 (2025) and 94.0 (2026) ([FRED](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXINUS)). A US tightening that strengthens the USD partly *offsets* its demand drag on Indian exporters by raising INR revenue.

### Inferences
Proposed transmission map for the matrix:

| Channel | Direction | Lag | Confidence |
|---|---|---|---|
| US rates ↑ → tech valuations ↓ → crossover/late-stage VC into India ↓ → startup hiring freezes and layoffs | Negative | 6–18 months | MODERATE; 2022–23 strongest |
| US rates ↑ → USD ↑/INR ↓ → INR margins of Indian IT exporters ↑ | Positive offset | Immediate | HIGH for the FX move; LOW for any hiring effect |
| Client demand (US GDP, discretionary spend) → Indian IT deal ramps → fresher onboarding | Positive | About 2–4 quarters | MODERATE; strength now weakened by AI productivity, elasticity about 0.4 in FY26 |
| AI capex substitution → Big Tech layoffs and services budget squeeze → fewer entry-level roles | Negative | Contemporaneous | MODERATE |
| Oil/inflation shock → RBI hikes → domestic startup cost of capital ↑ | Negative | 2026 → 2027 | MODERATE for the macro step; INSUFFICIENT for hiring, which is not yet observed |
| Immigration/mobility restrictions → onsite roles ↓, offshore delivery ↑ | Ambiguous | 1–2 years | LOW–MODERATE |

Alternative explanations to keep in view:
- Over-hiring in 2021 followed by a pyramid correction.
- Edtech demand normalising after schools reopened.
- Domestic Indian factors: IPO exits and domestic LPs replacing foreign capital.
- AI automation of junior tasks, independent of rates.
- Measurement differences between Tracxn and Inc42 data.

### Gaps
- No published VAR or panel estimate linking Fed rates to Indian VC or IT hiring was located; this needs academic and RBI literature work.
- No campus or fresher-hiring series is in this workstream. It should be joined from the hiring workstream to test the lags.
- Quarterly Indian funding data would be needed to estimate lags properly.

---

## Q8. Global youth and graduate unemployment trends (ILO)

### Takeaway
Global youth unemployment was at a 15-year low of 13% in 2023 (64.9mn people), so the global youth labour market was not in crisis in aggregate. However, the ILO flags weakening returns to tertiary education. In low-income countries, youth with advanced degrees had 21.0% unemployment against 5.8% for those with basic education.

### Cited Findings
- Global youth (15–24) unemployment was 13% in 2023, "the lowest level in the past 15 years". 64.9mn young people were unemployed, about 4mn below 2019 — [ILO GET Youth 2024](https://www.ilo.org/publications/major-publications/global-employment-trends-youth-2024) (A).
- In low-income countries in 2023, youth aged 15–29 with advanced degrees had 21.0% unemployment, against 5.8% with basic education. The report also notes "erosion in job-quality returns" for tertiary-educated youth, especially in high-income countries — [ILO GET Youth 2024](https://www.ilo.org/publications/major-publications/global-employment-trends-youth-2024) (A).
- US unemployment was 4.0% in Nov 2026, and the November 2026 payroll change was reported at −6,000 ([FRED UNRATE](https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE); [StockAnalysis](https://stockanalysis.com/news/fed-raises-rates-december-2026/)).

### Inferences
- The "educated unemployment" pattern (higher unemployment among more-educated youth in lower-income settings) is relevant to India's engineering graduates. This India-specific claim must be tested with PLFS data in another workstream.

### Gaps
- ILO global youth unemployment series for 2010–2022, 2024–2026, and any GET Youth 2026 edition were not retrieved. The World Bank WDI API (SL.UEM.1524.ZS, SL.UEM.NEET.ZS) timed out.
- No India or South Asia figures were extracted from the ILO report.

---

## Q9. Candidate global events for the event-impact and global-to-India transmission matrices

### Takeaway
There are 25 candidate events in `data/global_events.csv`. They break down by confidence as follows:
- **HIGH (6):** GE03 taper tantrum/INR, GE09 COVID, GE10 2020–21 liquidity boom, GE12 2022–23 Fed tightening, GE22 2026 Hormuz oil shock, GE25 rupee depreciation.
- **MODERATE (12).**
- **LOW (5):** GE05, GE07, GE08, GE13 and GE15. Evidence for these is thin or was not verified from primary sources this session.
- **INSUFFICIENT (2):** GE06 2017 US immigration tightening and GE20 HIRE Act.

### Cited Findings
Each row of `global_events.csv` carries its own evidence and URL. Summary:

| ID | Event | Period | Confidence |
|---|---|---|---|
| GE01 | Post-GFC ZIRP/QE | 2008-12 to 2015-12 | MODERATE |
| GE02 | Euro-area debt crisis | 2010–13 | MODERATE |
| GE03 | Taper tantrum / INR fall | 2013 | HIGH |
| GE04 | Oil price collapse | 2014–16 | MODERATE |
| GE05 | Fed normalisation | 2015–18 | LOW |
| GE06 | US H-1B tightening (BAHA) | 2017– | INSUFFICIENT |
| GE07 | US–China trade war | 2018– | LOW |
| GE08 | Fed 2019 cuts | 2019 | LOW |
| GE09 | COVID shock and easing | 2020 | HIGH |
| GE10 | Liquidity tech/VC boom | 2020–21 | HIGH |
| GE11 | Russia–Ukraine energy shock | 2022– | MODERATE |
| GE12 | Fed 2022–23 tightening | 2022–23 | HIGH |
| GE13 | US chip export controls | 2022– | LOW |
| GE14 | GenAI shock and AI capital reallocation | 2022-11– | MODERATE |
| GE15 | SVB collapse | 2023-03 | LOW |
| GE16 | Big Tech efficiency layoffs | 2022–25 | MODERATE |
| GE17 | 2024–25 easing (no India funding rebound) | 2024–25 | MODERATE |
| GE18 | US tariffs on India up to 50% | 2025–26 | MODERATE |
| GE19 | H-1B $100k fee | 2025-09– | MODERATE |
| GE20 | HIRE Act proposal | 2025-09– | INSUFFICIENT |
| GE21 | SCOTUS IEEPA ruling and US–India interim deal | 2026 | MODERATE |
| GE22 | Middle East war / Hormuz oil shock | 2026-03– | HIGH |
| GE23 | 2026 global re-tightening | 2026 | MODERATE |
| GE24 | AI infrastructure capex boom | 2024–26 | MODERATE |
| GE25 | Rupee depreciation | 2022–26 | HIGH |

### Inferences
- **For the 2027 outlook (projection, not observation),** the starting conditions are:
  - The Fed at 4.00–4.25%, with a projected median of 4.6% at end-2027.
  - The RBI at 6.00% with a tightening stance.
  - Oil assumed by the IMF to normalise only after a Hormuz reopening in March 2027.
  - AI-concentrated global VC.
  - A US–India goods deal pending ratification, with no services or H-1B relief.
  - IMF 2027 projections: world 3.4%, India 7.0%, US 2.3%.
- The macro channels therefore point to continued weak startup-route fresher demand and moderate IT services growth with low labour elasticity. The weak rupee and offshoring pressure from the H-1B fee are partial offsets.

### Gaps
- Events GE06, GE07, GE13, GE15 and GE20 need primary-source verification (BIS/USTR/USCIS/congress.gov) before they are used in final matrices.
- India-side impact magnitudes (hiring numbers) for each event must come from the hiring and IT-industry workstreams.
