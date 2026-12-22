# Prior art and existing data: does this research or dataset already exist?

Research date: 2026-12-19. Method: web search plus direct fetches. GitHub repositories were checked through the public GitHub API (unauthenticated, because `gh` was not logged in).

Source grades used in this note:
- **A**: official statistics, microdata or peer-reviewed or official-agency primary documents.
- **B**: an established institution's own primary report or page (think tank, university lab, industry body, assessment firm).
- **C**: secondary press coverage of a report, or headline numbers from a proprietary platform reported through the press.
- **D**: community, hobby or unverified mirrors, blogs, or a single unconfirmed source.

Where a fact was seen only in a search-result summary and not on the fetched page, it is marked "(snippet)".

---

## Q1. Does an open dataset already cover Indian CS/engineering graduate outcomes or fresher hiring over time?

### Takeaway
There is no open, longitudinal, CS-specific dataset of fresher hiring or outcomes. The closest existing work is Avanti Fellows' public pipelines. They cover PLFS unit data (2018-19 to CY2025), NIRF placement and median salary for top-200 institutes (2016-2025) and AICTE intake, passouts and placements (2012-13 to 2022-23). They are all-discipline and education-focused, carry no licence file, and do not touch macro, VC, AI or forecasts. Everything else is either:
- official raw data that needs heavy processing (PLFS, AICTE dashboard, NIRF PDFs);
- a single-college or single-snapshot toy dataset on Kaggle or Hugging Face;
- a community mirror of layoffs.fyi with an unclear licence.

### Cited Findings

**Official sources (Grade A)**
- **PLFS unit-level microdata** is on the MoSPI Microdata Portal (microdata.gov.in). Access is free but needs registration or login. The April–December 2025 monthly file has about 3.39 million cases and 108 variables, and ships with a README, layout file and text-to-CSV tool (snippet). — [MoSPI catalog 291](https://microdata.gov.in/nada/index.php/catalog/291); [get-microdata, 2020-21](https://microdata.gov.in/nada/index.php/catalog/206/get-microdata)
  - PLFS cannot identify a graduate's college. Avanti's analysis names this as a core limitation. — [Avanti: What we know about young Indians' job prospects](https://docs.avantifellows.org/analyses/employability/)
- **AICTE dashboard** has intake, enrolment, passouts and placements for 6 streams (including Engineering and MCA), AY 2012-13 to 2022-23. The cuts are national, state and institution-type. It is not branch-level CS in the Avanti extraction. — [avantifellows/external_data_sources README](https://github.com/avantifellows/external_data_sources)
  - Press-reported AICTE placement rates were 28.7% (2012-13), 31.95%, 32.65%, 37.32% and 38.39% (2016-17) (Grade C, NewsBytes) — [NewsBytes](https://www.newsbytesapp.com/news/india/campus-placement-data-for-engineers-in-2017-18/story)
  - Another report gives 45.2% for 2017-18. — [Swarajya](https://swarajyamag.com/amp/story/insta/aicte-data-shows-engineering-placements-at-seven-year-high-over-50-per-cent-graduates-receive-job-offers)
  - Careers360 gives absolute counts of B.Tech students placed: 396,702 (2018-19), 645,445 (2019-20), 578,297 (2020-21) and 618,687 (2021-22). — [Careers360](https://news.careers360.com/btech-engineering-college-aicte-data-course-placement-admission-graduation-aishe-vacant-seats)
  - Conflict: another outlet says only 59,494 engineering students got campus jobs in 2020-21. — [inkl](https://www.inkl.com/news/engg-colleges-see-drastic-drop-in-campus-placements)
  - The denominators differ between reports (graduates vs intake).
- **NIRF institutional disclosures** report graduates, placed counts and median salary per institute and programme. They are self-reported, unaudited and limited to colleges that choose to be ranked. Published outcomes exist for 263 of 2,897 engineering colleges (about 9.1%), covering 27.0% of graduates. — [Avanti employability synthesis](https://docs.avantifellows.org/analyses/employability/)
- **World Bank, Blom and Saeki (2011)** is WPS 5640 under CC BY 3.0 IGO. It is based on an employer survey (NPIU/FICCI/World Bank/MHRD). It found about 64% of employers rated fresh engineering hires "somewhat satisfactory or worse". It is a one-off cross-section with no time series. — [World Bank OKR](https://openknowledge.worldbank.org/entities/publication/72f9fd01-104b-51d8-958d-5a1e216a4d18/full); [PDF](https://documents1.worldbank.org/curated/en/455881468267873963/pdf/WPS5640.pdf)

**Processed, partly open datasets**
- **avantifellows/India-education-data** (Grade B; public GitHub, no licence detected by the API, created 2026-05-07, last push 2026-11-24). It holds:
  - tidy CSVs and parser scripts for AISHE 2021-22 out-turn;
  - the AISHE 2019-22 discipline panel, extrapolated to 2025-26;
  - AICTE dashboard panels for 2012-2023;
  - NIRF 2025 placement data (987 rows), plus an engineering tier aggregate;
  - IIT/NIT/IIIT scorecards (81 rows);
  - "STEM pipeline buckets 2024-25", which combine AISHE, NIRF and PLFS earnings.

  Source PDFs over 1 MB sit in a private GCS bucket. — [GitHub](https://github.com/avantifellows/India-education-data)
- **avantifellows/external_data_sources** (Grade B; public, no licence detected, last push 2026-12-18). It contains ingestion pipelines into BigQuery for:
  - PLFS unit data across 11 releases, 2018-19 to CY2025;
  - NIRF top-200 across 9 disciplines, 2016-2025;
  - AICTE 2012-13 to 2022-23, JoSAA cutoffs 2016 onward, UDISE+, NMC and more.

  The README warns that half the NIRF data comes from Dataful, "a paid Factly product, not NIRF directly", with known coverage limits. — [GitHub](https://github.com/avantifellows/external_data_sources)
- **Dataful.in NIRF compilation** (Grade C as a source; commercial Factly product per Avanti). It has institute-level admitted, graduated and placed counts plus median salary, by ranking year and state. — [Dataful 19315](https://dataful.in/datasets/19315/)
- **AMEO 2015 (Aspiring Minds Employment Outcomes)**, Grade B:
  - released on Zenodo on 2015-12-03 "for limited public use", with a no-warranty disclaimer;
  - individual-level records: AMCAT scores, first-job salary, title and location for Indian engineering graduates;
  - mirrored on Kaggle as "Engineering Graduate Salary Prediction", about 2,998 rows and 34 attributes per a CMU capstone (snippet);
  - one cohort only, with no time series. — [Zenodo 45735](https://zenodo.org/records/45735); [CMU capstone](https://www.stat.cmu.edu/capstoneresearch/spring2022/315files_s22/team17.html)

**Kaggle, Hugging Face and Mendeley "campus placement" datasets (Grade D)**
- These are single-college or synthetic student-level tables built for ML classification, mainly placed/not placed. Examples:
  - [HF Krooz/Campus_Recruitment_CSV](https://huggingface.co/datasets/Krooz/Campus_Recruitment_CSV)
  - [HF shambhuraje/Student_Placment_Data](https://huggingface.co/datasets/shambhuraje/Student_Placment_Data)
  - [HF harshiv/placefinal](https://huggingface.co/datasets/harshiv/placefinal/viewer/default/train)
  - [Mendeley campus-placement](https://data.mendeley.com/datasets/795k59sg3z)
  - Kaggle "Factors affecting campus placement" (benroshan), via the [Baselight mirror](https://baselight.app/u/kaggle/dataset/benroshan_factors_affecting_campus_placement)
  - [IEEE DataPort placement-prediction dataset](https://ieee-dataport.org/documents/student-placement-prediction-and-career-readiness-dataset-personalized-career-guidance)
- A Hugging Face search for "india placement" returned 0 datasets on 2026-12-19. — [HF search](https://huggingface.co/datasets?search=india%20placement)

**Layoffs mirrors (Grade D)**
- [HF hakunamatata1997/Layoffs_Data](https://huggingface.co/datasets/hakunamatata1997/Layoffs_Data) is scraped from layoffs.fyi and credits Roger Lee. It has 1K-10K rows and no licence shown in the results.
- Kaggle "layoffs_2022" (swaptr) covers 2019 onward with some fields removed; licence not shown. — [Baselight mirror](https://baselight.app/u/kaggle/dataset/swaptr_layoffs_2022)

**GitHub repositories (Grade D unless noted)**, from a GitHub API search on 2026-12-19:
- India tech-layoff repos are 0-star Power BI or ML portfolio projects, for example [Anuswiya93/LayoffLens-India](https://github.com/Anuswiya93/LayoffLens-India), [boyndasouth/2027-Tech-Layoffs-Forecast](https://github.com/boyndasouth/2027-Tech-Layoffs-Forecast) and [Danyaal-Hozefa/The-great-tech-workforce-reshuffle](https://github.com/Danyaal-Hozefa/The-great-tech-workforce-reshuffle).
- The "india fresher salary" query found [JakkulaVeerababu/fresher-jobs-2027](https://github.com/JakkulaVeerababu/fresher-jobs-2027) (23 stars, a list of companies hiring freshers) plus several 0-1 star EDA dashboards.
- [sankalpsharmaa/india-plfs](https://github.com/sankalpsharmaa/india-plfs) (MIT, 7 stars, last push 2022) is Stata code for raw PLFS processing.
- [kewonit/NIRFTL](https://github.com/kewonit/NIRFTL) is an NIRF top-200 tier list.
- [hemant2ai/India-Startup-Pulse](https://github.com/hemant2ai/India-Startup-Pulse) (MIT, created 2026-11-29) is a heuristic startup hiring-signal engine. It uses career-board velocity and Inc42/Entrackr/YourStory RSS, and includes backtest-accuracy JSON and a correction issue template. Its focus is live startup signals, not historical outcomes.

### Inferences
- The raw ingredients (PLFS, AICTE, NIRF, AISHE) are public but laborious. Avanti has already built the most complete public pipelines for them. Their lack of a licence means reuse is legally unclear; under GitHub's default the code is all-rights-reserved. Ask Avanti before copying their CSVs. Cite and link them.
- No existing open dataset gives:
  - (a) CS/IT-specific fresher hiring volumes by employer segment (IT services, GCC, startup, product) over 2010-2026;
  - (b) real fresher salary series;
  - (c) graded, reconciled figures where different sources disagree.

  This is the clearest data gap the project fills.
- AMEO 2015 is the only open individual-level Indian engineering salary dataset found, and it is a single 2015 cohort from one assessment firm.

### Gaps
- Kaggle search pages were not fetched directly, so licences and row counts of specific Kaggle datasets are unverified.
- The AICTE dashboard (facilitation.aicte-india.org) was not fetched directly. Branch-level (CSE) placement availability on the dashboard itself is unconfirmed.
- Whether Avanti's processed PLFS tables are publicly downloadable (vs only in their BigQuery) is unconfirmed. Several Avanti docs sub-pages (nirf-college-employability, nirf-outcomes/method, disciplines/01-engineering) returned HTTP 404 on fetch even though search had indexed them. They may have moved.

---

## Q2. Does comparable research exist?

### Takeaway
Plenty of high-quality research covers parts of this question. None found covers all of it, that is, a CS-specific, 2010-2026, global-to-India, graded and forecast synthesis.

The work falls into four groups:
- **PLFS-based studies of graduates overall**: SWI 2023/2026 and IER 2024.
- **Assessment-based "employability" scores**: ISR/Wheebox and Aspiring Minds NER.
- **Industry and employer-intent surveys**: NASSCOM, TeamLease EdTech and ICRIER 2026.
- **Rigorous AI and entry-level work outside India**: Stanford Canaries and Burning Glass.

The closest single analogue in method and spirit is Avanti Fellows' synthesis, which cross-checks NIRF claims against PLFS and publishes retractions.

### Cited Findings

**Azim Premji University, State of Working India (SWI)**
- **SWI 2023** (Grade B for the report, C via press; released 2023-09-20). It uses PLFS 2021-22 plus the India Working Survey.
  - Unemployment among graduates under 25 was 42.3%, against 21.4% for under-25s with higher-secondary education.
  - Graduate unemployment falls to 4.5% at ages 35-39.
  - All degrees are covered, not CS-specific; report data tables are published. — [Scroll](https://scroll.in/latest/1056325/scroll_in); [Down To Earth](https://www.downtoearth.org.in/news/governance/42-indian-graduates-under-25-unemployed-report-91898)
- **SWI 2026** (Grade C via press; released March 2026). It focuses on the transition from education to work.
  - 11 million of 63 million graduates aged 20-29 were unemployed as of 2023.
  - Unemployment is nearly 40% for ages 15-25 and 20% for ages 25-29.
  - 41% of young male job seekers do not find work even after three years.
  - SBI economists contested the data in ThePrint, and APU responded. — [The Wire](https://thewire.in/labour/nearly-40-of-indian-graduates-under-the-age-of-25-are-unemployed-azim-premji-report); [Careers360](https://news.careers360.com/unemployment-rate-40-pc-graduate-no-jobs-salary-employment-state-of-working-india-2026-report-mbbs-btech-fees-women-education-iti); [ThePrint](https://theprint.in/feature/indias-paradox-rise-in-educational-enrolment-steady-decline-in-employment/2881548)

**ILO-IHD India Employment Report 2024** (Grade A/B; released 2024-03-26)
- Youth are about 83% of the unemployed.
- Unemployment is 29.1% for graduates against 3.4% for the illiterate.
- Youth unemployment rose from 5.7% (2000) to 17.5% (2019), then fell to 12.4% (2022).
- The educated share of the unemployed is 65.7% in 2022. Press accounts conflict on the 2000 baseline (54.2% vs 35.2%).
- It covers all youth and is not CS-specific. — [ILO PDF](https://www.ilo.org/media/534736/download); [Drishti summary](https://www.drishtiias.com/daily-updates/daily-news-analysis/india-employment-report-2024-ilo)

**India Skills Report (Wheebox/ETS with CII and AICTE)** (Grade B for the PDF, C via press)
- ISR 2026 gives overall employability of 56.35% (up from 54.81%), B.E./B.Tech 70.15% (down from 71.5%), and by branch: CS 80%, IT 78%, ECE 75%, Mechanical 63%.
- Method: scores on the Wheebox Global Employability Test. Press reports conflict on sample size (700,000+ vs 100,000+).
- It measures test-based "employability", not hiring or salary outcomes, and the data is not open. — [ISR 2026 PDF](https://wheebox.com/assets/pdf/ISR_Report_2026.pdf); [Careers360](https://news.careers360.com/india-skills-report-2026-cs-computer-science-it-engineer-top-jobs-mba-employment-decline-ai-ml-bfsi-fmcg-pharma-women-hiring)

**Aspiring Minds / SHL, National Employability Report (Engineers) 2019** (Grade C via press)
- Over 80% of engineers were deemed unfit for knowledge-economy jobs.
- 3.84% had the skills for start-up software jobs; 2.5% had AI skills; 5.5% had basic programming skills.
- Based on AMCAT assessments. Proprietary; the only open spin-off is AMEO 2015. — [Business Standard](https://business-standard.com/amp/article/pti-stories/over-80-pc-indian-engineers-unemployable-lack-new-age-technological-skills-report-119032001040_1.html); [The Week](https://www.theweek.in/news/sci-tech/2019/03/21/knowledge-economy-Over-80-pc-Indian-engineers-lack-employability-skills.amp.html)

**Loyalka et al.** (Grade A; peer-reviewed)
- **2019 PNAS**: US CS/EE seniors outperform those in China, India and Russia by 0.76-0.88 SD. The Indian sample was 364 students.
- **2021 Nature Human Behaviour**: Indian and Russian students gain academic skills in their first two years, but China, India and Russia show no critical-thinking gains over four years relative to the US.
- These are skills studies, not labour-market outcomes. — [NHB 2021](https://www.nature.com/articles/s41562-021-01062-3.pdf); [Stanford CEPA](https://cepa.stanford.edu/node/2274); [World Bank blog](https://blogs.worldbank.org/en/education/who-trains-best-computer-scientists)

**NASSCOM Strategic Review 2026** (Grade C via press; Grade B for the press-release PDF; released 2026-02-24)
- FY26 revenue: $315B, up 6.1%.
- Net additions of about 135,000 in FY26 (about 133,000 in FY25); headcount rose from 5.82M to 5.95M.
- No fresher-specific net-addition number was found.
- HFS Research reports the top 5 IT firms shed 6,981 employees net in FY26, after adding 12,718 in FY25. — [NASSCOM press release PDF](https://nasscom.in/sites/default/files/media_pdf/Nasscom%20SR%20Press%20release.pdf); [Business Today](https://www.businesstoday.in/latest/corporate/story/it-industry-likely-to-hire-135000-employees-in-fy26-projects-nasscom-517760-2026-02-24); [HFS](https://www.hfsresearch.com/?p=210916)

**TeamLease EdTech, Career Outlook Report HY2 2025** (Grade C via press)
- Note: it is TeamLease **EdTech**, not "TeamLease Digital".
- Fresher hiring intent fell to 70% (from 74% in H1).
- By sector: e-commerce and tech startups 88%, retail 87%, manufacturing 82%.
- Sample: 1,065 employers. It is an intent survey, not realised hiring, and proprietary. — [Business Standard](https://www.business-standard.com/india-news/e-commerce-tech-startups-likely-to-lead-fresher-hiring-for-jul-dec-125081900940_1.html); [People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/e-commerce-and-tech-start-ups-push-fresher-hiring-intent-to-88percent-in-h2-2025-43039)

**ICRIER, "AI and Jobs" (2026)** (Grade B for the PDF, C via press)
- Survey of 651 IT firms in 10 Indian cities, November 2025 to January 2026.
- Found modest moderation in entry-level hiring, rising mid-level demand, and continued growth in total sector employment.
- This is the closest existing survey of Indian IT firms on AI and entry-level hiring. (Added 22 December 2026: the World Bank's October 2025 study of job ads is stronger evidence, and we missed it at first. See the [December 2026 update](refresh_dec_2026.md).) — [ICRIER PDF](https://www.icrier.org/pdf/AI-and-Jobs.pdf); [The Register](https://www.theregister.com/2026/02/19/ai_impact_tech_jobs_india/); [India TV](https://www.indiatvnews.com/technology/news/entry-level-hiring-moderates-as-ai-adoption-reshapes-india-it-sector-icrier-study-2026-02-15-1030335)
- Conflicting claims in the press:
  - LinkedIn data reportedly shows Indian entry-level hiring up 168% from 2023 to 2025.
  - Secondary pieces claim a 70% entry-level collapse between FY23 and FY24.
  - Neither was verified at a primary source. — [AIM](https://analyticsindiamag.com/ai-features/the-silent-collapse-of-entry-level-it-jobs-in-india)

**Stanford Digital Economy Lab, "Canaries in the Coal Mine?"** (Brynjolfsson, Chandar and Chen; Grade A/B working paper)
- In US ADP payroll data, workers aged 22-25 in the most AI-exposed occupations saw a 16% relative employment decline.
- The August 2026 update says the gap widened to 19%, with no economy-wide AI job losses.
- The authors call the results descriptive, not causal. A February 2026 note says interest rates do not explain the decline.
- A monthly dashboard tracks it. US only; no India counterpart was found. — [Paper page](https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/); [Nov 2025 PDF](https://digitaleconomy.stanford.edu/app/uploads/2025/11/CanariesintheCoalMine_Nov25.pdf); [Dashboard](https://digitaleconomy.stanford.edu/project/indicators/canaries-dashboard/); [Feb 2026 note](https://digitaleconomy.stanford.edu/news/canaries-interest-rates-and-timinga-more-on-recent-drivers-of-employment-changes-for-young-workers)

**Burning Glass Institute, "No Country for Young Grads"** (July 2025; Grade B page, C summaries)
- US-focused. It argues the entry-level decline for graduates is structural, not cyclical, with AI one of several forces, and is most pronounced in tech and finance. — [BGI](https://www.burningglassinstitute.org/research/no-country-for-young-grads); [eWeek](https://www.eweek.com/news/ai-impact-jobs-college-graduates/)

**Indeed Hiring Lab India** (Grade B for Hiring Lab posts, C for India figures via press)
- September 2025: 11.7% of Indian postings mention AI (up from 8.2% a year earlier); India ranks second after Singapore.
- Software development is about 1 in 5 Indian postings.
- May 2026: software development postings fell 12.3% over three months (press only).
- Indeed itself notes its India data skews toward tech. Aggregate charts are public; postings data is proprietary. — [Hiring Lab AU post](https://www.hiringlab.org/au/blog/2025/10/25/september-2025-in-labour-market-update-continued-growth-in-ai/); [People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/software-job-postings-fall-123percent-as-ai-reshapes-tech-hiring-in-india-indeed-50486); [YourStory](https://yourstory.com/2025/10/ai-talent-in-high-demand-as-share-of-job-postings-september-report)

**CMIE**
- A Business Standard column on CMIE survey data says graduates aged 20-24 had unemployment above 60% in September-December 2019 (Grade C). CMIE CPHS microdata is paid and proprietary.
- No clean 2025 CMIE figure for ages 20-24 was found. — [Business Standard](https://www.business-standard.com/article/opinion/the-real-unemployment-challenge-120012000721_1.html)

**Avanti Fellows analyses** (Grade B; no date on the page)
- They read PLFS microdata (263,446 people aged 21-34), NIRF, NAAC and AISHE/AICTE against each other. Findings:
  - 52.6% of engineering degree holders are in formal work, against 16.2% of general-degree holders.
  - NIRF median salary falls from Rs 19.5 lakh (top band) to Rs 4.0 lakh (bottom band), while placement rates barely move (76.0% to 67.6%).
  - Ranked colleges claim 83,764 graduates earning Rs 6 lakh or more, 1.80x the PLFS national estimate of 55,108. This suggests NIRF salary claims are inflated.
  - They retracted an earlier projection because its curves disagreed by nearly a factor of two.
- There is no formal grading scale, but limitations are flagged per source. — [Avanti employability](https://docs.avantifellows.org/analyses/employability/)

**2026 industry and platform reports on freshers and AI** (Grade C)
- **foundit Insights Tracker, July 2026**:
  - the IT sector's share of fresher hiring fell from 32% (2025) to 24% (2026), while GCCs rose from 8% to 11%;
  - AI roles are 4% of fresher hiring (about 1% in 2025);
  - 65% of fresher roles pay under Rs 5 LPA, and 3% pay over Rs 12 LPA. — [foundit](https://www.foundit.in/career-advice/foundit-insights-tracker-july-2026/)
- **Unstop Talent Report 2026**: 86% of students use AI tools; 55% of undergraduates lack formal AI training. — [Daily Guardian](https://thedailyguardian.com/india/86-of-students-use-ai-tools-yet-55-of-undergraduates-lack-formal-ai-training-unstop-talent-report-2026-782579/)
- **NASSCOM study (July 2026)**: 90% of engineering graduates are "AI-native or AI-proficient". This is a capability measure, not an outcome. — [Business Standard](https://www.business-standard.com/technology/artificial-intelligence/90-of-engineering-graduates-ai-native-or-ai-proficient-nasscom-study-126071400958_1.html)

### Inferences
- **What exists:**
  - PLFS-based graduate unemployment studies (SWI, IER) are authoritative but all-discipline. They cannot isolate CS/B.Tech-CSE outcomes or fresher salaries by employer type.
  - Employability reports (ISR, NER) measure test scores, not jobs, and they disagree wildly: ISR gives CS 80% "employable" while NER 2019 gave about 3.84% start-up-ready. That gap is a good entry for the contradictions register.
  - The rigorous AI and entry-level evidence (Canaries, BGI) is US-based. In India the strongest are the World Bank's 2025 study of job ads (added 22 December 2026) and ICRIER 2026, a firm survey over one time window.
- **The project's distinct contribution:** joining these strands into one CS-specific, multi-source, graded timeline with explicit reconciliation. The underlying measurement itself is not new.

### Gaps
- No 2025-2026 peer-reviewed or arXiv paper specifically on Indian CS-graduate *employment* and AI was found. The search returned only press, ICRIER and commentary.
- Full texts were not fetched for SWI 2026, ISR 2026, ICRIER 2026, BGI or the NASSCOM SR. Figures above come from press or snippets and should be verified against the PDFs before being quoted.
- Whether SWI 2026 reports any engineering or CS breakdown is not confirmed.

---

## Q3. Are there open trackers or dashboards for Indian tech hiring, and is their data open?

### Takeaway
All the major Indian hiring trackers are proprietary. They publish only headline numbers, through PDFs, blogs or press releases: Naukri JobSpeak, foundit Insights Tracker, Xpheno Active Tech Jobs, Inc42's layoff tracker and Indeed. None offers a machine-readable open download. Layoffs.fyi is free to view, but its licence for reuse is unclear; community mirrors exist without clear licences.

### Cited Findings
- **Naukri JobSpeak** (Info Edge; Grade B for its own PDFs):
  - monthly PDFs on infoedge.in go back to at least 2022, with blog summaries alongside;
  - the index has July 2008 = 1000 and covers white-collar job listings;
  - it excludes campus placements, so the "fresher" band (0-3 years) reflects lateral and direct listings;
  - the baseline was retrospectively revised (December 2022 note), and the methodology changed over time;
  - the historical series is available only via CEIC (paid), as growth rates by experience band. — [JobSpeak Dec 2022 PDF](https://www.infoedge.in/pdfs/News_Events_pdfs/Naukri-Jobspeak-December-2022.pdf); [JobSpeak Mar 2025 PDF](https://infoedge.in/pdfs/News_Events_pdfs/Naukri-Jobspeak-March-2025.pdf); [CEIC](https://www.ceicdata.com/en/taxonomy/term/458); [Naukri blog, Feb 2026](https://www.naukri.com/blog/naukri-jobspeak-it-hiring-shows-meaningful-recovery-and-ai-momentum-continues-white-collar-market-posts-12-yoy-growth-in-february-2026/)
- **foundit Insights Tracker** (Grade C): monthly blog reports with headline shares only, no download. — [foundit July 2026](https://www.foundit.in/career-advice/foundit-insights-tracker-july-2026/)
- **Xpheno Active Tech Jobs Outlook** (Grade C via press): monthly counts of active tech openings in 2026 were:

  | Month (2026) | Openings | Change |
  |---|---|---|
  | January | ~103k | -24% YoY |
  | February | ~109k | |
  | March | ~119k | |
  | April | ~110k | |
  | June | ~93k | 28-month low |
  | July | ~106k | |
  | November | ~130k | "record high", single source (Grade D) |

  Proprietary, press releases only. — [AIM](https://analyticsindiamag.com/it-services/indian-tech-hiring-down-24-yoy-in-jan-2026-xpheno-report); [People Matters](https://www.peoplematters.in/news/recruiting-and-onboarding/indias-tech-hiring-drops-to-28-month-low-as-active-openings-fall-to-93000-50047); [Deccan Herald, Nov 2026](https://www.deccanherald.com/business/indias-tech-hiring-hits-record-high-of-13-lakh-in-november-report-4200197)
- **Inc42 Indian Startup Layoff Tracker** (Grade C):
  - an article-format tracker: "37,260+ employees laid off by 130+ startups since 2022";
  - the 2025 year-in-review counts 9,500+ startup layoffs in 2025;
  - this conflicts with Deccan Chronicle's figure of about 3,800 across 24 companies, and an earlier 5,649+ mid-year Inc42 figure;
  - no downloadable data. — [Inc42 tracker](https://inc42.com/features/indian-startup-layoffs-tracker/); [Inc42 2025](https://inc42.com/buzz/a-year-of-pink-slips-9500-layoffs-among-indian-startups-in-2025/); [Deccan Chronicle](https://deccanchronicle.com/business/startups-raise-13-billion-in-2025-1927861)
- **layoffs.fyi** (Roger Lee): community mirrors on Hugging Face and Kaggle credit the source, but no licence was found in the results (Grade D). — [HF mirror](https://huggingface.co/datasets/hakunamatata1997/Layoffs_Data)
- **Commercial layoff datasets** exist, for example Intellizence and AWS Marketplace listings (Grade D, paid). — [Intellizence](https://intellizence.com/product/layoffs-dataset/)
- **Funding trackers**: Entrackr publishes quarterly and annual funding reports, for example Indian startup funding of $13B in 2025 with a record 18 IPOs. These are press-report format only. — [Entrackr 2025](https://entrackr.com/report/annual-funding-report/indian-startup-funding-drops-10-to-13-bn-in-2025-but-ipo-count-hits-record-18-10958045)

### Inferences
- The project can legitimately publish **derived, attributed summary figures** from these trackers: monthly headline values transcribed from public PDFs and press releases, each with its URL. Raw data from CEIC, Naukri, Xpheno or Inc42 cannot be redistributed.
- An open, versioned, cited compilation of JobSpeak, Xpheno, foundit and Inc42 headline figures in one CSV did not turn up anywhere. Even that modest compilation would be useful.

### Gaps
- Layoffs.fyi's own terms of use were not fetched.
- Whether Xpheno or foundit publish any downloadable tables was not confirmed beyond the press coverage.

---

## Q4. Gap assessment: what is genuinely new here, and what should the project cite, link to or merge with?

### Takeaway
Candidly, **the individual components are not new**. Graduate unemployment from PLFS (SWI, IER), NIRF vs PLFS cross-checks (Avanti), employability scores (ISR, NER), employer-intent surveys (TeamLease, ICRIER), AI entry-level evidence (Canaries, BGI, Indeed) and layoff trackers (Inc42, layoffs.fyi) all exist.

**What was not found anywhere is the combination**:
1. CS/IT-specific scope;
2. a continuous 2010-2026 timeline;
3. explicit global-macro and VC to India IT/GCC/startup transmission;
4. A-D source grading with a public contradictions register;
5. backtested scenario forecasts for 2027;
6. open CSVs plus code under a clear licence;
7. a student-facing explainer of sector accessibility.

The most similar existing effort is Avanti Fellows. Its work overlaps substantially on the India education-to-employment backbone and on the "reconcile conflicting sources" ethos, so the project should cite it prominently and ideally coordinate with it.

### Cited Findings
- Avanti already maintains public pipelines for PLFS (2018-19 to CY2025), NIRF (2016-2025) and AICTE (2012-13 to 2022-23), plus a cross-source synthesis. The synthesis uses verification scripts and published retractions, and finds NIRF salary claims 1.80x PLFS. No licence file was detected on these repos. — [external_data_sources](https://github.com/avantifellows/external_data_sources); [India-education-data](https://github.com/avantifellows/India-education-data); [Avanti synthesis](https://docs.avantifellows.org/analyses/employability/)
- Stanford's Canaries is the methodological gold standard for AI and early-career employment, with a monthly dashboard, but it is US payroll data only. — [Canaries dashboard](https://digitaleconomy.stanford.edu/project/indicators/canaries-dashboard/)
- ICRIER 2026 is a single survey wave. The World Bank's October 2025 study of job ads is the other India-specific one (added 22 December 2026, see the [December 2026 update](refresh_dec_2026.md)). — [ICRIER](https://www.icrier.org/pdf/AI-and-Jobs.pdf)
- Hobby GitHub projects on India tech layoffs and fresher salaries exist, but they have 0-23 stars, no source grading, and mostly no licence. — for example [LayoffLens-India](https://github.com/Anuswiya93/LayoffLens-India) and [fresher-jobs-2027](https://github.com/JakkulaVeerababu/fresher-jobs-2027)
- India-Startup-Pulse (MIT, November 2026) already applies backtesting and correction templates to Indian startup hiring signals, but for live job-board velocity rather than historical outcomes. — [GitHub](https://github.com/hemant2ai/India-Startup-Pulse)

### Inferences

**Genuinely new, assuming the project delivers it:**
- A CS-specific, cross-source, reconciled time series of fresher hiring by employer segment (IT services, GCC, startup, product), 2010-2026, with every number graded and sourced.
- A contradictions register that makes disagreements explicit, for example:
  - ISR "CS 80% employable" vs NER "3.84% start-up-ready";
  - Inc42 9,500 vs about 3,800 startup layoffs in 2025;
  - LinkedIn "+168% entry-level" vs ICRIER "moderation";
  - AICTE placement counts by denominator.
- A global VC/rates to Indian startup/GCC hiring transmission narrative tied to fresher outcomes. No prior work found does this for India.
- Backtested 2027 scenarios: none of the reports above publish backtests.

**Not new; cite rather than claim:**
- Graduate unemployment levels (SWI, IER).
- NIRF vs PLFS inconsistency (Avanti).
- The test-based employability framing (ISR, NER).
- AI entry-level effects in the US (Canaries, BGI).

**Main weakness relative to prior art:** most of the project's 2015-2026 fresher-hiring numbers will be Grade C (press releases of proprietary trackers and company statements). By contrast:
- SWI, IER and Avanti rest on PLFS microdata (Grade A);
- Canaries rests on payroll microdata.

To be credible, the "observed" backbone should come from PLFS unit data (for example, B.Tech/technical-degree holders aged 21-25, by year). The proprietary trackers should be framed as corroborating signals.

**Recommended actions:**
- **Cite and link:**
  - Avanti's synthesis and repos;
  - SWI 2023 and 2026;
  - IER 2024;
  - ISR 2026;
  - Blom & Saeki 2011;
  - Loyalka 2019 and 2021;
  - Canaries and its dashboard;
  - BGI 2025;
  - ICRIER 2026;
  - NASSCOM SR 2026;
  - Naukri JobSpeak PDFs;
  - AMEO 2015.
- **Consider coordinating** with Avanti Fellows. Ask them to add a licence, then either reuse their AICTE, NIRF and PLFS extractions with attribution or contribute the CS-specific slice back.
- **Position the open dataset** as "the graded, reconciled CS/IT fresher layer on top of public microdata". Do not present it as the first dataset on Indian graduate outcomes, because that claim would be false.
- **Optionally**, build an India-proxy "canaries" chart from PLFS: young vs older workers in IT occupations, 2018-2025. No one appears to have published one.

### Gaps
- (Closed on 22 December, see the re-check below.) No exhaustive Kaggle search was possible, because the pages are JS-rendered and were not fetched. A Kaggle dataset compiling Indian IT fresher hiring could exist and have been missed. Low likelihood, given the empty Hugging Face, GitHub and web results.
- Paywalled CMIE, CEIC, Indeed and LinkedIn Economic Graph research for India was not assessed in depth. LinkedIn's "+168%" figure was not traced to a primary source.
- Grey literature was not searched: academic theses, or IIM/IIT working papers on Indian IT entry-level hiring 2023-2026.

---

## Re-check on 22 December 2026

We searched again before writing on the front page how this project differs: 12 searches on Kaggle, 6 on GitHub, 8 on Hugging Face and 2 on the web. The words were combinations of India, fresher, IT hiring, campus placement, engineering graduates, headcount, layoffs, NIRF, IIT, naukri and job market.

**The closest projects found**

| Project | What it holds | Why it is not the same |
|---|---|---|
| [indian-tech-job-panel](https://github.com/Rohit-209/indian-tech-job-panel) | Job ads from 13 employers, collected every day for 12 weeks from September 2026 | Ads, mostly at the India offices of global firms. No hiring, pay or graduate numbers over the years |
| [jobspiq-public](https://github.com/jobspiq/jobspiq-public) (CC BY 4.0) | Dated snapshots of skills asked for, and pay stated, in Indian tech job ads | Covers the last 30 to 90 days of ads |
| [bharat-jobs-engine](https://github.com/DevPratyush/bharat-jobs-engine) (CC BY 4.0) | Totals from Naukri ads: skills, roles, pay | First snapshot in August 2026, from 1,375 ads |
| [India Salary Data 2026](https://huggingface.co/datasets/HarshitKZ/india-salary-benchmarks-2026) (CC BY-NC 4.0) | 49,355 job ads that state pay, January 2024 to June 2026, all industries | Ads, not hires. Not only tech or freshers |
| [India Tech Career Intelligence](https://huggingface.co/datasets/ShaikFayaz042/indian-tech-career-intelligence-2026) (MIT) | One million job records | Its page does not name the sources |
| [NIRF placement data 2017-2025](https://www.kaggle.com/datasets/thearkknight/nirf-placement-data-2017-2025) | Ranking data for the top 100 institutes | One source |
| [PICT placements](https://www.kaggle.com/datasets/parthabnave/pict-placements-2017-2024-raw), [IIT ISM placements](https://www.kaggle.com/datasets/harrykesh/iit-ism-2020-2025-placement-reports) | Several years of results from a single college | One college each |

Several Kaggle datasets about Indian freshers say in their own description that they are synthetic, meaning made by a computer for practice.

**What we conclude.** We still found no open dataset that follows fresher hiring, pay and graduate numbers in India year by year, with a source and a grade on every number. A search can miss things, so the front page says "we did not find", not "first". If you know of one, please [tell us](../../CONTRIBUTING.md) and we will link to it.
