<!--
  NOTES FOR AHILAN (readers can't see these)
  - This file is the master copy. Edit here, then run:  python scripts/build_blog.py ~/ahilan123.github.io
    That checks the numbers against the data and rebuilds blog.html.
  - "YOUR WORDS" marks where only you can write it. Delete the note when done.
  - To add a photo, copy one of the picture blocks below (picture line, then the caption in *stars*).
-->

# 2.27 lakh freshers to 83 thousand: what happened to CS jobs in India?

*By Ahilan Bhattacharya. Data till 22 December 2026. Anything about 2027 is a forecast, not a fact.*

Hello, Ahilan Bhattacharya here.

In FY22, four companies (TCS, Infosys, Wipro and HCLTech) hired **2.27 lakh freshers**. In FY26, the same four hired **83 thousand** [1]. That's 63% gone in four years.

And in those same four years, the industry's revenue went from $227bn to $315bn [2]. So the money came. The fresher jobs didn't.

I wanted to know where they went, with numbers and not vibes. This is what I found.

> **In a hurry? Go straight to what you need:**
>
> - Got a question, like "is 3.5 LPA okay?" or "will AI replace freshers?" **[Go here: 191 questions people actually asked](Questions/README.md)**, mostly on Quora, each with a 1-2 line answer.
> - Want the whole thing in 5 minutes? **[Read the simple version](explanation.md)**.
> - Don't believe me? Good. **[See how far you can trust this](evaluations/README.md)**.

## The short version

| | At the peak (FY22) | Now (FY26) |
|---|---|---|
| Freshers hired by the big four [1] | 2.27 lakh | **83 thousand** |
| Jobs the whole industry added in the year [2] | 4.5 lakh | **1.35 lakh** |
| Industry revenue [2] | $227bn | **$315bn** |
| Computer engineering graduates a year [6] | 2.2 lakh (2021-22) | **2.6 lakh** (2023-24), heading for 4.4 lakh |
| Starting pay at the big recruiters [3] | about ₹3.6 lakh | **₹3 to 3.4 lakh** |

More money, more graduates, fewer seats, same pay. Everything below is just me explaining this table.

# Part 1: The story

## Why I did this

<!-- YOUR WORDS: 1-2 lines on the moment this idea came to you. A real moment beats any statistic here. -->

I kept coming back to one question: if companies only want experienced engineers and stop training freshers, **where do the next experienced engineers come from?**

([My honest guess is here](thinking.md#3-firms-are-creating-their-own-shortage).)

The news says record revenue, new offices, AI creating jobs. Students say they can't find one. Both can't be true for the same people, right? So I checked.

## What I actually looked at

**16,200+ data points from 1,010+ sources**, across [21 sectors](sectors/README.md):

- **India:** government labour surveys, college data, RBI, company results, job portals, startup funding, layoffs.
- **World:** IMF, World Bank, ILO and the US Fed, to see what is an India problem and what is everyone's problem.

Every source gets a grade from A (government data, company filings) to D (unverified, so I don't build on it). [Here's exactly what the dataset has](dataset_release/README.md#what-this-dataset-is-in-plain-words).

## How it used to be

From 2010 to 2019 the deal was simple. Foreign companies sent work to India, and the big IT firms hired freshers in bulk from campus and trained them. The pay was low (TCS paid ₹3.1 lakh in 2008 [3]), but the door was wide open.

It did break sometimes. In 2009, Satyam made 9,000 freshers wait to join. In 2017-18, TCS added 7,775 people, down from 33,380 the year before [4]. Both times, hiring came back.

Then 2020 to 2022 happened. Everything went online, Indian startups raised $42bn in 2021 alone [5], and the industry added a record 4.5 lakh people in one year [2]. **That was the peak, and it was not normal.**

## How it broke

1. **2022 to 2024, the hangover.** Clients cut budgets and firms realised they had hired too many. TCS, Infosys and Wipro together lost 63,759 people in FY24 [15].
2. **2023 onward, growing without hiring.** A 1% rise in revenue used to bring about 0.7% more staff. Now it brings [about 0.4%](docs/TIMELINE_AND_BREAKS.md).
3. **2025 onward, AI.** It started taking the routine junior work, the same work freshers used to learn on.

That's the order things happened in. It's not proof of what caused what. [All 75 events are here, with dates and sources](docs/TIMELINE_AND_BREAKS.md).

# Part 2: Where we are now

## The jobs

[![Freshers hired by TCS, Infosys, Wipro and HCLTech, FY21 to FY26](visualizations/blog/freshers-hired.png)](visualizations/india/top_firms_fresher_hiring.png)
*FY22 was the odd one out. Click for the full chart.*

Look at FY21 and FY26. At these four firms, we are roughly back to where we were before the boom. So one honest way to read this is that the party ended. But here's the catch: **the number of students didn't go back.**

## The students

Computer engineering enrolment went from 9.4 lakh to **17.9 lakh** in four years [6]. About 2.6 lakh graduated in 2023-24. By 2026-27, I expect around [**4.4 lakh**](reports/forecast_report_2027.md) (somewhere between 3.7 and 4.5).

[![Computer engineering graduates a year, rising to a forecast 4.4 lakh in 2026-27](visualizations/blog/graduates.png)](visualizations/india/cs_supply_wave.png)
*The line of people gets longer every year. Click for the full chart, with enrolment.*

About the same seats as before the boom, way more people standing in line. In FY22 these four firms took in 110 freshers for every 100 new computer engineers. In FY26 it was **27** ([the chart](visualizations/india/jobs_per_100_graduates.png)). That's the whole problem in one line. And of all the Indian trends I tested, this jump in students is the only one that passes a [strict statistical test](docs/TIMELINE_AND_BREAKS.md).

## The pay

[![TCS fresher pay in 2008 and 2026, on paper and after inflation](visualizations/blog/pay.png)](visualizations/india/fresher_salary_real_vs_nominal.png)
*Same number on the offer letter, less than half the value. Click for the full chart.*

The big recruiters still start freshers at ₹3 to 3.4 lakh [3]. Almost the same number as 2008. After inflation, it's worth **less than half of what it was back then**.

## Your college still matters, mostly for pay

Colleges ranked 1 to 10 report a typical package of **₹19.5 lakh**. Colleges ranked 151 to 200 report **₹4 lakh** [17]. The share of students they say they placed differs much less. Colleges report these numbers themselves, and most tier-3 colleges don't report at all.

## The part that never shows up as "layoffs"

- **Waiting.** In 2024, a union complaint counted about 2,000 Infosys recruits still waiting to join, some for two years [16].
- **Offers that vanish.** IITs penalised 22 companies after 150+ offers weren't honoured [7].
- **No job at all.** Among engineering graduates aged 22 to 24, **29 to 36% of those looking for work don't have it** [8].
- **A degree doesn't protect you here.** In India, 13.5% of people with advanced education are unemployed, against 4.2% of everyone. In the US it's the other way round: 2.6% against 4.0% [18].

# Part 3: The good, the bad and the AI question

## The positives

It's not all bad, I mean it.

- Global companies' own offices in India (GCCs) grew from 19 lakh to **23.6 lakh people** in two years [9].
- AI/ML job posts went up **29% in 2026** [10].
- Hiring was cut in 2009 and in 2017-18, and it came back both times.
- The top is booming. In December 2026, one IIT Kharagpur student got an offer of about **₹9 crore** [11].

## The negatives

- That ₹9 crore is not "the market". At the same campus, only **33 of 1,200+ offers** crossed ₹1 crore [11].
- Most of the new jobs want **experience**. By one staffing firm's count, freshers went from 28% of GCC hiring to 15% in a year [12].
- Going abroad got harder too. Indian enrolment in US master's programmes fell 34% in 2025-26 [14], and Canadian study permits for Indians halved in 2025 [19].

## So is AI the reason?

Partly. And not first.

Fresher hiring started falling in 2022-23, before companies were using AI widely. Even in the US, software job ads were already down **36%** from their peak when ChatGPT came out [21]. But it is eating the routine junior work now. In the US, firms that adopted AI ended up with about **9% fewer juniors** than similar firms, while senior jobs didn't change [13].

For India, the World Bank went through 28 million job ads, mostly Indian [20]. After ChatGPT came out, entry-level ads for work AI can do a lot of, like software development, grew **21% slower** than ads for work it barely touches, like an electrician's. Senior roles didn't change. But those are ads, not hires, so anyone who tells you exactly how many jobs AI took here is guessing.

## And is a green GitHub worth it?

I checked. I took a random sample of public GitHub accounts from India (only totals, no names). In 2026, **72% of the people who call themselves software engineers had some activity. For students it was 51%** [22].

So there's a gap, but more than a quarter of the engineers show nothing at all. And a full graph means less now, because AI agents start over 40% of the pull requests on GitHub [23]. Two projects you can actually explain will do more for you than a wall of green squares.

## Where freshers can still get in

| Sector | Chances for a fresher | The catch |
|---|---|---|
| [IT services](sectors/it_services/README.md) | Most seats by far | Low, flat pay |
| [Banks' tech centres](sectors/banking_fintech/README.md) | Medium to high | Fintech startups are flat |
| [Consulting](sectors/consulting/README.md) | Medium to high | Intake is roughly flat |
| [Cybersecurity](sectors/cybersecurity/README.md) | Medium, through security monitoring jobs | The shortage is easing |
| [Cars and EVs](sectors/automotive_ev/README.md) | Medium | Engineering firms are cautious |
| [AI](sectors/artificial_intelligence/README.md) | Low to medium | Most posts want experience |
| [Chips](sectors/semiconductors/README.md) | Low to medium | Mostly for electronics students |

These ratings are judgement based on evidence, not a measurement. [All 21 sectors are here](sectors/README.md).

# Part 4: What comes next

## So what happens in 2027?

I added up what each big IT firm has said and already done. The six largest Indian ones hired about 91,000 freshers in FY26. For FY27, I get about **80,000**.

[![Freshers at the six largest Indian IT firms: FY26 actual and three FY27 forecasts](visualizations/blog/forecast.png)](visualizations/india/top_firms_fresher_hiring.png)
*My forecast for April 2026 to March 2027. Click for the firm-by-firm version.*

| In 2027 | If it goes badly | Most likely | If it goes well |
|---|---|---|---|
| Freshers at the six largest Indian IT firms | 64,000 | **80,000** | 92,000 |
| Jobs added by the whole industry | 31,000 | **93,000** | 179,000 |
| Starting pay after inflation | down 6% | **down 4%** | up 2% |

**No version of this brings back 2022.** I'm fairly unsure about the exact numbers, and I'd rather say that than pretend. [The full forecast is here](reports/forecast_report_2027.md). There are also [eight predictions with odds on them](thinking.md#9-our-bets-for-2027), and I'll check every one against what really happens. The first test is January 2027, when TCS reports its results.

## So what do you do?

The degree isn't the ticket anymore. This part is my reading of the evidence, not a formula:

- **First or second year:** the decisive moment is moving earlier. At top colleges, companies now pick a lot of people through third-year summer internships. Use this time to build something you can show.
- **Final year:** don't wait only for campus. National tests like TCS NQT put everyone through the same exam, and the score decides the pay track.
- **Already have an offer:** treat it as a plan, not a job, until you join. Keep applying till you have a date.
- **Everyone:** get good at what AI is still bad at. Checking and fixing AI-written code, systems, security, or really knowing one field like banking.

Most of us are not getting the crore offer. Most of us are in the middle, with flat pay and longer waits. So plan for the middle, and not for the headline.

<!-- YOUR WORDS: what are you doing differently after seeing this? One line. -->

## Five questions everyone asks

**Is CS still worth it?** It can be, but the degree alone no longer gets you hired.

**Is 3.5 LPA okay for a fresher?** It's normal at the big recruiters, where ₹3 to 4.5 lakh is typical.

**Can a company cancel my campus offer?** Yes, it happens even at IITs.

**Is testing still a safe place to start?** It's one of the riskier ones. Junior testing and first-line support are among the jobs most exposed to automation.

**When will mass hiring come back?** Not soon, on my forecast. Even the good case for FY27 is 92,000 at six firms. In FY22, just four of them hired 2.27 lakh.

**[The other 186, with sources, are here](Questions/README.md)**. Where the data has no answer, it says so.

# Part 5: Can you trust this?

## Why would you believe me?

Don't, blindly. I used AI agents to collect and crunch this, which is exactly why every number has a link you can open.

- When sources disagreed, I wrote it down. There are [23 such cases](evaluations/contradictory_evidence_register.csv), with how I handled each.
- That famous "6 lakh to 1.2 lakh freshers" number? It comes from [one staffing firm](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21) that hasn't published its method. So I used the companies' own numbers.
- I was wrong on the way too. With 5 years of data, US interest rates explained the startup crash almost perfectly. With 9 years, the link mostly vanished.
- The project gives itself **3.1 out of 5**. Not 5. There are real gaps.

| How sure am I? | About what |
|---|---|
| **Sure** | Revenue kept growing, headcount fell in FY24, startup funding crashed |
| **Fairly sure** | How much fresher hiring fell, how much pay lost to inflation, GCCs preferring experience |
| **Not sure** | The exact 2027 numbers |
| **Nobody knows yet** | Whether AI or interest rates caused the fall in India |

## Where it could be wrong

- **Hiring counts** cover everyone each firm hired, in India and abroad, from all degrees and not just CS.
- **Revenue and jobs added:** NASSCOM changed how it counts the industry around FY25, so trust the direction more than the exact growth.
- **Colleges:** most placement data is from IITs and ranked colleges. Tier-3 is almost invisible, and that's where most of the worry is.
- **The questions** lean heavily on Quora. I couldn't read Reddit or X.

## How this works, and how you can use it

Every figure sits in a table with its link, grade and date. A script checks the tables, makes the charts and runs the forecast, and anyone can rerun it. Another script checks the main numbers in this post against that data.

| You want | Go here |
|---|---|
| An answer to your question | [Questions](Questions/README.md) |
| What happened, year by year | [Timeline of 75 events](docs/TIMELINE_AND_BREAKS.md) |
| Which sectors take freshers | [21 sector pages](sectors/README.md) |
| An opinion, not just numbers | [What we think](thinking.md) |
| The raw data | [Open dataset](dataset_release/README.md), free to use |
| To help | [How to contribute](CONTRIBUTING.md) |

**One thing I need from you:** your college's placement numbers. Totals only, no names. That's the biggest hole in all of this, and no company is going to fill it for us.

It's all open: **[github.com/AHILAN123/Market-Trend](https://github.com/AHILAN123/Market-Trend)**. Found a mistake? Tell me, I'll fix it.

## References

| # | What | Source |
|---|---|---|
| 1 | Freshers hired, firm by firm | [FY22](https://www.businesstoday.in/technology/story/the-top-4-tech-firms-hired-22-lakh-freshers-in-fy22-how-do-they-plan-to-tackle-attrition-332031-2022-05-02); FY26: [TCS](https://www.businesstoday.in/technology/story/tcs-sees-23000-drop-in-staff-hr-clarifies-reasons-behind-the-decline-525764-2026-04-15), [Infosys](https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w05.htm), [HCLTech](https://informistmedia.com/EquityWire/48836/HCL-Tech-mgmt-says-hiring-of-freshers-in-FY27-to-be-similar-to-FY26), [Wipro](https://www.deccanherald.com/business/companies/ai-impact-wipros-campus-hiring-gradually-comes-down-in-4-years-3970729) |
| 2 | Industry revenue and net hiring | [NASSCOM 2026](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf), [Business Standard 2022](https://nasscom.in/sites/default/files/media_pdf/India-set-for-the-rising-techade-as-industry-revenues-soars-past-dollar-200-billion.pdf) |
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
| 15 | Headcount losses in FY24 | [Entrepreneur India](https://india.entrepreneur.com/news-and-trends/indian-it-majors-lost-over-63000-employees-in-fy24/473004) |
| 16 | Recruits still waiting to join | [People Matters](https://www.peoplematters.in/news/strategic-hr/tech-mahindra-delays-onboarding-of-1000-freshers-amid-hiring-slowdown-48782) |
| 17 | Pay and placement by college rank | [Avanti Fellows, from NIRF](https://docs.avantifellows.org/analyses/employability/) |
| 18 | Unemployment, India and the US | [ILO](https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_EDU_RT_A&ref_area=IND+USA+CHN+GBR+DEU+JPN+KOR+BRA+IDN+VNM+PHL&timefrom=2010&format=.csv&sex=SEX_T) |
| 19 | Canadian study permits | [Tribune](https://www.tribuneindia.com/news/diaspora/indian-students-see-50-per-cent-drop-in-canadian-study-permits-in-2025/) |
| 20 | AI and job ads in South Asia, mostly India | [World Bank, October 2025](https://documents1.worldbank.org/curated/en/099520310212533663/pdf/IDU-1bf9cfe2-ce51-4c62-b46e-613807362ae4.pdf) |
| 21 | US software job ads, month by month | [Indeed Hiring Lab](https://github.com/hiring-lab/job_postings_tracker) |
| 22 | GitHub activity in India | [My sample, with method and limits](research/notes/github_and_hiring.md) |
| 23 | AI agents on GitHub | [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) |
| | Everything else | [Full source list](research/source_registry/source_registry.csv), [credible sources by topic](docs/SOURCES.md) |
