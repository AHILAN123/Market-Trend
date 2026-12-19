<!--
  NOTES FOR AHILAN (readers can't see these)
  - "ADD PHOTO" marks where a picture fits, with a chart that already exists.
  - "YOUR WORDS" marks where only you can write it. Delete the note when done.
  - If you change a number, change its [source number] too.
-->

# 2.27 lakh freshers to 83 thousand: what happened to CS jobs in India?

*By Ahilan Bhattacharya. Data till 18 December 2026. Anything about 2027 is a forecast, not a fact.*

Hello, Ahilan Bhattacharya here.

In FY22, four companies (TCS, Infosys, Wipro and HCLTech) hired **2.27 lakh freshers**. In FY26, the same four hired **83 thousand** [1]. That's 63% gone in four years.

And in those same four years, the industry's revenue went from $227bn to $315bn [2]. So the money came. The fresher jobs didn't.

I wanted to know where they went, with numbers and not vibes. This is what I found.

> **In a hurry? Go straight to what you need:**
>
> - Got a question, like "is 3.5 LPA okay?" or "will AI replace freshers?" **[Go here: 132 questions people actually asked](Questions/README.md)**, mostly on Quora, each with a 1-2 line answer.
> - Want the whole thing in 5 minutes? **[Read the simple version](explanation.md)**.
> - Don't believe me? Good. **[See how far you can trust this](evaluations/README.md)**.

## Why I did this

<!-- YOUR WORDS: 1-2 lines on the moment this idea came to you. A real moment beats any statistic here. -->

I kept coming back to one question: if companies only want experienced engineers and stop training freshers, **where do the next experienced engineers come from?**

The news says record revenue, new offices, AI creating jobs. Students say they can't find one. Both can't be true for the same people, right? So I checked.

## What I actually looked at

**15,600+ data points from 960+ sources**, across [21 sectors](sectors/README.md). Government surveys, college data, company results, job portals, startup funding, layoffs, plus world data to compare with. Every source gets a grade from A (government data, company filings) to D (unverified, so I don't build on it). [Here's exactly what the dataset has](dataset_release/README.md#what-this-dataset-is-in-plain-words).

## How it used to be

From 2010 to 2019 the deal was simple. Foreign companies sent work to India, and the big IT firms hired freshers in bulk from campus and trained them. The pay was low (TCS paid ₹3.1 lakh in 2008 [3]), but you mostly got in.

It did break sometimes. In 2009, Satyam made 9,000 freshers wait to join. In 2017-18, TCS added 7,775 people, down from 33,380 the year before [4]. Both times, hiring came back.

Then 2020 to 2022 happened. Everything went online, Indian startups raised $42bn in 2021 alone [5], and the industry added a record 4.5 lakh people in one year [2]. **That was the peak, and it was not normal.**

## How it is now

![Freshers hired by the largest firms](visualizations/india/top_firms_fresher_hiring.png)

See the left side. FY26 is roughly where FY21 was, before the boom. So one honest way to read this is that the party ended. But here's the catch: **the number of students didn't go back.**

Computer engineering enrolment went from 9.4 lakh to **17.9 lakh** in four years [6]. About 2.6 lakh graduated in 2023-24. By 2026-27, I expect around [**4.4 lakh**](reports/forecast_report_2027.md) (somewhere between 3.7 and 4.5).

![Computer engineering students and graduates](visualizations/india/cs_supply_wave.png)

Same seats as before the boom, way more people standing in line. That's the whole problem in one line.

And pay? The big recruiters still start freshers at ₹3 to 3.4 lakh [3]. Almost the same number as 2008. After inflation, that's about **55% less than in 2010**.

<!-- ADD PHOTO: salary then vs now. A simple one you make yourself will work best. Data: data/processed/fresher_salary_real.csv -->

It also hurts in ways that never show up as "layoffs". Joining dates get pushed. IITs penalised 22 companies after 150+ offers weren't honoured [7]. Among engineering graduates aged 22 to 24, **29 to 36% of those looking for work don't have it** [8].

## The positives

It's not all bad, I mean it.

- Global companies' own offices in India (GCCs) grew from 19 lakh to **23.6 lakh people** in two years [9].
- AI/ML job posts went up **29% in 2026** [10].
- IT services, banking tech, consulting, entry-level security and automotive software still take freshers.
- The top is booming. In December 2026, one IIT Kharagpur student got an offer of about **₹9 crore** [11].

<!-- ADD PHOTO: visualizations/india/ai_ml_vs_it_postings.png -->

## The negatives

- That ₹9 crore is not "the market". At the same campus, only **33 of 1,200+ offers** crossed ₹1 crore [11].
- Most of the new jobs want **experience**. By one staffing firm's count, freshers went from 28% of GCC hiring to 15% in a year [12].
- AI is eating the routine junior work. In the US, firms that adopted AI ended up with about **9% fewer juniors** than similar firms, while senior jobs didn't change [13]. I found no such study for India, so anyone telling you "AI took your job" here is guessing.
- Going abroad got harder too. Indian enrolment in US master's programmes fell 34% in 2025-26 [14].

## So what happens in 2027?

I added up what each big IT firm has said and already done. The six largest hired about 91,000 freshers in FY26. For FY27 I get about **80,000** (64,000 if it goes badly, 92,000 if it goes well). [The full forecast is here](reports/forecast_report_2027.md), and I'll check it against what really happens.

**No version of this brings back 2022.**

## So what do you do?

The degree isn't the ticket anymore. My honest read is that the safer side is the work AI is still bad at: checking and fixing AI-written code, systems, security, or really knowing one field like banking.

Most of us are not getting the crore offer. Most of us are in the middle, with flat pay and longer waits. So plan for the middle, and not for the headline.

<!-- YOUR WORDS: what are you doing differently after seeing this? One line. -->

Still have a doubt? **[It's probably answered here](Questions/README.md)**. And where the data has no answer, it says so.

## Why would you believe this?

Don't, blindly. I used AI agents to collect and crunch this, which is exactly why every number has a link you can open.

- When sources disagreed, I wrote it down. There are [20 such cases](evaluations/contradictory_evidence_register.csv), with how I handled each.
- That famous "6 lakh to 1.2 lakh freshers" number? It comes from [one staffing firm](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21) that hasn't published its method. So I used the companies' own numbers.
- I was wrong on the way too. With 5 years of data, US interest rates explained the startup crash almost perfectly. With 9 years, the link mostly vanished.
- The project gives itself **3.1 out of 5**. Not 5. There are real gaps.

## Where it could be wrong

- **Hiring counts** cover everyone each firm hired, in India and abroad, from all degrees and not just CS.
- **Revenue:** NASSCOM changed how it counts the industry around FY25, so trust the direction more than the exact growth.
- **Colleges:** most placement data is from IITs and ranked colleges. Tier-3 is almost invisible, and that's where most of the worry is.
- **The questions** lean heavily on Quora. I couldn't read Reddit or X.

## How this works, and how you can use it

Every figure sits in a table with its link, grade and date. A script checks the tables, makes the charts and runs the forecast, and anyone can rerun it. Change my assumptions, or add your own college.

| You want | Go here |
|---|---|
| An answer to your question | [Questions](Questions/README.md) |
| What happened, year by year | [Timeline of 75 events](docs/TIMELINE_AND_BREAKS.md) |
| Which sectors take freshers | [21 sector pages](sectors/README.md) |
| The raw data | [Open dataset](dataset_release/README.md), free to use |
| To help | [How to contribute](CONTRIBUTING.md) |

**One thing I need from you:** your college's placement numbers. Totals only, no names. That's the biggest hole in all of this, and no company is going to fill it for us.

It's all open: **[github.com/AHILAN123/Market-Trend](https://github.com/AHILAN123/Market-Trend)**. Found a mistake? Tell me, I'll fix it.

## References

| # | What | Source |
|---|---|---|
| 1 | Freshers hired, firm by firm | [FY22](https://www.businesstoday.in/technology/story/the-top-4-tech-firms-hired-22-lakh-freshers-in-fy22-how-do-they-plan-to-tackle-attrition-332031-2022-05-02); FY26: [TCS](https://www.businesstoday.in/technology/story/tcs-sees-23000-drop-in-staff-hr-clarifies-reasons-behind-the-decline-525764-2026-04-15), [Infosys](https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w05.htm), [HCLTech](https://informistmedia.com/EquityWire/48836/HCL-Tech-mgmt-says-hiring-of-freshers-in-FY27-to-be-similar-to-FY26), [Wipro](https://www.deccanherald.com/business/companies/ai-impact-wipros-campus-hiring-gradually-comes-down-in-4-years-3970729) |
| 2 | Industry revenue and net hiring | [NASSCOM 2026](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf), [Business Standard 2022](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html) |
| 3 | Starting pay, 2008 and 2026 | [People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362); inflation from the [World Bank](https://data.worldbank.org/indicator/FP.CPI.TOTL?locations=IN) |
| 4 | Earlier hiring cuts | [Business Standard, 2009](https://www.business-standard.com/article/companies/satyam-defers-joining-dates-of-9-000-freshers-109032400199_1.html), [The Wire, 2018](https://thewire.in/economy/employee-addition-by-indian-information-technologys-big-4-drops-over-76) |
| 5 | Startup funding | [Inc42](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/) |
| 6 | Computer engineering students | [AISHE, Ministry of Education](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf) |
| 7 | Offers not honoured | [Business Today](https://www.businesstoday.in/jobs/story/oracle-among-22-firms-facing-2-year-ban-from-iit-campus-placements-over-revoked-offers-report-558027-2026-09-26) |
| 8 | Unemployment, engineering graduates | [Avanti Fellows, from the government's PLFS survey](https://docs.avantifellows.org/analyses/plfs/entry/engineering/) |
| 9 | GCC staff | [NASSCOM-Zinnov via NewsBytes](https://www.newsbytesapp.com/news/business/nasscom-zinnov-gccs-in-india-employ-236-million-plan-35-million-by-2030/tldr) |
| 10 | AI/ML job posts, 2026 | [ANI, from Naukri JobSpeak](https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm) |
| 11 | Crore offers at IIT Kharagpur | [Business Today](https://www.businesstoday.in/latest/trends/photo/iit-placements-2026-a-rs9-crore-offer-but-crore-plus-packages-are-under-3-of-kharagpurs-offers-572006-2026-12-09) |
| 12 | Fresher share of GCC hiring | [Quess via Business Standard](https://www.business-standard.com/economy/news/freshers-lose-ground-as-shorter-job-tenures-gain-traction-in-india-report-126081901290_1.html) |
| 13 | AI and junior jobs in the US | [Hosseini and Lichtinger, 2026](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf) |
| 14 | US master's enrolment | [Telangana Today, from Open Doors](https://telanganatoday.com/indian-enrolment-in-us-masters-programmes-drops-34-4) |
| | Everything else | [Full source list](research/source_registry/source_registry.csv), [credible sources by topic](docs/SOURCES.md) |
