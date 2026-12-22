# What happened, and where the timeline breaks

This page answers two questions: did we look at the big events, and when did the old pattern stop holding?

We log **75 events** from 2008 to 2027, each with a source and a date. The ones that matter most for CS graduates are below. The [full list](../data/processed/event_impact_matrix.csv) has the rest. No list can hold every event, and the gaps we know about are at the end.

## The breaks in one picture

![Where the timeline breaks](../visualizations/structural_breaks/timeline_breaks.png)

A **break** is a point where a pattern changes and the old trend stops being a good guide. It tells you **when** something changed. It does not tell you **why**.

## The breaks, one by one

| When | What changed | Before and after | How strong is it? | Source |
|---|---|---|---|---|
| 2008–09 | Campus hiring paused | Satyam pushed back joining for about 9,000 freshers. Infosys and others postponed campus hiring | Clear in reports. Before our data starts | [Satyam](https://www.business-standard.com/article/companies/satyam-defers-joining-dates-of-9-000-freshers-109032400199_1.html), [industry](https://www.business-standard.com/article/technology/satyam-slowdown-make-2009-hard-for-software-industry-109122000068_1.html) |
| 2017–18 | IT hiring slumped | TCS added 7,775 people, down from 33,380 a year earlier | Clear but short. Too many gaps to test | [The Wire](https://thewire.in/economy/employee-addition-by-indian-information-technologys-big-4-drops-over-76) |
| 2020 | Tech exports sped up | Growth went from 5% to 14% a year | Visible. Fails the strict test (p = 0.026) | [World Bank](https://data.worldbank.org/indicator/BX.GSR.CCIS.CD?locations=IN) |
| 2020–21 | CS enrolment took off | Growth went from 5% to 16% a year | **Passes the strict test (p = 0.001).** The only one in the Indian data that does | [AISHE](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf) |
| 2021–22 | Hiring and funding boom | 4.5 lakh net jobs in one year. Venture funding reached $38.5bn | Clear spike that did not last | [NASSCOM](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html), [Bain](https://www.bain.com/globalassets/noindex/2026/bain_report_india_venture_capital_report_2026.pdf) |
| 2022–24 | The boom reversed | Infosys headcount growth went from about 11% to 1% a year. TCS, Infosys and Wipro lost 63,759 people in FY24 | Clear in company figures. Fails the strict test (p = 0.043) | [Entrepreneur India](https://india.entrepreneur.com/news-and-trends/indian-it-majors-lost-over-63000-employees-in-fy24/473004) |
| February 2022 to March 2025 | US software job ads collapsed | From 229 to 62 on an index where February 2020 = 100. They were already at 147, down 36%, when ChatGPT came out on 30 November 2022 | Strong: 83 months of data. US only | [Indeed](https://github.com/hiring-lab/job_postings_tracker) |
| FY24 onward | Revenue grows without much hiring | 1% more revenue used to bring about 0.7% more staff. Now it brings 0.3–0.4% | Visible, but only a few years of data | [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) |
| 2025 onward | AI agents do routine coding | 90% of professional developers surveyed use them at least weekly | Too recent to test against Indian hiring | [JetBrains](https://blog.jetbrains.com/research/2026/08/ai-coding-agent-adoption-2026/) |

**The strict test** allows for checking several dates at once, which makes a false alarm more likely. We have few yearly figures, so a break can be real and still fail it. All results are in the [technical summary](../analysis/outputs/structural_breaks_summary.md).

### What this means for CS graduates

1. **This is the third time fresher hiring has been cut**, after 2009 and 2017–18. Both earlier times it came back.
2. **Two things are different now.** Companies are growing without hiring much, and far more graduates are coming. In 2017–18, CS enrolment was growing slowly.
3. **The best-proven change is on the student side.** The evidence for the surge in CS students is stronger than the evidence for any single cause of the hiring fall.

## Changes in how things are counted

These look like breaks in a chart, but nothing happened in the real world. We never draw one line across them.

| When | What changed | Why it matters | Source |
|---|---|---|---|
| 2017–18 | A new labour survey (PLFS) replaced the older ones | Earlier and later unemployment rates cannot be joined | [MoSPI](https://www.mospi.gov.in/sites/default/files/publication_reports/Key_employment_unemployment_indicators_PLFS_2024_final.pdf) |
| January 2025 | The survey was redesigned and became monthly | 2025 rates are not fully comparable with 2024 | [MoSPI](https://www.mospi.gov.in/uploads/publications_reports/publications_reports1797330065513_2b33cfec-5b9e-4518-8091-9a50c8b04506_Monthly_Bulletin_Nov_2026.pdf) |
| FY25 | NASSCOM began counting GCC staff in its total | Most of the jump from 54 to 58 lakh is counting, not hiring | [NASSCOM](https://community.nasscom.in/communities/nasscom-insights/rewiring-growth-changing-tech-landscape-strategic-review-2024?page=14) |
| 2026 | New base years for GDP and inflation | Old and new growth rates differ slightly | [MoSPI](https://www.mospi.gov.in/uploads/release_calendar/1796035887893_Press_Note_on_GDP_Estimates_for_Q2_2026-27.pdf) |

## The main events

"Effect" means the effect on jobs for CS graduates, as far as the evidence shows.

### 2008 to 2015: recovery and digital foundations

| Date | Event | Effect | Source |
|---|---|---|---|
| Sept 2008 | Global financial crisis | Negative. Campus hiring paused | [Business Standard](https://www.business-standard.com/article/technology/satyam-slowdown-make-2009-hard-for-software-industry-109122000068_1.html) |
| Dec 2008 – Dec 2015 | US interest rates near zero | Unclear. Cheap money came before the startup boom | [US Federal Reserve data](https://fred.stlouisfed.org/series/DFEDTARU) |
| 29 Sept 2010 | First Aadhaar number issued | Small. Later helped payments firms | [UIDAI](https://uidai.gov.in/en/media-resources/media/press-releases/4636-press-brief-for-national-launch-of-unique-identification-numbers-aadhaar.html) |
| 1 July 2015 | Digital India | Small direct hiring | [Digital India](https://www.digitalindia.gov.in/about) |

### 2016 to 2019: payments, cheap data and a hiring slump

| Date | Event | Effect | Source |
|---|---|---|---|
| 16 Jan 2016 | Startup India | Not measured | [Startup India](https://www.startupindia.gov.in/content/sih/en/about_us/about-us.html) |
| 11 Apr 2016 | UPI launched | Positive for payments engineering. Not counted | [NPCI](https://www.npci.org.in/PDF/npci/press-releases/2016/UPI_Launch_Press_Release_April_11_2016.pdf) |
| 23 June 2016 | Brexit vote | Slightly negative for work from UK clients | [NASSCOM](https://nasscom.in/sites/default/files/media_pdf/NASSCOM%20STATEMENT%20ON%20BREXIT%20ANNOUNCEMENT.pdf) |
| 5 Sept 2016 | Jio launches cheap 4G | Mixed. More apps, fewer telecom jobs | [Company release](https://www.ril.com/sites/default/files/2023-01/Media-Release-JIO-02092016.pdf) |
| 8 Nov 2016 | ₹500 and ₹1,000 notes withdrawn | Not measured. Digital payments rose later | [RBI](https://www.rbi.org.in/SCRIPTS/BS_PressReleaseDisplay.aspx?prid=38520) |
| 18 Apr 2017 | US order tightens H-1B checks | Negative. IT consulting firms were hit hardest | [Bloomberg Law](https://news.bloomberglaw.com/ip-law/it-consulting-industry-hardest-hit-by-jump-in-h-1b-denials-1) |
| 1 July 2017 | GST begins | Not measured | [Press Information Bureau](https://pib.gov.in/PressReleasePage.aspx?PRID=2279318) |
| Sept 2018 | IL&FS default and credit squeeze | Slightly negative for lending startups | [Business Standard, from RBI](https://www.business-standard.com/article/finance/nbfc-funding-to-commercial-sector-plunges-20-in-fy19-rbi-annual-report-119083000032_1.html) |

### 2020 to 2022: COVID and the boom

| Date | Event | Effect | Source |
|---|---|---|---|
| March 2020 | COVID-19 pandemic and lockdown | Short shock, then strong demand | [Down To Earth](https://www.downtoearth.org.in/health/who-declares-covid-19-outbreak-a-pandemic-69723) |
| 2020–2023 | Global chip shortage | Small. Led India to fund chip making | [US Commerce Department](https://www.commerce.gov/news/blog/2022/01/results-semiconductor-supply-chain-request-information) |
| 29 July 2020 | National Education Policy | Not measured | [Press Information Bureau](https://pib.gov.in/PressReleasePage.aspx?PRID=1642049) |
| 5 Nov 2020 | Work from anywhere allowed for outsourcing firms | Mixed. Wider hiring, less training in person | [Press Information Bureau](https://pib.gov.in/PressReleasePage.aspx?PRID=1670405) |
| 15 Dec 2021 | India's chip programme (₹76,000 crore) | Small. Mostly electronics engineers | [Press Information Bureau](https://pib.gov.in/PressReleasePage.aspx?PRID=1781723) |
| March 2022 – July 2023 | US raises rates by 5.25 points | Timing fits the slump. Cause not shown | [US Federal Reserve data](https://fred.stlouisfed.org/series/DFEDTARU) |
| 7 Oct 2022 | US limits chip exports to China | Indirect | [US Commerce Department](https://www.bis.gov/press-release/commerce-implements-new-export-controls-advanced-computing-semiconductor-manufacturing-items-peoples) |

### 2022 to 2026: reversal, AI and new shocks

| Date | Event | Effect | Source |
|---|---|---|---|
| 30 Nov 2022 | ChatGPT released | Fewer juniors at US firms that adopted AI. Not proven for India | [Harvard study](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf) |
| 10 Mar 2023 | Silicon Valley Bank fails | Short scare for startups | [FDIC](https://www.fdic.gov/news/press-releases/2023/pr23016.html) |
| March 2023 | Ban on new engineering colleges lifted | More CS graduates from 2027 | [Business Standard](https://business-standard.com/article/current-affairs/moratorium-on-new-engineering-tech-colleges-to-be-lifted-from-2023-aicte-123032301162_1.html) |
| 7 Mar 2024 | IndiaAI Mission (₹10,372 crore) | Small so far | [Press Information Bureau](https://pib.gov.in/PressReleasePage.aspx?PRID=2012355) |
| 1 Aug 2024 | EU AI Act takes effect | Some compliance work | [European Commission](https://commission.europa.eu/news/ai-act-enters-force-2024-08-01_en) |
| 27 July 2025 | TCS plans about 12,000 job cuts | Mostly middle and senior staff | [Business Today](https://www.businesstoday.in/technology/news/story/tcs-slashing-jobs-this-year-ceo-krithivasan-says-ai-isnt-why-12000-employees-will-be-let-go-486518-2025-07-28) |
| Aug 2025 | Real-money gaming banned | Negative. A hiring route for developers closed | [Entrepreneur India](https://india.entrepreneur.com/en-in/news-and-trends/mpl-to-cut-60-of-india-workforce-after-online-paid-gaming/496574) |
| 21 Nov 2025 | New labour codes | Unclear | [Business Today](https://www.businesstoday.in/latest/policy/story/equal-pay-social-security-night-shift-protections-what-the-new-labour-codes-mean-for-indias-it-workforce-503321-2025-11-23) |
| From March 2026 | Strait of Hormuz closed, oil prices jump | Negative for 2027. Led to new rate rises | [World Bank](https://blogs.worldbank.org/en/opendata/strait-of-hormuz-disruption-sends-oil-prices-surging) |
| 4 Dec 2026 | RBI raises its rate to 6% | Likely negative for startups | [RBI](https://www.rbi.org.in/scripts/FS_PressRelease.aspx?fn=2752&prid=64116) |

## What we may have missed

- **Slow changes with no single date.** Cloud computing, smartphones, China's growth and the spread of software work across countries shaped this whole period. They can't be placed on a timeline as one event.
- **Events outside technology.** Elections, floods and later COVID waves are not listed. We found no figures linking them to CS hiring.
- **Breaks before 2020 in Indian hiring.** The industry figures have gaps (no total for FY17 to FY20 that we could confirm), so only company reports show the 2017–18 slump.
- **Two events we keep out of the conclusions.** The US outsourcing tax (HIRE Act) is [a bill, not a law](https://www.congress.gov/119/bills/s2976/BILLS-119s2976is.htm). A reported change of chief executive at Nvidia in November 2026 rests on one research stream.

Some official pages could not be opened directly, so their content was read through search results. [Where the numbers come from](SOURCES.md) lists the most credible sources.
