# India's tech industry kept growing, but it stopped hiring at the bottom

*Revenue is up, entry-level hiring is down, and pay for the typical graduate has fallen in real terms.*

*By Ahilan Bhattacharya. Data till 18 Dec 2026. Anything about 2027 is a forecast, not a fact.*

---

## Motivation

I kept coming back to one question: if companies only want experienced engineers and stop training freshers, where do the next experienced engineers come from?

The news says Indian IT is at record revenue, global companies are opening offices here and AI is creating jobs. Students say they can't find one. Both can't be true for the same people, so I wanted to check with numbers and not vibes.

## What I looked at

- **15,600+ data points from 930+ sources**, each graded A to D. A is government data or company filings. D is blogs and Reddit, used only to find leads.
- **India:** labour surveys (PLFS), college data (AISHE, AICTE), RBI, NASSCOM, company results, job portals, startup funding and layoff trackers. **World:** IMF, World Bank, ILO, US Fed and more.
- **21 sectors**, from IT services and banking to chips, healthcare, gaming and space.

![The whole story in six charts](visualizations/summary/readme_dashboard.png)

## How it used to be

From 2010 to 2019 the deal was simple. Foreign companies sent work to India, and TCS, Infosys and Wipro hired freshers in bulk from campus and trained them. The pay was low (TCS paid ₹3.1 lakh in 2008 [1]), but you mostly got a job.

It wasn't always smooth. In 2009 Satyam made 9,000 freshers wait to join, and in 2017–18 TCS added 7,775 people, down from 33,380 the year before [13]. Both times, hiring came back.

Then came 2020 to 2022. Everything went digital, Indian startups raised $42bn in 2021 alone [2], and the industry added a record 4.5 lakh people in one year [3]. That was the peak.

## How it is now

Clients cut budgets, firms had hired too many, and it reversed. **Revenue came back. Hiring didn't.** The industry grew from $227bn to $315bn in four years, but it now adds about 1.35 lakh people a year, not 4.5 lakh [3].

For freshers, the cleanest number I found is this: TCS, Infosys, Wipro and HCLTech together took in **2.27 lakh freshers in FY22 and 83 thousand in FY26. That's down 63%** [4]. You'll see "6 lakh to 1.2 lakh" quoted everywhere, but that comes from one staffing firm that hasn't published its method.

Pay hasn't moved. The big recruiters still start freshers at ₹3 to 3.4 lakh [1]. After inflation, that's about **55% less than in 2010**.

And here's the part nobody talks about. Computer engineering enrolment almost doubled in four years, from 9.4 lakh to **17.9 lakh students** [5]. Of all the trends I tested, this is the only Indian one that passes a strict statistical test for a break. About 2.6 lakh graduated in 2023-24. By 2026-27 it could be around **4.4 lakh**.

![The supply wave](visualizations/india/cs_supply_wave.png)

It also hurts in ways that don't show up as layoffs. Joining dates get pushed by months. IITs penalised 22 companies after 150+ offers weren't honoured [6]. Among engineering graduates aged 22 to 24, **29 to 36% are unemployed** [7].

## The positives

- Global companies' own Indian offices (GCCs) grew from 19 lakh to **23.6 lakh people** in two years [8].
- AI/ML job posts went up **29% in 2026** [9]. Banking tech, consulting, entry-level security and automotive software still take freshers.
- The top end is booming. Trading firms offered some IIT students ₹1 to 2.6 crore.

## The negatives

- Most new growth wants **experience**. Freshers fell from 28% of GCC hiring to 15% in a year [10].
- Those crore offers were 33 out of 1,200+ at IIT Kharagpur. They're not "the market".
- The hyped sectors (chips, electronics, energy) mostly hire other branches.
- AI is eating routine junior work. In the US, firms that adopted AI ended up with about **9% fewer juniors** than similar firms that didn't, while senior jobs didn't change [11]. Nobody has done that study for India yet.
- Going abroad is harder. Indian enrolment in US master's programmes fell 34% this year [14].

## So what happens in 2027?

![Freshers hired by the largest firms](visualizations/india/top_firms_fresher_hiring.png)

I added up what each big IT firm has already done and said. The six largest hired about 91,000 freshers last year. For FY27 I get about **80,000** (64,000 if it goes badly, 92,000 if it goes well). Real starting pay probably slips another 4%. **No version of this brings back 2022.**

So there are more graduates and roughly the same number of seats, or fewer. That's the whole problem in one line.

## Conclusion

The degree isn't the ticket anymore. What gets you hired is proof that you can do what AI doesn't do well: checking and fixing AI-written code, systems, security, or really knowing one field like banking. The market has split into a small top that keeps getting richer and a huge middle with flat pay and longer waits. Most of us are in the middle, so plan for that and not for the crore headlines.

## Why should you believe this?

Don't, blindly. I used AI agents to collect and crunch all this, which is exactly why every number has a link and a grade.

- When sources disagreed, I wrote it down. There are 20 such cases, and how each was handled.
- I was wrong on the way too. With 5 years of data, US interest rates looked like they explained the startup crash almost perfectly. With 9 years, the link mostly vanished.
- The project scores itself **3.1 out of 5**. Others have done parts of this, like Avanti Fellows' open education data [12].

## Where it could be biased

- **Sources:** companies rarely publish fresher counts, so some numbers come from the press and staffing firms.
- **Top colleges:** most placement data is from IITs and ranked colleges. Tier-3 is almost invisible.
- **AI hype, both ways:** "AI did this" and "AI will fix this" are both unproven for India.

## How it works, and how you can use it

Every figure goes into a table with its link, grade and date. A script checks the tables, builds the charts and runs the forecast, and anyone can rerun it. You can filter to government data only, add your own college, or change my assumptions and see what 2027 looks like. There's also a small tool where you pick your college tier and branch and see realistic options, with no fake "63% chance of placement".

It's all free to use: **github.com/AHILAN123/Market-Trend**. If you have your college's placement numbers (totals only, no names), send them. That's the biggest gap.

---

## References

| # | What | Source |
|---|---|---|
| 1 | Starting pay, 2008 and 2026 | [People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362); inflation from the World Bank |
| 2 | Startup funding | [Inc42](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/) |
| 3 | Industry revenue and net hiring | [NASSCOM 2026](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf), [Business Standard 2022](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html) |
| 4 | Freshers hired, firm by firm | [FY22](https://www.businesstoday.in/technology/story/the-top-4-tech-firms-hired-22-lakh-freshers-in-fy22-how-do-they-plan-to-tackle-attrition-332031-2022-05-02); FY26: [TCS](https://www.businesstoday.in/technology/story/tcs-sees-23000-drop-in-staff-hr-clarifies-reasons-behind-the-decline-525764-2026-04-15), [Infosys](https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w05.htm), [HCLTech](https://informistmedia.com/EquityWire/48836/HCL-Tech-mgmt-says-hiring-of-freshers-in-FY27-to-be-similar-to-FY26), [Wipro](https://www.deccanherald.com/business/companies/ai-impact-wipros-campus-hiring-gradually-comes-down-in-4-years-3970729) |
| 5 | Computer engineering students | [AISHE, Ministry of Education](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf) |
| 6 | Offers not honoured | [Business Today](https://www.businesstoday.in/jobs/story/oracle-among-22-firms-facing-2-year-ban-from-iit-campus-placements-over-revoked-offers-report-558027-2026-09-26) |
| 7 | Unemployment, engineering graduates | [Avanti Fellows, from PLFS](https://docs.avantifellows.org/analyses/plfs/entry/engineering/) |
| 8 | GCC staff | [NASSCOM-Zinnov via NewsBytes](https://www.newsbytesapp.com/news/business/nasscom-zinnov-gccs-in-india-employ-236-million-plan-35-million-by-2030/tldr) |
| 9 | AI/ML job posts, 2026 | [ANI, from Naukri JobSpeak](https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm) |
| 10 | Fresher share of GCC hiring | [Quess via Business Standard](https://www.business-standard.com/economy/news/freshers-lose-ground-as-shorter-job-tenures-gain-traction-in-india-report-126081901290_1.html) |
| 11 | AI and junior jobs in the US | [Hosseini and Lichtinger, 2026](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf) |
| 12 | Open education data | [Avanti Fellows](https://github.com/avantifellows/external_data_sources) |
| 13 | Earlier hiring cuts | [Business Standard, 2009](https://www.business-standard.com/article/companies/satyam-defers-joining-dates-of-9-000-freshers-109032400199_1.html), [The Wire, 2018](https://thewire.in/economy/employee-addition-by-indian-information-technologys-big-4-drops-over-76) |
| 14 | US master's enrolment | [Telangana Today, from Open Doors](https://telanganatoday.com/indian-enrolment-in-us-masters-programmes-drops-34-4) |
| | All 75 events and breaks | [Timeline](docs/TIMELINE_AND_BREAKS.md) |
| | Everything else | [Full source list](research/source_registry/source_registry.csv) |
