# December 2026 refresh: new evidence on Indian freshers (22 December 2026)

A second research pass, made to fill gaps and correct mistakes in the first. Grades: A = official or first-hand; B = established research or major press; C = vendors, staffing firms and aggregators; D = blogs and posts. Data rows are in `data/raw/collection/`: `ai_and_india_jobs.csv`, `job_ads_2026.csv`, `student_outcomes_2026.csv`, `company_rules_and_pay.csv`, `iit_placements_parliament.csv` and `global_ai_and_migration.csv`. Company rules, bonds and worker rights are in [company_rules_and_rights.md](company_rules_and_rights.md).

## 1. AI and entry-level hiring: there are now studies with Indian data

**Correction.** Until 22 December this project said no study of AI and Indian hiring existed. That was wrong. The World Bank published one in October 2025, and we missed it.

- **World Bank, October 2025 (A).** 28 million online job ads from August 2020 to February 2025. They cover South Asia, but the "vast majority" are Indian, mostly city office jobs. The study compares jobs more and less exposed to AI, before and after ChatGPT came out in November 2022. — [South Asia Development Update, chapter 2](https://documents1.worldbank.org/curated/en/099520310212533663/pdf/IDU-1bf9cfe2-ce51-4c62-b46e-613807362ae4.pdf)
  - Ads fell about 20% for the office jobs that are most exposed to AI and least helped by it. Its examples are software developers, call centre agents, accountants and proofreaders.
  - Entry-level ads for jobs as exposed as a software developer grew 21% more slowly than for jobs as exposed as an electrician. More senior roles saw no change.
  - By experience asked for: 0 to 5 years, a clear fall (−0.290, standard error 0.058). 5 to 10 years and 10 to 15 years: no clear change (−0.078 and +0.076).
  - By education asked for: ads needing only a school certificate fell 24%. Ads needing a college degree did not change. This pulls against the entry-level result, and the report does not settle it.
  - Ads that ask for AI skills offer about 28% more pay. In 2025, 5.8% of Indian white-collar ads asked for them.
- **ICRIER, February 2026 (B, paid for by OpenAI; ICRIER says its views are its own).** 651 IT employers in 10 cities, about a 10% response rate, November 2025 to January 2026. — [AI and Jobs](https://www.icrier.org/pdf/AI-and-Jobs.pdf)
  - Entry-level headcount over two years: 55% of firms said it fell, 10% the same, 35% said it rose. Senior headcount: 14%, 82% and 4%.
  - Because of AI, 65% are hiring less, 24% are hiring more and 11% see no major change.
  - Work named as fading most: data entry and clerical 32%, manual testing 15%, entry-level programming 13%.
  - Skills wanted: prompt and generative AI work 68%, data analytics 36%, data science and machine learning 35%. Only 4% of firms had trained more than half their staff.
  - Outlook: 44% expect no major change, 28% growth, 27% decline.
- **Raymond (MIT) and Dillon (Microsoft Research), November 2026 (B; Microsoft sells Copilot).** 5,414 multinationals, 2021 to mid-2025, using the dates when contracts came up for review as a natural experiment. — [arXiv 2611.31083](https://arxiv.org/abs/2611.31083)
  - A year after a firm adopted GitHub Copilot, its technical hiring was down 29% and its junior software engineer hiring down about 40%. Layoffs, headcount and experienced hiring did not change.
  - The same firms' hiring in India: −0.060 with a standard error of 0.189. That could be a fall, a rise or nothing. The authors see no sign that work moved to India.
  - Copilot explains between 10% and 51% of the 2022 to 2024 fall in technical hiring, depending on the assumption. The rest is interest rates, over-hiring, a US tax change and other AI.
- About 23% of Indian firms say they use AI, against 43% in the US (A). — [World Bank, October 2026](https://thedocs.worldbank.org/en/doc/8ad688ae83bb2966f2ae7f2316431df3-0310012026/related/SAEU-Oct-2026-Chapter-2-Highlights.pdf)
- TCS's chairman said in June 2026 that within three years it may have as many AI agents as employees, and is unlikely to hire at the old scale (B). — [Business Standard](https://www.business-standard.com/companies/news/tcs-may-have-as-many-ai-agents-as-employees-in-three-years-chandra-126060900498_1.html)
- NITI Aayog said in October 2025 that AI could displace many tech and customer service jobs by 2031, or create up to 4 million new ones in five years (A; a scenario, not a measurement). — [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2177440)

**What this does and does not show.** AI is now linked to fewer entry-level job *ads* in mostly Indian data. It is not shown to have caused the fall in Indian fresher *hiring*, which started in 2022-23, before ChatGPT was widely used at work. Ads are not hires, and the study cannot separate jobs lost from jobs never created.

**US job ads, added later on 22 December. Correction.** Our timeline page said the steepest fall in US software job ads began in November 2022. It did not. On Indeed's index (February 2020 = 100) ads peaked at 229 in February 2022, were at 217.9 in June and 147 in November, touched 62 in March 2025 and stood at 82 in December 2026. ChatGPT came out on 30 November 2022, when ads were already 36% below the peak. — [Indeed Hiring Lab](https://github.com/hiring-lab/job_postings_tracker) (B)

## 2. How long the first job takes, and what a degree is worth

- **State of Working India 2026 (B).** Household panel, men aged 17 to 24, all degrees, not CS only. — [Azim Premji University](https://publications.azimpremjiuniversity.edu.in/6848/1/SWI%202026%20-%20Web.pdf), table 6.5
  - 48.8% of graduates found any kind of work within a year.
  - 6.7% found a permanent salaried job within a year, and 3.7% a permanent white-collar one.
  - Of everyone tracked, including those with only Class 12, about 41% had found no work after three years.
- **Same report, table 4.7.** Average lifetime gain after paying for the degree, in today's money: engineering Rs 16.8 lakh, medicine Rs 14.0 lakh, other technical courses Rs 8.4 lakh, non-technical courses Rs 6.7 lakh. It uses the 2017-18 labour survey.
  - For engineering, the extra lifetime earnings are Rs 25.9 lakh against Rs 6.6 lakh without the degree, a gap of Rs 19.3 lakh, and the average cost was Rs 2.5 lakh.
  - Our calculation: at the *average* gain, a degree that costs about Rs 19 lakh would leave nothing over. Good colleges earn far more than the average and weak ones less.
- Our calculation, at 10% interest over 10 years: a loan of Rs 10 lakh costs about Rs 13,200 a month, Rs 18 lakh about Rs 23,800, and Rs 25 lakh about Rs 33,000. To keep the Rs 25 lakh payment under a third of take-home pay, you need about Rs 1 lakh a month in hand.

## 3. IIT placements: what the 23 IITs told Parliament

Each IIT filled in its own row for a Rajya Sabha question due on 17 December 2025 (B, self-reported). — [IIT Delhi's right-to-information page](https://rti.iitd.ac.in/sites/default/files/rti_files/PQ2025.pdf)

| Year | Registered | Placed | Share placed |
|---|---|---|---|
| 2020-21 | 12,476 | 8,221 | 65.9% |
| 2021-22 | 13,837 | 11,132 | 80.5% |
| 2022-23 | 15,692 | 12,189 | 77.7% |
| 2023-24 | 17,204 | 12,287 | 71.4% |
| 2024-25 | 18,447 | 13,403 | 72.7% |

- The totals are ours. IITs count differently: some list every student who registered, some only one group, so compare years rather than campuses.
- The number placed went up every year. The share has fallen since 2021-22 because registrations grew 33% and placements only 20%. (2020-21 was the pandemic year.)
- This does not match the "38% of the 2024 batch unplaced" figure (21,500 registered, 13,410 placed). That count was made before the season ended, and it covers more students, both registered and placed. On the replies to Parliament about 29% were not placed in 2023-24.
- Placed is not the same as jobless otherwise. Some students go on to study, start a company or find work on their own.
- About 17 of the IITs split placed students into General, SC, ST, OBC and EWS. None says how many from each group registered, so **no placement rate by category can be worked out.**

## 4. What tech job ads ask for, November and December 2026

- **PrepNPlaced (C).** 17,723 ads from LinkedIn and company pages on Naukri, 27 October to 27 November 2026. — [report](https://www.prepnplaced.com/india-tech-hiring-report-2026)
  - Only 654 (3.7%) were entry-level or junior. It was 4.3% in October and 5.9% in July.
  - 0.4% were marked remote.
  - Python was named in 29.2%, Azure in 19.4% and AWS in 16.7%. Data analyst ads named SQL most (33.2%), then Excel (26.4%), Python (20.3%) and Power BI (19.9%).
- **Thirdwatch (C, sells the scraper it used).** 797 Naukri ads for eight tech roles, 3 to 10 December 2026. — [post](https://dev.to/thirdwatch/india-job-market-in-data-797-naukri-tech-listings-2026-5hh4)
  - 47 (6%) accepted zero experience. Those drew a typical 1,788 applicants each, against 279 for the rest.
  - Data analyst ads were the most crowded (745 applicants), AI engineer ads far less so (153). None of the DevOps or data scientist ads accepted zero experience.
  - Only 24% showed a salary.
- **JobGodam (C).** 4,259 live tech jobs on about 555 companies' own career pages, 3 December 2026. — [post](https://dev.to/jobgodam/the-tech-skills-indian-employers-ask-for-most-december-2026-5eb5)
  - All jobs: Python 40%, CI/CD 33%, AWS 29%, SQL 26%, Java 22%, Git 20%, generative AI 15%.
  - The 150 entry-level ones: Python 54%, SQL 44%, AWS 32%, machine learning 27%, Excel 24%, Java 23%, Git 23%.
  - 54.7% asked for senior people. That is nearly fifteen senior openings for every entry-level one, up from eight in July.
- **foundit, July 2026 (C, a job portal's index of all fresher jobs, not only tech).** — [The Hans India](https://www.thehansindia.com/hans/young-hans/employers-seek-more-specialised-skills-from-freshers-survey-1122312)
  - Fresher hiring was down 10% on a year earlier. IT firms' share of it fell from 32% in 2025 to 24% in 2026.
  - 42% of fresher ads were open to people with no internship experience. The other 58% preferred or required some.
  - About two-thirds of fresher jobs offered under Rs 5 lakh a year, and 12% offered Rs 8 lakh or more.
  - AI jobs were 4% of fresher hiring, up from about 1% in 2025. Within them, 44% were for AI engineers, data scientists and generative AI developers, and 51% for data analysts, prompt engineers, AI operations and AI testing.
  - By city: Delhi NCR 19%, Bengaluru, Mumbai and Pune 14% each, Hyderabad 11%.
- GCCs' experienced hires, by one recruiter's count: 41% from IT services, 32% from other GCCs, 27% from startups and product companies (C, method not stated). — [Taggd](https://taggd.in/blogs/hiring-trends-every-india-gcc-must-watch/)

## 5. Campus surveys, 2026

- **Deloitte, August 2026 (B).** — [release](https://www.pninews.com/indias-campus-talent-landscape-pivots-to-skill-based-hiring-as-86-percent-of-employers-adopt-ai-in-recruitment-deloitte-india/)
  - Typical BTech pay Rs 18.7 lakh at top-10 institutes and Rs 5.75 lakh at tier-3 colleges. For an MBA, Rs 27.4 lakh and Rs 8.4 lakh. MBAs earn 45-50% more than engineers from the same tier.
  - A data science or AI engineering degree earns about 9% more than other engineering degrees. AI and data *skills* earn 20-25% more.
  - 35% of employers say AI is creating new entry-level roles or skill needs, up from 21% a year earlier.
  - 72% use AI to screen resumes, and 48% use AI-based tests.
- **HirePro, 2026 (C, sells hiring software).** 10,000+ students, 80+ employers, 100+ colleges. — [release](https://hirepro.in/resources/news/only-9-of-corporates-say-fresh-college-graduates-are-job-ready-on-day-1-while-68-of-students-believe-they-are-hirepro-report)
  - 68% of students say they are job-ready on day one. 9% of employers agree.
  - 51% of employers still use CGPA to shortlist, and 21% hire on skills first.
  - 85% prefer freshers with generative AI skills. 12% require them.
- **Gi Group, September 2026 (C, a staffing firm).** 750 employers and 579 candidates. — [DQ India](https://www.dqindia.com/upskilling/what-should-freshers-learn-when-degrees-are-no-longer-enough-12581576)
  - What employers look for in a fresher: ability to learn 59%, clear everyday communication 52%, subject knowledge 29%.
  - Why interviews fail: 42% of employers say candidates can't apply their skills. Only 4% blame academic knowledge.
- **Referrals.** No count was found of how many freshers get in through one. The only estimate, about 30% of all hiring, is from 2011 (D, too old to rely on). — [Business Standard](https://www.business-standard.com/article/companies/30-hiring-through-employee-referrals-experts-111083000161_1.html)
- **LeetCode (C, a mock-interview company studying almost 700 of its own users, not India).** — [interviewing.io](https://interviewing.io/blog/how-well-do-leetcode-ratings-predict-interview-performance)
  - More problems solved went with better interview results, but the link is weak (correlation 0.27), and it does not prove cause.
  - People who went past 500 problems did "only marginally better" than those who stopped near 500.
  - Hard problems counted for more: 100 hard ones went with the same gain as about 233 medium ones. Contest ratings made no difference.
- Students and placement tests pull apart: in 23 interviews, Indian engineering students said campus tests ban AI while the jobs expect it (B, small). — [arXiv 2610.29140](https://arxiv.org/abs/2610.29140)

## 6. Pay rises after joining

- TCS raised pay by an average of 6-8% in India from April 2026, over 10% for top performers and 2-3% for the lowest rated. Its annual report gives 4.5-7% for junior and mid-level staff in FY26 (B). — [Business Standard](https://www.business-standard.com/companies/news/tcs-rolls-out-average-salary-hikes-of-6-8-for-employees-in-india-126051801278_1.html). Moneycontrol's figure was about 5%.
- Infosys raised pay from October 2026 for most staff, HCLTech started in October 2026, Wipro's last rise was on 1 March 2026, and Cognizant's next is in April 2027 (B). — [Business Today, 17 December 2026](https://www.businesstoday.in/amp/jobs/story/cognizant-salary-hikes-coming-from-april-2027-heres-how-it-compares-with-infosys-tcs-hcltech-and-wipro-573962-2026-12-17)
- Our calculation: Rs 3.36 lakh growing 7% a year is about Rs 3.85 lakh after two years and Rs 5.8 lakh after eight. Rs 3 lakh is Rs 25,000 a month before deductions, Rs 3.36 lakh is Rs 28,000, and Rs 3.5 lakh is about Rs 29,000.
- Rent: the cheapest room in 109 Bengaluru paying-guest listings started at a typical Rs 9,999 a month in October 2026, from Rs 6,613 in Marathahalli to Rs 14,572 in Indiranagar (C, one listing site). — [Instadwell](https://instadwell.com/blog/pg-in-bangalore-guide)

## 7. Fairness

- **Caste and the job people end up in (B, preprint).** In the 2025 labour survey (82,830 employed graduates, all subjects), 5.3% of graduates outside the SC, ST and OBC groups were software developers, against 2.1% of SC graduates. — [arXiv 2606.13314](https://arxiv.org/abs/2606.13314)
- **Bias in calls (B, old).** Researchers sent 3,160 made-up CVs to 371 jobs around Delhi. They found no caste or religious gap for software jobs, but did for call centre jobs. — [Banerjee and others, 2009](https://dspace.mit.edu/bitstream/handle/1721.1/52303/ResumePaper_July24.pdf). A second study found low-caste names needed 20% more applications to get a call. — [IZA 3737](https://docs.iza.org/dp3737.pdf)
- **Women.** They were about a third of campus placements in 2025, and 29% in IT services (C). This can't show whether firms prefer men, because it does not say how many women applied. — [Careernet](https://www.socialnews.xyz/2026/04/23/women-hiring-in-india-stable-with-33-pc-share-in-placements-report)
- No study was found that tests whether Indian tech firms prefer men.

## 8. Going abroad

- **Germany.** Indians working full time earned a typical 5,393 euros a month at the end of 2024, against 4,177 for Germans. Indians in graduate-level science and technology jobs went from 3,750 in 2012 to 32,847 in 2024 (B). — [German Economic Institute](https://www.iwkoeln.de/studien/axel-pluennecke-indische-beschaeftigte-verdienen-weiterhin-am-meisten.html)
  - Of the Indian students who came in 2015, 76% were still in Germany five years later, against 63% of all foreign students (B). — [SWP, citing the OECD](https://www.swp-berlin.org/10.18449/2025S12/). Staying is not the same as having a graduate job.
- **United States.** A final rule of 11 December 2026 raises the minimum pay for H-1B jobs from 9 February 2027. The lowest level moves from the 17th to the 34th percentile of local pay, which makes juniors dearer to sponsor (C, read in law firm summaries). — [Brown Immigration Law](https://brownimmigrationlaw.com/immigration-news-december-2026)
- **Japan.** India and Japan agreed in August 2025 to move 50,000 skilled Indians to Japan over five years, engineers included (A; a target, not a result). — [PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2161975)

## 9. Exams

- **JEE Advanced 2026 (A).** 1,87,389 registered, 1,79,694 sat both papers, 56,880 qualified and 18,861 got an IIT seat, about 1 in 10 of those who sat. Seats: 17,760 in 2024, 18,160 in 2025 and 18,826 in 2026. The report does not say how many were repeaters. — [report](https://jeeadv.ac.in/reports/2026.pdf)
- **SSC CGL (C, a coaching site citing the commission).** In 2025 about 13.5 lakh people sat the first stage and 15,118 were finally selected, about 1 in 89. In 2026, 30,94,823 applied for 10,731 posts. — [Oliveboard](https://www.oliveboard.in/blog/ssc-cgl-total-applicants/)
- **Bank IT officer (C).** The 2026 common exam for public banks opened with 301 IT officer posts, later revised to about 370. — [Testbook](https://testbook.com/ibps-so)
- **Public sector companies through GATE 2027 (C).** Grid-India (15 computer science posts), NTPC, Power Grid, NPCIL, NTPC Mining, DRDO and BARC list computer science. — [GATE Overflow's running list](https://gateoverflow.in/blog/18652/psu-career-opportunities-via-gate-2027)

## 10. Working life

- **The workforce is getting older (B, Mint's reading of annual reports).** At Infosys in FY26, 50.7% were 30 or under, the lowest share in 15 years. 45.7% were 31 to 50, the highest in 15 years, and 3.5% were over 50. — [People Matters](https://www.peoplematters.in/news/business/infosys-sees-lowest-proportion-of-under-30-employees-in-15-years-50011). At TCS in India, 47.7% were under 30 in FY25, down from 59% in FY22. That is 44,542 fewer young staff in three years. — [The Wire](https://m.thewire.in/article/economy/young-workforce-is-rapidly-declining-for-top-tech-companies-report)
  - Nobody tracks where people go when they leave IT services in their forties.

- In a March 2025 survey on the app Blind, 72% of 1,450 Indian IT staff said they work more than 48 hours a week and 25% said 70 or more (C). People chose to answer, so it overstates the average. — [Storyboard18](https://www.storyboard18.com/how-it-works/burnout-crisis-grips-indias-it-sector-25-of-professionals-work-70-hours-weekly-report-61114.htm)

## 11. Internships

- **The government's PM Internship Scheme now takes final-year students (A, 22 April 2026).** They must be 18 to 25 and bring a no-objection letter from their college. The rest of the rules did not change. — [PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2254498)
- By one recruiter's summary, internships that turn into job offers cover only 15-20% of a graduating class (C). — [Teksands](https://teksands.ai/news/ppo-conversions-up-6-as-india-inc-quietly-replaces-campus-interviews-with-internships)

## 12. Still missing

- Any Indian study that follows CS graduates from degree to job. Section 2 covers all subjects and men only.
- How many people hired in IT services later move to product companies.
- Results by category at the IITs as a share of those who registered.
- Fresher pay at startups. Every figure we found came from salary blogs.
- Whether bootcamps work. Masai's own blog says it has seen no independent audit of such claims. — [Masai](https://www.masaischool.com/blog/is-masai-school-worth-it-in-2026/)

## 13. What other forecasters expect for FY27

- **HAN Digital, October 2026 (B, method not published):** 4 lakh freshers at IT firms and GCCs in FY22, 1.75 lakh in FY26, up to 2.1 lakh in FY27. — [Economic Times](https://m.economictimes.com/jobs/fresher/ai-skills-redraw-entry-level-jobs-map-as-it-bpm-fresher-hiring-rebounds/articleshow/134934219.cms)
- **Recruitment firms, October 2026 (B, method not published):** a record low of about 110,000 IT freshers in FY26, and 115,000 to 135,000 in FY27. — [Economic Times](https://m.economictimes.com/tech/information-tech/it-firms-reboot-fresher-hiring-but-experienced-pros-hold-upper-hand/articleshow/134630020.cms)
- **TeamLease Digital and Apna, December 2026 (B, method not published):** 1.2 to 1.3 lakh freshers at IT services firms in FY27, described as flat, and 1.5 to 1.7 lakh at GCCs. — [Times of India](https://timesofindia.indiatimes.com/business/india-business/fresher-hiring-shifts-towards-gccs-as-it-cos-hiring-stays-flat/articleshow/136768996.cms)
- Our own middle forecast for IT freshers is 114,000 against about 120,000 in FY26. It is lower than all three. [The comparison](../../reports/forecast_report_2027.md#2c-what-others-expect-added-22-december-2026).
