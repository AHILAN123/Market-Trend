# Layoff patterns in technology, 2020 to December 2026 (global and India)

Data files written alongside these notes:
- `data/raw/collection/layoffs_aggregates.csv` (55 rows): layoffs.fyi, TrueUp, Crunchbase, Challenger (including AI-cited cuts), Oxford Economics, Inc42 India startup tallies, Indian IT net headcount, GCC estimates.
- `data/raw/collection/layoffs_events.csv` (99 rows): company-by-event panel. Big tech 26, Indian IT services 13, Indian startups 45, GCC/MNC India arms 8, other 7. Nine rows are fresher-related.

Conventions:
- Per-event rows cite the original news source. layoffs.fyi is used only for aggregate totals, because its terms restrict bulk redistribution.
- `stated_reason` is the company's or reporter's wording as given. `ai_cited` is "yes" only when the company itself (or the reporting) ties the cut to AI or automation. It is "unclear" when only "automation" is named, or when AI is described as a strategy rather than a substitute.
- Rows that overlap must not be summed: Oracle 2026-03-31, 2026-06-23 and 2026-09-14, and TCS 2025-07-27 and 2025-09-30.
- Access date for all rows: 2026-12-19.

## 1. Aggregate layoff totals (layoffs.fyi, TrueUp, Challenger, Crunchbase, India trackers)

### Takeaway
Global tech layoffs peaked in 2023, at about 263k on layoffs.fyi. They fell to about 153k in 2024 and about 123k in 2025, then rose again in 2026: by early August, 2026 had already passed all of 2025. In India the startup layoff wave peaked in 2022–23 at about 17–18k a year. It fell to about 9–9.5k in 2024–25 and to about 4.3k in 2026. Over the same period, the 2025–26 layoffs in India moved towards MNC India arms, GCCs and IT services.

### Cited Findings
- layoffs.fyi totals:
  - 2026, 1 Jan to 6 Aug: 125,759 employees at 264 companies.
  - 2025 full year: 122,606 at 278 companies.
  - 2024: 152,922.
  - Average cut per employer: 476 in 2026 against 441 in 2025.
  - IBTimes UK extrapolated about 210,000 for full-year 2026. This is a journalist's projection, not a recorded total.
  — [IBTimes UK](https://www.ibtimes.co.uk/tech-industry-record-job-cuts-2026-1813332)
- The latest layoffs.fyi snapshot found for 2026 is 126,305, about a week after 6 Aug — [Futurism](https://futurism.com/future-society/2026-tech-layoffs-surpass-2025). No December 2026 figure could be retrieved: the layoffs.fyi page renders its numbers client-side and WebFetch returned none.
- layoffs.fyi for 2024: "more than 150,000 job cuts across 549 companies" — [TechCrunch](https://techcrunch.com/2024/12/31/a-comprehensive-archive-of-2024-tech-layoffs/)
- layoffs.fyi for 2023: final total 262,735, stated as 59% above 2022. That implies about 165k for 2022 — [TechCrunch archive via Yahoo, search summary](https://au.news.yahoo.com/comprehensive-archive-2023-tech-layoffs-120043860.html). The 2022 total from other sources is about 150k ([Tech.co](https://tech.co/news/tech-layoffs-2022-150k)). Treat 2022 as a range of 150–165k.
- 2023 was front-loaded: 54,101 by 20 Jan 2023. About 70,000 tech workers lost jobs from Mar to Dec 2020 (the article does not name the tracker) — [Fortune](https://fortune.com/2023/01/20/tech-layoffs-2023-near-2020-totals-google-microsoft-amazon/)
- TrueUp, 2026 to August: 520 events and 174,721 people, or 787 a day against 674 a day in 2025 — [IBTimes UK](https://www.ibtimes.co.uk/tech-industry-record-job-cuts-2026-1813332)
- Crunchbase, US-based tech companies:
  - 2022: >93k. 2023: >191k. 2024: ≥95,667. 2025: about 127k — [Crunchbase](https://news.crunchbase.com/tech/tech-layoffs/)
  - 2026, Jan–Aug: ≥94,046 — [Crunchbase](https://news.crunchbase.com/?p=94113)
- Challenger (US announced cuts, all sectors):
  - 2025: 1,206,374, against 761,358 in 2024 — [Challenger](https://www.challengergray.com/blog/2025-year-end-challenger-report-highest-q4-layoffs-since-2008-lowest-ytd-hiring-since-2010/)
  - Tech sector, Jan–Nov 2026: 178,450 — [IBTimes](https://www.ibtimes.com/us-job-cuts-ai-november-2026-3810542)
  - November 2026: 75,321 cuts, the highest November since 2022 — [StockAnalysis](https://stockanalysis.com/news/us-job-cuts-november-2026/)
- Inc42 tallies of Indian startup layoffs:
  - 2022: 17,989 to 8 Dec, of which edtech was over 7,500 ([Inc42 edtech](https://inc42.com/buzz/from-talent-wars-to-mass-layoffs-shutdowns-edtech-startups-fire-7000-employees-in-2022/)).
  - 2023: 17k+. 2024: 9k+ ([Inc42](https://inc42.com/features/indian-startups-sacked-more-than-9000-employees-in-2024)).
  - 2025: 9,500+ across 44 startups ([Inc42](https://inc42.com/buzz/a-year-of-pink-slips-9500-layoffs-among-indian-startups-in-2025/)).
  - 2026: "over 4,300 jobs" across 17 companies listed, including Flipkart and Freshworks ([Inc42](https://inc42.com/buzz/startup-workforce-reset-4000-jobs-gone-in-ai-adoption-business-resets-in-2026/)).
- Inc42's cumulative tracker says "37,260+ employees by 130+ startups since 2022" — [Inc42 tracker](https://inc42.com/features/indian-startup-layoffs-tracker/). This is below the sum of its own annual reviews (about 53k for 2022–25), so the tracker is stale.
- A layoffs.fyi-based count via Moneycontrol gives 2,387 employees at 11 startups in H1 2025, much lower than Inc42 — [People Matters](https://www.peoplematters.in/amp/news/performance-management/layoffs-decline-52-in-indian-startups-in-2025-only-7-companies-cut-jobs-45414)
- India-wide 2026 compilation (MNC India arms, GCCs and others): "at least 18,000 jobs" Jan–Nov 2026. The article itself calls this "indicative figures rather than a confirmed count". A further 10–15k are "believed to have exited" through buyouts and forced resignations — [Business Today](https://www.businesstoday.in/technology/news/story/tech-layoffs-in-india-in-2026-ai-push-and-restructuring-have-put-over-18000-jobs-at-risk-571087-2026-12-03)

### Inferences
- The three global trackers differ by 30–40% for the same period. In Jan–Aug 2026, layoffs.fyi shows about 126k and TrueUp about 175k. The project should show tracker ranges, not a single number, and should not mix trackers in one time series.
- 2026 is the second-worst year after 2023 on every tracker, but its composition is different: fewer companies, larger average cuts, and many more rounds cite AI.
- In India, the startup layoff curve and the IT/MNC layoff curve diverge. Startups shrank sharply after the 2022–23 funding winter and are now small in absolute numbers. The 2025–26 losses for Indian tech workers sit mostly at TCS, Oracle India, Cognizant, Accenture and GCCs.

### Gaps
- No primary layoffs.fyi annual totals for 2020, 2021 or 2022 were retrievable. The page is JS-rendered, and press figures are about 70k for 2020 (partial), about 15k for 2021 (search summary only, no citable page), and 150–165k for 2022.
- No year-end 2026 layoffs.fyi or TrueUp figure (December) was found.
- No TrueUp annual totals for 2022–2025 were found.
- Entrackr annual layoff tallies for India were not found. Only its per-event stories were.

## 2. Company-level events: who cut, when, how much and why

### Takeaway
Big tech cut in two waves. The first, from Nov 2022 to Jan 2023, was framed around over-hiring and macro conditions. The second, from 2025 to 2026, was framed around "efficiency" and AI: Salesforce, Amazon, Meta, Oracle, HP and Accenture. Indian IT services rarely announce layoffs. TCS's 12,261 in July 2025 is the exception, and it explicitly denied an AI cause. Indian startup layoffs in 2025 were dominated by the real-money-gaming ban and shutdowns. In 2026, most of the rounds Inc42 lists cite AI.

### Cited Findings
- **Big Tech, first wave:**
  - Meta, Nov 2022: 11,000+ (13%) — [CNBC](https://www.cnbc.com/amp/2023/01/18/tech-layoffs-microsoft-amazon-meta-others-have-cut-more-than-60000.html)
  - Amazon, Jan 2023: 18,000+, plus 9,000 in Mar 2023 — [CNBC](https://www.cnbc.com/amp/2023/01/18/tech-layoffs-microsoft-amazon-meta-others-have-cut-more-than-60000.html)
  - Alphabet, 20 Jan 2023: 12,000 (about 6%) — [NPR](https://www.npr.org/2023/01/20/1150234270/google-layoffs-12000-jobs)
  - Microsoft, Jan 2023: 10,000 (about 5%), "refocuses its strategy on artificial intelligence and away from hardware" — [CBS](https://www.cbsnews.com/news/tech-layoffs-sector-google-recession-2023-02-07/)
  - Salesforce, Jan 2023: 10%. Counts conflict: CBS says about 7,300, PBS about 8,000 — [CBS](https://www.cbsnews.com/news/tech-layoffs-sector-google-recession-2023-02-07/)
- **2024:**
  - Intel, Aug: about 15,000 (15%). CEO memo: "Our revenues have not grown as expected".
  - Cisco: 4,000+ in Feb (5%) and 5,600 in Sep (7%).
  - Dell: about 6,000 (10-K).
  - SAP: 8,000 roles in restructuring.
  - IBM: undisclosed cuts. IBM had earlier outlined replacing up to 8,000 jobs with AI.
  - India: Swiggy about 400 (7%, pre-IPO), Byju's about 500, Ola Electric up to 500.
  — [TechCrunch](https://techcrunch.com/2024/12/31/a-comprehensive-archive-of-2024-tech-layoffs/)
- **2025:**
  - Microsoft: 6,000 in May ([Fortune](https://fortune.com/2025/05/13/microsoft-largest-mass-layoff-in-years/)) and about 9,000 in July, more than 15,000 for the year. The framing was "removing layers of management", not AI ([Fortune](https://fortune.com/2025/07/02/microsoft-layoffs-9000-ai/)).
  - Intel: plan to reach about 75,000 core employees by end-2025, from 99,500. That implies about 24,000 through layoffs and attrition ([SiliconANGLE](https://siliconangle.com/2025/07/24/intel-lay-off-15-more-staff-year-end-scale-back-foundry-investments/)).
  - Salesforce: support staff cut "from 9,000 heads to about 5,000, because I need less heads" (Benioff), with AI agents now handling about 50% of support ([NBC](https://www.nbcnews.com/business/business-news/salesforce-ceo-confirms-4000-layoffs-need-less-heads-ai-rcna228703)).
  - Amazon: 14,000 corporate roles in Oct, framed around AI reshaping work ([The Register](https://www.theregister.com/2025/10/28/amazon_14000_jobs_cut/)).
  - HP: 4,000–6,000 by FY2028, tied to AI productivity ([Gulf News](https://gulfnews.com/technology/ai-job-cuts-the-8-major-companies-replacing-humans-with-bots-1.500450587)).
- **2026:**
  - Amazon: 16,000 in Jan. CBS notes the memo "did not explicitly mention AI" ([CBS](https://www.cbsnews.com/news/ai-layoffs-2026-artificial-intelligence-amazon-pinterest)).
  - Meta: about 8,000 (10%) announced 23 Apr and effective 20 May. It also cancelled 6,000 open roles and moved 7,000 staff into AI workflow roles ([SiliconANGLE](https://siliconangle.com/2026/04/23/meta-cuts-10-staff-cancels-6000-open-roles-ai-efficiency-push/)).
  - Block: about 10,000 down to about 6,000. Pinterest: about 15%. Coinbase: 700. PayPal: about 4,760 over 2–3 years, unconfirmed. All four cite AI ([CBS](https://www.cbsnews.com/news/ai-layoffs-2026-artificial-intelligence-amazon-pinterest)).
  - Oracle: headcount down about 21,000 (about 13%) over its fiscal year. Its annual report says AI adoption "resulted, and may continue to result, in reductions to our workforce" ([IBTimes UK](https://www.ibtimes.co.uk/tech-industry-record-job-cuts-2026-1813332)).
  - Etsy: about 220 staff. The CEO said "these decisions weren't driven by AI" ([IBTimes UK](https://www.ibtimes.co.uk/tech-industry-record-job-cuts-2026-1813332)).
- **Indian IT services:**
  - TCS, July 2025: 12,261 (about 2%), mostly middle and senior roles. Krithivasan: "driven by where there is a skill mismatch" and "not because of AI giving some 20 percent productivity gains" ([Business Today](https://www.businesstoday.in/technology/news/story/tcs-slashing-jobs-this-year-ceo-krithivasan-says-ai-isnt-why-12000-employees-will-be-let-go-486518-2025-07-28)).
  - TCS headcount then fell 19,755 in Q2 FY26 (613,069 to 593,314). Of these, about 6,000 were "released" and the rest were attrition, with Rs 1,135 cr in severance. NITES alleges forced resignations ([The Wire](https://thewire.in/labour/tcs-sheds-nearly-20000-jobs-in-q2-surpassing-its-earlier-layoff-plan)).
  - Accenture: headcount down 11,419 in Jun–Aug 2025, with an $865m restructuring. Staff who cannot be reskilled will be "exited" ([YourStory](https://yourstory.com/ai-story/accenture-cuts-11000-jobs-ai-workforce-shift)).
  - Cognizant "Project Leap", 2026: an estimated 12,000–13,000 programme total, with no India figure confirmed ([Business Today](https://www.businesstoday.in/technology/news/story/tech-layoffs-in-india-in-2026-ai-push-and-restructuring-have-put-over-18000-jobs-at-risk-571087-2026-12-03)).
- **Oracle India:**
  - About 12,000 India roles in the round starting 31 Mar 2026. This is a press estimate; Oracle declined to comment ([Business Today](https://www.businesstoday.in/technology/story/oracle-lays-off-thousands-globally-india-cuts-may-reach-12000-523419-2026-03-31)).
  - A September round of about 3,000 hit India engineering and senior staff ([Business Today](https://www.businesstoday.in/technology/news/story/oracle-layoffs-hit-india-engineers-senior-employees-affected-as-cuts-spread-globally-555704-2026-09-15)).
  - Inc42 says about 15,000 India roles over 2026 ([Inc42](https://inc42.com/buzz/startup-workforce-reset-4000-jobs-gone-in-ai-adoption-business-resets-in-2026/)).
- **Indian startups, 2022–24:**
  - Byju's: more than 2,500 (about 5%) in Oct 2022. Inc42 says about 4,000 across subsidiaries.
  - Unacademy: about 1,000 in Apr 2022 and 350 in Nov 2022.
  - Both from [Business Today](https://www.businesstoday.in/amp/entrepreneurship/story/byjus-ola-cars24-meesho-which-start-up-has-cut-how-many-jobs-349793-2022-10-13).
  - Vedantu: 385, its fourth round ([FPJ](https://www.freepressjournal.in/education/more-blow-to-edtech-unicorns-as-vedantu-lays-off-385-employees)).
  - Swiggy: 380 in Jan 2023, citing macro conditions; the CEO called over-hiring "poor judgement" ([Entrackr](https://entrackr.com/2023/01/foodtech-company-swiggy-lays-off-380-employees/)).
  - ShareChat cut 20% and Dunzo 3% in Jan 2023 ([Business Today](https://www.businesstoday.in/technology/story/over-2000-employees-in-india-lost-their-jobs-in-the-past-one-week-366981-2023-01-21)).
  - Paytm: about 1,000 (about 10%) in Dec 2023, citing AI-led automation ([Business Today](https://www.businesstoday.in/latest/corporate/story/paytm-lays-off-over-1000-employees-impacting-10-of-its-headcount-report-410672-2023-12-25)).
- **Indian startups, 2025:** Inc42 lists 44 startups. About 37% of them shut down and about 46% restructured.
  - Ola Electric: 1,000+.
  - BluSmart: 800, after its operations were suspended.
  - Eternal/Zomato: 500–600 in support roles, with "non-performance" cited alongside the AI support platform.
  - Real-money gaming firms after the Online Gaming Act (assent 22 Aug 2025): Head Digital Works about 500 (about two-thirds of staff), Gameskraft 400+, Junglee 350, MPL about 60% of India staff, PokerBaazi 200, Zupee about 170, plus Probo and Hike shutting down.
  — [Inc42](https://inc42.com/buzz/a-year-of-pink-slips-9500-layoffs-among-indian-startups-in-2025/)
- **Indian startups, 2026:**
  - Livspace: 1,000 (about 12%), linked to AI agents.
  - Freshworks: about 500 (11%), linked to AI.
  - Flipkart: 400–500, from its performance review.
  - Swiggy Instamart: about 340.
  - Innovaccer: 340, moving to an "AI-native" company.
  - Spinny: 50 from product and tech, with "AI agents writing most code".
  - SuperOps, Acko, GoKwik, Apna Mart and Interview Kickstart all cite AI.
  - Krutrim cut 20–25 people, about half of what remained.
  — [Inc42](https://inc42.com/buzz/startup-workforce-reset-4000-jobs-gone-in-ai-adoption-business-resets-in-2026/)

### Inferences
- Stated reasons shift over time:
  - 2022–23: over-hiring, macro conditions and funding.
  - 2024: cost and profitability, with pre-IPO clean-ups at Swiggy and Ola.
  - 2025: regulation (the RMG ban, the BluSmart/SEBI action) and shutdowns in India; AI, "efficiency" and "layers" at big tech.
  - 2026: AI-first restructuring, across both big tech and Indian startups.
- The 2026 Indian startup rounds are mostly small (50–500) and concentrated in tech and product teams that are restructuring around AI. That is a qualitative change from the 2022 edtech mass layoffs, which hit sales and educators.

### Gaps
- No primary 8-K or press-release figures were fetched for big tech. Counts come from tier-1 press (B).
- No 2025–26 events were found for Google, Cisco, IBM, Dell or SAP-global with numbers, beyond small WARN notices. The table also lacks HCLTech, Tech Mahindra, LTIMindtree and Capgemini events: no 2026 company-level cut figures were found for them.
- No event-level data was found for Meesho (a figure of 251 in 2023 appears only in a roundup, not in a primary report) or for Dunzo's later wind-down.
- India impact for global big tech rounds is mostly undisclosed.

## 3. Fresher-specific harm (delayed onboarding, revoked or downgraded offers, assessment terminations)

### Takeaway
The harm to freshers in Indian IT shows up mainly as onboarding delays and assessment-based terminations, not as announced layoffs. The union-reported counts are large: about 30,000 delayed in 2022 and over 10,000 deferred in 2024. Company-confirmed figures are smaller: Wipro 452 (2023) and Infosys about 300 (Feb 2025) plus later batches, about 800 in total by press count.

### Cited Findings
- **Oct 2022:** Infosys, Wipro and Tech Mahindra delayed onboarding. NITES says about 30,000 were affected — [Business Today](https://businesstoday.in/latest/corporate/story/infosys-wipro-tech-mahindra-delay-onboarding-around-30000-it-professionals-impacted-says-nites-president-349224-2022-10-07)
- **Jan 2023:** Wipro confirmed 452 freshers terminated for "poor performance in internal assessments". An early report said 800. Wipro waived the Rs 75,000 training bond — [Business Standard](https://business-standard.com/article/companies/in-layoff-season-wipro-fires-452-freshers-on-performance-grounds-123012001344_1.html)
- **Feb 2023:** Wipro offered a reduced salary to more than 4,000 freshers assessed in Sep–Oct 2021 (per NITES) — [The Register](https://www.theregister.com/2023/02/22/wipro_freshers_pay_cuts/)
- **Jun 2024:** Infosys, Wipro and TCS deferred onboarding of more than 10,000 graduates, citing uncertainty in North America and Europe — [Business Today](https://www.businesstoday.in/technology/news/story/indian-it-giants-infosys-wipro-tcs-defer-onboarding-of-over-10000-fresh-graduates-433249-2024-06-14)
- **Infosys Mysuru trainees, 2025:**
  - Feb: about 300 by the company's count; NITES says about 700 ([People Matters](https://www.peoplematters.in/amp/news/performance-management/infosys-denies-700-layoffs-confirms-300-exit-of-trainees-instead-44281)).
  - 26 Mar: 30–45 ([Business Today](https://businesstoday.in/latest/corporate/story/further-to-the-announcement-infosys-lets-go-of-more-trainees-from-mysuru-campus-offers-alternative-roles-469599-2025-03-27)).
  - 18 Apr: 240 ([Business Today/Moneycontrol](https://www.businesstoday.in/amp/latest/corporate/story/infosys-lets-go-240-freshers-over-failed-assessments-offers-free-upskilling-support-report-472534-2025-04-18)). The News Minute reports 370 instead ([TNM](https://www.thenewsminute.com/news/infosys-continues-layoffs-despite-ongoing-probe-370-more-let-go)).
  - 29 Apr: 195. Business Today puts the cumulative total at about 800 since Feb ([Business Today](https://businesstoday.in/tech-today/news/story/infosys-layoffs-195-more-trainees-fired-at-infosys-mysuru-campus-474008-2025-04-29)).
- **Jan 2026:** NITES complained to the labour ministry about 250+ Wipro campus selects whose letters of intent did not disclose a possible indefinite delay — [Deccan Herald](https://www.deccanherald.com/amp/story/business%2Fcompanies%2Fit-union-flags-wipro-onboarding-delays-files-labour-ministry-complaint-over-250-freshers-left-waiting-3867092)
- **2025:** TCS delayed onboarding of 600+ lateral hires (not freshers). TCS says it will honour all offers — [Outlook Business](https://www.outlookbusiness.com/corporate/over-600-techies-left-in-limbo-as-tcs-delays-onboarding-indefinitely-complaint-filed-with-govt)

### Inferences
- For freshers, the dominant mechanism is that hiring is deferred or rationed: offers are delayed, downgraded, or ended through training assessments. Layoff trackers miss most of this, because they count announced job cuts among existing staff.
- Assessment-based exits cluster in demand troughs: Wipro in Jan 2023, during the deep slowdown, and Infosys in Feb–Apr 2025 after the big 2022 campus intake was finally onboarded. That suggests the assessments double as a capacity valve. This is an inference; the companies say performance was the cause.

### Gaps
- No company-confirmed total for deferred onboardings exists. All the large numbers come from NITES.
- No data was found on revoked (rather than delayed) offers at TCS, HCLTech, LTIMindtree or Cognizant.
- No fresher-specific counts were found for startups.

## 4. Patterns: sector and year mix, AI attribution and its credibility, attrition versus layoffs, link to funding and rates

### Takeaway
AI attribution rose sharply, from under 17k US cuts in 2023–24 combined to 54.8k in 2025 and 142k in Jan–Nov 2026 (about 21% of all US announced cuts). Independent analysts (Oxford Economics, Yale Budget Lab) judge a meaningful share of this to be "AI-washing". Indian IT services shed staff mainly through attrition that is not backfilled, together with fresher-hiring cuts. In FY24 the top three firms lost about 64k net without mass layoff announcements. Layoff waves track the 2022–23 rate shock and funding winter, with a lag.

### Cited Findings
- **Challenger AI-cited cuts (US):**
  - 2023–24 combined: 16,989 ([CFO.com](https://www.cfo.com/news/year-end-jobs-report-layoffs-shot-up-hiring-plans-are-modest-Challenger-Gray-Christmas/809647/)).
  - 2025: 54,836, or 4.5% of all cuts ([Challenger](https://www.challengergray.com/blog/2025-year-end-challenger-report-highest-q4-layoffs-since-2008-lowest-ytd-hiring-since-2010/)).
  - Jan–Nov 2026: 142,393, about 21%, up 160% on the same point in 2025.
  - Nov 2026: 20,992, or 28% of the month. "Market/economic conditions" was still the top reason at 25,107 (33%).
  — [CFO Dive](https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/)
- **Oxford Economics (7 Jan 2026):** about 55k AI-cited cuts against 245k for "market and economic conditions" in Jan–Nov 2025. Its comment: "We suspect some firms are trying to dress up layoffs as a good news story rather than bad news, such as past over-hiring". Productivity growth has decelerated, which is inconsistent with large-scale AI substitution — [Fortune](https://fortune.com/2026/01/07/ai-layoffs-convenient-corporate-fiction-true-false-oxford-economics-productivity/)
- **Yale Budget Lab (Martha Gimbel):** "it just doesn't seem like there's major macroeconomic effects here" — [Fortune](https://fortune.com/2026/02/02/ai-labor-market-yale-budget-lab-ai-washing/)
- **Credibility checks in the event panel:**
  - TCS explicitly denied AI. Analysts disagreed ([Business Today](https://www.businesstoday.in/technology/news/story/tcs-slashing-jobs-this-year-ceo-krithivasan-says-ai-isnt-why-12000-employees-will-be-let-go-486518-2025-07-28)).
  - Etsy denied AI ([IBTimes UK](https://www.ibtimes.co.uk/tech-industry-record-job-cuts-2026-1813332)).
  - Amazon's Jan 2026 memo did not mention AI ([CBS](https://www.cbsnews.com/news/ai-layoffs-2026-artificial-intelligence-amazon-pinterest)).
  - The Register points out that Salesforce's own study found GenAI agents succeeded on only 58% of single-step tasks, which weakens the claim behind its support cuts ([The Register](https://www.theregister.com/2025/09/02/salesforce_4000_jobs_ai)).
- **AI-cited share in this project's event panel** (a convenience sample, not representative):

  | Year | Events | AI-cited "yes" | "unclear" |
  |---|---|---|---|
  | 2022 | 5 | 0 | 0 |
  | 2023 | 11 | 1 | 1 |
  | 2024 | 12 | 0 | 1 |
  | 2025 | 33 | 7 | 2 |
  | 2026 | 38 | 17 | 4 |

  Among Indian startup rounds, 3 of 18 cited AI in 2025, when 8 rounds were driven by the RMG ban. In 2026 the figure was 9 of 16.
- **Attrition and hiring freezes rather than layoffs in Indian IT:**
  - FY24: TCS −13,249, Infosys −25,994 (its first decline since at least 2001), Wipro −24,516, Tech Mahindra −6,945, HCLTech +1,537 ([Business Standard](https://business-standard.com/amp/companies/news/infosys-fy24-headcount-declines-by-25-994-for-the-first-time-ever-124041801026_1.html); [BQ Prime](https://www.bloombergquint.com/business/64000-employees-exit-wipro-infosys-tcs-in-fy24); [Business Today](https://www.businesstoday.in/technology/news/story/top-5-indian-it-companies-lost-69167-employees-in-fy24-report-427193-2024-04-27)).
  - Firms "have not necessarily laid off employees but have reduced hiring to levels lower than the number of employees leaving" ([Entrepreneur India](https://india.entrepreneur.com/news-and-trends/indian-it-majors-lost-over-63000-employees-in-fy24/473004)).
  - FY26: the top five's net headcount fell 6,981 ([Business Today](https://www.businesstoday.in/technology/news/story/tech-layoffs-in-india-in-2026-ai-push-and-restructuring-have-put-over-18000-jobs-at-risk-571087-2026-12-03)).
  - TCS's Q2 FY26 fall of 19,755 included only about 6,000 involuntary "releases" ([The Wire](https://thewire.in/labour/tcs-sheds-nearly-20000-jobs-in-q2-surpassing-its-earlier-layoff-plan)).
  - Indian IT firms filed more US WARN notices in early 2026 (Infosys, HCLTech) ([DQ India](https://www.dqindia.com/news/ai-reshapes-onsite-model-as-indian-it-sees-rising-us-job-cuts-11733894)).
- **GCCs:**
  - 2025 layoffs: 5,500–6,500 (UnearthIQ), while net GCC hiring rose ([NewsBytes](https://www.newsbytesapp.com/news/business/indian-gccs-cut-6-000-jobs-in-2025-amid-global-slowdown/story)).
  - 2026 estimates range from 4,000–5,000 (3AI) to 25,000–30,000 (EIIRTrend), against a base of 2.4–2.5m GCC employees ([People Matters](https://www.peoplematters.in/news/strategic-hr/india-gcc-layoffs-estimates-range-from-5000-to-30000-as-ai-changes-hiring-priorities-52387)).
  - Closures: more than 25 in 2025 per Neovay ([Business Standard](https://www.business-standard.com/technology/tech-news/gccs-struggle-to-go-beyond-cost-arbitrage-in-ai-era-shows-data-126071401063_1.html)). AIM's tracker shows only 3 in 2026 (Opendoor, Cambium, Hy-Vee, about 600 people) plus 9 ownership changes ([AIM](https://analyticsindiamag.com/gcc/gccs-closed-or-sold-2026)).
  - Wells Fargo is consolidating its Chennai GCC into Bengaluru and Hyderabad ([YourStory](https://yourstory.com/2025/05/wells-fargo-chennai-gcc-closure-relocation-bengaluru-hyderabad)).
- **Funding and rates:**
  - The project already records the Fed hiking from 0.25% to 5.50% (Mar 2022 to Jul 2023), Indian startup funding falling from $42bn (2021) to $25bn (2022), and global VC falling from $462bn (2022) to $285bn (2023). See `data/raw/collection/global_events.csv`, row GE12.
  - Layoff peaks: layoffs.fyi 2023 at 262,735 ([TechCrunch via Yahoo](https://au.news.yahoo.com/comprehensive-archive-2023-tech-layoffs-120043860.html)); Inc42 India startups 2022–23 at about 17–18k a year ([Inc42](https://inc42.com/features/indian-startups-sacked-more-than-9000-employees-in-2024)).

### Inferences
- **AI attribution is rising but only partly credible.**
  - Hard evidence is strongest where a firm names a function and a mechanism: Salesforce support (9k to 5k), Spinny's tech team (225 to 175, with AI writing code), and Paytm's operations and lending roles.
  - It is weakest where AI appears only as a strategic theme during a cost reset: Oracle, Meta and Accenture are all spending heavily on AI capex, and the cuts help fund it.
  - The working classification for the report should be "AI-funded" (cuts that pay for AI capex) versus "AI-substituted" (work actually automated). Most big tech rounds from 2025 to 2026 look AI-funded.
- **Indian IT reduces staff quietly.** The tools are unannounced attrition, fewer fresher intakes, deferred onboarding and assessment exits. This means layoff trackers seriously understate harm to Indian entry-level workers. The best proxies are net headcount change and fresher intake, which the project already has in `india_it_gcc_startups.csv`.
- **The timing fits the rate shock.**
  - 2022–23 layoffs followed the 2022 rate hikes within 6–12 months.
  - India's startup layoffs peaked in the same window as the funding collapse.
  - 2024's decline came as hiring froze rather than through further cuts.
  - The 2025–26 rebound is not explained by rates (they were easing in the US), so it points to AI-capex reallocation and post-pandemic margin resets.
  - This is a descriptive alignment, not an estimated correlation. There are too few annual points for formal statistics.
- **For fresher hiring in India,** the relevant layoffs are IT services, GCCs and MNC India arms (TCS, Oracle, Cognizant, Accenture), not startups. These firms' cuts fall on middle and senior management, but they come with flat or falling fresher intakes, so the effect on entry-level workers shows up through hiring, not through firing.

### Gaps
- No NBER working paper or Federal Reserve note specifically on tech layoffs and AI attribution was found within the search budget. Only press summaries of Oxford Economics and Yale Budget Lab were found. A St. Louis Fed analysis is mentioned secondhand, but its findings were not retrieved.
- Challenger figures for 2023 and 2024 AI-cited cuts are only available combined (16,989).
- Tom's Hardware reports "nearly 80,000 tech layoffs in Q1 2026, almost 50% due to AI", but the article body could not be read, so the tracker and method are unknown. It is not added to the CSV.
- No sector-by-year breakdown from layoffs.fyi or TrueUp could be retrieved. The sector and segment shares in this project come from the convenience event panel only, and should be labelled that way.
- No India equivalent of Challenger's reason coding exists. The India AI share depends on Inc42's editorial selection.
