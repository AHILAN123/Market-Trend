# What is happening to CS jobs in India, explained simply

*A 5-minute read. Every number links back to the data in this repo. Facts are current to 22 Dec 2026; anything about 2027 is a forecast.*

## 1. The short version

For twenty years, a CS degree in India worked like a conveyor belt. You graduated, a big IT services company hired you in bulk from campus, trained you, and paid about ₹3–3.5 lakh a year. That belt has slowed sharply. The industry is still growing, but it has learned to grow **without hiring many freshers**.

- Indian tech revenue rose from **$227bn to $315bn** between FY22 and FY26 ([NASSCOM, FY22](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html), [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf)).
- Yearly net hiring fell from **~450,000 to ~135,000** over the same years (same sources).
- TCS, Infosys, Wipro and HCLTech hired **227,000 freshers in FY22 and 83,244 in FY26**, a fall of 63% ([FY22](https://www.businesstoday.in/technology/story/the-top-4-tech-firms-hired-22-lakh-freshers-in-fy22-how-do-they-plan-to-tackle-attrition-332031-2022-05-02); FY26: [TCS](https://www.businesstoday.in/technology/story/tcs-sees-23000-drop-in-staff-hr-clarifies-reasons-behind-the-decline-525764-2026-04-15), [Infosys](https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w05.htm), [HCLTech](https://informistmedia.com/EquityWire/48836/HCL-Tech-mgmt-says-hiring-of-freshers-in-FY27-to-be-similar-to-FY26), [Wipro](https://www.deccanherald.com/business/companies/ai-impact-wipros-campus-hiring-gradually-comes-down-in-4-years-3970729)).
- Starting pay at the big recruiters has barely moved since 2010. After inflation, it's worth **less than half** of what it was in 2010 ([People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362), [World Bank prices](https://data.worldbank.org/indicator/FP.CPI.TOTL?locations=IN)).
- Meanwhile more graduates are coming. Computer engineering enrolment went from 9.4 to **17.9 lakh** in four years ([AISHE, Ministry of Education](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf)). Graduates could go from 2.6 lakh (2023-24) to about **4.4 lakh** in 2026-27 ([our forecast](data/forecasts/cs_graduate_supply_forecast.csv)).

## 2. How we got here: four phases

| Phase | What happened | What it did to freshers | Source |
|---|---|---|---|
| **2010–2019: the steady belt** | Global companies outsourced to India; TCS, Infosys and Wipro hired tens of thousands of freshers a year | Mass hiring, flat pay. Getting a job was easy, but the pay was low | [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) |
| **2020–2022: the boom** | Near-zero interest rates, the shift to digital during COVID, a startup funding bubble ($42bn in 2021) | Record hiring (~450k net in FY22), high attrition, bidding wars | [NASSCOM, FY22](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html), [Inc42](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/) |
| **2022–2024: the bust** | Client budget cuts, over-hiring unwound, US rates rose, startup funding −75% from its 2021 spike (back to about its 2017–2020 level) | FY24 saw the first headcount fall at the top IT firms in ~20 years; offers deferred for months | [Entrepreneur India](https://india.entrepreneur.com/news-and-trends/indian-it-majors-lost-over-63000-employees-in-fy24/473004) |
| **2025–2026: grow without hiring** | Firms push "non-linear" growth; AI handles routine coding and testing; GCCs expand but want experience | Revenue grows 2.5–3× faster than headcount; fresher hiring stays low | [NASSCOM](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf) |

2026 added another shock. A Middle East war closed the Strait of Hormuz, oil and inflation jumped, and the US Fed, the ECB and India's RBI all **raised interest rates again**. That makes 2027 harder.

It also wasn't the first time. Fresher hiring was cut in [2009](https://www.business-standard.com/article/companies/satyam-defers-joining-dates-of-9-000-freshers-109032400199_1.html) and again in [2017–18](https://thewire.in/economy/employee-addition-by-indian-information-technologys-big-4-drops-over-76), and it recovered both times. See [every event and break, with sources](docs/TIMELINE_AND_BREAKS.md).

## 3. Is AI the reason?

**Partly. And not first.**

- India's fresher collapse began in **2022–23**, before companies were using AI at scale. The more likely first causes are over-hiring in the boom and weak client demand. Interest rates rose at the same time, but the data can't show they caused it.
- In the US, firms that adopted AI ended up with about **9%** fewer **juniors** than similar firms ([Hosseini and Lichtinger](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf)). They did it by hiring fewer people, not by layoffs, and senior jobs were unaffected.
- For India, the best evidence is a [World Bank study](https://documents1.worldbank.org/curated/en/099520310212533663/pdf/IDU-1bf9cfe2-ce51-4c62-b46e-613807362ae4.pdf) of 28 million job ads, most of them Indian. After ChatGPT came out, ads for entry-level jobs as exposed to AI as a software developer's grew **21% more slowly** than ads for jobs as exposed as an electrician's. Senior roles saw no change. These are ads, not hires. (Until December 2026 this page said no such study existed. That was our mistake.)
- IT services job postings are flat while **AI/ML postings grew +29% in 2026** ([Naukri via ANI](https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm)), and those AI/ML roles mostly want experience.

**Bottom line:** AI isn't eliminating computing work. It's eliminating the *routine junior tasks* freshers used to learn on.

## 4. Where the jobs are now

- **Still hiring freshers:** IT services (fewer, but still the largest volume), banking and finance tech centres (GCCs), consulting firms, entry-level cybersecurity (SOC analyst) and automotive software.
- **Growing, but for experienced people:** GCCs in general, AI/ML roles, healthcare and pharma tech centres.
- **Big headline growth but few CS jobs:** semiconductors, electronics manufacturing, renewable energy, data centres, space. These mostly hire ECE, mechanical or blue-collar workers.
- **Shrunk:** EdTech, real-money gaming (banned in Aug 2025) and fintech startups.
- **The top tier is booming:** quant and HFT firms pay ₹1–2.6 crore to a few dozen IIT students. At IIT Kharagpur, offers of ₹1 crore or more were under 3% of the total ([Business Today](https://www.businesstoday.in/latest/trends/photo/iit-placements-2026-a-rs9-crore-offer-but-crore-plus-packages-are-under-3-of-kharagpurs-offers-572006-2026-12-09)).

The market has **split in two**. A small, globally priced top tier keeps getting richer. The large middle faces flat pay, longer job searches and more competition.

## 5. What 2027 probably looks like (forecast)

| | Bad case | **Most likely** | Good case | Source |
|---|---|---|---|---|
| Fresher hiring vs 2026 | falls ~20% | **about flat (~−5%)** | up ~10% | [our forecast](data/forecasts/scenarios_2027.csv) |
| Industry net hiring (FY27) | ~30k | **~90k** | ~180k | [our forecast](data/forecasts/scenarios_2027.csv) |
| Six largest IT firms, freshers (FY27, was 91k) | 64k | **80k** | 92k | [our forecast](data/forecasts/firm_fresher_forecast.csv) |
| Real starting pay | −6% | **−4%** | +2% | [our forecast](data/forecasts/scenarios_2027.csv) |

**What decides which case happens:**
- whether AI investment keeps flowing;
- whether interest rates keep rising;
- when the Strait of Hormuz reopens;
- whether the US–India trade deal takes effect.

**Dates to watch:**
- January 2027: TCS results open the reporting season.
- February 2027: NASSCOM's annual review gives the first full-year FY27 hiring number.
- 13 May 2027: India's data protection law takes full effect, which helps security and compliance hiring.

## 6. What this means if you're a student

This part is based on the evidence above. For our own opinions, see [what we think](thinking.md).

1. **The degree alone no longer sorts you; proof of skill does.** Projects, internships and pre-placement offers are now the main signals.
2. **Learn to work *with* AI, not just to code.** Debugging and reviewing AI-written code, systems and security work, and domain knowledge are the tasks AI isn't absorbing.
3. **Look beyond IT services.** Banking and finance GCCs, cybersecurity, consulting and automotive software are the most realistic alternatives for freshers.
4. **Be realistic about pay.** The typical first job pays ₹3–4 LPA; the headline crore offers are rare outliers.
5. **Going abroad is harder in 2026:** uncertain US H-1B rules, Canada and Australia student caps, and a shorter UK post-study visa. Indian enrolment in US master's programmes fell 34% in 2025-26 ([Telangana Today, from Open Doors](https://telanganatoday.com/indian-enrolment-in-us-masters-programmes-drops-34-4)).
6. **Treat an offer as a plan, not a job, until you join.** Joining dates slip, and some offers are withdrawn. Keep applying until you have a date.

## 7. How sure are we?

- **Sure (HIGH):** revenue kept growing, headcount fell in FY24, startup funding collapsed, and US junior postings fell.
- **Fairly sure (MODERATE):** the size of the fresher fall, the real pay decline, and GCC growth skewing to experienced hires.
- **Not sure (LOW):** the exact 2027 numbers.
- **Unknown (INSUFFICIENT EVIDENCE):** whether AI or interest rates *caused* the Indian decline.

The project's own quality score is **3.1 / 5**: honest reporting on a patchy evidence base. Details are in [evaluations/](evaluations/).

*Got a question? [189 short answers](Questions/). Want an opinion? [What we think](thinking.md). Want to help? Send your college's placement numbers: [CONTRIBUTING.md](CONTRIBUTING.md).*
