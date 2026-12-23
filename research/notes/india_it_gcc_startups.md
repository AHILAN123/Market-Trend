# India's IT services, GCC and startup employment, and fresher hiring (FY2010 to 18 December 2026)

Scope and conventions:
- Indian fiscal year (FY) = April to March. FY2026 = 1 April 2025 to 31 March 2026. FY2027 is in progress: Q1 = April to June 2026, Q2 = July to September 2026.
- Cognizant reports by calendar year (CY). HCLTech's fiscal year ended in June until about FY2021, then moved to April to March.
- As of 18 December 2026, **no company has reported Q3 FY27 (October to December 2026)**. TCS usually starts results season in the second week of January ([NaukriMitra](https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/)). Q2 FY27 is therefore the latest quarter available.
- Hiring measures are kept apart throughout: **announced target**, **offers**, **onboarded joiners** and **net additions** (headcount change after attrition).
- Source grades:
  - **A**: company filings, government or NASSCOM/Zinnov originals.
  - **B**: reputable business press reporting primary figures.
  - **C**: aggregators, compilations or figures seen only in a search snippet.
  - **D**: self-described illustrative or unverifiable content.
- Where an A-grade original could not be opened (403/406 errors), the figure is cited through the secondary page or snippet that carried it, and the grade is lowered.
- Machine-readable data: `data/india_it_gcc_startups.csv`. It has 283 rows, with one row per company per fiscal year for headcount.
- Access limits: web search ran out of quota partway through the research. These pages returned errors:
  - NASSCOM PDFs (406)
  - Business Standard, Deccan Herald, YourStory, PIB and infosys.com transcripts (403)
  - eparlib.nic.in (DNS failure)
  - Careers360 salary article (410)

## 1. NASSCOM: industry revenue, exports, employment and net additions, FY2010 to FY2026

### Takeaway
- Direct employment roughly doubled, from about 2.5M (FY2011) to about 5.95M (FY2026e).
- Net additions peaked at about 450k in FY2022, collapsed to about 60k in FY2024, and recovered only to about 133k to 135k in FY2025 and FY2026.
- Revenue kept growing (US$227B in FY22 to US$315B in FY26e). Headcount growth has clearly decoupled from revenue growth since FY2023.
- The FY2024-to-FY2025 headcount jump (5.43M to 5.8M) is mostly a **restatement that adds GCC headcount**, not new hiring.

### Cited Findings
- **FY2011 to FY2014 employment (Grade A original; seen only via search snippet):** a Lok Sabha answer lists 2.54M, 2.78M (2011-12), 2.97M (2012-13) and 3.10M (2013-14, estimated) — [Lok Sabha / eparlib](https://eparlib.nic.in/bitstream/123456789/687459/1/406.pdf).
- **FY2012 revenue:** NASSCOM's annual report says 2011-12 "crossed the milestone of USD 100 billion in revenues" — [NASSCOM Annual Report 2011-12 (Scribd copy)](https://www.scribd.com/doc/112291598/NASSCOM-Annual-Report-2011-2012).
- **FY2013:** the industry "adds 188,000 jobs"; direct employment is about 3 million — [NASSCOM 2013 summary (SlideShare)](https://es.slideshare.net/sneha_kapoor/indian-it-bpm-sector-in-india-2013-a-summary).
- **FY2015:** revenue of US$146B ([domain-b](https://www.domain-b.com/infotech/itnews/20150211_segment.html)). The industry was a net hirer, "adding ~2,30,000 employees in FY15" (search snippet; Grade C).
- **FY2016:** the employee base reached 3.7M, with about 200,000 added — [Communications Today, NASSCOM statement](https://www.communicationstoday.co.in/nasscom-statement-job-creation-and-hiring-in-indian-it-bpm-industry/).
- **FY2019:** the industry "employs about 4.1 million people directly" — [NASSCOM Strategic Review 2019](https://nasscom.in/sites/default/files/uploads/temp/NASSCOM_Strategic_Review_2019_Decoding_Digital_Secured_15032019.pdf) (snippet; PDF returned 406).
- **FY2018 to FY2023 exports and domestic revenue, from IBEF's March 2024 deck (citing NASSCOM):**
  - FY2018 exports of US$126B and FY2023 exports of US$194B (CAGR 9.01%), and FY23 domestic revenue of US$53B, are stated in the text — [IBEF IT & BPM, March 2024](https://www.ibef.org/download/1716536157_IT-and-BPM-March-2024.pdf).
  - The chart labels read as exports of 136, 147, 150 and 170, and domestic revenue of 45, 44, 46 and 57, for FY19 to FY22 (US$B).
  - These chart values are my transcription of labels, so the year mapping is inferred. Exports plus domestic matches NASSCOM totals: FY20 = 191, FY22 = 227.
- **FY2021:** the industry added 138,000 people and employed 4.5M as of March 2021 — [Free Press Journal reporting NASSCOM](https://www.freepressjournal.in/business/top-5-it-companies-to-add-around-1-lakh-employees-in-fy-2022-industry-added-138-lakh-people-in-fy2021-nasscom).
- **FY2022:**
  - Revenue was about US$227B (+15.5%) — [Business Standard](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html).
  - The industry "added 450,000 new hires in FY22, the highest ever", taking the base to 5 million. Other NASSCOM material says 445K.
- **FY2023:** revenue of about US$245B (estimate) and 290,000 net new jobs, for a total of about 5.4M — [YourStory](https://yourstory.com/2023/03/indian-tech-industry-revenue-reach-245-billion-29-lakh-new-jobs-nasscom); [IBEF](https://www.ibef.org/download/1716536157_IT-and-BPM-March-2024.pdf).
- **FY2024 (NASSCOM SR 2024):** revenue of US$253.9B (+3.8%), or US$199B excluding hardware. Net additions were about 60,000, for a headcount of about 5.43M — [Business Insider India](https://www.businessinsider.in/careers/news/tech-industry-in-india-hits-254-bn-in-revenue-in-fy24-adds-60k-employees/articleshow/107755597.cms).
- **FY2025 (NASSCOM SR 2025):**
  - Headcount is given as about 5.8M. NASSCOM restated GCC revenue and headcount using its 2024 GCC landscape report (search snippet of [NASSCOM community, SR 2024/2025 pages](https://community.nasscom.in/communities/nasscom-insights/rewiring-growth-changing-tech-landscape-strategic-review-2024?page=14)).
  - Revenue was originally US$282.6B (exports US$224.4B, domestic US$58.2B) and was later revised to US$297B — [Wikipedia, citing SR 2025/2026](https://en.wikipedia.org/wiki/Information_technology_in_India).
- **FY2026 (NASSCOM Strategic Review 2026, released late February 2026; estimates):**
  - Revenue of about US$315B (+6.1%), exports of about US$246B (+5.6%) and domestic revenue of about US$69B (+7.9%).
  - Headcount of about 5.95M (+2.3%), a net addition of about 135,000.
  - AI-related revenue of US$10B to US$12B.
  - Sources: [YourStory](https://yourstory.com/enterprise-story/2026/02/india-tech-industry-revenue-to-touch-315-billion-in-fy26-nasscom); [Indian Startup News](https://indianstartupnews.com/news/indias-tech-industry-set-to-hit-315-billion-in-fy26-as-ai-drives-growth-nasscom-11153971).
- **Grade-D detail on FY25/FY26:** a "reader's guide" gives FY25 headcount of 58.15 lakh and FY25 net additions of 1.33 lakh. Its FY26 segment split is:
  - IT services US$149B
  - BPM US$59B
  - ER&D US$63B
  - Software products US$23B
  - Hardware US$21B

  The page says its articles are "illustrative samples", so it is Grade D and should be used only as a cross-check — [MediaVault](https://www.mediavaultglobalmagazine.com/article/nasscom-strategic-review-fy26-reader-guide).
- **Definitions conflict:** a 2014 NASSCOM document puts total direct employment at about 3 million. NASSCOM's own BPM figures have been disputed (search summary of [NASSCOM Talent Supply and Demand Analysis 2014](https://nasscom.in/sites/default/files/uploads/docs/ssc_council/reports/NASSCOM_Talent_Supply_and_Demand_Analysis.pdf)).

### Inferences
- **Hiring by era (net additions):**
  - FY2011 to FY2016: about 0.2M a year.
  - FY2021 to FY2023: 0.14M, 0.45M and 0.29M (the post-COVID digital boom).
  - FY2024 to FY2026: 0.06M, about 0.13M and 0.135M.
- The FY2022 net addition of 450k was about 3.3 times FY2021 and 7.5 times FY2024. This is the single largest structural swing in the series.
- **The headcount series is not continuous.** NASSCOM folded restated GCC headcount into the SR 2025 base, so the jump from 5.43M (FY24 original) to 5.8M (FY25) cannot be read as about 370k of hiring.
- Revenue figures are also revised later (FY25: US$282.6B to US$297B). Any time series should use one vintage, or state the vintage it uses.

### Gaps
- **No verified NASSCOM figures** for FY2010 employment or revenue, FY2017, FY2018 and FY2020 employment, or FY2011 to FY2014 revenue and exports. The original Strategic Review PDFs returned errors, and search quota ran out.
- **No FY2027 outlook from NASSCOM was found.** The SR 2026 coverage that was accessed carries no FY27 projection.
- **No back-cast series exists.** I could not find a NASSCOM series that consistently includes or excludes GCCs across years.

## 2. Company-level headcount, fresher hires, net additions, attrition and utilisation (FY2010 to Q2 FY27)

### Takeaway
- After the FY2022–FY2023 hiring peak, the large Indian IT firms went three years with flat or falling headcount. TCS fell from 614,795 (FY23) to 584,519 (FY26), including a roughly 12,000-person layoff.
- They have resumed modest net hiring in FY27: the top five added about 13.9k net in Q2 FY27.
- **Fresher intake has stabilised at a much lower level than FY22–FY23:**
  - TCS: about 40k a year.
  - Infosys: about 20k a year.
  - HCLTech: about 11–12k a year.
  - Wipro: about 7.5k in FY26, and no target at all for FY27.

### Cited Findings
**Headcount at fiscal year end** (full series in CSV):
- **TCS:**
  - FY2012: 238,583; FY2018: 394,998; FY2021: 488,649 — [Dazeinfo citing TCS annual reports](https://dazeinfo.com/2020/05/26/number-of-tcs-employees-worldwide-by-year-graphfarm/).
  - Derived from those figures: FY2011 about 198,614, FY2017 about 387,223, FY2020 about 448,464.
  - FY2022 to FY2026: 592,195; 614,795; 601,546; 607,979; 584,519 — [StockAnalysis](https://stockanalysis.com/quote/nse/TCS/employees/).
  - Q1 FY27: 593,798. Q2 FY27: 598,056, after net adds of +9,279 and +4,258; Q2 attrition was 13.3%, down from 13.6% — [Business Today](https://www.businesstoday.in/markets/stocks/story/tcs-adds-4258-employees-in-q2-marks-third-quarter-of-headcount-addition-560460-2026-10-08).
  - In FY25 the Q2 peak was 612,724. FY25 net change was +6,433; Q4 FY25 was +625 — [GoodReturns](https://www.goodreturns.in/news/tata-hiring-tcs-hires-625-employees-in-q4-onboarded-42-000-trainees-in-fy25-1418425.html).
- **Infosys:**
  - FY2010 to FY2026: 113,800 → 130,820 → 150,000 → 156,688 → 160,405 → 176,187 → 194,044 → 200,364 → 204,107 → 228,123 → 242,371 → 259,619 → 314,015 → 343,234 → 317,240 → 323,578 → 328,594 — [StockAnalysis](https://stockanalysis.com/stocks/infy/employees/).
  - FY26 is confirmed by [Business Today](https://www.businesstoday.in/technology/story/infosys-headcount-falls-by-over-8400-in-q4-workforce-at-328594-527161-2026-04-23). Headcount was 337,034 in December 2025, then fell by 8,440 in Q4. Q4 voluntary attrition was 12.6% and utilisation excluding trainees was 83%.
  - Q1 FY27: 328,062. Q2 FY27: 332,542 (+4,480); attrition 12.7% — [NaukriMitra](https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/).
- **Wipro:**
  - FY2010 to FY2024, rounded 20-F values: 108k, 112k, 130k, 130k, 130k, 140k, 150k, 160k, 160k, 170k, 175k, 200k, 240k, 250k, 232k — [StockAnalysis](https://stockanalysis.com/stocks/wit/employees/).
  - Precise values: FY25 233,346; FY26 242,156 (+135 QoQ, about +8,810 YoY); attrition 13.8% — [Business Today](https://www.businesstoday.in/technology/story/wipro-adds-135-employees-in-q4-attrition-eases-to-14-526016-2026-04-16).
  - Q1 FY27: 243,044. Q2 FY27: 236,328 (−6,716); utilisation 83.4% — [NaukriMitra](https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/).
- **HCLTech:**
  - FY26: 227,181 (net +3,761) — [People Matters](https://www.peoplematters.in/amp/news/performance-management/slower-growth-steady-attrition-and-rising-ai-revenue-define-hcltechs-fy26-performance-49340).
  - Q1 FY27: 223,889 (−3,292). Q2 FY27: 230,339 (+6,450); attrition 12.8% — [NaukriMitra](https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/).
- **Tech Mahindra:**
  - StockAnalysis gives FY22 to FY26 as 112,654; 116,331; 119,911; 119,343; 119,337 ([StockAnalysis](https://stockanalysis.com/quote/nse/TECHM/employees/)).
  - The same page and NaukriMitra give Q2 FY27 as 152,206.
  - **Definitional break:** the annual figures probably exclude BPO. They cannot be compared with the 152k total.
- **LTIMindtree:** FY22 44,523 (LTI only, before the merger); FY23 84,546; FY24 81,650; FY25 84,307; FY26 87,950; Q2 FY27 88,835 — [StockAnalysis](https://stockanalysis.com/quote/nse/LTIM/employees/).
- **Cognizant (calendar year, global):** CY2010 104,000 → CY2022 355,300 (peak) → CY2024 336,800 → CY2025 351,600; September 2026: 359,900 — [StockAnalysis](https://stockanalysis.com/stocks/ctsh/employees/). The CY2012 value of 124,100 is suspect: it is lower than both 2011 and 2013.
- **Net-addition aggregates:**
  - TCS, Infosys and Wipro combined were −63,759 in FY24 and +13,553 in FY25 (TCS 6,433, Infosys 6,388, Wipro 732) — [Business Today](https://www.businesstoday.in/latest/corporate/story/tcs-infosys-wipros-hiring-top-it-firms-hire-13500-in-fy25-infosys-leads-on-wage-hikes-472491-2025-04-17).
  - The top five firms added a net +13,918 in Q2 FY27 — [NaukriMitra](https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/).
  - Xpheno: the top six listed IT services firms recorded 92,000 exits and a net reduction of 24,422. The period was not verified (search snippet; [The Wire headline](https://thewire.in/news/top-six-it-companies-reduce-employee-count-by-24000-hiring-dips)).

**Fresher hiring by company:**
- **TCS:**
  - "Reportedly hired 40,000 graduates in 2020" — [Analytics India Magazine](https://analyticsindiamag.com/ai-features/the-silent-collapse-of-entry-level-it-jobs-in-india).
  - 42,000 trainees onboarded in FY25, "as planned" (CHRO Milind Lakkad) — [GoodReturns](https://www.goodreturns.in/news/tata-hiring-tcs-hires-625-employees-in-q4-onboarded-42-000-trainees-in-fy25-1418425.html).
  - FY26 target: "similar or little higher" — [Business Today](https://www.businesstoday.in/latest/corporate/story/tcs-infosys-wipros-hiring-top-it-firms-hire-13500-in-fy25-infosys-leads-on-wage-hikes-472491-2025-04-17).
  - "More than 40,000 fresher hires annually over the past three years", versus **25,000 fresher offers** for FY27 — [Business Today, June 2026](https://www.businesstoday.in/technology/story/it-hiring-falls-to-28-month-low-but-demand-for-ai-talent-remains-strong-535469-2026-06-08).
  - About 14,000 freshers had joined by the end of Q1 FY27 — [Business Today](https://www.businesstoday.in/markets/stocks/story/tcs-adds-4258-employees-in-q2-marks-third-quarter-of-headcount-addition-560460-2026-10-08).
  - About 10,000 joined in Q2, for an H1 total of about 24,000 (news reports of management comments; Grade C) — [NaukriMitra](https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/).
- **Infosys:**
  - Over 50,000 freshers onboarded in FY23 and 11,900 in FY24 — [Outsource Accelerator](https://news.outsourceaccelerator.com/indian-it-giants-fresh-grads-fy25/).
  - The FY25 target of 15,000–20,000 was met — [Business Today](https://www.businesstoday.in/latest/corporate/story/tcs-infosys-wipros-hiring-top-it-firms-hire-13500-in-fy25-infosys-leads-on-wage-hikes-472491-2025-04-17).
  - FY26 target 20,000, with 18,000 onboarded by March 2026 — [Business Today (Xpheno piece)](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21). The target was reportedly met ([Outlook Business](https://www.outlookbusiness.com/corporate/india-incs-fresher-hiring-sees-steep-drop-amid-ai-adoption)).
  - FY27 target about 20,000. About 8,000 joined in Q2 FY27, putting the company more than halfway to target — [DQIndia/ search summaries](https://www.dqindia.com/news/infosys-q2-fy27-results-ai-revenue-surges-as-growth-outlook-weakens-12742451); [NaukriMitra](https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/).
- **Wipro:**
  - Planned 38,000 fresher onboardings for FY23. The source says 19,000 were hired "in the prior fiscal year", which is ambiguous. 10,000 were hired in FY25 — [AIM](https://analyticsindiamag.com/ai-features/the-silent-collapse-of-entry-level-it-jobs-in-india).
  - FY26 guidance was cut to 7,500–8,000 from about 10,000 — [Business Today](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21).
  - About 7,500 hired in FY26, more than 3,000 of them in Q4. The CHRO said: "We don't have any target for fresher hiring for the next fiscal. It's completely on demand" — [Business Today](https://www.businesstoday.in/technology/story/wipro-hits-pause-on-campus-hiring-as-ai-shift-forces-526096-2026-04-17).
- **HCLTech:**
  - FY25 plan: more than 10,000 ([Outsource Accelerator](https://news.outsourceaccelerator.com/indian-it-giants-fresh-grads-fy25/)).
  - FY26 actual: 11,744 freshers ([People Matters](https://www.peoplematters.in/amp/news/performance-management/slower-growth-steady-attrition-and-rising-ai-revenue-define-hcltechs-fy26-performance-49340)).
  - FY27: Q1 1,056, Q2 6,136, full-year expectation 10,000–11,000 ([NaukriMitra](https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/)).
- **Tech Mahindra:** FY25 plan of 6,000 ([Outsource Accelerator](https://news.outsourceaccelerator.com/indian-it-giants-fresh-grads-fy25/)). For FY26 it said it "will hire fewer freshers"; nearly 1,000 candidates were still awaiting joining letters ([Business Today](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21)).
- **Deferred onboarding:** a Wipro letter of intent issued in May 2025 had its joining "deferred by seven months", and more than 200 Wipro recruits flagged deferrals. NITES (an IT employees' union) says hiring numbers are announced "to assure investors" but do not all materialise — [Business Today](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21).
- **Workforce ageing:**
  - TCS employees under 30 were about 48% of 6.08 lakh in FY25, the lowest since FY22.
  - Infosys employees aged 30 or under fell from 53% (FY25) to 50.7% (FY26) (Mint analysis via [Outlook Business](https://www.outlookbusiness.com/corporate/india-incs-fresher-hiring-sees-steep-drop-amid-ai-adoption)).
- **TCS layoffs:**
  - In July 2025 TCS said it would release about 12,000 employees (about 2% of its workforce; Reuters: about 12,200), mainly mid- and senior-level, over FY26 — [Yahoo Finance/Reuters](https://finance.yahoo.com/news/tcs-cut-more-12-000-091131053.html); [People Matters](https://www.peoplematters.in/news/talent-management/tcs-announces-12000-layoffs-by-fy26-in-strategic-workforce-realignment-42242).
  - The CEO said the move was not about AI or cost-cutting ([Business Today](https://www.businesstoday.in/technology/news/story/tcs-layoffs-whos-at-risk-as-12000-roles-face-the-axe-globally-486534-2025-07-28)).
  - Severance reportedly ranges from 6 months to 2 years of salary. This comes from anonymous-source reporting ([Business Today](https://www.businesstoday.in/latest/corporate/story/tcs-layoffs-employees-may-get-6-months-to-2-years-severance-package-says-report-496561-2025-10-02)).
  - **Later developments:**
    - FY26 headcount fell 23,460 ([Outlook Business](https://www.outlookbusiness.com/corporate/india-incs-fresher-hiring-sees-steep-drop-amid-ai-adoption)).
    - Net hiring resumed: Q2 FY27 was "the third consecutive quarter of net headcount growth" after the FY26 "global restructuring" ([Business Today](https://www.businesstoday.in/markets/stocks/story/tcs-adds-4258-employees-in-q2-marks-third-quarter-of-headcount-addition-560460-2026-10-08)).

### Inferences
- The fresher pipeline of the five largest Indian firms (TCS, Infosys, Wipro, HCLTech, TechM) was roughly 80k–90k a year in FY25–FY26. The FY27 run-rate looks similar or slightly lower: TCS has issued 25k offers versus about 40k joiners before, and Wipro has no target. Infosys and HCLTech are holding steady.
- FY24 is the trough year. Infosys onboarded 11,900 freshers, down from more than 50k in FY23, and the three largest firms shed about 64k net.
- **TCS's FY26 decline was more than the announced layoff.** Headcount fell by 23,460, which is about 11k more than the 12,000 announced. That gap is consistent with attrition not being backfilled, though this is not proven.
- Utilisation excluding trainees is about 83–86% at Infosys and Wipro. Both firms are running near full deployment, so new demand would need hiring. Management, however, describes demand as "volatile".

### Gaps
- **Fresher totals not disclosed:** TCS for FY2010–FY2019 and FY2022–FY2024; Infosys exact FY22 and FY25 numbers; Wipro and HCLTech before FY25.
- **Accenture India headcount:** not disclosed in filings, and no source was accessed.
- **Cognizant India split:** not accessed.
- **HCLTech before FY25:** headcount for FY2010–FY2024 not retrieved.
- **TCS series:** FY2010, FY2013–FY2016 and FY2019 not verified.
- **Company fact sheets:** not opened directly. The figures rely on StockAnalysis (Grade C) and the business press (Grade B).
- **2022–24 deferrals:** I found no primary source for the size of the onboarding deferrals of 1–2 years (offers made in 2022, joined in 2023–24). Only the 2025–26 Wipro and TechM examples above are sourced.

## 3. Fresher starting salaries and pay-ratio debates

### Takeaway
- Mass-recruiter fresher pay has stayed at roughly ₹3–3.6 LPA in nominal terms from 2007–08 to 2026, which means it has fallen sharply in real terms.
- Premium tracks and AI roles (₹6–12 LPA and above) are the only clearly rising entry segment.
- The salary evidence is mostly B/C grade, and some of it rests on anecdote.

### Cited Findings
- **TCS:**
  - About ₹3.16 LPA in 2007 (from a Reddit post) and about ₹3.36 LPA in 2026 (attributed to Careers360) — [Business Today, Feb 2026](https://www.businesstoday.in/latest/trends/story/rs-316-lpa-in-2007-rs-336-lpa-in-2026-indias-it-fresher-pay-freezes-even-as-revenues-double-515211-2026-02-09).
  - The same article says BTech costs have nearly quadrupled since 2010, to ₹10–25 lakh.
- **2008 vs 2026 (via India Today):** TCS paid about ₹3.1 lakh and Infosys about ₹2.8 lakh in 2008. Both pay ₹3–3.1 lakh in 2026 — [People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362).
- **AI and niche roles:** entry-level AI/ML roles pay ₹6–12 lakh, and niche GenAI roles pay more than ₹22 lakh. Entry-level AI, cloud and cybersecurity roles pay 30–60% more than commodity roles (TeamLease Digital's Neeti Sharma, in the same People Matters article).
- **Careers360 (search snippet; page returned 410; Grade C):**
  - Infosys paid ₹3.25 LPA in 2010 (not confirmed: the page is gone) and ₹3.6 LPA in 2022. Infosys itself gave ₹3.25 lakh in October 2015.
  - The 2007 TCS salary, adjusted for inflation, would be about ₹7.89 lakh in 2025, against an actual ₹3.37 lakh (about a 60% shortfall) — [Careers360](https://engineering.careers360.com/articles/btech-graduates-in-wipro-infosys-tcs-earning-less-plumbers-electricians-brutal-reality).
- **Range across firms:** Infosys, Wipro and Accenture entry packages "largely remain in the Rs 3–4 LPA range" ([Business Today](https://www.businesstoday.in/latest/trends/story/rs-316-lpa-in-2007-rs-336-lpa-in-2026-indias-it-fresher-pay-freezes-even-as-revenues-double-515211-2026-02-09)). "Rs 3.5–4 LPA for over a decade" ([AIM](https://analyticsindiamag.com/ai-origins-evolution/why-indian-graduates-do-not-want-to-join-it-companies/), search snippet).
- **Implied employer cost:** hiring 10,000 freshers costs about ₹400 crore in salaries, which implies about ₹4 lakh per fresher — [Business Today](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21).
- **Executive vs fresher pay:** former Infosys CFO Mohandas Pai says executive pay "soared" while fresher pay barely kept pace with inflation (search summary; [The Bridge Chronicle](https://www.thebridgechronicle.com/tech/big-tech-small-cheques-india-it-freshers-ceo-salaries-2025)).

### Inferences
- The flat nominal fresher wage over about 18 years, with the supply of engineering graduates said to have grown 7–8 times (Business Today, unattributed), fits a buyer's market for generic CS and engineering graduates. The pay premium has moved to skills-based tracks and to GCCs.

### Gaps
- **Premium tracks:** no verified figures were retrieved for TCS Digital or Prime, Infosys Specialist Programmer or DSE, or Wipro Elite or Turbo. From background knowledge these are roughly ₹7–11.5 LPA, but that is **unverified and not entered in the CSV**.
- **CEO-to-fresher pay ratio:** no figure was found. The ratios in annual reports, such as the ratio to median employee pay, were not accessed.
- **No year-by-year salary series:** I found no systematic series, such as a NASSCOM or AON survey, of the fresher CTC offered by mass recruiters each year.

## 4. Aggregate fresher-hiring estimates and the claim of about 600k (FY22) falling to about 120k (FY25)

### Takeaway
- The "600k to 120k" claim traces to **Xpheno** (Kamal Karanth's staffing intelligence firm), as reported by Business Today on 21 March 2026. It refers to fresher hiring across "India's IT sector", and no methodology is published.
- The claim is directionally consistent with company data (Infosys more than 50k to 11.9k; TCS about 103k net in FY22 to about 40k freshers a year). However, its levels cannot be reconciled with other estimates, and its scope is undefined.

### Cited Findings
- **The original claim:** "from a peak of 600,000 in FY22 to about 120,000 in FY25, according to Xpheno", an 80% fall. FY26 is "expected to remain only marginally higher". Karanth attributes the fall to revenue, cost and margin pressure since H2 2022. No methodology is given — [Business Today, 21 March 2026](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21). The same numbers are repeated by [Analytics Insight](https://www.analyticsinsight.net/jobs/tech-hiring-rebound-in-india-why-freshers-still-face-a-tough-market).
- **Earlier Xpheno estimates:**
  - Mid-2024: a campus intake outlook of about 100k–120k for FY25 ([Business Standard](https://www.business-standard.com/companies/news/hiring-for-fy25-to-go-into-off-campus-season-124073101374_1.html), snippet).
  - FY26: about 120k absorbed, "same as prior year" ([Deccan Herald](https://www.deccanherald.com/india/karnataka/bengaluru/fresher-hiring-to-remain-muted-in-2025-26-data-3832181), snippet).
- **TeamLease Digital:** 1.6 lakh freshers expected to find engineering jobs, down from 2.3 lakh in FY23 — [AIM, May 2025](https://analyticsindiamag.com/ai-features/the-silent-collapse-of-entry-level-it-jobs-in-india).
- **Company FY25 plans:** the top five firms planned about 90,000 (headline). The listed components sum to about 81k–88k — [Outsource Accelerator](https://news.outsourceaccelerator.com/indian-it-giants-fresh-grads-fy25/). Another headline cited 140,000 sector freshers for FY25 (search result, unverified).
- **NASSCOM net hiring:** FY22 net hiring across all roles was 450k ([Business Standard](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html)). A Business Today podcast summary cites NASSCOM FY22 "net IT hiring" of about 230,000, which conflicts with this (search summary).
- **Xpheno job-openings index:**
  - Active tech openings were 93,000 in June 2026, a 28-month low: −17% YoY and −14% MoM, down from 119,000 in March 2026.
  - Entry-level openings fell 44% YoY, to about 10,000 from 13,000 the month before.
  - Careernet says direct campus hiring is 30–35% below historical levels.
  - Indeed reports tech postings up 8.2% YoY.
  - Sources: [Business Today, June 2026](https://www.businesstoday.in/technology/story/it-hiring-falls-to-28-month-low-but-demand-for-ai-talent-remains-strong-535469-2026-06-08); [Outlook Business](https://www.outlookbusiness.com/corporate/india-incs-fresher-hiring-sees-steep-drop-amid-ai-adoption).
- **Naukri JobSpeak:** for March 2026, it reports 9% white-collar hiring growth and says "FY26 closes at 8%, the strongest job growth in three years" (headline only; [Naukri blog](https://www.naukri.com/blog/naukri-jobspeak-march-26-records-a-9-rise-in-white-collar-hiring-as-fy26-closes-at-8-the-strongest-job-growth-in-three-years/amp)). The IT-sector sub-index values were not retrieved.

### Inferences
**Reconciliation:**
1. **Different measures:** Xpheno counts gross fresher intake, NASSCOM counts net additions, and TeamLease counts engineering jobs for freshers. Gross intake can exceed net additions when attrition is high, as it was in FY22. So a gross intake of about 600k alongside a net addition of 450k is internally plausible.
2. **FY25 bottom-up:** TCS (42k), Infosys (about 15–20k), Wipro (about 10k), HCLTech (more than 10k) and TechM (about 6k) total about 83k–88k for **five firms alone**. A sector total of 120k would leave only about 30k–40k for every mid-tier firm, GCC, product company and startup combined. That looks low, given the GCC fresher projections (about 1 lakh entry-level jobs by 2026, FirstMeridian).
   - Either Xpheno's "IT sector" means IT services firms only, or the 120k figure is conservative.
   - TeamLease's 1.6 lakh for engineering roles is the more plausible all-employer figure.
3. **The FY22 level of about 600k is not corroborated by company disclosures** accessed here. The FY22 peak of TCS plus Infosys plus Wipro plus HCLTech was probably about 200k–250k, which is an inference only, because FY22 company fresher numbers were not retrieved.
- **Best defensible statement:** fresher intake by Indian IT services fell by roughly 60–80% from FY22 to FY24–FY25, and has been flat at that lower level through FY26 and H1 FY27. Exact sector levels are uncertain to within about ±50%.

### Gaps
- Xpheno's methodology, firm coverage and data source were not published or found.
- CIEL HR and Quess fresher estimates were not retrieved, because search quota ran out.
- Naukri JobSpeak's IT sub-index time series was not retrieved.
- TCS, Infosys and Wipro FY22 fresher numbers were not retrieved. Without them the 600k baseline cannot be tested bottom-up.

## 5. Global Capability Centres (GCCs): count, employees, functions, cities, salaries, and the substitution question

### Takeaway
- GCCs are the fastest-growing segment of Indian tech employment:
  - About 1,300 or more GCCs around FY2019, rising to 1,700 or more GCCs with 1.9M staff in FY2024, and 2,117 GCCs and 3,728 units with 2.36M staff in FY2026.
  - Revenue was about US$98.4B in FY26, meeting the 2030 target about four years early.
- GCC headcount is **already inside the NASSCOM total** (restated in SR 2025). GCCs and NASSCOM therefore must not be added together.

### Cited Findings
- **FY2024:** over 1,700 GCCs and over 2,975 centres, about US$64.6B in revenue and over 1.9M employees — NASSCOM-Zinnov (search snippet; [NASSCOM GCC 5-year journey](https://nasscom.in/knowledge-center/publications/india-gcc-landscape-report-5-year-journey)).
- **FY2019 to FY2024:** more than 400 centres were added, and the GCC talent pool grew by 24% (per [BusinessWorld](https://businessworld.in/article/india%E2%80%99s-gcc-market-revenues-to-touch-99-105-bn-by-2030-532640), snippet). India had "1300+" GCCs, year not explicit (NASSCOM page snippet).
- **FY2026 (Zinnov-Nasscom India GCC Landscape FY26):**
  - 2,117 GCCs employing 2.36M, with about US$98.4B in revenue.
  - More than 500 new GCCs and more than 1,000 new units in the past five years.
  - India holds about 28% of the global GCC AI talent pool, second only to the US.
  - Source: [Business Today, May 2026](https://www.businesstoday.in/technology/news/story/the-big-boom-how-indias-gcc-story-hits-2030-target-4-years-early-530265-2026-05-07). The figure of 3,728 units comes from [Flexiple](https://flexiple.com/gcc/statistics).
  - A July 2026 Nasscom-Zinnov release says GCCs are "increasingly leading the AI mandate" ([PR Newswire](https://www.prnewswire.com/in/news-releases/india-s-gccs-are-increasingly-leading-the-ai-mandate-for-global-enterprises-driving-global-value-creation-nasscom--zinnov-report-302817463.html); not opened).
- **Mid-market GCCs (2025):** more than 480 centres and 680 units, employing over 210,000 (27% of GCCs) — [Zinnov-nasscom Mid-Market Report 2025](https://zinnov.com/centers-of-excellence/zinnov-nasscom-mid-market-global-capability-centers-gccs-2025-report/) (snippet).
- **Projections:**
  - US$99B–105B in revenue by 2030 (Nasscom-Zinnov 2024; [BusinessWorld](https://businessworld.in/article/india%E2%80%99s-gcc-market-revenues-to-touch-99-105-bn-by-2030-532640)).
  - "Plan 3.5 million by 2030" ([NewsBytes headline](https://www.newsbytesapp.com/news/business/nasscom-zinnov-gccs-in-india-employ-236-million-plan-35-million-by-2030/tldr)).
  - FirstMeridian: a 3M workforce and about 4 lakh fresher jobs by 2030. About 1 lakh of 1.5 lakh jobs to 2026 are entry-level, and 40% of the workforce is women — [Careers360/PTI, April 2025](https://news.careers360.com/indias-gcc-workforce-expected-create-4-lakh-jobs-for-freshers-2030-firstmeridian/amp).
- **Demand share:** GCCs make up 18% of active tech openings, up 31% YoY, while IT services openings are down — [Business Today, June 2026](https://www.businesstoday.in/technology/story/it-hiring-falls-to-28-month-low-but-demand-for-ai-talent-remains-strong-535469-2026-06-08).
- **Cities and real estate (via [Flexiple](https://flexiple.com/gcc/statistics), Grade C, citing the originals):**
  - Bengaluru: more than 900 units and 34–39% of the GCC market (JLL, February 2026).
  - Karnataka: more than 600k GCC employees, about 35% of the national total (Government of Karnataka).
  - Hyderabad: about 20% of GCCs (Telangana Socio-Economic Outlook 2026).
  - Pune: 15–20% (JLL).
  - GCCs took nearly 40% of India's office leasing in 2025, up from under 30% in 2022 (Colliers).
- **Salaries (Flexiple platform data, August 2026; not a survey):** median software-engineer pay is ₹15.7 LPA in Bengaluru, ₹14.1 in Delhi, ₹10.4 in Hyderabad, ₹9.7 in Mumbai, ₹9.5 in Pune and ₹7.6 in Chennai — [Flexiple](https://flexiple.com/gcc/statistics).
- **Counting conventions differ.** Some reports count parent companies (2,117) and others count individual centres (3,728). Quess uses its own database of more than 2,400 GCCs ([Capsight summary](https://cms.capsight.si/india-gcc-report/)).

### Inferences
- **Double counting:**
  - NASSCOM's FY25–FY26 base of 5.8M–5.95M was restated to include GCCs, so GCCs account for about 40% of NASSCOM's FY26 total (2.36M of 5.95M).
  - GCC headcount rose by about 460k from FY24 to FY26, while the total net additions for the whole industry in FY25–FY26 were about 268k. Put together, these imply that **non-GCC (IT services and BPM) employment was flat or shrinking** over FY25–FY26.
  - This is an inference from mixing two report vintages, so it is indicative only.
- **Substitution or new employment:**
  - GCC growth partly replaces work that was outsourced to Indian IT services. Captives in-source engineering, AI and product work.
  - Part of it is new: mid-market firms are setting up centres for the first time.
  - The evidence above (GCC openings +31% YoY against IT services openings −16% MoM; GCCs leading AI mandates) fits **partial substitution**. No source quantifies the split.
- **For CS graduates,** GCCs offer higher pay (roughly ₹8–16 LPA medians, all experience levels) but recruit fewer freshers. The claimed figure is about 1 lakh entry-level jobs over about two years, against IT services' historic 200k or more a year.

### Gaps
- No verified GCC counts or employee numbers for 2010–2018 (for example, the commonly cited figure of about 750 GCCs in 2010 is untraced).
- No source-grade figure for the fresher share of GCC hiring. The FirstMeridian figure is a projection from a staffing firm.
- No GCC city-share data for Chennai, NCR or Mumbai.
- EY GCC reports and the original NASSCOM-Zinnov PDFs were not accessed.

## 6. Startups: employment, unicorns, layoffs (2022–24) and the 2025–26 recovery and IPO wave

### Takeaway
- **Recognition and jobs:**
  - DPIIT recognition and the jobs startups report to it accelerated sharply: 55,200 startups recognised in FY26 (+51.6%), reporting 4.99 lakh direct jobs.
  - The cumulative totals were about 2.23 lakh startups and 23.36 lakh jobs by March 2026.
  - These job counts are **self-reported at recognition, not tech payroll data**.
- **Layoffs:** funded tech startups cut about 18k jobs in 2022, about 17k in 2023 and about 9k in 2024 (Inc42).

### Cited Findings
- **DPIIT totals:**
  - December 2025: 2,07,135 recognised startups and 21.9 lakh direct jobs — [Tribune](https://www.tribuneindia.com/news/business/startup-india-recognises-2-07-lakh-ventures-21-9-lakh-jobs-created/).
  - 31 March 2026: more than 2.23 lakh startups and more than 23.36 lakh direct jobs. FY26 recognitions were 55,200+, up from 36,400+ in FY25. Direct jobs at newly recognised startups were 4,99,400+, up from 3,66,870+ — [PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2253019) (snippet; 403 on fetch); [Inc42](https://inc42.com/?p=555314).
  - KNN (27 October 2026) gives 2,50,046 startups and 25.42 lakh jobs. This is unconfirmed — [KNN](https://knnindia.co.in/news/newsdetails/sectors/start-up/dpiit-reports-25-lakh-startups-generating-2542-lakh-jobs-47957-compliance-cuts).
- **Layoffs (Inc42):**
  - 2022: 17,989 at 52 startups as of 8 December 2022 (more than 18k for the year) — [Inc42](https://inc42.com/features/indian-startups-restructure-cut-18k-jobs-in-2022-will-2023-bring-stability).
  - 2023: more than 17k. 2024: more than 9k, with Paytm, Ola Electric, BYJU'S and Swiggy making up over 70% — [Inc42](https://inc42.com/features/indian-startups-sacked-more-than-9000-employees-in-2024).
  - Cumulative tracker: 37,264 across 130 startups. This does not reconcile with the annual sum of about 44k. Experts estimate 5,000 or more unreported cuts — [Inc42 tracker](https://inc42.com/features/indian-startup-layoffs-tracker/).
- **Funding:** January–November 2024 funding was over US$10B, against US$8.67B in the same period of 2023 — [Inc42](https://inc42.com/features/indian-startups-sacked-more-than-9000-employees-in-2024).
- **Recovery signals:** a July 2025 report says "Indian startups to add 80,000 jobs in FY26 as hiring rebounds post funding winter" (headline only) — [All Things Talent](https://allthingstalent.org/indian-startups-to-add-80000-jobs-in-fy26-as-hiring-rebounds-post-funding-winter/2025/07/10/).

### Inferences
- **DPIIT's "jobs created" is not a net-employment measure.** It is a self-declared count at recognition, covers all sectors and does not subtract closures. It should not be read as tech or CS-graduate employment.
- Layoffs of about 44k over three years are small against the IT-BPM workforce of about 5.8M, though they were concentrated in tech, product and edtech roles that hire CS graduates.

### Gaps
- **Unicorns:** no unicorn counts by year (Tracxn or Hurun) were retrieved.
- **IPOs:** no details were retrieved on the 2025–26 IPO wave (Swiggy, Zepto, Groww, Lenskart, PhysicsWallah). Search quota was exhausted before these searches.
- **Startup tech employment:** no independent payroll-based measure, such as EPFO-linked data, was found.

## 7. Revenue per employee and the "non-linear" growth push (FY23–FY26)

### Takeaway
- Revenue and headcount have clearly decoupled since FY23.
- **NASSCOM revenue rose about 39%,** from US$227B to US$315B (FY22 to FY26e). Over the same period headcount rose about 19%, and part of that rise is the GCC restatement.
- **At company level:** TCS headcount fell about 5% from FY23 to FY26, while Infosys's Q4 FY26 revenue rose 13.4% YoY on headcount growth of about 1.6%.
- **AI revenue** is now reported at more than 10% of revenue at TCS and Infosys. Management attributes the hiring caution partly to AI efficiencies, but not uniformly. The TCS CEO said the layoffs were "not about AI".

### Cited Findings
- **Derived revenue per employee (industry):** about US$36k (FY12: 100/2.78), about US$45k (FY22: 227/5.0), about US$47k (FY24: 253.9/5.43) and about US$53k (FY26: 315/5.95). These are my own calculations from the NASSCOM figures in section 1.
- **NASSCOM FY26:** revenue +6.1% against headcount +2.3%. AI revenue was US$10B–12B. More than 2M professionals were upskilled in AI, including 200k–300k in advanced AI skills — [YourStory](https://yourstory.com/enterprise-story/2026/02/india-tech-industry-revenue-to-touch-315-billion-in-fy26-nasscom) (search summary).
- **TCS Q2 FY27:**
  - Revenue ₹73,188 crore (+11.2% YoY).
  - Annualised AI revenue US$3.1B, more than 10% of revenue.
  - Learning hours up 17% QoQ to 17.1M.
  - Source: [Business Today](https://www.businesstoday.in/markets/stocks/story/tcs-adds-4258-employees-in-q2-marks-third-quarter-of-headcount-addition-560460-2026-10-08).
- **Infosys:**
  - AI was 10.5% of Q2 FY27 revenue, up from 8.2% the quarter before.
  - FY27 guidance was cut to 1–2% constant-currency growth.
  - Management said a fresher needs 6–8 months of training before deployment.
  - Source: [DQIndia](https://www.dqindia.com/news/infosys-q2-fy27-results-ai-revenue-surges-as-growth-outlook-weakens-12742451) (search summary).
  - Q4 FY26 revenue was ₹46,402 crore (+13.38% YoY) — [Business Today](https://www.businesstoday.in/technology/story/infosys-headcount-falls-by-over-8400-in-q4-workforce-at-328594-527161-2026-04-23).
- **Wipro:** ties its FY27 hiring pause to "rising AI-led efficiencies" ([Business Today](https://www.businesstoday.in/technology/story/wipro-hits-pause-on-campus-hiring-as-ai-shift-forces-526096-2026-04-17)).
- **HCLTech:** reports "perhaps over 60% productivity increase in certain areas". TeamLease Digital says 25–30% of development will happen through AI — [AIM](https://analyticsindiamag.com/ai-features/the-silent-collapse-of-entry-level-it-jobs-in-india).
- **Xpheno's Karanth** attributes the fresher decline mainly to revenue, cost and margin pressure since H2 2022, not to AI — [Business Today](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21).
- **Counter-view from analysts:** AI is "repricing" core services. This is "AI deflation" — [Wright Research](https://www.wrightresearch.in/blog/what-happens-to-indian-it-when-ai-reprices-its-core-business/) (not opened).

### Inferences
- **Timing:** the decoupling began in FY23–FY24, before generative AI was deployed at scale in delivery. Demand slowdown and margin defence (utilisation rising from the post-COVID bench) explain the first phase.
- **AI is a credible second-phase driver from FY26 onward.** In this phase, firms hold fresher intake flat even as revenue grows, and treat hiring as "on demand".
- The evidence does not separate the two effects.

### Gaps
- No company revenue-per-employee series from primary filings was compiled (revenue in US$ by year was not retrieved).
- No management quantification was found of how many headcount AI has displaced.

## 8. Geographic concentration: Bengaluru, Hyderabad, Pune, Chennai, NCR, Mumbai and tier-2 cities

### Takeaway
- For GCCs, Bengaluru (about 34–39%), Hyderabad (about 20%) and Pune (15–20%) dominate. No sourced city split was found for IT services employment overall, or for tier-2 expansion.

### Cited Findings
- **GCC city shares:**
  - Bengaluru: more than 900 GCC units and 34–39% of the market.
  - Karnataka: more than 600k GCC employees (about 35% of the GCC workforce).
  - Hyderabad: about 20% of GCCs and 20–23% of GCC office demand (2022–25).
  - Pune: 15–20%.
  - Flexiple states that no verifiable city counts exist for Chennai, Mumbai or NCR, and that EY India is the only source discussing tier-2 GCCs.
  - Source: [Flexiple](https://flexiple.com/gcc/statistics) (citing JLL, Government of Karnataka and Telangana).
- **Pay gradient:** median software-engineer pay is ₹15.7L in Bengaluru, against ₹7.6L in Chennai — [Flexiple](https://flexiple.com/gcc/statistics).
- **Kolkata:** IT exports were ₹25,918 crore in 2021–22 — [Wikipedia](https://en.wikipedia.org/wiki/Information_technology_in_India).

### Inferences
- Better-paid entry opportunities for CS graduates (GCCs, AI roles) are more concentrated in Bengaluru, Hyderabad and Pune than mass IT-services hiring is.

### Gaps
- No STPI or NASSCOM city-level employment series was found for IT services.
- No sourced data on tier-2 city expansion (Coimbatore, Indore, Jaipur, Kochi and others) was retrieved, because search quota was exhausted.
