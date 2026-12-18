# India: Macroeconomic Transformation, Labour Market and Digital/Tech Policy, 2010 to 18 December 2026

Scope and conventions. This note covers India only. The historical period is FY2010-11 to FY2019-20 (calendar 2010-2020). The contemporary period runs from 2020 to 18 Dec 2026. Labels used:
- "FY" means the Indian fiscal year (April to March).
- World Bank WDI national-accounts years are labelled by the starting calendar year of the fiscal year, so WDI "2025" is FY2025-26. This was checked against NSO figures, e.g. WDI 2019 = 3.87%, which matches FY2019-20's 3.9%.
- WDI balance-of-payments and CPI series are calendar years.

Every row is in `data/india_macro_labour.csv` (430 rows) and `data/india_policy_timeline.csv` (21 rows). The raw API pulls are in `data/raw/` and the build scripts in `data/make_*.py`, so the work can be reproduced. Source grades:
- **A**: primary official document or database read directly in this session.
- **B**: official figure seen via a search extract or a reputable secondary source, where the primary page could not be opened.
- **C**: media or aggregator report of official data, or Wikipedia.
- **D**: not verified in this session.

Search-budget disclosure. The shared web-search budget ran out partway through this task. As a result, CMIE CPHS, technical-degree unemployment, Budget 2025-26, state GCC policies, PLI outcomes, 5G, GST, demonetisation and NEP were **not** researched. They are listed as gaps and nothing was filled in for them.

---

## Q1. Macroeconomy 2010-2026: growth, size, inflation, rates, structure, services/software exports, FDI

### Takeaway
India grew faster in 2021-2026 than in the historical decade. Real growth averaged about 6.6% in FY11-FY20 and about 8.0% in FY22-FY26, on WDI figures. Growth came with a services- and ICT-export boom: ICT service exports roughly doubled from about $100bn (2020) to about $200bn (2025). Manufacturing's share of GDP did not rise. As of Dec 2026 the macro backdrop has turned to tightening. CPI has been above 6% since late 2026, and the RBI raised the repo rate to 6.00% on 4 Dec 2026, after the 2025 easing cycle that took it to 5.25%.

### Cited Findings
**Historical period (FY2010-11 to FY2019-20), World Bank WDI**
- Real GDP growth by FY (WDI label 2010-2019) was 8.5, 5.24, 5.46, 6.39, 7.41, 8.0, 8.26, 6.8, 6.45 and 3.87%, a simple mean of about 6.6%. — [World Bank WDI NY.GDP.MKTP.KD.ZG](https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.MKTP.KD.ZG?format=json)
- Nominal GDP was $1.68tn in FY11 and $2.84tn in FY20. GDP per capita was $1,348 in FY11 and $2,041 in FY20. — [WDI NY.GDP.MKTP.CD](https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.MKTP.CD?format=json); [WDI NY.GDP.PCAP.CD](https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.PCAP.CD?format=json)
- CPI inflation (calendar year) was 11.99% in 2010, 8.91% in 2011, 9.48% in 2012 and 10.02% in 2013. It fell to 4.91% in 2015, 3.33% in 2017 and 3.73% in 2019, after the inflation-targeting regime came in. — [WDI FP.CPI.TOTL.ZG](https://api.worldbank.org/v2/country/IND/indicator/FP.CPI.TOTL.ZG?format=json)
- Sector shares of GDP, FY11 to FY20:
  - Manufacturing: 17.0% to 13.5%.
  - Services: 45.0% to 50.1%.
  - Agriculture: 17.0% to 16.8%.
  - Source: [WDI NV.IND.MANF.ZS](https://api.worldbank.org/v2/country/IND/indicator/NV.IND.MANF.ZS?format=json); [NV.SRV.TOTL.ZS](https://api.worldbank.org/v2/country/IND/indicator/NV.SRV.TOTL.ZS?format=json); [NV.AGR.TOTL.ZS](https://api.worldbank.org/v2/country/IND/indicator/NV.AGR.TOTL.ZS?format=json)
- ICT service exports (BoP, calendar year) were $54.2bn in 2010, $74.8bn in 2014, $78.5bn in 2017 and $94.4bn in 2019. That is near-stagnation in 2014-2017, at about 1-2% a year. Total services exports went from $117.1bn (2010) to $214.8bn (2019). — [WDI BX.GSR.CCIS.CD](https://api.worldbank.org/v2/country/IND/indicator/BX.GSR.CCIS.CD?format=json); [WDI BX.GSR.NFSV.CD](https://api.worldbank.org/v2/country/IND/indicator/BX.GSR.NFSV.CD?format=json)
- FDI net inflows (IMF BoP liabilities basis, calendar year) were $27.4bn in 2010, $24.0bn in 2012, $44.0bn in 2015 and $50.6bn in 2019. — [WDI BX.KLT.DINV.CD.WD](https://api.worldbank.org/v2/country/IND/indicator/BX.KLT.DINV.CD.WD?format=json)
- Policy rate history. FRED/IMF IFS carries the RBI **Bank Rate**, which has been aligned with the MSF rate since Feb 2012. End-March Bank Rate values were 9.5 (2012), 8.5 (2013), 9.0 (2014), 8.5 (2015), 7.75 (2016), 6.75 (2017), 6.25 (2018), 6.5 (2019) and 4.65 (2020). Subtracting the MSF-repo corridor gives an implied end-March repo of 8.5, 7.5, 8.0, 7.5, 6.75, 6.25, 6.0, 6.25 and 4.40%. — [FRED INTDSRINM193N](https://fred.stlouisfed.org/series/INTDSRINM193N)
  - The corridor was 100bp to Apr-2016, 50bp to Aug-2019 and 25bp after that.
  - The repo values are my derivation (status "estimated"), not an RBI table.

**Contemporary period (FY2020-21 to Dec 2026)**
- Real GDP growth in WDI was -5.78% (FY21), 9.69% (FY22), 7.85% (FY23), 7.32% (FY24), 7.19% (FY25) and 7.82% (FY26). Nominal GDP was $3.91tn in FY26 and GDP per capita $2,670. — [WDI](https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.MKTP.KD.ZG?format=json)
- NSO Provisional Estimates (5 Jun 2026, new base 2022-23) put FY26 real GDP growth at 7.7%, against 7.1% in FY25. Q4 FY26 grew 7.8%, and the real GDP level was ₹323.12 lakh crore. — [DD News](https://ddnews.gov.in/en/indias-economy-grows-7-7-in-fy-2025-26-q4-growth-accelerates-to-7-8/); [Business Today](https://www.businesstoday.in/amp/latest/economy/story/indias-economy-accelerates-gdp-growth-hits-7-7-in-fy26-fastest-pace-in-two-years-535164-2026-06-05)
  - A later MoSPI table reportedly revises FY26 to 7.8% (not verified). WDI's 7.82% is consistent with that revision.
- **FY27 H1 (latest)**, from the NSO press note of 30 Nov 2026 (base 2022-23). — [MoSPI Q2 FY27 Press Note](https://www.mospi.gov.in/uploads/release_calendar/1796035887893_Press_Note_on_GDP_Estimates_for_Q2_2026-27.pdf)
  - Real GDP grew 7.9% in Q2 (vs 8.1% in Q2 FY26) and 7.9% in H1 (vs 7.5%).
  - Nominal GDP grew 12.5% in Q2. Nominal GDP was ₹89.84 lakh crore in Q2 and ₹178.11 lakh crore in H1.
  - Real GVA grew 7.8% in Q2 and 8.0% in H1.
  - By sector in Q2: secondary 9.6%, manufacturing 9.3%, tertiary 8.8%. "Financial, Real Estate, IT & Professional Services" grew 11.8%; the NSO explicitly cites "IT and Professional services" as a driver. Trade/transport/communication grew 6.9% and agriculture 2.1%. GFCF grew 10.4% and PFCE 7.1%.
- **CPI and inflation regime.**
  - Headline CPI was 6.17% in Nov 2026 (provisional, new base 2024=100). Food inflation was 9.04%, rural 6.74% and urban 5.46%. Nov 2026 was the highest reading since Oct 2024 and above the 6% upper tolerance band. — [MoSPI CPI Nov 2026](https://www.mospi.gov.in/uploads/latestReleases/latest_release_1797244360891_8394876e-f412-48b4-b0b5-0ebbf643aa45_Press_Release_of_CPI_for_November_2026.pdf); [DD India](https://ddindia.co.in/2026/12/indias-retail-inflation-rises-to-6-17-in-november-food-inflation-at-9-04/)
  - A year earlier the reading was 0.71% (Nov 2025) and 0.25% (Oct 2025) on the 2012 base. — [Business Standard](https://www.business-standard.com/amp/economy/news/retail-inflation-rises-marginally-to-0-71-in-november-from-0-25-in-oct-125121200683_1.html)
  - Calendar-year CPI in WDI: 6.62 (2020), 5.13 (2021), 6.7 (2022), 5.65 (2023), 4.95 (2024), 2.4 (2025). — [WDI](https://api.worldbank.org/v2/country/IND/indicator/FP.CPI.TOTL.ZG?format=json)
- **RBI, 4 Dec 2026.** — [RBI Monetary Policy Statement, 4 Dec 2026](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116)
  - The repo rate went up 50bp to **6.00%**. The vote was 5-1, with Nagesh Kumar voting for 25bp. The stance stays "calibrated tightening".
  - Reasons given: core CPI rose from 3.7% to 4.5%, plus El Niño and credit growth.
  - Projections: FY27 CPI 5.3% (Q3 6.3, Q4 6.1, Q1 FY28 5.8, Q2 FY28 5.3). FY27 GDP 7.5%, up from 7.2% (Q3 7.5, Q4 7.1, Q1 FY28 7.2, Q2 FY28 7.3).
  - The previous move was +25bp to 5.50% in Oct 2026, the first hike since Feb 2023. — [Deccan Herald](https://www.deccanherald.com/business/rbi-mpc-meeting-live-updtaes-repo-rate-hiked-by-50-bps-to-6-4241534)
  - Before that, a Dec 2025 cut took the repo to 5.25%. — [Outlook Business](https://www.outlookbusiness.com/economy-and-policy/rbi-reduces-repo-rate-by-25-bps-to-525-maintains-neutral-stance-lifts-fy26-growth-forecast)
- Sector shares in WDI for FY26: services 49.1%, manufacturing 13.5%, agriculture 16.5% of GDP. Manufacturing has stayed at about 13-14% since FY20. — [WDI](https://api.worldbank.org/v2/country/IND/indicator/NV.SRV.TOTL.ZS?format=json)
- **Software and computer services exports, from the RBI annual survey.** — [RBI Survey on Computer Software & ITES Exports 2025-26, 18 Sep 2026](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63625)
  - Software services exports were $204.7bn in FY25 and **$221.4bn** in FY26 (+8.2%). Including commercial presence (Mode 3), they were $218.6bn and $239.3bn (+9.5%).
  - Computer services were $138.1bn and **$153.4bn**, rising from 67.4% to 69.3% of the total. Within that, IT services were $131.3bn and $147.0bn; software product development fell from $6.8bn to $6.4bn.
  - ITES/BPO was $66.6bn and $68.0bn.
  - The US share rose from 52.9% to 54.1%. The on-site share fell from 9.3% to 8.3%.
  - Survey response: 2,363 of 7,569 firms, covering about 89% of exports.
- ICT service exports in BoP terms (calendar year) were $99.5bn (2020), $119.5bn (2021), $144.8bn (2022), $162.6bn (2023), $177.7bn (2024) and $200.3bn (2025). Total services exports were $203.1bn in 2020 and $412.3bn in 2025. — [WDI BX.GSR.CCIS.CD](https://api.worldbank.org/v2/country/IND/indicator/BX.GSR.CCIS.CD?format=json); [WDI BX.GSR.NFSV.CD](https://api.worldbank.org/v2/country/IND/indicator/BX.GSR.NFSV.CD?format=json)
- FDI net inflows (IMF BoP liabilities, calendar year) were $64.4bn (2020), $44.7bn (2021), $49.9bn (2022), $28.1bn (2023), $27.1bn (2024) and $40.8bn (2025). — [WDI](https://api.worldbank.org/v2/country/IND/indicator/BX.KLT.DINV.CD.WD?format=json)
- **DPIIT FDI equity.**
  - FY26 total was $58.85bn (+18%). Computer software & hardware was the top sector at **$13.9bn**, up from $7.8bn in FY25. Services were $10.01bn. — [India Briefing](https://www.india-briefing.com/news/india-fdi-inflows-fy-2025-26-top-countries-sectors-states-45422.html); [Tradebrains](https://tradebrains.in/money/fdi-report-fy-2025-26-top-10-countries-and-sectors-driving-foreign-investment-in-india/)
  - **H1 FY27** total was $42.33bn (+20%). Computer software & hardware took $10.10bn, behind services at $11.08bn. — [ThePrint](https://theprint.in/economy/fdi-equity-inflows-rise-20-pc-to-usd-42-33-bn-in-apr-sep-dpiit-data/3120078/)
  - Conflict: one outlet labels the $13.94bn figure as April-December rather than the full year.

### Inferences
- Measured in USD, ICT service exports grew about 9.1% a year from 2010 to 2025. The path was uneven: about 6% a year in 2010-16, near-flat in 2014-17, and about 15% a year in 2020-25. The post-2020 surge is the main macro channel behind 2021-22 fresher hiring. The slowdown to +8.2% in FY26 (RBI survey) suggests that channel is now growing more slowly.
- Off-site delivery is rising, and computer services' share is rising while product development falls. This fits a model of delivery from India, including GCC-style captive work, rather than product IP.
- The FY26 doubling of DPIIT FDI into computer software and hardware is consistent with GCC and data-centre investment. This is inference only: DPIIT does not split by sub-activity in the material accessed.
- The post-2020 growth acceleration came with a flat-to-falling manufacturing share (WDI: 14.1% in FY21, 13.5% in FY26). Growth has been services- and construction-led, which matters for how many non-IT employers hire CS graduates.
- Tightening in late 2026 (repo at 6.00%, CPI above 6%) is a headwind for startup funding and for interest-sensitive sectors heading into 2027. RBI still projects 7%+ growth.

### Gaps
- RBI's *own* annual BoP series for FY2010-11 to FY2025-26 could not be retrieved; RBI DBIE and the Handbook need interactive access. That covers the "software services" receipts line, total services exports, and **net FDI** (RBI's net-of-outward-FDI measure, widely reported to have collapsed in FY25). WDI calendar-year BoP data is used as a proxy. RBI FY figures differ in timing and in their net-FDI concept.
- RBI software-survey figures before FY25 (e.g. FY11-FY24) were not retrieved.
- Nominal FY26 GDP in INR and per-capita NNI for FY26 (PE) could not be confirmed.
- RBI repo for Mar 2010, Mar 2011 and Mar 2023 to Mar 2025 is not in the FRED series. The 2025 cut sequence (6.50 to 5.25) was only partially verified. All rates should be cross-checked against RBI DBIE.
- NSO GVA sector shares under the new 2022-23 base were not retrieved; the WDI shares mix base-year vintages.

---

## Q2. Labour market: PLFS, EUS/NSSO, ILO-IHD, CMIE — youth and graduate unemployment

### Takeaway
Official youth (15-29) unemployment fell steadily from 17.8% (PLFS 2017-18) to about 10% (2022-23 and 2023-24), on a usual-status basis. Urban youth unemployment remains high at 14.7% in 2023-24, and 16.9% on the weekly (CWS) measure in Nov 2026. Graduates are the most unemployment-prone education group: about 13% for all graduates aged 15+ in 2023-24, and 29.1% for *graduate youth* in 2022 per ILO-IHD. Educated youth made up about two-thirds of the unemployed. The PLFS revamp in January 2025, and the pre-2017 EUS/NSSO surveys, create methodology breaks that prevent a single 2010-2026 series.

### Cited Findings
**Historical (pre-PLFS, 2011-2016)**
- Labour Bureau 5th EUS (2015-16): unemployment for ages 15+ on usual status was 3.7%. A Labour Ministry note warns that PLFS and Labour Bureau results "are not comparable due to different sampling methodology and coverage". — [Parliament answer (eparlib)](https://eparlib.sansad.in/bitstream/123456789/695032/1/46666.pdf)
- A Rajya Sabha answer (Feb 2019) reports Labour Bureau EUS unemployment for "graduate & above" with a 2015-16 value of **18.4**. The extract was truncated, so the age group and status are unverified. — [Rajya Sabha PQ 247](https://rsdebate.nic.in/bitstream/123456789/693151/2/PQ_247_02012019_U2347_p282_p286.pdf)
- A Lok Sabha answer gives an all-India EUS figure of 5.1% for "educated youth" aged 18-29 in 2015-16. The definition was not verified from the extract. — [Lok Sabha AU352](https://eparlib.nic.in/bitstream/123456789/767112/1/AU352_13_16.pdf)
- ILO-IHD (computed from NSSO/PLFS unit data): youth unemployment rose from **5.7% (2000) to 17.5% (2019)** and fell to **12.1% (2022)**. — [ILO-IHD India Employment Report 2024, Executive Summary](https://www.ilo.org/media/534736/download)

**PLFS annual (July-June, usual status ps+ss), youth 15-29**, from [DGE/MoLE "Employment Indicators in India" (PLFS tables)](https://dge.gov.in/sites/default/files/2025-05/Employment_Indicators_In_India.pdf)

| Group | 2017-18 | 2018-19 | 2019-20 | 2020-21 | 2021-22 | 2022-23 | 2023-24 |
|---|---|---|---|---|---|---|---|
| All-India youth UR | 17.8 | 17.3 | 15.0 | 12.9 | 12.4 | 10.0 | 10.2 |
| Urban youth UR | 20.6 | 20.2 | 19.9 | 18.5 | 17.2 | 15.7 | 14.7 |
| Urban female youth UR | 27.2 | 25.7 | 24.9 | 24.9 | 21.6 | 21.7 | 20.1 |
| Rural youth UR | 16.6 | 16.0 | 12.9 | 10.7 | 10.6 | 8.0 | 8.5 |

- Youth WPR rose from 31.4% to 41.7% and youth LFPR from 38.2% to 46.5% (2017-18 to 2023-24).

**PLFS by education (age 15+, usual status)**
- Graduates: LFPR rose from 60.0% to 66.2% and WPR from 49.7% to 57.5% (2017-18 to 2023-24). Postgraduate & above: LFPR rose from 67.8% to 71.0% and WPR from 57.9% to 62.2%. — [DGE "Employment Situation in the Country"](https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf)
- The **implied unemployment rate** (1 − WPR/LFPR) for graduates is **17.2% (2017-18) and 13.1% (2023-24)**, and for PG & above 14.6% and 12.4%. A search extract of the DGE material gives graduates at 17.2 and **13.0** and PG+ at 14.6 and 12.4, which is consistent. The graduate rate is age 15+, not youth-specific. — [DGE](https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf)

**PLFS calendar-year (from 2023)**
- Unemployment for ages 15+ on usual status was 3.1% (CY2023) and 3.2% (CY2024). On CWS it was 5.0% and 4.9%. Urban CWS was 6.7% in both years, and urban usual status went from 5.2% to 5.0%. — [MoSPI Key Employment-Unemployment Indicators, PLFS 2024](https://www.mospi.gov.in/sites/default/files/publication_reports/Key_employment_unemployment_indicators_PLFS_2024_final.pdf)

**Revamped monthly PLFS (from Jan 2025; CWS)**
- The PLFS sample design was "revamped from January, 2025" to produce monthly rural and urban CWS estimates and rural+urban quarterly estimates. Nov 2026 is the 20th monthly bulletin. — [PLFS Monthly Bulletin Nov 2026](https://www.mospi.gov.in/uploads/publications_reports/publications_reports1797330065513_2b33cfec-5b9e-4518-8091-9a50c8b04506_Monthly_Bulletin_Nov_2026.pdf)
- Youth 15-29, rural+urban CWS unemployment, Jul to Nov 2026: 15.6, 15.1, 15.2, 14.7 and **14.0**. In Nov 2026 it was 12.9% for men and 16.8% for women. Urban youth: 18.6, 18.7, 19.0, 18.3 and **16.9** (urban female youth 23.8% in Nov). Rural youth: 12.5% in Nov. For ages 15+, the all-India rate was 4.7% and urban 6.3%; LFPR was 56.3%. — [PLFS Monthly Bulletin Nov 2026](https://www.mospi.gov.in/uploads/publications_reports/publications_reports1797330065513_2b33cfec-5b9e-4518-8091-9a50c8b04506_Monthly_Bulletin_Nov_2026.pdf)

**ILO-IHD India Employment Report 2024 (released 26 Mar 2024)**
- In 2022, youth unemployment was **29.1% among graduates** and 18.4% for youth with secondary education or above, against 3.4% for youth who cannot read or write. Educated young women had higher rates than men. — [ILO-IHD Executive Summary](https://www.ilo.org/media/534736/download)
- About two-fifths of technically qualified youth work in jobs unrelated to their qualification. The WPR among technically qualified non-student youth "has declined sharply, raising concerns about the quality of technical education". — [ILO-IHD Executive Summary](https://www.ilo.org/media/534736/download)
- Press reports of the full report give these figures:
  - Youth made up **82.9%** of all unemployed (2022).
  - The educated share of unemployed youth was **65.7%** (2022). Its 2000 baseline is reported inconsistently: 35.2% (Gktoday) vs 54.2% (Outlook).
  - Graduate youth unemployment was 34.5% for women and 26.4% for men.
  - Source: [Outlook](https://www.outlookindia.com/national/report-illiterate-youth-more-likely-to-be-employed-than-graduates-women-worst-affected); [Gktoday](https://www.gktoday.in/india-employment-report-2024/)
  - The "83% of unemployed are youth" statistic is often misreported as "83% of youth are unemployed".

**ILO modelled youth (15-24) unemployment (WDI)**
- 23.3% (2010), rising to 26.0% (2018), then 22.95% (2019), 17.7% (2022), 15.6% (2023) and 16.0% (2025). This is a model estimate, not a survey reading. — [WDI SL.UEM.1524.ZS](https://api.worldbank.org/v2/country/IND/indicator/SL.UEM.1524.ZS?format=json)

### Inferences
- Graduate unemployment (about 13% at 15+) is roughly 4× the overall usual-status rate (3.2%). Graduate *youth* unemployment is likely about 2-3× the graduate 15+ rate, per ILO-IHD's 29.1% in 2022. That puts fresh CS graduates in the highest-risk cell of India's labour market, even while aggregate indicators improve.
- The fall in youth unemployment from 2017-18 to 2023-24 came with rising LFPR and WPR, especially among rural women. Much of the improvement is rural and self-employment-driven (ILO-IHD notes pandemic-era growth in unpaid household work). It says little about the graduate-level salaried jobs relevant to CS graduates.
- Urban youth CWS unemployment of 16.9-19.0% in mid/late 2026 is the most relevant official high-frequency indicator for urban degree-holders, and it is not falling sharply. The Jul-Nov 2026 decline (19.0 to 16.9) may be seasonal; there is not yet a full year for comparison.

### Gaps
- **PLFS unemployment for technical-degree holders** (B.Tech/BE/MCA) and for graduates aged 15-29 was not retrieved. The PLFS 2023-24 annual report PDF URL returned 404, and the search budget ran out. The report's education tables (Statement on general and technical education) are the source to pull.
- **NSSO 68th round (2011-12)** graduate unemployment was not retrieved.
- **CMIE CPHS** graduate unemployment (e.g. for ages 20-24) was not researched; the search budget was exhausted. CMIE data is also paywalled.
- PLFS annual 2024-25, the calendar-2025 annual report and the quarterly 2025-26 bulletins were not parsed.
- The labour-market chapter of Economic Survey 2025-26 was not read directly.

---

## Q3. EPFO net payroll as a formal-hiring proxy (esp. ages 18-25)

### Takeaway
EPFO net payroll additions rose from about 61 lakh (FY19) to a peak of about 1.39 crore (FY23), then 1.31 crore (FY24). People aged 18-25 account for roughly 55-60% of new members. A full 2025-26 series was not retrieved. The PM-VBRY wage subsidy (from Aug 2025) means post-2025 first-timer counts partly reflect the incentive, not only underlying hiring.

### Cited Findings
- Net payroll additions across all ages: 15.5 lakh (Sep 2017 to Mar 2018), 61.1 lakh (FY19), 78.6 lakh (FY20), 77.1 lakh (FY21), 1.223 crore (FY22), **1.385 crore (FY23)** and 1.315 crore (FY24). Monthly figures for Apr to Aug 2024 were 13.5, 14.2, 14.9, 17.3 and 18.5 lakh. — [DGE "Employment Situation in the Country"](https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf)
- EPFO net additions turned negative in Apr-May 2020 and recovered to 12.2 lakh by Sep 2020. The data is provisional and continuously revised. — [DGE](https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf)
- For ages 18-25, net payroll was about 9.72 lakh in Jun 2025 (+11.41% m/m) and about 9.13 lakh in Jul 2025 (+4.09% y/y, out of a 21.04 lakh total). — [MoLE PIB (Jun 2025)](https://pib.gov.in/PressReleasePage.aspx?PRID=2158341); [EPFO July 2025 release](https://www.epfindia.gov.in/site_docs/PDFs/EPFO_PRESS_RELEASES/EPFO_RecordsAdditionOf21.04%20LakhNetMembersDuring%20uly2025.pdf)
- In Jun 2026, 18-25 year-olds were 59.14% of new EPFO members, with more than 19 lakh net additions. — [Business Today](https://www.businesstoday.in/amp/personal-finance/news/story/epfo-adds-over-19-lakh-members-in-june-rolls-out-easier-online-update-facility-536695-2026-06-13)

### Inferences
- EPFO additions mix new hires, formalisation and re-joiners. A rising 18-25 share signals entry into *formal* jobs generally, not specifically tech jobs. The data has no industry or degree split that would isolate CS graduates.

### Gaps
- FY25 and FY26 annual EPFO totals, the 18-25 annual series, and any sector-wise (IT/ITES) breakdown were not retrieved. PIB pages returned 403 to the fetch tool.

---

## Q4. Policy programmes shaping demand for computing talent (dates, outlays, outcomes)

### Takeaway
The policy stack has moved through three phases:
- Digital public infrastructure and formalisation (Aadhaar, Digital India 2015, UPI 2016).
- Manufacturing and deep tech (PLI, ISM 2021, ISM 2.0 in 2026).
- AI, data and R&D (IndiaAI 2024, DPDP 2023/2025, RDI 2025), together with a direct employment subsidy (PM-VBRY, 2025-27).

Measured outcomes are large for UPI and startup *counts*. They are early-stage or small relative to the IT-services workforce for semiconductors, IndiaAI and RDI.

### Cited Findings
- **Digital India**: launched 1 Jul 2015 (MeitY). No single programme outlay was found. The PMGDISHA digital-literacy sub-scheme received ₹2,351.38 crore in 2017. — [Wikipedia: Digital India](https://en.wikipedia.org/wiki/Digital_India)
- **Aadhaar**: more than 1.39bn identities and about 99.9% adult coverage as of 2025. — [Wikipedia: Digital India](https://en.wikipedia.org/wiki/Digital_India)
- **UPI**: — [PIB/MoF](https://pib.gov.in/PressReleasePage.aspx?PRID=2257087); [YourStory](https://yourstory.com/2026/08/upi-completes-10-years-clocks-nearly-13000-fold-rise-transaction-volume)
  - FY26: 24,161.69 crore transactions worth ₹314.23 lakh crore. FY25: 18,586.60 crore, ₹260.56 lakh crore.
  - Value grew 21% in FY26. December 2025 was then a monthly record at 2,163 crore transactions.
  - Volume is up about 13,000-fold since FY17 (1.78 crore).
  - Conflict: an earlier provisional FY26 figure of 21,860 crore was reported on 31 Mar 2026.
- **Startup India** (DPIIT recognition): — [PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2253019); [Entrackr](https://entrackr.com/news/india-adds-over-55000-startups-in-fy26-highest-since-startup-india-launch-11739317)
  - More than 2.23 lakh recognised startups as of 31 Mar 2026.
  - 55,200 recognised in FY26 (+51.6% vs about 36,400 in FY25).
  - More than 23.36 lakh direct jobs since inception, 4.99 lakh of them in FY26. Jobs are self-reported.
  - An unverified Oct 2026 figure gives 2,50,046 startups.
- **India Semiconductor Mission 1.0**: outlay ₹76,000 crore (launched Dec 2021). — [Wikipedia: Semiconductor industry in India](https://en.wikipedia.org/wiki/Semiconductor_industry_in_India); [Telangana Today](https://telanganatoday.com/india-approves-12-semiconductor-projects-with-rs-1-64-lakh-crore-investment-pipeline)
  - 12 manufacturing units approved, with about ₹1.64 lakh crore committed.
  - Micron, Kaynes Semicon and CG Semi have begun commercial production.
  - Micron (Gujarat/Sanand): $2.75bn, construction from Sep 2023.
  - Tata Electronics-PSMC Dholera fab: ₹91,000 crore, 28nm, 50,000 wafer starts per month.
  - Tata TSAT (Morigaon/Jagiroad, Assam): ₹27,000 crore.
  - 24 design-linked-incentive (DLI) chip-design projects.
- **ISM 2.0**: approved by Cabinet in July 2026 (reported as 15 Jul) with an outlay of ₹1,27,500 crore, covering fabs, packaging, equipment, materials and design. — [News on AIR](https://newsonair.gov.in/govt-approves-semiconductor-mission-2-0-to-strengthen-manufacturing-self-reliance-meity/); [Business Today](https://www.businesstoday.in/amp/technology/news/story/indias-ism-2-0-cuts-chip-subsidies-bets-on-building-a-deeper-ecosystem-543542-2026-07-17)
  - Fab subsidy is cut to 40% (silicon) and 35% (other), from 50%.
  - The Finance Ministry panel had earlier cleared ₹1.25 lakh crore.
- **IndiaAI Mission**: ₹10,372 crore. — [Lokmat Times](https://www.lokmattimes.com/technology/indiaai-mission-onboards-38231-gpus-190-projects-approved-jitin-prasada-1/amp); [Devdiscourse](https://www.devdiscourse.com/article/law-order/3850323-10372-cr-indiaai-mission-onboards-38000-gpus-190-projects-approved)
  - 38,231 GPUs onboarded by Mar 2026 (Lok Sabha reply by MoS Jitin Prasada), at about ₹65 per GPU-hour.
  - 190 projects approved.
  - 22,787 GPUs (56.21%) of committed capacity allocated as of Feb 2026.
  - Unverified claims: 45,000+ GPUs by Jun 2026, and a 62K "ecosystem" figure from AIM.
- **Union Budget 2026-27** (1 Feb 2026): — [Digital India/MeitY](https://www.digitalindia.gov.in/press_release/budget-2026-27-lays-strong-foundation-for-ai-data-centres-and-semiconductor-ecosystem/); [ThePrint](https://theprint.in/economy/budget-2026-allocates-rs-1000-crore-for-indiaai-mission-pushes-data-centres-and-ai-upskilling/2842947)
  - IndiaAI: ₹1,000 crore, down from ₹2,000 crore the previous year, per ThePrint.
  - ISM 2.0: ₹1,000 crore provision.
  - Electronics Components Manufacturing Scheme: raised from about ₹22,000 crore to ₹40,000 crore.
  - ₹500 crore for AI Centres of Excellence.
  - A tax holiday **to 2047** for foreign companies providing cloud services to global customers from Indian data centres.
- **DPDP Act 2023**: Lok Sabha passed it on 7 Aug and Rajya Sabha on 9 Aug 2023; assent came on 11 Aug 2023. — [Wikipedia: DPDP Act](https://en.wikipedia.org/wiki/Digital_Personal_Data_Protection_Act,_2023); [YourStory](https://yourstory.com/2025/11/digital-personal-data-protection-dpdp-rules-2025-rollout-over-18-months)
  - DPDP Rules 2025 were notified on 13/14 Nov 2025, with commencement in phases:
    - 13 Nov 2025: Data Protection Board and other immediate provisions.
    - 13 Nov 2026: consent-manager provisions.
    - **13 May 2027**: the remaining core obligations.
- **RDI Scheme**: Cabinet approval 1 Jul 2025; launch 3 Nov 2025. — [YourStory](https://yourstory.com/2026/05/india-rdi-fund-first-deep-tech-startups-funding); [pmindia.gov.in](https://www.pmindia.gov.in/en/news_updates/cabinet-approves-research-development-and-innovation-rdi-scheme-to-scale-up-research-development-and-innovation-in-strategic-and-sunrise-domains/); [Asianet Newsable](https://newsable.asianetnews.com/business/rdi-scheme-gets-proposals-worth-rs-25000-cr-in-3-months-tdb-secy-articleshow-kz2pbe3)
  - Outlay: ₹1 lakh crore over six years (₹20,000 crore in FY26), lent at 3-4% for up to 15 years.
  - The first call opened 1 Feb 2026. By 30 Apr, 124 proposals worth more than ₹25,000 crore had come in.
  - First TDB disbursement: 13 May 2026, to five deep-tech startups (e.g. Dhruva Space ₹105 crore).
  - There was no disbursement in FY26.
- **PM-VBRY (formerly ELI)**: outlay ₹99,446 crore, running 1 Aug 2025 to 31 Jul 2027. — [Angel One](https://www.angelone.in/news/economy/pm-vbry-registers-60-lakh-first-time-employees-since-august-2025-more-than-18-lakh-women-benefit); [Cleartax](https://cleartax.in/s/pradhan-mantri-viksit-bharat-rozgar-yojana); [PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2159009)
  - Target: more than 3.5 crore jobs, including 1.92 crore first-time entrants.
  - More than 60 lakh first-time employees registered (18.04 lakh women), per EPFO data reported by Angel One (date unclear). Cleartax reports about 70 lakh registered and about 10 lakh paid; a PIB backgrounder says more than 15 lakh paid. These figures conflict.

### Inferences
- The policies with the largest *measured* scale (UPI, startup recognition) affect CS employment indirectly, through fintech and startup hiring. The policies explicitly about frontier tech (ISM, IndiaAI, RDI) have budgets that are small relative to the IT-services sector, whose FY26 exports alone were $221bn. Their graduate-hiring effect through 2027 is likely concentrated in VLSI, embedded and ML niches.
- The FY27 IndiaAI allocation was halved, and utilisation is partial. That points to execution limits rather than funding limits.
- DPDP's May-2027 deadline falls inside the forecast window. It is a plausible near-term driver of compliance, privacy and security engineering demand (inference).
- PM-VBRY ends 31 Jul 2027. EPFO first-timer counts after Aug 2025 should not be read as pure demand signals.

### Gaps
Each of the following was **not verified in this session**:
- Exact launch dates and outlays for Startup India (16 Jan 2016), demonetisation (8 Nov 2016), GST (1 Jul 2017), NEP 2020 (29 Jul 2020) and 5G (1 Oct 2022). The dates in brackets are background knowledge, marked grade D in the CSV.
- PLI scheme outlays and outcomes, including IT hardware PLI 2.0.
- Union Budget 2025-26 tech measures.
- State GCC policies (e.g. Karnataka, Maharashtra, Tamil Nadu, Telangana, Gujarat).
- The ISM 1.0 Cabinet approval date, and approval dates for individual projects other than Kaynes.

---

## Q5. Digital economy share of GDP

### Takeaway
MeitY estimated that the digital economy was 11.74% of national income in FY2022-23 (₹31.64 lakh crore, about $402bn). It projected 13.42% by FY25 and about 20% of GVA by 2029-30. The MeitY Secretary put the current share at "about 13%" in 2026.

### Cited Findings
- 11.74% of national income (FY23), equal to ₹31.64 lakh crore or about $402bn. Projected to reach 20% of GVA by 2029-30, growing about twice as fast as the economy. — [PIB/MeitY Jan 2025](https://pib.gov.in/PressReleasePage.aspx?PRID=2097125); [PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2095260)
- Projected 13.42% by 2024-25. — [IndBiz](https://indbiz.gov.in/indias-digital-economy-to-outpace-national-growth-by-2030)
- Some reports attribute the study to MeitY working with ICRIER. — [Outlook Business](https://www.outlookbusiness.com/news/indias-digital-economy-to-drive-one-fifth-of-gdp-by-2030-surpassing-agri-manufacturing)

### Inferences
- The digital economy share is rising by about 0.8pp a year on MeitY's projection. Even so, a 20% GVA share would be smaller than the employment share of agriculture. A rising digital GVA share is compatible with modest headcount growth if productivity rises.

### Gaps
- No independent (non-MeitY) estimate was retrieved. The GDP vs GVA and 2029-30 vs 2030 inconsistencies are unresolved. No digital-economy *employment* estimate was found.

---

## Q6. Economic Survey statements on AI, employment and graduate employability

### Takeaway
Economic Survey 2025-26 (Jan 2026) is the first to devote a full chapter to AI ("Evolution of the AI ecosystem in India: the way forward"). It concludes there is "no AI job apocalypse yet" but rising medium-term risks, and proposes an AI Economic Council. Its specific findings on graduate employability were not retrieved.

### Cited Findings
- The Survey has a dedicated AI chapter. It finds AI has not yet caused widespread job losses and flags medium-term risks. It points to job quality, wage inequality and regional concentration of high-skill AI roles as concerns, and recommends sector-wise employment monitoring. — [Storyboard18](https://www.storyboard18.com/amp/how-it-works/ai-has-yet-to-trigger-mass-job-losses-says-economic-survey-2025-26-88478.htm); [Communications Today](https://www.communicationstoday.co.in/no-ai-job-apocalypse-yet-but-risks-rising-economic-survey-fy26/)
- It proposes an "AI Economic Council" to guide adoption while safeguarding employment. It also flags a gap in data-curation startups. — [Outlook Business](https://www.outlookbusiness.com/budget/economic-survey-2025-26-proposes-creation-of-ai-economic-council-flags-gap-in-data-curation-startups)
- It warns that AI infrastructure risks threaten India's IT "job engine". — [Storyboard18](https://www.storyboard18.com/digital/ai-infrastructure-risks-pose-threat-to-indias-it-job-engine-economic-survey-warns-88470.htm)
- The chapter PDF is listed on the Budget site. — [indiabudget.gov.in ch.14](https://www.indiabudget.gov.in/economicsurvey/doc/eschapter/echap14.pdf)
- A ThePrint headline says the Survey warns that the AI impact on labour "will be globally felt but problem magnified for India". Which Survey edition this refers to was not verified; it may be 2024-25. — [ThePrint](https://theprint.in/economy/ai-impact-on-labour-will-be-globally-felt-but-problem-magnified-for-india-warns-economic-survey/2472733)

### Inferences
- Official framing has moved from "AI as opportunity" to managed risk. This matters for how policymakers will read 2026-27 fresher-hiring data.

### Gaps
- The Economic Survey 2024-25 text on AI and employment was not retrieved; I recall that Survey discussed AI and labour, but this is unverified here. Direct quotes from either Survey on graduate employability (e.g. India Skills Report and NASSCOM references) were not retrieved, and the chapter PDFs were not parsed.

---

## Q7. Methodology breaks, source grading and access disclosures

### Takeaway
No continuous like-for-like series exists for 2010-2026 on unemployment, GDP or CPI. Every series in the CSV carries a note on its break, and the report writer should not splice series across them.

### Cited Findings
- **Labour surveys.** The NSSO EUS (68th round 2011-12) and Labour Bureau EUS (2011-2016) are not comparable with PLFS (2017-18 onward). — [Parliament answer](https://eparlib.sansad.in/bitstream/123456789/695032/1/46666.pdf)
  - PLFS annual reports use July-June usual status. From 2023 there are calendar-year reports.
  - From Jan 2025 the revamped PLFS produces monthly and quarterly CWS for rural+urban. — [PLFS Monthly Bulletin Nov 2026](https://www.mospi.gov.in/uploads/publications_reports/publications_reports1797330065513_2b33cfec-5b9e-4518-8091-9a50c8b04506_Monthly_Bulletin_Nov_2026.pdf)
- **GDP.** The new base year 2022-23 applies to the FY26 PE and FY27 quarterly data, with Proportional Denton benchmarking. The quarterly back-series was released on 27 Feb 2026. — [MoSPI Q2 Press Note](https://www.mospi.gov.in/uploads/release_calendar/1796035887893_Press_Note_on_GDP_Estimates_for_Q2_2026-27.pdf)
- **CPI.** The base changed to 2024=100, replacing 2012. — [Gktoday](https://www.gktoday.in/india-releases-november-2026-cpi-data-on-a-2024-base/)

### Inferences
- Comparisons that are safe to make: PLFS 2017-18 to 2023-24 usual status (one consistent series), and monthly CWS within 2025-26.

### Gaps
Access failures and limits in this session:
- `pib.gov.in` returned HTTP 403 to the fetch tool, so PIB figures are grade B, taken from search extracts.
- The PLFS 2023-24 annual report URL returned 404.
- RBI DBIE was not reachable non-interactively.
- The Wikipedia PLI and ISM pages returned 404.
- The ILO Employment Report was read only as its Executive Summary.
- The shared web-search budget (200) ran out midway, so CMIE CPHS, technical-degree PLFS rates, Budget 2025-26, state GCC policies and several policy dates are not covered.
