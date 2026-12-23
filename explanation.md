# What is happening to CS jobs in India, explained simply

*A 5-minute read. Every number links to its source or to our data. Facts are current to 22 December 2026. Anything about 2027 is a forecast.*

**New to the words?** A *fresher* is a new graduate in a first job. A *lakh* is 100,000 and a *crore* is 100 lakh. *LPA* is lakhs of rupees a year. *FY26* runs from April 2025 to March 2026. A *GCC* is a global company's own office in India.

## 1. The short version

For years, a CS degree in India worked like a conveyor belt. You graduated, a big IT company hired you in bulk from campus, trained you, and paid about ₹3–3.5 lakh a year. That belt has slowed sharply. The industry is still growing, but it has learned to grow **without hiring many freshers**.

- **The money went up.** Indian tech revenue rose from **$227bn to $315bn** between FY22 and FY26 ([NASSCOM, FY22](https://nasscom.in/sites/default/files/media_pdf/India-set-for-the-rising-techade-as-industry-revenues-soars-past-dollar-200-billion.pdf), [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf)).
- **Hiring went down.** The industry added about 450,000 net jobs in FY22 and about 135,000 in FY26 (same sources). TCS, Infosys, Wipro and HCLTech hired **227,000 freshers in FY22 and 83,244 in FY26**, a fall of 63% ([FY22](https://www.businesstoday.in/technology/story/the-top-4-tech-firms-hired-22-lakh-freshers-in-fy22-how-do-they-plan-to-tackle-attrition-332031-2022-05-02); FY26: [TCS](https://www.businesstoday.in/technology/story/tcs-sees-23000-drop-in-staff-hr-clarifies-reasons-behind-the-decline-525764-2026-04-15), [Infosys](https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w05.htm), [HCLTech](https://informistmedia.com/EquityWire/48836/HCL-Tech-mgmt-says-hiring-of-freshers-in-FY27-to-be-similar-to-FY26), [Wipro](https://www.deccanherald.com/business/companies/ai-impact-wipros-campus-hiring-gradually-comes-down-in-4-years-3970729)).
- **More graduates are coming.** Students enrolled in computer engineering went from 9.4 to **17.9 lakh** in four years ([AISHE, Ministry of Education](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf)). Graduates could go from 2.6 lakh in 2023-24 to about **4.4 lakh** in 2026-27 ([our forecast](data/forecasts/cs_graduate_supply_forecast.csv)).
- **So each job has more people after it.** For every 100 new computer engineers, those four firms hired 110 freshers in FY22 and about **27** in FY26 ([our calculation](data/processed/jobs_per_100_graduates.csv)). Other employers hire too, so read this as a direction, not as your odds.
- **Starting pay stood still.** At the big recruiters it has barely moved since 2008. After inflation it is worth **less than half** of what it was then ([People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362), [World Bank prices](https://data.worldbank.org/indicator/FP.CPI.TOTL?locations=IN)).

![Four charts: industry revenue is up, fresher hiring at the biggest firms is down, more computer engineers graduate, and starting pay buys less than half as much as in 2008](visualizations/summary/readme_dashboard.png)

## 2. How we got here

| When | What happened | What it meant for freshers | Source |
|---|---|---|---|
| **2010–2019: the steady belt** | Foreign companies sent work to India. TCS, Infosys and Wipro hired tens of thousands of freshers a year | Jobs were easy to get, but the pay was low and flat | [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) |
| **2020–2022: the boom** | Cheap loans, everyone moving online during COVID, and a rush of startup money ($42bn in 2021) | Record hiring, with about 450,000 net jobs in FY22. Firms fought over people | [NASSCOM, FY22](https://nasscom.in/sites/default/files/media_pdf/India-set-for-the-rising-techade-as-industry-revenues-soars-past-dollar-200-billion.pdf), [Inc42](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/) |
| **2022–2024: the bust** | Clients cut budgets, and firms had hired too many. US interest rates rose. Startup funding fell by about three quarters, back to its 2017–2020 level | In FY24 the biggest Indian IT firms shrank for the first time in about 20 years. Joining dates slipped by months | [Entrepreneur India](https://india.entrepreneur.com/news-and-trends/indian-it-majors-lost-over-63000-employees-in-fy24/473004) |
| **2025–2026: growth without hiring** | Firms earn more without adding many people. AI does routine coding and testing. GCCs expand, but want experience | Revenue grows 2.5 to 3 times faster than staff numbers. Fresher hiring stays low | [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) |

2026 brought another shock. A war in the Middle East closed the Strait of Hormuz, oil and prices jumped, and central banks in the US, Europe and India **raised interest rates again**. That makes 2027 harder.

It wasn't the first slump. Fresher hiring was cut in [2009](https://www.business-standard.com/article/companies/satyam-defers-joining-dates-of-9-000-freshers-109032400199_1.html) and again in [2017–18](https://thewire.in/economy/employee-addition-by-indian-information-technologys-big-4-drops-over-76), and it came back both times. [Every event, with sources](docs/TIMELINE_AND_BREAKS.md).

## 3. Is AI the reason?

**Partly. And not first.**

- The fall in fresher hiring began in **2022–23**, before companies were using AI widely. The likelier first causes are too much hiring in the boom and clients spending less. Interest rates rose at the same time, but the data can't show they caused it.
- The US shows the same order. Software job ads there peaked in February 2022 and were already **36% lower** when ChatGPT came out at the end of November ([Indeed](https://github.com/hiring-lab/job_postings_tracker)).
- Later, US firms that adopted AI ended up with about **9%** fewer juniors than similar firms ([Hosseini and Lichtinger](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf)). They hired fewer people instead of firing them. Senior jobs were not affected.
- For India, the best evidence is a [World Bank study](https://documents1.worldbank.org/curated/en/099520310212533663/pdf/IDU-1bf9cfe2-ce51-4c62-b46e-613807362ae4.pdf) of 28 million job ads, most of them Indian. After ChatGPT came out, entry-level ads for work AI can do a lot of, such as software development, grew **21% more slowly** than ads for work it barely touches, such as an electrician's. Senior roles saw no change. These are ads, not hires. (Until December 2026 this page said no such study existed. That was our mistake.)
- Job ads in IT services are flat, while **AI and machine learning ads grew 29% in 2026** ([Naukri via ANI](https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm)). Most of those want experience.

**In short:** AI has not killed computing work. It is taking over the routine junior tasks that freshers used to learn on.

## 4. Where the jobs are now

![How easily a fresher gets in, by sector](visualizations/sectoral/sector_chances.png)

- **Still hiring freshers:** IT services (fewer than before, but still the most), GCCs of banks and finance firms, consulting, entry-level cybersecurity and car software.
- **Growing, but mostly for experienced people:** GCCs in general, AI and machine learning, and the tech centres of health and drug companies.
- **In the headlines, but with few CS jobs:** chips, electronics factories, renewable energy, data centres and space. They mostly hire electronics or mechanical engineers and factory workers.
- **Shrunk:** education startups, real-money gaming (banned in August 2025) and fintech startups.
- **Doing very well:** trading firms, which pay ₹1–2.6 crore to a few dozen IIT students. At IIT Kharagpur, offers of ₹1 crore or more were under 3% of the total ([Business Today](https://www.businesstoday.in/latest/trends/photo/iit-placements-2026-a-rs9-crore-offer-but-crore-plus-packages-are-under-3-of-kharagpurs-offers-572006-2026-12-09)).

The market has **split in two**. A few people at the top are paid world prices. The large middle has flat pay, longer searches and more competition.

## 5. What 2027 probably looks like (forecast)

| | Bad case | **Most likely** | Good case | Source |
|---|---|---|---|---|
| Fresher hiring compared with 2026 | falls about 20% | **about flat (−5%)** | up about 10% | [our forecast](data/forecasts/scenarios_2027.csv) |
| Net jobs added by the industry, FY27 | about 30,000 | **about 90,000** | about 180,000 | [our forecast](data/forecasts/scenarios_2027.csv) |
| Freshers at the six largest Indian IT firms, FY27 (91,000 in FY26) | 64,000 | **80,000** | 92,000 | [our forecast](data/forecasts/firm_fresher_forecast.csv) |
| Starting pay after inflation | −6% | **−4%** | +2% | [our forecast](data/forecasts/scenarios_2027.csv) |

Some recruiters are more hopeful than we are. They expect 5 to 23% more freshers at IT firms in FY27 ([who expects what](reports/forecast_report_2027.md#2c-what-others-expect-added-22-december-2026)).

**What decides which one we get:**

- whether money keeps flowing into AI;
- whether interest rates keep rising;
- when the Strait of Hormuz reopens;
- whether the US–India trade deal takes effect.

**Dates to watch:**

- January 2027: TCS opens the results season.
- February 2027: NASSCOM's yearly review gives the first full hiring number for FY27.
- 13 May 2027: India's data protection law takes full effect, which should help security and compliance hiring.

## 6. What this means if you're a student

This part follows from the evidence above. For our own opinions, see [what we think](thinking.md).

1. **The degree alone no longer sorts you. Proof of skill does.** Projects, internships and offers that grow out of internships count most now.
2. **Learn to work with AI, not only to code.** Checking and fixing code that AI wrote, systems, security, and knowing an industry well are the parts AI isn't taking over.
3. **Look beyond IT services.** GCCs of banks, cybersecurity, consulting and car software are the most realistic other doors for freshers.
4. **Be realistic about pay.** The typical first job pays ₹3–4 LPA. The crore offers in the news are rare.
5. **Going abroad is getting harder.** US work visa rules are uncertain, Canada and Australia limit student numbers, and the UK cuts its post-study visa to 18 months from January 2027. Indian enrolment in US master's programmes fell 34% in 2025-26 ([Telangana Today, from Open Doors](https://telanganatoday.com/indian-enrolment-in-us-masters-programmes-drops-34-4)).
6. **Treat an offer as a plan, not a job, until you join.** Joining dates slip, and some offers are withdrawn. Keep applying until you have a date.

## 7. How sure are we?

- **Sure (HIGH):** revenue kept growing, staff numbers fell in FY24, and both startup funding and US software job ads collapsed.
- **Fairly sure (MODERATE):** how far fresher hiring and real pay fell, and that GCCs lean towards experienced people.
- **Not sure (LOW):** the exact 2027 numbers.
- **Nobody knows yet (INSUFFICIENT EVIDENCE):** whether AI or interest rates *caused* the fall in India.

We score our own work **3.1 out of 5**: honest reporting on patchy evidence. [How we got that score](evaluations/).

*Got a question? [191 short answers](Questions/). Want an opinion? [What we think](thinking.md). Want to help? Send your college's placement numbers: [CONTRIBUTING.md](CONTRIBUTING.md).*
