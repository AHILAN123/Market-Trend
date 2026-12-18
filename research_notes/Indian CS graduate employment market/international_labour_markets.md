# International technology labour markets and India's comparative position (2010 to 18 Dec 2026)

Companion dataset: `data/international_comparisons.csv` (891 rows; 13 columns: series_id … notes). Every number below is in the CSV unless marked "text only". Source grades: A = official or primary; B = transparent institutional or peer-reviewed; C = credible press or industry; D = blog or anecdote. Status labels: observed, estimated or projected. Access date for all items is 2026-12-18.

**Access notes:**
- The World Bank API (PA.NUS.PPP) returned a WAF block or HTTP 502 on the access date. PPP conversion therefore uses the IMF WEO DataMapper "implied PPP conversion rate" (PPPEX), which is conceptually the same as PA.NUS.PPP and anchored to ICP 2021.
- bls.gov blocks scripted download. BLS figures were read page by page, so the OEWS series has gaps (2015 and 2024 pages were not retrievable).
- NY Fed data were downloaded directly from the interactive's CSV files.
- Indeed data come from the hiring-lab GitHub repo.
- Eurostat data come from its JSON API.
- WebSearch worked, though many 2026 items rest on press or law-firm reporting (C).

---

## Q1. United States: software employment, wages, recent-grad outcomes, postings, H-1B and OPT

### Takeaway
US software employment is still larger and better paid than before 2020, but entry is much harder:
- Software development postings hit a trough of about 61% of the pre-pandemic level in May 2025 and were about 82% by early December 2026.
- CS and computer engineering graduates have above-average unemployment (7.0% and 7.8%, against 4.2% for all majors).
- H-1B demand has fallen sharply since FY2024.
- The $100k H-1B fee was extended to September 2027 but is blocked by court order.
- A proposed OPT fee rule (October 2026) is a new threat to the student-to-work pipeline that Indians dominate.

### Cited Findings
**BLS OEWS employment and wages (A).** Classification note: before 2019, software developers were SOC 2010 codes 15-1132 (applications) and 15-1133 (systems). May 2019 used a hybrid code, 15-1256 (developers plus QA/testers). From May 2021 the code is 15-1252 (developers only), with 15-1253 (QA/testers) separate. Levels across these breaks are not strictly comparable.
- May 2019, 15-1256 (developers + QA): employment 1,406,870; annual mean wage $111,620; median hourly $51.69 (about $107.5k a year). — [BLS OEWS May 2019](https://www.bls.gov/oes/2019/may/oes_nat.htm)
- May 2021, 15-1252: employment 1,364,180; median $120,730; mean $120,990; 10th percentile $64,470; 25th percentile $90,870. — [BLS OEWS May 2021 15-1252](https://www.bls.gov/oes/2021/may/oes151252.htm)
- May 2023, 15-1252: employment 1,656,880; median hourly $63.59 (about $132.3k a year); mean $138,110. QA/testers (15-1253): 203,040 employed, mean $108,460. Computer programmers (15-1251): 120,370 employed, mean $107,750. All computer and mathematical occupations (15-0000): 5,177,400. — [BLS OEWS May 2023](https://www.bls.gov/oes/2023/may/oes_nat.htm)
- May 2025: software developers' median pay was $135,980 and QA/testers' was $104,300.
- BLS Employment Projections put software developer jobs at 1,717,800 in 2025. This is a different basis from OEWS and includes the self-employed.
- Projected growth for 2025–35 is +10% (+174,700) for developers and +6% for QA. Combined openings are about 106,100 a year. — [BLS OOH, Software Developers](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm)

**NY Fed, Labor Market for Recent College Graduates (A).** The table released in February 2026 uses ACS data for 2024 and covers ages 22–27. Rates:

| Major | Unemployment | Underemployment | Early-career median wage | Mid-career median wage |
|---|---|---|---|---|
| Computer Engineering | 7.78% | 15.8% | $90,000 | $131,000 |
| Computer Science | 6.99% | 19.1% | $87,000 | $120,000 |
| Information Systems & Management | 5.98% | 25.6% | $67,000 | $100,000 |
| All majors | 4.21% | 39.35% | $58,000 | $87,000 |

— [NY Fed](https://www.newyorkfed.org/research/college-labor-market)

- Computer engineering was second-worst of 73 majors and computer science fifth-worst, per press coverage. — [VnExpress](https://e.vnexpress.net/news/tech/tech-news/us-s-computer-engineering-grads-post-second-highest-unemployment-rate-5048192.html) (C)
- The NY Fed says major-level data "are updated annually at the beginning of each calendar year". 2024 is therefore the latest major table available in December 2026.
- Aggregate recent-graduate unemployment (3-month moving average, seasonally adjusted) was 5.23% in September 2026, against 3.97% for all workers and 2.77% for all college graduates. Recent-graduate underemployment was 42.5%. This is the 2026:Q3 release of 2 November 2026; October 2025 values are estimated because of missing data. — [NY Fed](https://www.newyorkfed.org/research/college-labor-market)
- An earlier vintage based on 2023 data gave computer engineering 7.5% and computer science 6.1%, per press reports. — [search summary, C]

**Indeed software development postings index (B; 1 February 2020 = 100; total postings, monthly mean of daily seasonally adjusted values).**
- US: the index peaked at 233.8 in February 2022 and bottomed at 61.1 in May 2025. It was 67.4 in December 2024, 66.9 in December 2025 and about 82 in early December 2026. So it recovered roughly 20 points in 2026 but is still about 18% below the pre-pandemic level.
- The same series in other countries in early December 2026:
  - UK: 61.5 (peak 181.6 in April 2022).
  - Germany: 46.5, a new low (peak 168.8).
  - France: 50.8, a new low.
  - Canada: 75.5.
  - Australia: 97.4.
- The tracker does not cover India. — [Indeed Hiring Lab job_postings_tracker](https://github.com/hiring-lab/job_postings_tracker)

**H-1B cap registrations (A).**

| FY | Eligible registrations | Eligible, beneficiaries with multiple registrations | Selected | Selection rate (researcher calculation) |
|---|---|---|---|---|
| 2021 | 269,424 | 28,125 | 124,415 | about 46% |
| 2022 | 301,447 | 90,143 | 131,924 | |
| 2023 | 474,421 | 165,180 | 127,600 | |
| 2024 | 758,994 | 408,891 | 188,400 | about 25% |
| 2025 | 470,342 | 47,314 | 135,137 | |
| 2026 | 343,981 | 7,828 | 120,141 | about 35% |

- Eligible unique beneficiaries were about 442,000 in FY2025 and about 339,000 in FY2026.
- FY2027 was the first lottery under the weighted (wage-level) selection rule, and the registration fee is $215. USCIS had not published FY2027 counts on its data page as of the access date. — [USCIS H-1B Electronic Registration Process](https://www.uscis.gov/working-in-the-united-states/temporary-workers/h-1b-specialty-occupations/h-1b-electronic-registration-process); [USCIS FY2027 selection bulletin](https://content.govdelivery.com/accounts/USDHSCIS/bulletins/410e914)
- India's share: in FY2023, 72% of approved H-1B petitions were for India-born workers and 12% for China-born. — [CRS IF12912](https://www.congress.gov/crs_external_products/IF/PDF/IF12912/IF12912.2.pdf), citing the USCIS FY2023 Characteristics report (A). I could not retrieve the FY2024 or FY2025 Characteristics reports.
- About two-thirds of H-1B workers are in computer-related occupations. — [CRS](https://www.everycrsreport.com/reports/IF12912.html)

**The $100,000 H-1B fee (C/B; legal status in 2026).**
- Proclamation 10973 (19 September 2025) imposed a $100k payment on new consular-notification H-1B petitions filed after 21 September 2025.
- A D.C. district court upheld the fee in December 2025, in the Chamber of Commerce case, which is now on appeal at the D.C. Circuit.
- On 8 June 2026 the District of Massachusetts vacated the fee policy in its entirety, holding it to be an unauthorized tax.
- On 24 July 2026 the First Circuit denied the government's request for a stay. The merits appeal is pending. — [SHRM](https://www.shrm.org/topics-tools/news/talent-acquisition/federal-court-strikes-down-trump-h1b-fee); [Barnes & Thornburg](https://btlaw.com/en/insights/alerts/2026/first-circuit-denies-governments-request-to-stay-decision-striking-down-100000-h1b-fee); [Jurist](https://www.jurist.org/news/2026/07/us-appeals-court-continues-ban-on-100k-fee-for-h-1b-visas/)
- A proclamation signed 18 September 2026 extended the fee through 21 September 2027, and an executive order directed closer review of H-1B filings.
- Fragomen and Columbia ISSO (1 October 2026) say the fee remains blocked by two court orders and should not be enforced. — [Fragomen](https://www.fragomen.com/insights/united-states-president-trump-extends-dollar100000-h-1b-fee-but-policy-currently-vacated-by-court-order.html); [Columbia ISSO](https://isso.columbia.edu/news/white-house-issues-new-h-1b-proclamation-and-executive-order); [SHRM](https://www.shrm.org/topics-tools/news/100k-h-1b-fee-extended-through-2027)

**OPT.**
- OPT participants of all origins numbered 335,785 in 2025/26 (+14%). — [ICEF Monitor on Open Doors 2026](https://monitor.icef.com/2026/11/new-international-enrolments-in-us-fell-18-in-2025-26-new-data-says-trend-is-continuing) (C)
- Indian OPT participants: 69,062 (2022/23), 97,556 (2023/24) and 143,740 (2024/25, +47.3%). — [Open Doors India Fact Sheet 2025](https://opendoorsdata.org/wp-content/uploads/2026/01/OD_India_Fact-Sheet-2025.pdf) (A)
- DHS published a proposed rule, "Optional Practical Training Fees" (Federal Register 2026-20660, 8 October 2026). — [Federal Register](https://www.federalregister.gov/documents/2026/10/08/2026-20660/optional-practical-training-fees)
- One university summary describes a $70,000 fee per OPT recommendation under that rule. — [Univ. of Wyoming ISS](https://www.uwyo.edu/iss/immigration-topics/optional-practical-training.html) (B; single source, so the amount is unverified)
- The IIE Fall 2026 snapshot shows OPT participation down 6%. — [ICEF](https://monitor.icef.com/2026/11/new-international-enrolments-in-us-fell-18-in-2025-26-new-data-says-trend-is-continuing)

### Inferences
- For Indian CS graduates the US entry funnel has narrowed at three points at once:
  1. Postings are still below 2020 levels.
  2. US-trained CS graduates themselves face about 7% unemployment.
  3. Visa friction is rising, through H-1B weighted selection, the fee (blocked but extended), and the proposed OPT fee.
- The fall in FY2024–FY2026 registrations mostly reflects the end of multiple registrations per beneficiary. Unique beneficiaries fell only from about 442k to about 339k.
- The 2026 recovery in postings (61 → 82) is real but partial, and outside the US it is weaker: Germany and France were at new lows in December 2026. This reduces Europe's absorptive capacity for Indian developers in the near term.

### Gaps
- OEWS employment and median for May 2024 and May 2025, and the 15-1132 history for 2010–2018, could not be retrieved (bls.gov blocks scripts, and the pages redirected). The OEWS May 2025 employment figure in particular is missing. The OOH 1.72m figure is on the Employment Projections basis.
- FY2027 H-1B registration counts are not published on the USCIS page. FY2024–25 India share of approvals is not retrieved. Indian OPT counts for 2025/26 are not retrieved.
- The final text and amount of the October 2026 OPT fee NPRM are unverified.

---

## Q2. Indian students abroad: totals by destination, 2015–2026

### Takeaway
India became the largest source of international students in the US in 2023/24 (331,602, ahead of China's 277,398) and reached 363,019 in 2024/25. Growth was driven by OPT. In 2025/26 the total fell about 6.5%, with graduate enrolment down 34%. Canada (caps), Australia (planning levels) and the UK (Graduate Route cut to 18 months from 2027) have all tightened at the same time.

### Cited Findings
**US, Open Doors (A).** Indian students in the US, including OPT:

| Year | Students |
|---|---|
| 2016/17 | 186,267 |
| 2017/18 | 196,271 |
| 2018/19 | 202,014 |
| 2019/20 | 193,124 |
| 2020/21 | 167,582 |
| 2021/22 | 199,182 |
| 2022/23 | 268,923 |
| 2023/24 | 331,602 |
| 2024/25 | 363,019 |

— [Open Doors India Fact Sheet 2025](https://opendoorsdata.org/wp-content/uploads/2026/01/OD_India_Fact-Sheet-2025.pdf); [2024](https://opendoorsdata.org/wp-content/uploads/2024/12/OpenDoors_FactSheet_India_2024.pdf)

- Breakdown in 2024/25: graduate 177,892 (−9.5%), undergraduate 40,135 (+11.3%), OPT 143,740 (+47.3%).
- F-visas issued to Indians fell 33.2% in 2024 (fact sheet).
- In 2023/24 India was the top place of origin, with China at 277,398. — [Open Doors 2024 press release](https://opendoorsdata.org/wp-content/uploads/2024/11/OD24_Open-Doors-2024-Press-Release.pdf)

**Open Doors 2026 (2025/26), reported by ICEF (C):**
- India: −6.5% (implying about 339,400; a secondary report gives 339,435, which I did not verify) and graduate −34%.
- All origins: total 1,146,160 (−3%); new enrolments 228,120 (−18%); excluding OPT 810,378 (−8%).
- Fall 2026 snapshot: international enrolment −9%, graduate −15%, new students −15%. — [ICEF Monitor](https://monitor.icef.com/2026/11/new-international-enrolments-in-us-fell-18-in-2025-26-new-data-says-trend-is-continuing)

**Canada (A/B):**
- IRCC planned up to 408,000 study permits for 2026, of which 155,000 are for new arrivals. The application cap is 309,670.
- From 2026, master's and PhD students at public institutions are exempt from the cap. — [IRCC CIMM briefing, March 2026](https://www.canada.ca/en/immigration-refugees-citizenship/corporate/transparency/committees/cimm-mar-23-2026/international-students.html); [2026 allocations](https://www.canada.ca/en/immigration-refugees-citizenship/news/notices/2026-provincial-territorial-allocations-under-international-student-cap.html)
- New international students in 2025 numbered about 115,385, down 61% from 2024. This figure is from a search summary of CIMM material and should be verified.
- The new-arrival target was reportedly kept at about 150,000 a year for 2027–29, and Indian study permits fell about 66%. — [Careers360](https://news.careers360.com/indian-students-study-abroad-canada-govt-extends-15-lakh-cap-till-2029-ircc-data-shows-permits-down-66-immigration-plan-colleges) (C)
- India has been Canada's top source of international students for a decade.

**Australia (A):**
- The National Planning Level for new overseas student commencements was 270,000 in 2025 and 295,000 in 2026, and is held at 295,000 for 2027.
- It is a prioritisation system for visa processing, not a hard cap. — [Dept of Education](https://www.education.gov.au/managed-system-international-education-2026)

**UK (C):**
- The May 2025 immigration white paper cut the Graduate Route from 24 to 18 months for bachelor's and master's graduates, effective 1 January 2027. PhD stays at 36 months.
- The Skilled Worker skill floor was raised to RQF6, and the general salary threshold is £41,700.
- Indians made up about 42% of roughly 176,000 Graduate Route grants. — [The PIE News](https://thepienews.com/breaking-uk-graduate-route-reduced-to-18-months-under-immigration-white-paper/); [Careers360](https://news.careers360.com/uk-graduate-route-shrinks-18-months-post-study-work-student-visa-immigration-rules-white-paper-regrettable-say-indian-students)

**Germany (B):** more than 50,000 Indians study at German universities. — [SWP 2025](https://www.swp-berlin.org/10.18449/2025RP04/)

### Inferences
- The 2024/25 Indian peak in the US was mostly a lagged OPT stock effect. The flow (graduate enrolment) was already falling (−9.5%) and then fell 34% in 2025/26. Expect the OPT stock to start falling in 2026/27 (snapshot −6% for all origins).
- All four Anglosphere destinations tightened in 2024–2026. Germany is the main large destination that is expanding its intake.

### Gaps
- No MEA or Bureau of Immigration "Indian students abroad by country" series for 2015–2026 was retrieved, so totals for Canada, the UK and Australia by year are missing.
- The primary Open Doors 2026 India table (absolute 2025/26 count and OPT) was not retrieved.
- UK Home Office Graduate Route grants by nationality, by year, were not retrieved from gov.uk.

---

## Q3. Entry-level software engineer pay: India against the US, UK, Germany, Singapore and Poland

### Takeaway
Measured at market exchange rates, a top-tier Indian entry-level software engineer (Levels.fyi median ₹14.3 LPA, about $15k) earns about one-ninth of a US peer ($141k). Measured in PPP terms, the gap shrinks to about 2× (about $71k international dollars). The mass-recruiter IT-services fresher at about ₹3.36 LPA earns about $3.6k nominal, or about $17k PPP. That is roughly 1/40 of US nominal pay and still well below Poland in PPP terms. This gap is India's cost advantage as an offshoring destination.

### Cited Findings
Medians are entry-level software engineer total compensation from a Levels.fyi snapshot taken 18 December 2026 (C; self-reported, skewed to large tech and product firms). FX is the 2026 year-to-date average from FRED (A). PPP uses the IMF PPPEX 2026 value (A source; the 2026 value is an IMF projection).

| Country | Median TC (local) | n | FX (LCU/USD) | Nominal USD | PPP factor | PPP intl $ |
|---|---|---|---|---|---|---|
| United States | $141,000 | 6,036 | 1 | 141,000 | 1 | 141,000 |
| Germany | €65,771 | 164 | 0.8695 | 75,643 | 0.719 | 91,476 |
| United Kingdom | £52,030 | 512 | 0.7462 | 69,731 | 0.661 | 78,714 |
| Singapore | S$85,152 | 334 | 1.2798 | 66,535 | 0.788 | 108,061 |
| Poland | PLN 121,327 | 94 | 3.7276 | 32,548 | 1.91 | 63,522 |
| India (Levels.fyi) | ₹1,425,141 | 2,047 | 94.02 | 15,157 | 20.02 | 71,172 |
| India (mass recruiter, ₹3.36 LPA) | ₹336,000 | n/a | 94.02 | 3,574 | 20.02 | 16,780 |

Sources:
- [Levels.fyi India](https://www.levels.fyi/t/software-engineer/levels/entry-level/locations/india), [US](https://www.levels.fyi/t/software-engineer/levels/entry-level/locations/united-states), [UK](https://www.levels.fyi/t/software-engineer/levels/entry-level/locations/united-kingdom), [Germany](https://www.levels.fyi/t/software-engineer/levels/entry-level/locations/germany), [Singapore](https://www.levels.fyi/t/software-engineer/levels/entry-level/locations/singapore), [Poland](https://www.levels.fyi/t/software-engineer/levels/entry-level/locations/poland)
- FX: [FRED DEXINUS](https://fred.stlouisfed.org/series/DEXINUS), DEXUSUK, DEXUSEU, DEXSIUS and CCUSMA02PLM618N
- PPP: [IMF PPPEX](https://www.imf.org/external/datamapper/PPPEX)
- India mass-recruiter CTC: [Business Today, February 2026](https://www.businesstoday.in/latest/trends/story/rs-316-lpa-in-2007-rs-336-lpa-in-2026-indias-it-fresher-pay-freezes-even-as-revenues-double-515211-2026-02-09) (C). Infosys, Wipro and Accenture entry packages are in the ₹3–4 LPA range. See also this project's `india_it_gcc_startups.md` §3.

Further context:
- FX moved over the period: the INR averaged 87.15/USD in 2025, about 94.0 in 2026 YTD, and 92.33 on 11 December 2026. — [FRED](https://fred.stlouisfed.org/series/DEXINUS)
- IMF PPPEX for India stayed at about 19.7–20.7 LCU per international dollar from 2015 to 2026. — [IMF](https://www.imf.org/external/datamapper/PPPEX)
- Deel/Carta: median pay for engineering and data roles in India fell about 40% to about $22,000 in 2025, the lowest of 15 countries. — [CIO](https://www.cio.com/article/4083886/india-tech-pay-plunges-40-signaling-a-shift-inome-offshoring-dynamics.html) (C; platform sample, so composition effects are likely)
- US official benchmarks:
  - OEWS 15-1252 10th percentile $64,470 and 25th percentile $90,870 (May 2021). — [BLS](https://www.bls.gov/oes/2021/may/oes151252.htm)
  - NY Fed early-career median for CS majors $87,000 (2024). — [NY Fed](https://www.newyorkfed.org/research/college-labor-market)
  - Both are far below the Levels.fyi $141k, which reflects the Big Tech skew.

### Caveats
1. Levels.fyi is self-reported and over-represents FAANG-type and product firms. The Indian, German and Polish samples are small (n = 164 for Germany, 94 for Poland). Totals include stock and bonus.
2. GDP-wide PPP is not a tech-worker consumption basket, and it overstates Indian purchasing power for internationally priced goods (devices, education, travel, remittances).
3. The 2026 PPP is an IMF projection. FX swung about 8% for INR between 2025 and 2026.
4. Gross pay ignores tax, social contributions and employer costs. These are much higher in Germany and the UK, and nominal comparisons overstate their take-home pay.
5. "Entry level" means different things across sources (Levels.fyi L3/SDE-1 against NY Fed ages 22–27 against BLS percentiles).

### Inferences
- The relevant comparison for the median Indian CS graduate is the mass-recruiter wage. In PPP terms it is about 1/8 of the US Levels.fyi median and about 1/4 of Poland's. In nominal terms it is about 1/9 of Poland's. This explains both the strength of the offshore/GCC model and the pull to migrate.
- For top-tier Indian graduates, PPP-adjusted pay (about $71k) is close to the UK (about $79k) and above Poland. So top-quartile graduates gain less from emigrating to Europe than to the US or Singapore.

### Gaps
- Official entry-level wage series for comparable occupations (ONS ASHE, Destatis, MOM, GUS) were not retrieved.
- Levels.fyi Germany and Poland samples are small.
- The World Bank PA.NUS.PPP series was not accessible, so IMF PPPEX is used instead.

---

## Q4. Graduate supply and developer population

### Takeaway
India produces the largest number of science and engineering first degrees in the world (about 2.5 million in 2020, against 2.0 million for China and 0.9 million for the US). It has the second-largest GitHub developer base (21.9 million in 2025), which GitHub projects to pass the US by 2030 (57.5 million).

### Cited Findings
- S&E first university degrees in 2020: India 2.5 million, China 2.0 million, US 0.9 million. In 2014: India 1.9 million, China 1.7 million, US 742,000.
- NSF counts computer science under engineering for China and Japan, and the S&E definition includes social sciences. — [NSF S&E Indicators 2024](https://ncses.nsf.gov/pubs/nsb202332/international-comparisons-of-s-e-higher-education); [2018](https://nsf.gov/statistics/2018/nsb20181/report/sections/higher-education-in-science-and-engineering/international-s-e-higher-education) (A)
- China's college graduates (all fields, Ministry of Education): 12.22 million in 2025, about 12.7 million in 2026 and 12.99 million projected for 2027. — [China Daily](https://govt.chinadaily.com.cn/s/202511/21/WS694a4679498e368550339281/china-to-have-12-7-million-new-college-graduates-next-year.html); [People's Daily](https://en.people.cn/n3/2026/1120/c90000-20521356.html) (B)
- India's domestic CS output, from AISHE 2021-22 (A): 8.47 lakh BE/BTech pass-outs, of which at least about 2.18 lakh were in computer engineering or AI/DS. See this project's `graduate_supply_outcomes.md` §2 (not duplicated in this CSV).
- GitHub Octoverse 2025:
  - India has 21.9 million developers on GitHub, second to the US, and added 5.2 million in the year (+31%), which is 14% of all new developers worldwide.
  - India is now the largest base of open-source contributors.
  - GitHub projects 57.5 million Indian developers by 2030, overtaking the US. — [GitHub Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/); [Business Standard](https://www.business-standard.com/industry/news/github-india-57-million-developers-2030-ai-growth-125102801381_1.html) (B)
  - A US 2030 projection of about 54.7 million is cited only in secondary sources.

### Inferences
- Supply is not India's constraint. Its 2.5 million S&E degrees a year exceed China's and are about 2.8 times US output. Absorption (domestic hiring plus foreign visas) is the constraint.
- GitHub accounts measure platform sign-ups, not employed developers. India's lead in new accounts largely reflects students, so it should not be read as employment.

### Gaps
- UNESCO UIS and OECD counts of ICT-field (ISCED-F 06) tertiary graduates by country were not retrieved, and NSF's HED-30 computer-science breakdown was not extracted.
- The Stack Overflow Developer Survey country shares were not retrieved.

---

## Q5. Competing Asian destinations: China, Japan, South Korea, Taiwan, Vietnam, the Philippines and Singapore

### Takeaway
China's graduate glut keeps youth unemployment at 17–19% even under the narrower post-2023 definition. Japan, Korea and Taiwan have structural tech-talent shortages but take Indian engineers only in the thousands. The Philippines (1.9 million IT-BPM workers, $40bn) and Vietnam (about 0.53 million IT workers) compete mostly in voice/BPO and price-led software work, not in India's scale-GCC segment. Singapore keeps raising Employment Pass salary floors under COMPASS.

### Cited Findings
**China (C):**
- Unemployment among 16–24-year-olds excluding students was:
  - 17.3% in October 2025 and 16.9% in November 2025. — [Global Times](https://www.globaltimes.cn/page/202512/1350889.shtml)
  - 17.9% in July 2026. — [SCMP](https://scmp.com/economy/china-economy/article/3364538/record-graduate-influx-lifts-chinas-youth-jobless-rate-179-july)
  - 18.9% in August 2026 and 18.0% in September 2026. — [Trading Economics](https://tradingeconomics.com/china/youth-unemployment-rate/news/593601)
  - 17.2% in October 2026. — [SCMP](https://www.scmp.com/economy/economic-indicators/article/3374856/chinas-youth-unemployment-rate-down-tide-fresh-graduates-continues-ebb)
- Methodology: the NBS suspended the series after June 2023, when the old definition including students peaked at 21.3% (text only, from prior knowledge of NBS releases; not re-fetched). It resumed from the December 2023 data with students excluded. — [Trading Economics](https://tradingeconomics.com/china/youth-unemployment-rate/news/485930); [Atlantic Council](https://www.atlanticcouncil.org/blogs/econographics/same-metric-still-a-mess-the-geoeconomics-of-youth-unemployment-in-china/)

**Japan (B/C):**
- METI's 2016 IT talent supply-demand survey estimated a shortfall of about 170,000 in 2015, rising to as much as about 790,000 in 2030 (high scenario).
- Later METI ranges are 450,000–800,000.
- A 2024 JETRO/METI event in Bengaluru cited a shortfall of 180,000 software engineers by 2030.
- Japanese recruiters (IBJ, Rakuten Bengaluru, with over 1,000 engineers by 2020) are turning to India. — [nippon.com](https://www.nippon.com/en/japan-topics/g01044/); [IndBiz](https://indbiz.gov.in/japan-faces-software-engineer-shortage-looks-to-india-for-talent)

**South Korea (C):**
- The E-7-1 visa covers 67 occupations, including application software developers.
- The base wage must be at least 80% of the prior year's GNI per capita.
- 66.7% of 805 international students said getting an E-7 visa is a significant hurdle. — [Korea Times](https://www.koreatimes.co.kr/amp/business/companies/20250417/why-korean-visa-rules-are-holding-back-export-firms-from-hiring-white-collar-foreign-workers); [KPMG](https://kpmg.com/xx/en/our-insights/gms-flash-alert/2026/flash-alert-2026-080.html)

**Taiwan (C):**
- The semiconductor talent shortage was 34,000 workers in May 2025 (104 Job Bank/ITRI). — [Tribune](https://www.tribuneindia.com/news/business/taiwans-semiconductor-talent-shortage-reaches-34000-in-may)
- About 2,700 Indian engineers work in Taiwan's high-tech firms, according to the TECC representative. — [The Week](https://www.theweek.in/magazine/theweek/cover/2026/05/16/interview-indian-students-can-gain-experience-in-taiwan-and-return-to-serve-india-mumin-chen.html)

**Philippines (B):**
- IT-BPM export revenues exceeded $40bn in 2025 (+5%), with 1.9 million workers (+4%).
- The 2026 targets are $42bn and about 1.97 million workers. — [ABS-CBN/IBPAP](https://www.abs-cbn.com/news/business/2026/1/28/it-bpm-sector-hits-historic-high-of-over-40b-in-revenues-in-2025-1838); [Philstar](https://www.philstar.com/business/2026/01/29/2504140/it-bpm-revenues-breach-40-billion-mark/amp/)

**Vietnam (C):**
- There were about 530,000 IT (and BPO) workers in 2025, up from about 350,000 in 2019. — [Vietnam Briefing](https://www.vietnam-briefing.com/news/vietnam-it-services-market-nearshore-and-offshore-outsourcing-opportunities.html)
- IT-outsourcing market estimates of about $0.7–0.8bn vary widely by research firm.
- The Kearney GSLI ranks Vietnam around 6th to 7th.

**Singapore (A/B):**
- The Employment Pass minimum qualifying salary is S$5,600 a month (S$6,200 in financial services). — [MOM](https://www.mom.gov.sg/passes-and-permits/employment-pass/eligibility)
- From 1 January 2027 it rises to S$6,000 (up to S$11,500 for applicants aged 45+), and the COMPASS C1 salary benchmarks are revised. — [EY, August 2026](https://taxnews.ey.com/news/2026-1789-singapore-updates-salary-benchmarks-for-employment-pass-applications); [MOM COMPASS](https://www.mom.gov.sg/compass)
- COMPASS, the points-based complementarity framework, has applied since September 2023 (text only, prior knowledge).
- The C2 "qualifications" criterion and the C3 "diversity" criterion, which penalises firms with a high share of one nationality, are relevant to Indian applicants (text only, prior knowledge; not re-fetched).

### Inferences
- In scale, none of these Asian competitors threatens India's GCC and IT-services position:
  - The Philippines' 1.9 million workers are mostly in non-software BPO.
  - Vietnam's 0.5 million IT workforce is about one-tenth of India's tech workforce (about 5.8 million per NASSCOM; see `india_it_gcc_startups.md`).
- China's surplus graduates do not compete for Western offshore work at scale because of geopolitics, but they cap Chinese wages.
- Japan and Taiwan are niche but rising destinations for Indian engineers, at the level of thousands, not hundreds of thousands.

### Gaps
- No primary METI 2026 update was found.
- No Korean or Japanese government counts of Indian IT workers were retrieved. (Japan's MHLW foreign-worker statistics by nationality were not retrieved.)
- NBS figures for November 2026 were not yet published or found.
- No official VINASA or Vietnam export figures were found.

---

## Q6. European Union, UK and EFTA: ICT employment, Germany's Blue Card and trade agreements

### Takeaway
EU ICT-specialist employment grew from 6.56 million (3.5% of employment) in 2015 to 10.45 million (5.0%) in 2025. Germany is the largest market, at 2.32 million (5.5%). But German and French software postings were at record lows in December 2026. Germany is the most open large destination (Blue Card IT threshold €45,934 in 2026; a target of 90,000 Indian skilled visas a year). The UK–India CETA (in force 15 July 2026) and EFTA TEPA (in force 1 October 2025) improve mobility and investment, but only at the margins.

### Cited Findings
**Eurostat isoc_sks_itspt (A; broad ISCO-08 ICT-specialist definition, EU-LFS; the 2021 IESS series break means levels before and after 2021 should be compared with caution).**

| Area | 2015 (thousand) | 2020 (thousand) | 2025 (thousand) | Share of employment, 2015 → 2025 |
|---|---|---|---|---|
| EU27 | 6,555 | 8,442 | 10,451 | 3.5% → 5.0% |
| Germany | 1,466 | 1,934 | 2,319 | 3.7% → 5.5% |
| France | 907 | | 1,428 | → 4.9% |
| Poland | 424 | | 779 | 2.6% → 4.5% |
| Netherlands | 414 | | 709 | |
| Sweden | 294 | | 471 | → 8.9% |
| Ireland | 95 | | 172 | |

— [Eurostat isoc_sks_itspt](https://ec.europa.eu/eurostat/databrowser/view/isoc_sks_itspt/default/table)

**Indeed software development postings (1 February 2020 = 100), December 2026:** Germany 46.5 and France 50.8, both new lows; UK 61.5. — [Indeed Hiring Lab](https://github.com/hiring-lab/job_postings_tracker) (B)

**Germany Blue Card (A/C):**
- 2026 thresholds: €50,700 standard and €45,934.20 reduced (shortage occupations, IT specialists, recent graduates). — [Bundesagentur für Arbeit](https://www.arbeitsagentur.de/vor-ort/zav/working-and-living-in-germany/iss-en/issue-03-2026/blue-card)
- 2027: €53,100 and €48,108.60. — [Vialto](https://vialtopartners.com/regional-alerts/germany-immigration-eu-blue-card-salary-thresholds-to-increase-in-2027)
- In October 2024 Germany raised its annual skilled-worker visa goal for Indians from 20,000 to 90,000. This is a policy target, not a quota.
- SWP notes that Blue Card inflows are declining overall while Indian student and trainee arrivals rise, and that most Indians employed in Germany work in STEM/IT. — [SWP Research Paper 2025/RP04](https://www.swp-berlin.org/10.18449/2025RP04/) (B)

**UK–India CETA (C):**
- The agreement and the Double Contribution Convention entered into force on 15 July 2026.
- The DCC exempts temporarily posted Indian workers from UK social security contributions (reported up to 5 years; the standard term is 3 years, so check the treaty text). Over 75,000 professionals and 900 firms are expected to benefit.
- India gets services commitments across 137 sub-sectors. — [Deccan Herald](https://www.deccanherald.com/india/india-uk-deals-on-free-trade-social-security-come-into-force-4075199); [Al Jazeera](https://www.aljazeera.com/amp/news/2026/7/15/india-uk-trade-deal-comes-into-effect-whats-cheaper-in-each-country-now); [Business Today](https://www.businesstoday.in/amp/latest/economy/story/bt-explainer-india-uk-ceta-zero-duty-on-99-of-exports-137-services-sectors-opens-for-india-537679-2026-06-18)

**EFTA TEPA (A):**
- Signed 10 March 2024; in force 1 October 2025.
- The EFTA states "aim" to raise FDI into India by $50bn within 10 years and a further $50bn in the following 5 years, and to facilitate 1 million direct jobs. Commentators describe this as aspirational. — [EFTA](https://www.efta.int/media-resources/news/efta-india-trade-and-economic-partnership-agreement-enters-force-joint); [Swissinfo](https://www.swissinfo.ch/fre/global-trade/the-trade-agreement-between-india-and-efta-countries-comes-just-at-the-right-time/89966219)

### Inferences
- Europe's structural ICT growth (+60% in a decade) coexists with a cyclical hiring slump in 2025–26. For Indian graduates, Germany's lower Blue Card IT threshold (about €46k, about $53k) is reachable at entry level, given the Levels.fyi Germany median of €65.8k. The binding constraints are language and the weak postings cycle.
- The CETA social security relief lowers the cost of onsite postings for Indian IT services firms in the UK. It helps intra-company deployment more than new-graduate migration.

### Gaps
- Eurostat's "enterprises reporting hard-to-fill ICT vacancies" series (isoc_ske_itrcrn2) was not pulled.
- Blue Cards issued to Indians by year (BAMF/Destatis) were not retrieved.
- The EU Talent Pool status was not checked.

---

## Q7. Middle East: UAE and Saudi Arabia tech recruitment and AI investment

### Takeaway
The Gulf is building large-scale AI infrastructure (Stargate UAE's 1 GW cluster; Saudi HUMAIN's target of 1.9 GW by 2030) and reports some of the fastest AI-hiring growth. But I found no reliable data on how many Indian engineers these programmes recruit.

### Cited Findings
- Stargate UAE is a 1 GW cluster within a 5 GW UAE–US AI campus in Abu Dhabi, with a first phase of about 200 MW targeted for 2026. — [Khaleej Times](https://www.khaleejtimes.com/uae/how-uae-ai-power-race-computing-infrastructure-talent) (C)
- Saudi HUMAIN targets 1.9 GW by 2030, has $23bn of partnerships (AWS, AMD, Nvidia, Cisco, Qualcomm) and plans up to 600,000 Nvidia GPUs over three years. — [Khaleej Times](https://www.khaleejtimes.com/business/uae-saudi-arabia-emerge-as-ai-infrastructure-powerhouses-as-gulf-bets-on-long-term-growth) (C)
- RemotePass data reported by Gulf Business: the UAE's AI hiring rose from 32% to 48% (metric definition unclear). AI engineer hiring rose 31% and data scientist hiring 43% year on year. — [Gulf Business](https://gulfbusiness.com/en/2026/jobs/ai-engineers-wanted-uae-becomes-global-hiring-hotspot/); [Gulf News](https://gulfnews.com/business/ai-talent-is-reshaping-hiring-pay-and-career-paths-across-the-gulf-1.500421015) (C)

### Inferences
- The Gulf's AI build-out is capital- and infrastructure-heavy (data centres) rather than a mass software-employment engine. It is likely to absorb experienced Indian engineers in the thousands rather than new graduates at scale. This is an inference, not data.

### Gaps
- There is no official count of Indian ICT workers in the UAE or Saudi Arabia, and nothing on Saudization or Emiratisation quotas for tech roles. MEA diaspora data and Gulf ministry data were not retrieved.

---

## Q8. Remote cross-border hiring (Deel and Remote)

### Takeaway
India is a top-five country for workers hired through Deel and a leading source of AI-trainer contractors. But Deel/Carta data show the median pay for Indian engineering and data roles falling about 40% to about $22k in 2025, the lowest of 15 countries. Remote hiring channels are therefore price-competitive, not premium.

### Cited Findings
- Deel Global Hiring Report 2025 (2024 data): India ranked 4th among top worker countries, after the US, the Philippines and Argentina. India ranked #2, after the US, among the top countries hiring AI trainers. — [Deel](https://www.deel.com/global-hiring-report-2025/); [Deel 2026 report](https://www.deel.com/global-hiring-report-2026/) (C)
- Deel/Carta: median pay for engineering and data roles in India was about $22,000 in 2025, down about 40%. — [CIO](https://www.cio.com/article/4083886/india-tech-pay-plunges-40-signaling-a-shift-inome-offshoring-dynamics.html) (C)
- Indian firms hire globally too: 77% of 1,008 Indian decision-makers plan to increase global hiring within 12–18 months (Deel survey). — [Business Today](https://www.businesstoday.in/jobs/story/indias-companies-are-no-longer-just-the-worlds-talent-hub-theyre-hiring-globally-548673-2026-08-12) (C)

### Inferences
- The –40% figure probably mixes real wage pressure with a shift in the mix of Deel's Indian worker base, for example toward contractors and juniors. Do not read it as an economy-wide wage decline. The official PLFS and NASSCOM data elsewhere in this project are the better guide.

### Gaps
- The Remote.com State of Remote Work report figures for India were not retrieved.
- Deel's country contractor counts are not published in absolute numbers.

---

## Cross-cutting synthesis: India's competitive position (inferences)

1. **Cost moat intact.** At market FX, Indian entry pay is 1/9 (top tier) to 1/40 (mass recruiter) of US Levels.fyi pay, and about half to one-tenth of Polish pay. No Asian competitor matches India's combination of scale and English-language software depth.
2. **Outward-mobility channels narrowing all at once, 2024–2026.** The pressure comes from the US (H-1B weighted lottery, the $100k fee extended but blocked, the OPT fee proposal, Indian graduate enrolment −34%), Canada (caps; Indian permits down about 66%), Australia (planning levels), and the UK (Graduate Route cut to 18 months, RQF6 skill floor). Germany and Japan are the exceptions, but they absorb tens of thousands, not hundreds of thousands.
3. **Global cyclical trough for junior developers.** Software postings in December 2026 were below February 2020 levels in the US (82), UK (62), Germany (47), France (51) and Canada (76). US CS and computer engineering graduates have above-average unemployment. The entry-level squeeze is global, not India-specific.
4. **Structural demand still rising.** EU ICT specialists rose about 60% between 2015 and 2025, BLS projects +10% for developers over 2025–35, METI projects a large Japanese shortfall, and Gulf AI capex is growing. This supports the offshore/GCC model, in which work moves to India rather than graduates moving abroad, as the main channel for Indian CS graduates.
