# India's tech industry kept growing, but it stopped hiring at the bottom

*Revenue is up, entry-level hiring is down, and pay for the typical graduate has fallen in real terms.*

*By Ahilan Bhattacharya. Data till 18 Dec 2026. Anything about 2027 is a forecast, not a fact.*

---

## What I actually looked at

- **3,100+ data points from 530+ sources**, each graded A to D (A = government data or company filings, D = blogs and Reddit, used only to find leads).
- **India:** PLFS, AISHE, AICTE, RBI, MOSPI, EPFO, NASSCOM, company reports, Naukri JobSpeak, startup funding trackers. **World:** IMF, World Bank, ILO, US Fed, BLS, NY Fed, Eurostat, Crunchbase.
- **21 sectors**, from IT services, GCCs and startups to banking/quant, cybersecurity, AI, semiconductors, auto, telecom, healthcare, manufacturing, energy, e-commerce, government tech, edtech, gaming and space.

All of it is open: data, code and charts (link at the bottom).

## Motivation

Honestly, this started from what I kept seeing around me. Everyone's doing CS, everyone's grinding DSA, and still seniors are waiting months for onboarding, taking 3.5 LPA offers, or going for a master's because there's nothing else. Then the news says Indian IT posted record revenue, GCCs are "booming" and AI is "creating jobs". Both can't be true for the same people. So I wanted to check, with numbers and not vibes, what actually happened since 2010 and what 2027 looks like for a CS grad.

![The whole story in six charts](visualizations/summary/readme_dashboard.png)

## How it used to be

From 2010 to 2019 the model was simple: US and European companies outsourced work, and TCS, Infosys and Wipro hired freshers in bulk from campus, trained them and put them on projects. Pay was low (about ₹3.2 lakh a year in 2007 [1]) but the job was almost guaranteed. Then 2020–22: zero interest rates, COVID made everything digital, Indian startups raised $42bn in 2021 alone [5], and the industry added a record ~450,000 people in FY22 [2]. That was the peak.

## How it is now

Money got expensive in 2022, clients cut budgets, and the boom reversed. In FY24 TCS, Infosys and Wipro together **lost 63,759 employees** [3], the first fall like that in ~20 years. Startup funding dropped ~75% and has stayed around $10–12bn a year [5], which is roughly where it was in 2017–2020. So 2021 was the weird year, not now.

What matters most for us: **revenue came back, hiring didn't.** Industry revenue went from $227bn (FY22) to $315bn (FY26), but net hiring fell from ~450k to ~135k a year [2]. Revenue now grows 2.5–3x faster than headcount. Fresher intake at IT services firms is down roughly **60–80%** from the peak. (You'll see "600k to 120k" quoted everywhere, but it comes from one staffing firm with no published method, and company filings don't match it [4], so trust the range, not the number.)

Pay is the worst bit. TCS paid freshers about ₹3.16 lakh in 2007 and about ₹3.36 lakh in 2026 [1]. After inflation, that's roughly a **55% pay cut since 2010**. Meanwhile India produces **2.5–3.2 lakh** CS-type graduates a year and the number keeps rising [6], and among engineering graduates aged 22–24, **29–36% are unemployed** [7].

## The positives

- GCCs (global companies' own Indian offices) grew from 1.9M to **2.36M** people in two years [8], and they pay better than IT services.
- AI/ML job postings went up **29% in 2026** [9]. Data, cloud and cybersecurity are growing too.
- Banking tech (BFSI GCCs), consulting, entry-level security roles (SOC) and automotive software are real alternatives for freshers.
- The top end is genuinely booming: quant and HFT firms are offering ₹1–2.6 crore to a few dozen IIT students.

## The negatives

- Most new growth wants **experience**. In healthcare GCCs, 93% of demand is for experienced hires.
- The crore offers are **under 3% of offers even at top IITs**. They're not "the market".
- The hyped sectors (semiconductors, electronics, data centres, renewables) mostly hire ECE, mechanical or assembly workers, not CS grads.
- AI is eating routine junior work. In the US, firms that adopted AI hired about **9% fewer juniors** while senior jobs didn't change [10]. India has no such study yet.
- Going abroad is harder too: the H-1B fee fight, student caps in Canada and Australia, and a shorter UK post-study visa.

![Which sectors actually hire freshers](visualizations/sectoral/sector_accessibility_matrix.png)

## So what happens in 2027? (forecast)

![2027 scenarios](visualizations/forecasts/scenarios_2027_overview.png)

Most likely: fresher hiring stays about flat (maybe ~5% down), the industry adds ~90k people instead of 135k, and real starting pay falls another ~3%. A good year is slightly positive, a bad one cuts fresher hiring ~20%. **No case brings back 2022-style mass hiring.** It hinges on AI investment, interest rates, and when the Strait of Hormuz reopens (2026's oil shock made the Fed, ECB and RBI raise rates again).

## Conclusion

The degree isn't the ticket anymore; India makes 3 lakh of them a year. What gets you hired is proof you can do what AI doesn't do well: debugging and reviewing AI-written code, systems, security, knowing a domain like banking. The market has split in two, a small top that keeps getting richer and a huge middle with flat pay and longer waits. Most of us are in the middle, so plan for that, not for the crore headlines.

## Why should you believe any of this?

Don't, blindly. That's why it's open:

- Every number links to its source and has a grade, so you can filter to only government data and filings and see what still holds.
- When sources disagree I didn't pick the convenient one. There's a list of 17 contradictions and how each was handled.
- The forecasts were tested on past years. Simple models beat fancy ones, so I used the simple ones.
- I graded the project myself: **3 out of 5**. The reporting is solid, the evidence is patchy (little 2010–15 sector data, no official CS-only job data).
- Parts of this exist already: Avanti Fellows' open PLFS/AICTE/NIRF pipelines [11] and Stanford's "Canaries" for the US [10]. What didn't exist was a CS-specific, graded, open timeline tying it all together.

## Where it could be biased

- **Source bias:** many fresher numbers come from staffing firms and press releases (grade C), because companies don't publish fresher counts properly.
- **Top-college bias:** placement data mostly exists for IITs and NIRF colleges. Tier-3 colleges, where most students are, are almost invisible.
- **Survivorship:** we see the companies that report, not the ones that quietly stopped hiring.
- **AI hype both ways:** "AI caused this" and "AI will create jobs" are both unproven for India, so I marked them insufficient evidence.

Every future release will track these and score the previous forecast against what actually happened.

## How this whole thing works

1. **Collect:** every figure goes into a CSV with its link, grade, date, and whether it's observed, estimated or a forecast.
2. **Reconcile:** a script merges it all, never fills gaps silently, and never adds numbers with different definitions (GCC jobs are already inside NASSCOM's total, for example).
3. **Analyse:** growth rates, break-point tests (did 2022 really change things?), and the 2027 scenarios.
4. **Check:** automated tests, a quality scorecard and the contradictions list.
5. **Open it up:** the dataset is CC BY 4.0. Load it in pandas, filter by grade, add your college's numbers, or rerun the forecast with your own assumptions. There's also a small tool where a student picks their college tier, branch and sectors and sees realistic options, with no fake "63% placement chance".

Repo, data and tool: **github.com/AHILAN123/Market-Trend**. If you have your college's placement numbers, send them (aggregate only, no names). That's the biggest gap.

---

## References

| # | Claim | Source |
|---|---|---|
| 1 | TCS fresher pay ₹3.16L (2007) vs ₹3.36L (2026) | [Business Today, Feb 2026](https://www.businesstoday.in/latest/trends/story/rs-316-lpa-in-2007-rs-336-lpa-in-2026-indias-it-fresher-pay-freezes-even-as-revenues-double-515211-2026-02-09) |
| 2 | Industry revenue $227bn (FY22) and $315bn (FY26); net hiring ~450k (FY22) and ~135k (FY26) | [NASSCOM Strategic Review 2026](https://d3r3sr3o54kk15.cloudfront.net/s3fs-public/media_pdf/India%E2%80%99s%20tech%20industry%20continues%20to%20redefine%20AI-led%20transformation%2C%20efficiency%20and%20skilling--%20Nasscom%20Annual%20Strategic%20Review%202026.pdf), [Business Standard, Feb 2022](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html) |
| 3 | TCS + Infosys + Wipro −63,759 in FY24 | [Entrepreneur India](https://india.entrepreneur.com/news-and-trends/indian-it-majors-lost-over-63000-employees-in-fy24/473004) |
| 4 | "600k to 120k" fresher claim (Xpheno) and why it's disputed | [Business Today, Mar 2026](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21); [contradictions register](evaluations/contradictory_evidence_register.csv) |
| 5 | Indian startup funding by year | [Inc42 2025 report](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/) |
| 6 | CS-family graduate supply | AISHE 2021-22 and AICTE data; see [research/notes/graduate_supply_outcomes.md](research/notes/graduate_supply_outcomes.md) |
| 7 | Engineering graduates aged 22–24 unemployment (PLFS) | [Avanti Fellows PLFS analysis](https://docs.avantifellows.org/analyses/plfs/entry/engineering/) |
| 8 | GCC headcount 2.36M | [NASSCOM–Zinnov via NewsBytes](https://www.newsbytesapp.com/news/business/nasscom-zinnov-gccs-in-india-employ-236-million-plan-35-million-by-2030/tldr) |
| 9 | AI/ML postings +29% in 2026 | [Naukri JobSpeak](https://www.naukri.com/blog/naukri-jobspeak-white-collar-hiring-grows-6-in-june-2026-ai-ml-and-fresher-hiring-lead-the-charge/) |
| 10 | AI and junior hiring (US) | [Hosseini & Lichtinger, May 2026](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf); [Stanford "Canaries"](https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/) |
| 11 | Existing open education/PLFS data | [Avanti Fellows external_data_sources](https://github.com/avantifellows/external_data_sources) |
| – | Everything else (530+ sources) | [research/source_registry/source_registry.csv](research/source_registry/source_registry.csv) |
