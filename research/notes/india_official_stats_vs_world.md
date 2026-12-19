# India official statistics versus harmonised world data, 2010-2026

Files (all in `data/raw/collection/`): `india_world_panel.csv` (11,053 rows, 433 series, India, 10 comparator countries, World and OECD), `official_india_series.csv` (405 transcribed GoI rows), `india_goi_vs_harmonised.csv` (GoI and harmonised values side by side, same year), `india_world_definitions.csv` (definition table), `india_world_panel_headline_wide.csv` (country-year view). Every panel row starts its notes with `basis=GOI_NATIONAL`, `basis=INTL_HARMONISED` or `basis=INTL_HARMONISED_MODELLED`. Access date 2026-12-19.

## How does India compare with other countries on graduate unemployment?

### Takeaway
On one common definition, India's problem is specific to educated workers. Overall unemployment is ordinary, but unemployment among people with advanced education is three to six times the rate in the comparator countries.

### Cited Findings
- Unemployment with advanced education, age 15+, 2024: India 13.5%, Indonesia 4.4%, Brazil 3.6%, Philippines 3.5%, South Korea 2.7%, UK 2.7%, US 2.6%, Germany 2.5%, Vietnam 2.3% - [ILOSTAT UNE_DEAP_SEX_AGE_EDU_RT_A](https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_EDU_RT_A&ref_area=IND&format=.csv)
- Overall unemployment, age 15+, 2024, same source: India 4.2%, US 4.0%, UK 4.4%, Germany 3.4%, Brazil 6.8% - [ILOSTAT](https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_EDU_RT_A&ref_area=IND&format=.csv)
- Age 15-24 with advanced education, 2024: India 40.2%, Indonesia 22.3%, Vietnam 15.6%, Philippines 15.2%, Brazil 10.1%, UK 9.2%, South Korea 6.1%, Germany 5.9%, US 5.7% - [ILOSTAT](https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_EDU_RT_A&ref_area=IND&format=.csv)
- The India advanced-education rate was 7.5% in 2010 and 8.1% in 2012 (NSS rounds), 16.5% in 2018, 17.9% in 2020 and 13.5% in 2025 (PLFS) - [ILOSTAT](https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_EDU_RT_A&ref_area=IND&format=.csv)
- Youth (15-24) unemployment, modelled, 2024: India 15.8%, World 12.4%, China 15.2%, Brazil 15.7%, UK 14.3% - [ILOSTAT modelled estimates, Nov. 2026](https://rplumber.ilo.org/data/indicator/?id=UNE_2EAP_SEX_AGE_RT_A&ref_area=IND&format=.csv)
- Youth not in work, education or training, modelled, 2024: India 24.2% (women 39.4%), World 19.8% (women 27.0%) - [ILOSTAT EIP_2EET_SEX_RT_A](https://rplumber.ilo.org/data/indicator/?id=EIP_2EET_SEX_RT_A&ref_area=IND&format=.csv)

### Inferences
- India's all-ages youth rate is near China's and Brazil's. The gap with peers opens up once the comparison is limited to people with advanced education.
- The 40% figure covers only under-25s who finished advanced education and are in the labour force. It is not the share of all graduates without work, and many graduates are still studying at that age.

### Gaps
- China has no ILOSTAT rate by education. Japan's stops in 2020. ILO publishes no World figure by education, and this API carries no OECD average (the WDI copy of the series does: 4.8% in 2024).
- There is no harmonised unemployment rate for engineering graduates in any country.

## What do the official Indian series say?

### Takeaway
Official graduate unemployment fell from 17.2% to 13.0% between 2017-18 and 2023-24. Computer engineering enrolment nearly doubled in four years, so the graduating classes are about to get much larger.

### Cited Findings
- PLFS unemployment, graduates 15+, usual status, 2017-18 to 2023-24: 17.2, 16.9, 17.2, 15.5, 14.9, 13.4, 13.0% - [MoSPI PLFS API](https://api.mospi.gov.in/api/plfs/getData?indicator_code=3&state_code=99)
- Same measure, calendar years 2022-2025: 14.2, 13.2, 12.9, 11.2%. Women 17.4% and men 9.0% in 2025 - [MoSPI PLFS API](https://api.mospi.gov.in/api/plfs/getData?indicator_code=3&state_code=99)
- Graduate labour force participation rose from 60.0% to 66.2% and the share in work from 49.7% to 57.5% (2017-18 to 2023-24) - [MoSPI PLFS API](https://api.mospi.gov.in/api/plfs/getData?indicator_code=1&state_code=99)
- Monthly youth (15-29) unemployment, weekly status: 13.8% in April 2025, peak 16.2% in June 2026, 14.0% in November 2026 - [MoSPI PLFS API](https://api.mospi.gov.in/api/plfs/getData?indicator_code=3&state_code=99)
- NSS 2011-12, graduate and above, usual status, age 15-29: rural men 19.1%, rural women 29.6%, urban men 16.3%, urban women 23.4% - [NSS Report 554, Statement 6.5](https://mospi.gov.in/sites/default/files/publication_reports/nss_report_554_31jan14.pdf)
- Labour Bureau EUS, usual principal status, 15+: 3.8% (2011-12), 4.7, 4.9, 5.0 (2015-16), 5.4% (2016-17). Graduates aged 18-24: 22.4% in 2016-17 - [Sixth EUS report](https://dge.gov.in/sites/default/files/2024-05/EUS_2016-17.pdf)
- Computer Engineering undergraduate enrolment: 633,030 (2012-13), 935,270 (2019-20), 1,786,849 (2023-24) - [AISHE 2012-13](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2025/06/20250604192794875.pdf), [AISHE 2019-20](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2025/06/20250604434323531.pdf), [AISHE 2023-24](https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf)
- Computer Engineering out-turn: 172,327 (2019-20) to 262,408 (2023-24). All B.Tech. and B.E. out-turn was flat at 806,471 and 819,452 - same AISHE reports
- EPFO new subscribers aged 18-25: 7.11 million in FY2018-19, 6.21 million in FY2023-24 - [MoSPI payroll report](https://mospi.gov.in/sites/default/files/press_release/Payroll%20Reporting%20in%20India-An%20Employment%20Perspective%20-%20August%2C%202024%20211024.pdf)
- RBI software services exports: US$97.1 billion (FY2016-17), 190.7 (FY2023-24), 221.4 (FY2025-26) - [RBI 2017-18 survey](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=45700), [RBI 2025-26 survey](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63625)
- DPIIT: 10,604 startups recognised in 2019, 34,779 in 2023, 55,200+ in FY2025-26, with 499,400+ self-reported jobs that year - [PIB Jan 2024](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2002100), [PIB 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2253019)

### Inferences
- Computer engineering is taking a larger share of a flat engineering total, not adding to it: 21% of B.Tech./B.E. out-turn in 2019-20, about 32% in 2023-24. This ratio mixes two AISHE tables, so treat it as approximate.
- Students enrolled in 2021-22 to 2023-24 graduate mostly from 2025 to 2027, so the 2023-24 out-turn understates current supply.
- Software exports more than doubled from FY2016-17 to FY2025-26, while new formal enrolments of 18-25 year-olds were lower in FY2023-24 than in FY2018-19. EPFO covers all industries, so this is consistent with weak entry hiring but does not prove it for IT.

### Gaps
- The MoSPI API has no unemployment rate by education for ages 15-29, for weekly status, or for months and quarters. It has no technical-degree breakdown.
- AICTE: the dashboard host did not resolve. The panel reuses project rows (AICTE presentation to 2018-19, press reports after that, grade C). The project's Careers360 "B.Tech. intake" of 2.4-2.5 million was left out because the degree-only figure is about 1.25 million, so it probably pools diploma seats. 'Placed' exceeds 'passed' in 2020-21, so it should not be used for placement rates - [Avanti Fellows](https://docs.avantifellows.org/analyses/aicte-aishe-capacity/)
- EPFO by age: full years end at FY2023-24, plus June and July 2025 from PIB. The labour.gov.in and epfindia.gov.in payroll files returned 404.
- The AISHE 2011-12 report was not found on the AISHE page. Out-turn for Information Technology inside engineering is not tabulated for 2012-13, 2021-22 and 2022-23.
- AISHE 2023-24 contradicts itself: its Table 11 gives 4,291,797 regular-mode B.Tech./B.E. students, its Box 14 gives 4,415,836. The panel uses Table 11.
- EUS rates by education were found only in the 2016-17 report. The project's existing 18.4% graduate figure for EUS 2015-16 (grade C) could not be confirmed in Volume I.
- The RBI Handbook was not used; the survey releases go back to FY2016-17 only. No Economic Survey appendix figures were added.
- MoSPI's headline GVA tables do not give a separate IT or ISIC section J total, on either the old or the new 2022-23 base.

## Why do Indian and international numbers differ, and which should be used?

### Takeaway
Use ILO series to compare India with other countries, and PLFS to follow India over time. Do not mix them in one line.

### Cited Findings
- Same people, two definitions, 2024, age 15+: PLFS usual status 3.2%, PLFS weekly status 4.9%, ILO 4.2% - [MoSPI PLFS API](https://api.mospi.gov.in/api/plfs/getData?indicator_code=3&state_code=99), [ILOSTAT](https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_EDU_RT_A&ref_area=IND&format=.csv)
- The ILO rate is 0.7 to 2.2 points below PLFS weekly status and 0.7 to 3.1 points above usual status over 2018-2025 - computed in `india_goi_vs_harmonised.csv`
- For graduates the two sources nearly agreed from 2022 to 2024 (within 0.6 points). In 2025 they split: PLFS fell to 11.2% while ILO rose to 13.5% - same sources
- WDI's India advanced-education series equals the ILO series in every year both publish - [WDI SL.UEM.ADVN.ZS](https://data.worldbank.org/indicator/SL.UEM.ADVN.ZS)
- WDI ICT service exports for India are 10% to 28% below RBI software services exports over 2016-2025 (US$200.3 billion in 2025 against US$221.4 billion in FY2025-26) - [WDI BX.GSR.CCIS.CD](https://data.worldbank.org/indicator/BX.GSR.CCIS.CD), [RBI](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63625)

### Inferences
- The 2025 fall in official graduate unemployment should not be presented as a clear improvement. PLFS changed its sample design in January 2025, its own weekly-status rate rose from 4.9% to 5.3%, and the ILO graduate rate did not fall.
- India's headline youth rate covers ages 15-29, most countries' covers 15-24. India's 10.3% for 2024 must not be set beside another country's 15-24 rate; the like-for-like India figure is about 15.6-15.8%.
- The rise from about 8% in 2012 to 16.5% in 2018 mixes a real change with a change of survey. ILOSTAT has no Indian survey point for 2011 or 2013-2017.

### Gaps
- The exact rule ILO uses to assign PLFS data to calendar years is not documented in the API. Its values sit closer to MoSPI's calendar-year estimates, which is an inference from the numbers.

## How does India's tech economy compare?

### Takeaway
India is the largest ICT service exporter in this group, but tech jobs are a small share of its workforce.

### Cited Findings
- ICT service exports, 2025: India US$200.3 billion, US 101.7, China 73.6, UK 65.7, Germany 59.4 - [WDI BX.GSR.CCIS.CD](https://data.worldbank.org/indicator/BX.GSR.CCIS.CD)
- ICT share of service exports, 2025: India 48.6%, World 15.7% - [WDI BX.GSR.CCIS.ZS](https://data.worldbank.org/indicator/BX.GSR.CCIS.ZS)
- Computer programming and consultancy (ISIC 62), share of employment, 2024: India 1.0%, UK 3.2%, US 2.5%, Germany 2.5%, Brazil 0.8% - [ILOSTAT EMP_TEMP_SEX_EC2_NB_A](https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_EC2_NB_A&ref_area=IND&format=.csv)
- The same industry in India employed about 2.27 million in 2020, 4.36 million in 2022, 4.89 million in 2024 and 4.68 million in 2025 - [ILOSTAT](https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_EC2_NB_A&ref_area=IND&format=.csv)

### Inferences
- IT employment grew quickly after 2020 and then levelled off from 2023. These are survey estimates of a small group, so a 4% move between 2024 and 2025 may be sampling noise.

### Gaps
- OECD's own ICT employment series was not pulled; the ILO series covers the same question. Comparators exclude some large exporters, such as Ireland.
- UIS shares for India in ICT jump between years (4.9% in 2020, 2.6% in 2022, 3.9% in 2023), so no trend should be read from them.
- The classic World Bank API was returning errors; the same WDI data came from the World Bank's Data360 API.
