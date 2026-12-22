# AI (Generative, Agentic, Coding Assistants) and Entry-Level Software/Computing Employment: Global and India, 2022 – 18 Dec 2026

Scope note for the report writer. Access date for every source is 2026-12-18. These notes keep six concepts apart: (1) task exposure (what AI could do), (2) realised usage/automation (what AI is observed doing), (3) displacement (jobs or hiring lost), (4) transformation (task content changing within jobs), (5) productivity effects (output per worker), and (6) new job creation. Most evidence is US-based. India-specific causal evidence on AI and fresher hiring does not exist in the sources reviewed (see Gaps).

Source grades used here and in `data/ai_automation.csv`:
- **A**: peer-reviewed journal articles, official statistical or multilateral bodies (ILO, IMF, NY Fed), and academic working papers built on large administrative or résumé datasets with transparent identification (for example Stanford DEL/ADP, Harvard résumé data, NBER).
- **B**: established research or think-tank units and platform research arms with disclosed methods (Indeed Hiring Lab, Burning Glass Institute, METR, DORA, Anthropic Economic Index, Microsoft Research), plus arXiv preprints by less established authors.
- **C**: company statements and earnings commentary, vendor and VC reports with proprietary methods (SignalFire, ServiceNow/Pearson, TeamLease, Naukri JobSpeak), and quality press.
- **D**: aggregator blogs and secondary write-ups without primary data.

The CSV holds one row per quantitative observation, using the columns that were specified.

## 1. What do empirical studies show about AI and young / entry-level workers (global)?

### Takeaway
Several independent datasets show the same pattern in the US, with some echoes in Europe. Since late 2022, employment and hiring of 22–25-year-olds and "junior" workers in AI-exposed occupations, software development included, have fallen relative to less-exposed peers. Senior employment has held up or grown, and there is still no economy-wide displacement. The main mechanism is fewer hires, not more layoffs. Effect sizes range from about 5% (Sweden) to about 19% (US, ADP descriptive gap). All the authors present these as descriptive or quasi-causal results, and confounders (interest rates, post-2022 over-hiring correction, education, pre-trends) are only partly ruled out.

### Cited Findings
**Brynjolfsson, Chandar & Chen, "Canaries in the Coal Mine?" (Stanford Digital Economy Lab; grade A)**
- The August 2026 revision uses ADP payroll data on "millions" of US workers through June 2026. Employment of 22–25-year-olds in AI-exposed occupations is now **19% below** where it would be had it kept pace with less-exposed peers. Experienced workers show no comparable gap. — [Stanford DEL PDF, Aug 2026](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf)
- **The headline number has changed across versions.** Earlier versions headlined firm-shock-adjusted regression estimates: **13%** (July 2025 data, the original August 2025 paper) and **16%** (September 2025 data, the November 2025 revision). The August 2026 version switches to a simpler descriptive "kept-pace" measure. On that measure the gap was **15%** at the July 2025 vintage and **19%** by June 2026. Press reports mixing 13%, 15%, 16% and 19% are therefore citing different vintages and different estimators. — [Stanford DEL PDF](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf); [AI Weekly, 25 Aug 2026](https://aiweekly.co/alerts/stanfords-brynjolfsson-study-entry-level-employment-in-ai-exposed-jobs-now-19); [Fortune, 8 Dec 2026, citing 16%](https://fortune.com/2026/12/08/young-workers-ai-entry-level-software-jobs-bar-going-up-burning-glass-girls-who-code/)
- In levels, employment of 22–25-year-olds in the two most-exposed quintiles fell about **11%** between November 2022 and June 2026. In the three least-exposed quintiles it grew about **10%**. — [Stanford DEL PDF](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf)
- The paper documents six facts:
  - no widespread economy-wide displacement;
  - the age divergence has widened steadily since August 2025;
  - it works mainly through reduced hiring, not separations;
  - declines are concentrated where AI usage substitutes for tasks (automation), while employment is flat or rising where usage complements workers;
  - adjustment is through employment, not base pay.
  — [Stanford DEL PDF](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf)
- **Robustness and caveats stated by the authors:**
  - The result persists when excluding technology firms and computer occupations, and when controlling for occupational interest-rate exposure (AI exposure and rate exposure are *negatively* correlated) and for remote work.
  - It **attenuates when controlling for education**, shows **some pre-ChatGPT divergent trends** (especially around COVID), and is **more pronounced in ADP than in national survey benchmarks**.
  - The authors call these results "canaries", not causal estimates.
  — [Stanford DEL PDF](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf)
- **Software developers, pay:** pay for 22–25-year-olds grew somewhat faster than for older workers after ChatGPT, though the gap narrows late in the sample. The authors say this may reflect composition (firms cutting hiring of lower-paid engineers). — [Stanford DEL PDF](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf)
- **Canaries Dashboard (monthly; last updated 21 Oct 2026):**
  - The panel covered about 25,000 firms and 4.6 million workers at launch, across more than 730 occupations.
  - Since November 2022, early-career employment in the most-exposed quintile has contracted **4.5%/yr (women)** and **2.5%/yr (men)**. In the least-exposed quintile it has grown **1.3%/yr (women)** and **2.7%/yr (men)**.
  - Software developers aged 22–25 show "large declines", but the page gives no number.
  - The dashboard says its sample is not nationally representative.
  — [Canaries Dashboard](https://digitaleconomy.stanford.edu/project/indicators/canaries-dashboard/)

**Hosseini & Lichtinger, "Generative AI as Seniority-Biased Technological Change" (Harvard; version of 6 May 2026; grade A)**
- **Data:** US résumé data on **65 million workers at more than 280,000 firms (2015–2025)**. Adoption is identified from "GenAI integrator" job postings. Adopters are about **3.7%** of firms but about **16%** of employment. — [Hosseini & Lichtinger, May 2026 PDF](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf); [SSRN 5425555](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5425555)
- **Difference-in-differences:** from 2023Q1, junior employment at adopting firms falls about **9% after six quarters** relative to non-adopters. Senior employment shows no break in trend.
- **Triple-difference** (firm×time and industry×time×seniority fixed effects): also about **9%** after six quarters.
- **Staggered event study:** about **8%** after eight quarters, with no significant pre-trends.
- **By exposure:** junior employment in high-exposure occupations falls about **7%** relative to low-exposure occupations between 2022Q4 and 2025Q1.
- **Mechanism:** the decline comes mainly from **slower hiring rather than separations**, and GenAI-exposed tasks are increasingly removed from junior job postings.
— [Hosseini & Lichtinger PDF](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf)
- The paper uses Anthropic Economic Index data to show that real usage leans toward automation for junior-occupation tasks and toward augmentation for senior-occupation tasks. — [Hosseini & Lichtinger PDF](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf)

**Other studies cited in Hosseini & Lichtinger's literature review (secondary citation; original papers not read)**
- **Lodefalk et al. (2026), Sweden:** employment of 22–25-year-olds in high-exposure occupations fell about **5.5%** relative to less-exposed occupations within the same employers. Workers over 50 saw a slight increase.
- **Crane & Soto (2026), US CPS:** growth in computer-programmer employment is about **3 percentage points lower** after ChatGPT than before, controlling for industry shocks.
- **Simon (2025):** entry-level postings fell **more than 35%** since January 2023. A 10-point rise in exposure predicts an 11% fall in entry-level demand.
- **Chandar (2025) and the FT (2025)** find no systematic differences in CPS data. **Eckhardt & Goldschlag (2025)** find significant unemployment differences for only 2 of 5 exposure measures.
— [Hosseini & Lichtinger PDF](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf)

**Independent survey-data check (grade B, single author, preprint)**
- **Bhardwaj (arXiv 2612.08082, 16 Nov 2026):** uses 141 monthly CPS files (January 2015 to October 2026). The exposed-to-unexposed employment ratio for ages 22–25, relative to ages 35–49, fell **9.0%** (95% CI 3.2–14.4%).
  - About **38%** of that comes from older workers' ratio rising.
  - Against ages 50–64, the CI includes zero.
  - In a window matched to the payroll study, the fall is **9.2%** (CI 1.4–16.9%), "below the 19% payroll gap."
  - The decline is concentrated in December 2025 to October 2026, and the base-year ratio was already below most 2015–19 values.
  - The author says the design does not identify the effect of GenAI.
  — [arXiv 2612.08082](https://arxiv.org/abs/2612.08082)

**Null / small-effect evidence**
- **Humlum & Vestergaard (Denmark; BFI WP 2025-56, later NBER w33777 "Still Waters, Rapid Currents"):**
  - Data: adoption surveys of 25,000 workers in 7,000 workplaces across 11 exposed occupations, linked to employer-employee registers.
  - The study finds precise **null effects on earnings and hours**. The NBER version rules out effects larger than **2%** two years after adoption; the earlier version reported 1%.
  - Self-reported time savings are about **3%**.
  — [BFI working paper](https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effects/); [NBER w33777](https://www.nber.org/papers/w33777)
- **Yale Budget Lab:** its April 2026 update finds the occupational mix is shifting somewhat faster than before but "not yet changing in ways that clearly align with the introduction of AI". Its recent-graduate test compares ages 20–24 with 25–34. I could not open the full April PDF, so this rests on search summaries. — [Yale Budget Lab, April 2026 PDF](https://budgetlab.yale.edu/node/1419/pdf); [Yale Budget Lab tracker page](https://budgetlab.yale.edu/research/evaluating-impact-ai-labor-market-current-state-affairs)
- **NY Fed, 2026 Q3:** recent-graduate unemployment is **5.2%**, the lowest in more than a year, and underemployment is **42.5%**. — [NY Fed College Labor Market](https://www.newyorkfed.org/research/college-labor-market)
  - In secondary coverage of the NY Fed by-major table (2024 ACS data), computer engineering has **7.8%** unemployment (2nd highest of 73 majors) and computer science about **7.0%** (from 4.3% in 2022). Both have underemployment below 20%, and median early-career pay is **$90k (CE)** and **$87k (CS)**. — [VnExpress (secondary; grade C)](https://e.vnexpress.net/news/tech/tech-news/us-s-computer-engineering-grads-post-second-highest-unemployment-rate-5048192.html)
  - Indeed reports that a New York Fed argument links remote work, rather than AI, to graduates' difficulties. — [Indeed Hiring Lab, 23 Jul 2026](https://hiringlab.indeed.com/2026/07/23/the-labor-market-is-tilting-toward-seniority/)

**Postings and hiring-flow data (US, grade B/C)**
- **Indeed Hiring Lab (US):**
  - Entry-level roles were **4.5%** of software-development postings in Q1 2026, the lowest of any sector. Senior roles were **69.3%**.
  - From 2019 to 2025, tech's entry-level share fell just over 1 pp, its mid-level share fell 7.7 pp, and its senior share rose 9 pp.
  - Seniority is classified from task content (entry level = 0–1 years), with about 95% accuracy on manual checks.
  - Indeed does **not** attribute the shift to AI alone. It also cites Fed rate hikes and the post-pandemic correction.
  — [Indeed Hiring Lab, 23 Jul 2026](https://hiringlab.indeed.com/2026/07/23/the-labor-market-is-tilting-toward-seniority/)
- **Indeed Hiring Lab, "AI and Job Postings: From Destruction to Creation?" (8 Jul 2026):**
  - US software-development postings are up almost **15%** since Claude Code launched (24 Feb 2025), while all postings fell 7%.
  - They are still about **27.5% below** February 2020.
  - **71%** of the May 2025–May 2026 increase came from senior roles and **37%** from AI-titled roles (the two overlap).
  — [Indeed Hiring Lab](https://hiringlab.indeed.com/?p=20708)
- **SignalFire State of Talent 2025:**
  - New grads were **7%** of Big Tech hires, with new-grad hiring down 25% from 2023 and **more than 50% from 2019**.
  - At startups, new grads were under 6% of hires, down more than 30% from 2019.
  - Big Tech hiring of people with 2–5 years' experience rose 27%.
  — [SignalFire 2025](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2025)
  - The "50%" figure is about the share of hires, not absolute headcount. — [Semafor](https://www.semafor.com/article/05/21/2025/tech-companies-are-hiring-fewer-early-career-workers-report-says)
- **SignalFire State of Talent 2026 (22 Jun 2026):**
  - New-grad hiring is down about **65%** at 12 "Tech Majors" and about **76%** at early-stage startups compared with 2019.
  - Total Tech Major hiring is 25% below 2019; in 2022 it was 63% above.
  - Graduates of the top 20 US CS programs are **45% less likely** to land a Tech Major role.
  - Data come from the proprietary "Beacon AI" platform (650M+ profiles). The report presents AI as a cause but does not isolate it.
  — [SignalFire 2026](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026)
- **Burning Glass Institute & Girls Who Code, "Computer Science Still Matters" (December 2026, via Fortune):**
  - Covers early 2022 to early 2026, using tens of millions of postings.
  - Software postings asking for **≤2 years' experience fell from 19.3% to 14.1%**, while those asking for **≥10 years rose from 10.7% to 15.9%**.
  - Entry-level software-developer postings fell **nearly 30%** since ChatGPT.
  - Overall software-developer employment kept growing after 2023.
  — [Fortune, 8 Dec 2026](https://fortune.com/2026/12/08/young-workers-ai-entry-level-software-jobs-bar-going-up-burning-glass-girls-who-code/)
- **Burning Glass Institute, "No Country for Young Grads" (July 2025):** the problem is described as structural. It names four drivers: an AI "Expertise Upheaval" eliminating junior tasks, lean post-pandemic staffing, AI as an accelerant, and a graduate glut. The public page gives no CS-specific figures. — [Burning Glass Institute](https://www.burningglassinstitute.org/research/no-country-for-young-grads)

### Inferences
- The *direction* is well supported across three independent data types: payroll (ADP), résumés (Hosseini & Lichtinger), and postings (Indeed, Burning Glass, Lightcast-based work). Entry-level and junior demand in AI-exposed, codified-knowledge occupations has weakened relative to senior demand since 2023, and the mechanism is fewer hires.
- The *size* is uncertain. It ranges from about 5% (Sweden, within-employer) to about 9% (US résumé DiD; CPS ratio) to about 19% (ADP descriptive gap). Survey data give roughly half the ADP magnitude, and education controls attenuate the ADP result.
- Attributing the effect to AI rather than to rate shocks or the post-2022 correction is stronger in the firm-level adoption design (Hosseini & Lichtinger: firm×time fixed effects, event study with no pre-trends) than in occupation-exposure designs. Even there, it rests on "integrator posting" as an adoption proxy.
- Software postings and senior employment recovered in 2025–26 while junior shares kept falling. That pattern looks more like seniority-biased restructuring than a cyclical downturn alone, which would normally hit all levels.

### Gaps
- I could not access the original August 2025 Canaries PDF (the URL now serves the 2026 version). The widely quoted "~20% decline in software developers aged 22–25 from the late-2022 peak" is therefore **not verified** here. The August 2026 version shows software developers only in appendix figures, without a headline percentage in the text.
- **Not verified:** the February 2026 Stanford note on interest rates and timing, the Yale Budget Lab full numeric results, and the IZA/Lightcast paper (reported in secondary sources as a 14–15% relative fall in junior software-developer vacancies). Also unverified: a *Contemporary Economic Policy* paper reported in a secondary search summary as finding that GitHub Copilot adoption *raised* firms' monthly probability of hiring software engineers by 3–5%, driven by entry-level hires. Its primary URL was not found, so it is excluded from the CSV but noted as potential counter-evidence.
- The Indeed figure that all-sector entry-level postings were down 7.5% year on year (May 2026) appeared only in a search snippet ([Indeed](https://hiringlab.indeed.com/?p=20778)) and was not fetched.

## 2. What is the productivity evidence for AI coding assistants?

### Takeaway
Controlled evidence shows large speed-ups on narrow, well-specified tasks (about 56%) and moderate gains in field deployments (about 26% more completed tasks), with larger gains for juniors (27–39%) than seniors (8–13%). The one RCT on experienced developers working in mature codebases with early-2025 tools found a **19% slowdown**. METR's late-2025 follow-up points to speed-ups but is badly compromised by selection. Company "share of code AI-generated" claims (Google 75% of new code) measure *generation*, not productivity or headcount.

### Cited Findings
- **Peng, Kalliamvakou, Cihon & Demirer (2023), GitHub Copilot RCT:** developers implementing an HTTP server in JavaScript finished **55.8% faster** with Copilot. — [arXiv 2302.06590](https://arxiv.org/abs/2302.06590)
- **Cui, Demirer, Jaffe, Musolff, Peng & Salz:** three field experiments at Microsoft, Accenture and an anonymous Fortune 100 firm, published in *Management Science*.
  - Completed weekly tasks rose **26%** on average.
  - Recent hires and juniors gained **27–39%**; seniors gained **8–13%**.
  - Adoption was about 60% after a year, higher among less-experienced developers.
  — [MIT Sloan summary](https://mitsloan.mit.edu/ideas-made-to-matter/how-generative-ai-affects-highly-skilled-workers); [Management Science DOI 10.1287/mnsc.2025.00535](https://pubsonline.informs.org/doi/suppl/10.1287/mnsc.2025.00535)
- **METR RCT (early 2025):** 16 experienced open-source developers, 246 tasks. AI use made tasks take **19% longer** (CI +2% to +39%), while developers believed AI had made them about 20% faster. — [METR update, 24 Feb 2026](https://metr.org/blog/2026-02-24-uplift-update/); [arXiv 2507.09089](https://arxiv.org/pdf/2507.09089)
- **METR follow-up (late 2025):** 57 developers, 143 repos, 800+ tasks.
  - Estimated effect: **−18%** time (CI −38% to +9%) for returning developers and **−4%** (CI −15% to +9%) for new recruits.
  - 30–50% of developers withheld tasks they did not want to do without AI.
  - METR calls the data "only very weak evidence" and believes speed-ups were probably larger in early 2026 than in early 2025. It is redesigning the study.
  — [METR, 24 Feb 2026](https://metr.org/blog/2026-02-24-uplift-update/)
- **DORA 2025, "State of AI-assisted Software Development":**
  - About **90%** of respondents use AI at work, up 14% from 2024 (n ≈ 5,000).
  - AI adoption is now associated with higher delivery throughput (reversing 2024) but still with higher instability.
  - DORA frames AI as an "amplifier" of existing organisational strengths and weaknesses.
  — [Google blog on DORA 2025](https://blog.google/technology/developers/dora-report-2025/); [DORA 2025 report PDF](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf)
  - About **30%** of users report little or no trust in AI-generated code (secondary). — [Splunk review](https://www.splunk.com/en_us/blog/learn/state-of-devops.html)
- **Google, share of new code AI-generated:**
  - "More than a quarter" (October 2024).
  - "Well over 30%" (April 2025).
  - 50% (fall 2025).
  - **75%** of new code "AI-generated and approved by engineers" (Pichai at Cloud Next, April 2026).
  — [Semafor, 24 Apr 2026](https://www.semafor.com/article/04/24/2026/google-ceo-says-75-of-companys-new-code-is-ai-generated); [Fast Company](https://fastcompany.com/91531519/google-ceo-says-75-of-the-companys-code-is-ai-generated); [ITPro (25%)](https://www.itpro.com/technology/artificial-intelligence/sundar-pichai-says-more-than-25-percent-of-googles-code-is-now-generated-by-ai-and-its-a-big-hint-at-the-future-of-software-development)
- **Anthropic Economic Index (India brief):** Indian Claude.ai conversations imply a **15x** task speed-up (12x globally). This is a model-estimated "economic primitive", not a measured productivity outcome. — [Anthropic India brief, 16 Feb 2026](https://www.anthropic.com/research/india-brief-economic-index)
- **SignalFire:** AI "dramatically increases" senior engineers' productivity and moves the bottleneck to code review. Engineers per engineering manager at Tech Majors rose to about 12 from 10 (2019). This is interpretation, not controlled evidence. — [SignalFire 2026](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026)

### Inferences
- In the RCTs, gains are larger for juniors *per task*. The labour-market data show junior *hiring* falling. Hosseini & Lichtinger reconcile the two: if output demand is inelastic, labour-saving productivity gains plus displacement of the simplest tasks reduce junior demand even when juniors gain most per task.
- "Share of code AI-generated" is not a productivity measure. It says nothing about review cost, defect rates (DORA instability), or headcount.
- Evidence from 2026 on agentic tools (Claude Code, Codex-style agents) is mostly observational or self-reported. No clean RCT on late-2026 agentic workflows was found.

### Gaps
- I did not verify a primary source for Microsoft's claim that 20–30% of its code is AI-written (Nadella, 2025). It is excluded.
- I found no published productivity RCT or field experiment run in an Indian IT services firm.

## 3. What do exposure indices say (task exposure versus realised usage)?

### Takeaway
Exposure indices rank software, data and clerical work as highly exposed, but they measure *potential* overlap, not displacement. Realised-usage data (Anthropic, Microsoft) confirm that software development is the single largest use case. Coding-agent usage is heavily automation-oriented (79% on Claude Code), and India's usage is the most software-concentrated of any country.

### Cited Findings
- **Eloundou et al., "GPTs are GPTs" (2023):** about **80%** of the US workforce could have at least 10% of tasks affected, and about **19%** at least 50%. About **15%** of tasks could be done significantly faster at the same quality, rising to **47–56%** with LLM-powered tooling. — [arXiv 2303.10130](https://arxiv.org/abs/2303.10130)
- **ILO (May 2025 refined index):** about **one in four** workers globally are in occupations with some GenAI exposure. The index covers about 30,000 tasks at the 6-digit ISCO level. The mean automation score is 0.29 (0.30 in 2023). The ILO expects transformation rather than elimination for most jobs. — [ILO research brief](https://www.ilo.org/publications/generative-ai-and-jobs-2025-update); [ILO WP 140](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure)
  - Clerical jobs have the highest exposure. Exposure has increased for "media-, software- and finance-related" occupations (search snippet of the ILO text). — [ILO WP 140](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure)
- **IMF (January 2024):** about **40%** of global jobs are exposed: 60% in advanced economies, 40% in emerging markets, 26% in low-income countries. In advanced economies about half of exposed jobs may benefit and half face reduced demand. — [IMF blog, Georgieva](https://www.imf.org/en/Blogs/Articles/2024/01/14/ai-will-transform-the-global-economy-lets-make-sure-it-benefits-humanity)
- **Microsoft Research (Tomlinson et al.), "Working with AI":** based on about 200,000 Bing Copilot conversations over 9 months. Information work is the most common and successful activity. Occupation-level applicability rose over the period (arXiv revised 23 Oct 2026). — [arXiv 2507.07935](https://arxiv.org/abs/2507.07935)
- **Anthropic Economic Index:**
  - Globally, Claude.ai use is **57% augmentation / 43% automation** (January 2026 report). — [Anthropic, Jan 2026](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report)
  - Software-development analysis of 500,000 coding interactions (April 2025): Claude Code was **79% automation** and Claude.ai **49%**. JS/TS was 31% and HTML/CSS 28% of queries. About 20% of tasks were UI/web app building. Startups were 32.9% of Claude Code conversations. — [Anthropic, 28 Apr 2025](https://www.anthropic.com/research/impact-software-development)
  - **India brief (16 Feb 2026; data 13–20 Nov 2025; India N=58,098):**
    - India has **5.8%** of global Claude.ai use (rank 2) but ranks 101/116 per capita.
    - **45.2%** of India's O*NET-mapped tasks are software-related, the highest share of any country.
    - Work use is 51.3% (46% globally). The AI autonomy score is 3.60 (3.38 globally).
    - Maharashtra, Tamil Nadu, Karnataka and Delhi account for 51.9% of use.
    - The brief gives **no** India-specific automation/augmentation split.
    — [Anthropic India brief](https://www.anthropic.com/research/india-brief-economic-index)

### Inferences
- In theory, India's IT export model is more exposed than the average economy, because its computing workforce is concentrated in codified, specification-driven tasks (application development, maintenance, testing). The Anthropic India data show that Indian AI use is dominated by exactly those tasks. That is usage, not displacement.
- High automation shares in agentic coding tools mean coding work is being delegated, not merely assisted. That supports the "displacement of junior task bundles" channel.

### Gaps
- None of the exposure indices give a validated India-specific occupational exposure for IT services roles. The ILO country breakdown for India was not retrieved.
- Microsoft's occupation-level applicability scores (for example for "computer and mathematical") were not retrieved. They are in the GitHub repo microsoft/working-with-ai, which was not accessed.

## 4. India: what do companies, NASSCOM, job portals and government say, and what has actually happened?

### Takeaway
**Corrected on 22 December 2026.** We first wrote that India had no causal study of AI and hiring. The World Bank published one on job *ads* in October 2025, and we missed it: see the [December 2026 update](refresh_dec_2026.md). No study covers actual fresher *hires*. What else exists is management commentary, headcount filings, portal indices and industry-body surveys.
- Realised outcomes: very weak net hiring at the top five IT firms in FY25–FY26, a recovery to +16,055 net adds in H1 FY27, and fresher intake well below the FY22 peak.
- Management rarely names AI as the reason for cuts. TCS explicitly denied AI caused its 2025 cuts.
- NASSCOM's president said in November 2026 that AI is a real concern for freshers.
- AI/ML postings are growing 20–32% year on year, while IT-services postings and 0–3-year roles are flat to negative.

### Cited Findings
**Company actions and commentary**
- **TCS, July 2025:** about **12,000** job cuts (about 2% of the workforce) during FY26. CEO K Krithivasan said: "This is not because of AI giving some 20 percent productivity gains." He attributed the cuts to "skill mismatch" and deployability. Most affected staff are reported to be mid-to-senior level. TCS reports AI upskilling of **550,000** employees at basic level and **100,000** at advanced level. — [Business Today, 28 Jul 2025](https://www.businesstoday.in/technology/news/story/tcs-slashing-jobs-this-year-ceo-krithivasan-says-ai-isnt-why-12000-employees-will-be-let-go-486518-2025-07-28)
  - Reuters reported that TCS did not answer questions on how many cuts were tied to AI adoption. — [Reuters via TradingView](https://ar.tradingview.com/news/reuters.com%2C2025%3Anewsml_L6N3TQ0HJ%3A0-india-s-new-it-playbook-begins-with-layoffs)
  - The shift to product-aligned delivery reduced demand for traditional project and program managers (Krithivasan: "When we did programs in the old waterfall method, we had multiple leadership teams. That's changing."). — [Business Today](https://www.businesstoday.in/technology/news/story/tcs-slashing-jobs-this-year-ceo-krithivasan-says-ai-isnt-why-12000-employees-will-be-let-go-486518-2025-07-28)
- **Fresher hiring (compiled from press; grade C/D):**
  - **TCS** hired over **44,000** freshers in FY26 and had made about **25,000** offers for FY27.
  - **Infosys** targets "at least **20,000**" freshers in FY27 (CFO Jayesh Sanghrajka) and onboarded about **8,000** in the September quarter.
  - **HCLTech** expects **10,000–11,000** graduate hires and onboarded **6,136** freshers in the September quarter.
  - **Wipro** has no fresher target. CHRO Saurabh Govil called hiring "completely on demand, very volatile environment".
  - The TCS CHRO tied future hiring to demand, "especially for AI skills".
  — [Masai School compilation (secondary)](https://www.masaischool.com/blog/fresher-hiring-2027-it-services-what-to-expect/)
- **Net headcount, top five IT firms:**
  - H1 FY27 net adds were **+16,055**, against **+3,097** in H1 FY26.
  - Q2 FY27: TCS +4,258, Infosys +4,480, Tech Mahindra +1,928, Wipro −6,716.
  - UnearthInsight estimates freshers at about **60–65%** of net adds, or **12,000–13,000** freshers in H1 FY27, and expects FY27 net adds below 30,000–40,000.
  — [Lapaas Voice citing Business Standard/Moneycontrol](https://lapaasvoice.com/indian-it-companies-add-16055-employees-in-h1fy27)
  - **Conflict:** the Masai compilation's "about 24,000 graduates in H1" for TCS alone is inconsistent with UnearthInsight's 12,000–13,000 for all five firms combined. Gross onboarding and net adds are being mixed. Treat both as unverified until checked against company filings.
- A secondary analysis claims IT-services fresher intake fell from about **600,000 (FY22)** to about **120,000 (FY25)**. Its provenance is unknown (grade D). — [Masai/aggregator search result](https://www.masaischool.com/blog/fresher-hiring-2027-it-services-what-to-expect/)
- **The Register (January 2026):** argued that the big four had largely stalled hiring while leaning on AI, hiring people with AI skills "as fast as they can find them" while retraining senior staff. The article itself could not be fetched (paywall redirect); this is from the search summary. — [The Register, 19 Jan 2026](https://www.theregister.com/2026/01/19/hcl_infosys_tcs_wipro_results/)

**NASSCOM / industry bodies**
- **NASSCOM president Rajesh Nambiar (to Nikkei Asia, reported 7 Nov 2026):** "From a fresher's point of view, it is a concern, (and) I will not sugarcoat it any differently." Basic coding and testing, the traditional entry work, are being automated. The article also gives about **6 million** direct tech jobs in FY26, net **+135,000** (+2.3%), and **2.6 million** engineering/technology enrolments across 5,903 institutions. — [AI Weekly summary of Nikkei Asia](https://aiweekly.co/alerts/nasscom-chief-warns-ai-is-squeezing-indias-it-freshers-out)
- **NASSCOM "State of AI-Native Talent in India" (July 2026):** reported as finding about 90% of early-career tech talent "AI-native or AI-proficient". One secondary piece says more than 90% use AI tools but only **23%** qualify as AI-native engineers. NASSCOM also flagged a decline in "deep engineering skills". The primary report and the Business Standard and YourStory articles returned 403 errors. — [Business Standard headline](https://www.business-standard.com/technology/artificial-intelligence/90-of-engineering-graduates-ai-native-or-ai-proficient-nasscom-study-126071400958_1.html); [YourStory headline](https://yourstory.com/2026/07/as-ai-automates-routine-tasks-nasscom-flags-decline-in-deep-engineering-skills)
- **Deloitte–NASSCOM (August 2024):** India's AI talent demand is projected to rise from about 600,000–650,000 to more than **1.25 million** by 2027. This is a projection. — [Deloitte India press release](https://www.deloitte.com/in/en/about/press-room/bridging-the-ai-talent-gap-to-boost-indias-tech-and-economic-impact-deloitte-nasscom-report.html)
- **TeamLease Digital (2026):**
  - The GenAI skills gap is about **53%** and the cloud gap **55–60%**.
  - Only **16%** of IT professionals have AI skills.
  - AI-core roles start at **2.5–3x** AI-support pay.
  — [YourStory, Sep 2026](https://yourstory.com/2026/09/talent-gap-genai-cloud-india-stands-53-60-teamlease-digital-report); [CareerIndia, 14 Dec 2026](https://www.careerindia.com/news/india-ai-hiring-trends-2026-top-roles-salary-insights-essential-skills-011-70131.html)

**Job-portal indices (Naukri JobSpeak; grade C)**
- **June 2026:** AI/ML roles up **25%** year on year; overall white-collar hiring up 6%. — [Naukri](https://www.naukri.com/blog/naukri-jobspeak-white-collar-hiring-grows-6-in-june-2026-ai-ml-and-fresher-hiring-lead-the-charge/)
- **August 2026:** AI/ML up **31%** and fresher hiring up 15% year on year; overall up 14% (search-result snippet; the page returned 403). — [Naukri](https://www.naukri.com/blog/naukri-jobspeak-white-collar-hiring-grows-14-in-aug-fresher-hiring-ai-roles-lead/)
- **September 2026:** IT/software hiring **−4%** year on year and AI/ML **+20%**. — [Indian Television](https://indiantelevision.com/mam/india-white-collar-hiring-grows-2-per-cent-in-september-2026/)
- **October 2026:** overall **+14%** (index 2,836 against 2,480); IT/software services **+5%**; AI/ML **+32%**; GCCs **+18%** (search-result snippet). — [Naukri](https://www.naukri.com/blog/naukri-jobspeak-white-collar-hiring-grows-14-in-october-manufacturing-roles-lead/)
- **October–November 2026 reading:** overall **+2%**; AI/ML **+20%**; **"0–3 years" roles −0.5%**; GCCs +7%. This **conflicts** with the October-only figures, so the base period is probably different. — [CareerIndia, 14 Dec 2026](https://www.careerindia.com/news/india-ai-hiring-trends-2026-top-roles-salary-insights-essential-skills-011-70131.html)
- **FY26:** white-collar hiring closed up **8%**, "the strongest job growth in three years" (headline only). — [Naukri, March 2026](https://www.naukri.com/blog/naukri-jobspeak-march-26-records-a-9-rise-in-white-collar-hiring-as-fy26-closes-at-8-the-strongest-job-growth-in-three-years/)

**Vendor projections (grade C; projections, not observations)**
- **ServiceNow/Pearson (November 2024):** AI will drive **2.73 million** new tech jobs in India by 2028. The workforce is projected to grow from 423.73M to 457.62M. Software application developers are projected at +109,700, software testers at +45,300, and system administrators to have 6.9 hours a week automated or augmented. — [ServiceNow press release](https://newsroom.servicenow.com/press-releases/details/2024/Indias-workforce-to-grow-by-33-9-million-with-AI-transformation-driving-2-73-million-tech-jobs-by-2028-ServiceNow-AI-Skills-and-Jobs-Report-11-13-2024-traffic/default.aspx); [Entrepreneur India](https://india.entrepreneur.com/technology/ai-will-drive-273-million-new-tech-jobs-in-india-by-2028/482813)
- **ServiceNow/Pearson (2025):** agentic AI will "redefine" **10.35 million** roles by 2030, with more than 3 million new tech jobs by 2030. — [ServiceNow 2025 press release](https://newsroom.servicenow.com/press-releases/details/2025/Indias-leap-to-AI-Maturity-begins-with-skills-as-Agentic-AI-expected-to-redefine-10-35-million-jobs-by-2030-New-ServiceNow-Report-2025/default.aspx)

### Inferences
- **Announcements versus realised changes.** The only realised large cut, TCS's 2025 reduction of about 12,000, was officially *not* attributed to AI and fell mostly on mid/senior levels. Fresher intake did fall sharply from FY22, but the evidence cannot separate AI from the post-FY22 demand slump, discretionary-spend cuts and bench clean-ups. The FY27 recovery in net adds (mostly freshers) shows that fresher hiring did not collapse to zero once demand improved.
- Indian portal data show the same seniority and specialisation tilt as the US: AI/ML and GCC demand is growing, while general IT services and 0–3-year roles are flat or falling. That fits the "pyramid narrowing" hypothesis. It is correlational.
- Vendor projections (2.73M jobs; 10.35M roles "redefined") are scenario estimates and should not be treated as observed job creation.

### Gaps
- **Economic Survey 2024-25:** the AI-and-labour chapter PDF on indiabudget.gov.in returned 403. Its contents could not be verified and are **not cited**.
- No primary earnings-call transcripts (TCS, Infosys, Wipro, HCLTech, Cognizant) were accessed. As a result, specific "pyramid reshaping", "decoupling revenue from headcount" and "AI-led productivity" quotes from Infosys, HCLTech, Wipro and Cognizant are **not verified** in these notes. Cognizant's statements were not retrieved at all.
- **Not accessed:** the Indeed India AI/GenAI posting data, the NASSCOM AI-native report primary PDF, and the NASSCOM Strategic Review FY26 primary document.
- There is no India dataset comparable to ADP or résumé panels for measuring fresher *employment* by AI exposure. The World Bank's 2025 study uses job ads instead. This is still a major gap for claims about hiring.

## 5. Are new AI roles (AI engineer, MLOps, LLM app developer, evaluation, forward-deployed engineer, AI safety) accessible to fresh BTech graduates?

### Takeaway
AI-titled roles are a fast-growing *share* of engineering demand, but the evidence points to experience-weighted demand. In the US, much of the posting rebound is senior and AI-titled. In India, AI/ML postings grow at 20–32% while 0–3-year postings are flat. These roles do not (yet) absorb freshers at the scale the traditional services pyramid did.

### Cited Findings
- **SignalFire 2026, change in share of engineering roles since ChatGPT:** AI/ML engineers **+39%**, research engineers **+28%**, forward-deployed engineers **+30%**, sales engineers about +11%, cybersecurity +3%, front-end engineers about **−25%**. — [SignalFire 2026](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026)
- **Indeed (US):** of the May 2025–May 2026 increase in software postings, **37%** came from AI-titled roles and **71%** from senior roles (overlapping). — [Indeed Hiring Lab](https://hiringlab.indeed.com/?p=20708)
- **Burning Glass/GWC:** postings asking for ≤2 years fell from 19.3% to 14.1%, and those asking for ≥10 years rose from 10.7% to 15.9%. — [Fortune](https://fortune.com/2026/12/08/young-workers-ai-entry-level-software-jobs-bar-going-up-burning-glass-girls-who-code/)
- **India, CareerIndia (14 Dec 2026):** headlined "Why Companies Are Skipping Freshers for Specialized Talent". AI/ML is up 20% while 0–3-year roles slipped 0.5%. Top roles cited are GenAI engineer, MLOps engineer, data engineer for AI, AI security engineer and AI product manager. — [CareerIndia](https://www.careerindia.com/news/india-ai-hiring-trends-2026-top-roles-salary-insights-essential-skills-011-70131.html)
- **HCLTech's fresher intake** is reported to have shifted toward an "elite" data/AI/cybersecurity cohort of 15–20% of intake. This is unverified secondary reporting. — [Masai compilation](https://www.masaischool.com/blog/fresher-hiring-2027-it-services-what-to-expect/)
- **Naukri AI jobs report (2025; exact month not verified):** AI job growth for entry-level roles reported at +34%. This is an older figure from a search snippet and is not in the CSV. — [Naukri AI jobs report](https://www.naukri.com/blog/naukri-ai-jobs-report/)

### Inferences
- Forward-deployed, research and AI/ML engineering roles have grown as a share of the role mix, while front-end (an easy entry route) shrank. For BTech freshers this means the role mix is moving toward work that needs either demonstrable projects or experience.
- Postings for AI roles that are open to freshers exist and are growing from a small base. The absolute count is not enough to offset a narrower services pyramid.

### Gaps
- **Not found:** systematic posting-level evidence on experience requirements for AI engineer, MLOps, AI evaluation, prompt/agent engineering or AI safety roles, either in India (Naukri, Foundit, LinkedIn) or globally. No source gave the share of AI postings open to 0–1-year candidates or requiring a master's/PhD.
- No data found on AI-safety or AI-evaluation hiring volumes.

## 6. What do employers expect of freshers (AI fluency, productivity), and how are interviews and coding assessments changing?

### Takeaway
There is qualitative and survey evidence that the bar has risen. Employers ask for less tool-specific and more problem-solving and communication skill, more experience, and AI fluency. NASSCOM benchmarks "AI-native" talent. I could not verify primary evidence on changes to interview and assessment formats.

### Cited Findings
- **Entry-level computing postings, three years to early 2026:** mentions of problem-solving, communication and collaboration rose **18%**, while mentions of named tools and platforms fell **11%**. Burning Glass researcher: employers have "stopped hiring people to learn on the job". — [Fortune / Burning Glass, Dec 2026](https://fortune.com/2026/12/08/young-workers-ai-entry-level-software-jobs-bar-going-up-burning-glass-girls-who-code/)
- **NASSCOM (July 2026)** launched a benchmark of AI capability among early-career professionals ("State of AI-Native Talent") and urged academia to move beyond traditional coding instruction. Nambiar: "the level of transformations required in the curriculum has never been this significant." — [AI Weekly/Nikkei](https://aiweekly.co/alerts/nasscom-chief-warns-ai-is-squeezing-indias-it-freshers-out); [Business Standard headline](https://www.business-standard.com/technology/artificial-intelligence/90-of-engineering-graduates-ai-native-or-ai-proficient-nasscom-study-126071400958_1.html)
- **US hiring-manager survey (Intelligent, April 2024):** 78% of 804 respondents anticipate laying off recent graduates due to AI. This is an intention survey of low reliability. — [cited in Hosseini & Lichtinger](https://raw.githack.com/s-mahdihosseini/Website/b99fa2962dcc4c165bbc3c41dd283afa99c5ccfb/GenAI_SenBTC_May_2026.pdf)
- **TCS** links redeployment to AI skill levels and reports 550,000 basic and 100,000 advanced AI-trained staff. — [Business Today](https://www.businesstoday.in/technology/news/story/tcs-slashing-jobs-this-year-ceo-krithivasan-says-ai-isnt-why-12000-employees-will-be-let-go-486518-2025-07-28)
- **METR:** developers increasingly refused to work without AI. 30–50% withheld tasks they did not want to do without AI, which suggests AI use is now a work norm. — [METR](https://metr.org/blog/2026-02-24-uplift-update/)

### Inferences
- If juniors can no longer "learn on the job" through simple tickets, employers will screen for evidence of judgement, code review, debugging of AI output and domain context, not raw syntax. This is consistent with the falling tool-mention and rising soft-skill shares.

### Gaps
- **Not verified with primary sources:** employers allowing or requiring AI in coding interviews (for example reported pilots by large US tech firms), changes in HackerRank/CodeSignal-type assessments, and Indian mass-recruiter test formats (TCS NQT, Infosys, Wipro), because search budget ran out. Treat any claims on this topic as unverified.

## 7. Which tasks and occupations are most exposed, and which are complementary?

### Takeaway
The most exposed are codified, well-specified tasks: routine coding (UI/web app building especially), testing, simple debugging, maintenance, clerical work and customer support. Complementary areas are tacit, experience-based, systems-level and accountability-heavy work. Empirically, declines track *automative* usage and codified knowledge. Experienced workers in tacit-knowledge occupations are growing.

### Cited Findings
- Declines for young workers are concentrated in occupations where AI usage substitutes for tasks and in **codified-knowledge** occupations. **Tacit-knowledge** occupations show faster employment growth for experienced workers. — [Stanford DEL PDF](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf)
- **Anthropic coding usage:** JS/TS (31%) and HTML/CSS (28%) dominate. UI/UX component and web/mobile app development make up about 20% of tasks, and Claude Code usage is 79% automation. — [Anthropic, Apr 2025](https://www.anthropic.com/research/impact-software-development)
- **Front-end engineer share** fell about 25% since ChatGPT, while cybersecurity rose 3% and AI/ML 39%. — [SignalFire 2026](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026)
- **ILO:** clerical work has the highest exposure; media, software and finance exposure is increasing. — [ILO WP 140](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure)
- **NASSCOM president:** basic coding and software testing, the traditional starting work for graduates, are being automated. — [AI Weekly/Nikkei](https://aiweekly.co/alerts/nasscom-chief-warns-ai-is-squeezing-indias-it-freshers-out)
- **Indian IT mix shift:** demand is falling for application maintenance, manual testing and basic service desk, while hiring moves toward AI, cloud, cybersecurity and specialised engineering (TeamLease Digital CEO via Business Standard). — [Lapaas Voice](https://lapaasvoice.com/indian-it-companies-add-16055-employees-in-h1fy27)
- Customer service representatives aged 22–25 also show "noticeable declines" in ADP data. — [Canaries Dashboard](https://digitaleconomy.stanford.edu/project/indicators/canaries-dashboard/)

### Inferences
- India's traditional fresher entry tasks (ADM, manual testing, L1 support, BPO-adjacent IT support) overlap heavily with the most-exposed, automation-oriented task cluster. Systems, infrastructure, security, cloud and domain-heavy engineering look relatively complementary.

### Gaps
- No India-specific task-level exposure study for IT/BPM roles was found. BPO-specific employment evidence for 2024–26 was not retrieved.

## 8. Net assessment: does AI increase or decrease total demand for computing talent, and how good is the evidence?

### Takeaway
As of 18 December 2026 the best evidence supports **composition change rather than aggregate collapse**:
- Total software employment and senior or AI-titled demand are stable to rising (US software postings +15% since February 2025; overall software-developer employment growing).
- Entry-level demand per unit of output is falling (junior shares, new-grad shares and junior employment at adopting firms are all down).

The Jevons-type expansion argument has support at the aggregate and senior level, but no evidence yet shows it restoring junior hiring. Causal identification is moderate at best (best: the Hosseini & Lichtinger firm-adoption event study), and the India-specific evidence covers job ads, not hires ([December 2026 update](refresh_dec_2026.md)).

### Cited Findings
- **No economy-wide displacement**, but a widening junior gap. — [Stanford DEL PDF](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf)
- **US software postings:** +15% since February 2025, but 27.5% below February 2020; the growth is senior- and AI-heavy. — [Indeed Hiring Lab](https://hiringlab.indeed.com/?p=20708)
- **Overall software-developer employment** kept growing after 2023 while entry-level postings fell about 30%. — [Fortune/Burning Glass](https://fortune.com/2026/12/08/young-workers-ai-entry-level-software-jobs-bar-going-up-burning-glass-girls-who-code/)
- **SignalFire:** the "AI Code Apocalypse" "has failed to materialize", while new-grad hiring at Tech Majors is down about 65% compared with 2019. — [SignalFire 2026](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026)
- **Denmark:** precise nulls on earnings and hours (bound of about 2%). — [NBER w33777](https://www.nber.org/papers/w33777)
- **Brynjolfsson et al.** note that productivity gains can raise or lower employment "depending on ... how elastic demand is for the output of those workers". — [Stanford DEL PDF](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf)
- **India:** FY26 direct tech employment grew 2.3% (+135,000) to about 6M. The top five IT firms added +16,055 net in H1 FY27. — [AI Weekly/Nikkei](https://aiweekly.co/alerts/nasscom-chief-warns-ai-is-squeezing-indias-it-freshers-out); [Lapaas Voice](https://lapaasvoice.com/indian-it-companies-add-16055-employees-in-h1fy27)
- **Indeed** names Fed rate hikes and the post-pandemic correction as potentially "at least partially at play". — [Indeed Hiring Lab, 23 Jul 2026](https://hiringlab.indeed.com/2026/07/23/the-labor-market-is-tilting-toward-seniority/)

### Inferences
- **Substitution channel.** The evidence is strongest for displacement of *junior task bundles* and reduced junior *hiring* at adopting firms, a 7–9% relative effect within 6–8 quarters in US résumé data.
- **Expansion (Jevons) channel.** Plausible at the aggregate level (posting rebound, growth of AI roles and GCCs), but it accrues mainly to experienced and specialised workers.
- **Confounders.** Rate hikes, the 2022 over-hiring reversal and the US R&D tax amortisation change (Section 174, noted by Brynjolfsson et al.) overlap in time with GenAI diffusion. In India, the FY23–FY25 demand slowdown in BFSI and US discretionary IT spend coincides with the fresher collapse.
- **Implication for Indian CS graduates.** The most defensible reading is a narrower and more selective entry funnel, with higher expected skill at entry (AI fluency plus fundamentals). It is not the disappearance of computing work. This is an inference from mostly US evidence plus Indian correlational data.

**Evidence-quality summary**

| Evidence type | Typical grade | Main limitation |
|---|---|---|
| Firm-adoption résumé DiD (Hosseini & Lichtinger) | A | Adoption proxy; US only |
| ADP payroll (Brynjolfsson et al.) | A | Descriptive; non-representative; education attenuation |
| CPS replication (Bhardwaj) | B | Single author; noisy; not causal |
| RCTs on productivity (Peng; Cui; METR) | A–B | Narrow tasks or small n; tools now outdated |
| Postings (Indeed, Burning Glass, Naukri) | B–C | Postings ≠ hires; classification methods vary |
| VC/vendor reports (SignalFire, ServiceNow) | C | Proprietary data; causal language not backed by design |
| Indian company commentary | C | Self-interested; AI attribution avoided or ambiguous |

### Gaps
- **Not found:** any study on Indian fresher employment by AI exposure (a World Bank study of job ads was found later: [December 2026 update](refresh_dec_2026.md)); Indian administrative data (PLFS by occupation/age) linked to AI exposure.
- No evidence was found for 2026 on agentic AI's realised headcount effects at Indian IT firms beyond press commentary.
- Search budget was exhausted before targeted searches on earnings transcripts (Infosys, HCLTech, Wipro, Cognizant), interview-format changes, and posting-level experience requirements for AI roles could be run. These remain open.
