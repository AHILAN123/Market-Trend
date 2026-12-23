# Supply and employment outcomes of India's CS-family undergraduates, 2010 to 18 December 2026

Scope note for the report writer. "CS-family" means BE/BTech in CSE, IT, Computer Engineering, AI/ML, AI and Data Science, Data Science and CS and Design. BCA, BSc (CS), MCA, MTech and diploma are kept separate throughout.

Source grades:
- **A**: official statistics, a parliamentary reply or a peer-reviewed paper.
- **B**: a primary report from a vendor, NGO or institution.
- **C**: press reporting of primary data.
- **D**: anecdotal or social-media material, or our own estimate.

Access date for all sources is 2026-12-18. Every number below is also in `data/graduate_supply_outcomes.csv`, which has 255 rows. Values marked "estimated" or "projected" there are our own calculations; the method is in the Inferences sections.

## 1. AICTE intake, enrolment, pass-outs, placements and the branch shift

### Takeaway
AICTE engineering capacity peaked around 2014-15, at about 31.8 lakh seats including diploma. It was then cut hard: 5.63 lakh seats were removed in 2019-22, and new colleges were under a moratorium until 2022. After that, UG intake grew again, almost entirely in CS and allied branches. By 2024-25, CS and allied branches had about 3.9 lakh of the 12.53 lakh BTech admissions (about 31%), more than mechanical and civil combined. AICTE's "placement" counts are institutional self-reports. In several states they exceed the number of graduates, so they cannot be used as an outcome measure.

### Cited Findings
- **AICTE degree + diploma engineering series**, from AICTE's own presentation [A]. Columns are intake, enrolment, passed and campus-placed.

  | Year | Intake | Enrolment | Passed | Placed |
  |---|---|---|---|---|
  | 2012-13 | 26,99,617 | 17,53,369 | 10,73,553 | 4,12,845 |
  | 2013-14 | 29,51,850 | 18,00,132 | 11,90,038 | 4,55,399 |
  | 2014-15 | 31,82,775 | 17,39,507 | 12,68,737 | 5,13,427 |
  | 2015-16 | 30,94,596 | 16,78,612 | 13,25,039 | 5,46,462 |
  | 2016-17 | 29,99,138 | 15,60,559 | 14,00,258 | 5,61,232 |
  | 2017-18 | 28,70,988 | 14,86,752 | 12,19,609 | 5,52,328 |
  | 2018-19 | 27,12,022 | 13,86,350 | reported as 0 | 5,91,856 |

  Source: [AICTE Statistics, AIU Zonal Meet 2019-20](https://www.aiu.ac.in/documents/meetings/Zonal%20Meet%2019-20/PPT/CENTRAL/Dr.%20RAVINDRA.KUMAR.%20Soni,%20Director,AICTE%20Presentation.pdf)
- **Placed/passed ratio from that series (our calculation):** 38.5% (2012-13), 38.3% (2013-14), 40.5% (2014-15), 41.2% (2015-16), 40.1% (2016-17), 45.3% (2017-18). This covers degree and diploma combined. — [AICTE/AIU](https://www.aiu.ac.in/documents/meetings/Zonal%20Meet%2019-20/PPT/CENTRAL/Dr.%20RAVINDRA.KUMAR.%20Soni,%20Director,AICTE%20Presentation.pdf)
- **Engineering enrolment series reported as "BTech"**, 2012-13 to 2020-21: 17,51,538; 17,84,127; 17,39,357; 16,77,754; 15,59,229; 14,86,462; 14,16,319; 14,10,683; 12,75,880. Intake was 26,95,333 in 2012-13 and 23,66,728 in 2021-22. The 2012-13 figures match AICTE's degree + diploma totals, so this series is not UG-only [C]. — [Careers360](https://news.careers360.com/btech-admission-27-percent-drop-engineering-enrollment-seats-aicte-stop-new-colleges-education-ministry-dharmendra-pradhan/amp)
- **A second Careers360 series, also labelled "BTech" [C]:**
  - Intake/enrolment: 23,68,590/13,84,326 (2019-20); 24,42,918/12,95,347 (2020-21); 25,39,502/14,11,001 (2021-22).
  - Students placed: 3,96,702 (2018-19); 6,45,445 (2019-20); 5,78,297 (2020-21); 6,18,687 (2021-22).
  - Source: [Careers360, 27 Apr 2023](https://news.careers360.com/btech-engineering-college-aicte-data-course-placement-admission-graduation-aishe-vacant-seats)
- **Placed exceeds graduates in AICTE state data for 2021-22 [C]:**
  - Kerala: 11,800 placed vs 9,862 graduates.
  - Telangana: 39,728 vs 36,646.
  - Delhi: 5,618 vs 4,333.
  - Tamil Nadu: 99,340 placed vs 99,972 graduates (99%).
  - Source: [Careers360](https://news.careers360.com/btech-engineering-college-aicte-data-course-placement-admission-graduation-aishe-vacant-seats)
- **UG-only figures for 2024-25 [C]:**
  - Approved intake 14.90 lakh; enrolment 12.53 lakh. That is the highest in eight years and 67% above 2017-18.
  - Vacancy rate 16.36%.
  - Enrolment by branch: CS and allied (including AI, DS and cyber) 3,90,245; mechanical 2,36,909; civil 1,72,936; ECE 1,60,450; electrical 1,25,902.
  - 2021-22 approved UG seats were about 12.54 lakh, described as a "decade low". About 15.98 lakh are approved for 2025-26.
  - Source: [EducationPost, 3 Aug 2025](https://educationpost.in/news/education/aicte-data-shows-btech-seat-enrolment-hits-eightyear-high-as-computer-science-drives-growth)
- **All-India BTech fill rate (AICTE):** 53.73% (2020-21), 65.45% (2021-22), 73.33% (2022-23), 73.40% (2023-24), 75.07% (2024-25) [C]. Mechanical and civil enrolment fell from 2022-23. — [Careers360 2025](https://news.careers360.com/btech-courses-aicte-engineering-enrolment-rise-ai-computer-science-cs-job-decline-civil-mechanical-data-5-yr-high-placement-salary)
- **Branch admission rates [C]:** CSE was 63% in 2017-18, 79% in 2019-20 and 84% in 2021-22. Mechanical was 47% in 2017-18, 43% the next year and 36% in 2020-21. These come from a search excerpt of ThePrint's AICTE-data article; the page itself was blocked by a Cloudflare check. — [ThePrint](https://theprint.in/india/demand-for-core-engineering-courses-on-rise-shows-aicte-data-computer-science-electronics-remain-favourites/1483375)
- **Seats cut, closed or cancelled (BTech + diploma) [B]:** 1,86,244 (2019-20), 2,29,955 (2020-21), 1,46,687 (2021-22), totalling 5,62,886. AICTE stated it would not accept applications for new engineering institutions "till 2022", with exceptions for emerging areas. — [Careers360 reporting Lok Sabha reply, 26 Jul 2021](https://news.careers360.com/5.62-lakh-engineering-seats-cut-btech-diploma-aicte-dharmendra-pradhan-lok-sabha-education-ministry)
- **AI/DS branch arrival, from AISHE 2021-22 UG enrolment [A]:**
  - Enrolment: AI & Data Science 10,317; AI & ML 11,699; AI 2,173; Data Science 2,577.
  - Out-turn the same year: only 234 (AI & DS) and 163 (AI & ML).
  - Source: [AISHE 2021-22](https://educationforallinindia.com/wp-content/uploads/2024/04/AISHE_Report_2021-22_Ministry_of_Education.pdf)

### Inferences
- **Two different scopes are in circulation.** One is about 24–27 lakh "intake" (all engineering levels, or degree + diploma). The other is 12.5–15 lakh (UG BTech only). Press articles label both "BTech". The report should only compare like with like. The EducationPost UG series is the right one for CS-share analysis.
- **The AI/DS branches started taking students around 2020-21.** Enrolment of about 22,000 in AI/ML and AI/DS by 2021-22, against only about 400 graduates that year, implies first intakes in roughly 2020-21. Their first large graduating cohorts would arrive in 2024-25 to 2026.
- **AICTE "placed" is not an outcome measure.** The 63% jump in placed students in a single year (2018-19 to 2019-20) is implausible. So are states reporting placed > graduates. The likely causes are offers rather than people being counted, multiple offers per student, cumulative or misaligned cohorts, and self-reporting incentives. That makes AICTE "placed" unusable as an employment measure. The 38–45% placed/passed ratio for 2012-18 is a ceiling on on-campus placement, not an employment rate.

### Gaps
- **AICTE dashboard.** The live dashboard (facilities.aicte-india.org/dashboard) returned 404 or loads data dynamically. We could not extract official branch-wise (CSE/IT/AI/DS) intake, enrolment, pass-out or placement series for 2012-13 to 2025-26, so branch shares rely on press reporting of AICTE data.
- **The "2022 cap removal on CSE seats".** We could not verify a specific AICTE notification lifting a CSE-specific seat cap in 2022. We verified only these points:
  - The moratorium on new engineering colleges ran "till 2022".
  - EducationPost says 2024-25 intake rose "after the seat-expansion cap was lifted".
  - A search excerpt says AICTE lifted the moratorium on new colleges and courses in 2023.

  The writer should describe this as "the end of the 2020–22 moratorium and the relaxation of seat-expansion limits (2022-23/2023-24)" unless another researcher found the notification.
- **2025-26 actual enrolment by branch** was not found.
- **Placed counts after 2021-22** were not found.

## 2. AISHE BTech, MCA and MTech enrolment and out-turn, and the CS share

### Takeaway
AISHE 2021-22 is the latest final report we could obtain. It counts 8.47 lakh BE + BTech pass-outs, of which at least about 2.18 lakh are in Computer Engineering or AI/DS disciplines (26.3% of UG engineering out-turn). Computer Engineering plus IT plus AI/DS makes up 36.4% of UG engineering enrolment, so the CS share of graduates is rising cohort by cohort. MCA (48,016 graduates), MTech (48,490) and BCA (145,878) are separate and smaller pipelines.

### Cited Findings
All figures in this section are from [AISHE 2021-22, Ministry of Education](https://educationforallinindia.com/wp-content/uploads/2024/04/AISHE_Report_2021-22_Ministry_of_Education.pdf) [A].

- **Programme-wise enrolment, 2021-22:**
  - B.Tech 25,15,263; B.E. 13,30,069.
  - BCA 6,22,697; MCA 1,66,211; M.Tech 1,35,076.
- **Programme-wise out-turn, 2021-22:**
  - B.Tech 5,09,360; B.E. 3,37,253, for a combined 8.47 lakh.
  - MCA 48,016; M.Tech 48,490; BCA 1,45,878.
- **UG out-turn by discipline (Table 35):**
  - Engineering & Technology total: 8,29,627.
  - Computer Engineering 2,17,465; AI & DS 234; AI & ML 163; CS & Design 54; Data Science 1.
  - Mechanical 1,58,431; Civil 1,13,903; Electronics 1,32,751; Electrical 85,207.
  - A separate non-E&T "IT & Computer" discipline (mostly BCA/BSc-type) had 2,58,203 graduates.
- **UG enrolment by discipline (Table 12):**
  - E&T total: 39,04,516.
  - Computer Engineering 12,53,748; Information Technology 1,39,070; AI & ML 11,699; AI & DS 10,317; Data Science 2,577; AI 2,173.
  - Mechanical 5,43,641; Civil 4,21,852.
  - The report states the highest E&T enrolment is in Computer Engineering, followed by Mechanical, Electronics, Civil and Electrical.
- **B.Tech + B.E. enrolment (regular mode):** 39,40,080 (2017-18); 37,70,949 (2018-19); 36,44,045 (2019-20); 36,63,685 (2020-21); 38,45,332 (2021-22).
- **BCA enrolment (regular mode):** 4,32,382 (2017-18) rising to 5,70,504 (2021-22), up 32%.
- **Coverage:** Out-turn tables are "based on actual response". 1,162 of 1,168 universities, 42,825 of 45,473 colleges and 10,576 of 12,002 standalone institutions responded.

### Inferences
- **The CS share is rising.** CS-family share of UG E&T out-turn is 26.3% (2021-22 graduates, who entered around 2017-18). CS-family share of UG E&T enrolment is 36.4%, a four-year stock covering 2018-19 to 2021-22 entrants. Together these imply the CS share of graduating cohorts rose from roughly a quarter towards a third or more by 2025-26.
- **Mechanical and civil are falling behind.** Their out-turn (2.72 lakh combined) still exceeded Computer Engineering in 2021-22. On enrolment they were already behind (9.65 lakh vs 14.2 lakh CS-family), so they will fall well below CS in graduate counts from about 2023 onward.
- **IT branch classification is unclear.** In the UG out-turn table, IT does not appear as a separate E&T discipline, unlike in the enrolment table. IT BTech graduates may be folded into Computer Engineering or into "Other E&T". The 2.18 lakh figure is therefore a lower bound.

### Gaps
- **Historical AISHE reports.** AISHE reports for 2011-12 to 2020-21 could not be downloaded (education.gov.in URLs returned 404). The discipline-level CS share of out-turn is therefore available only for 2021-22. The AISHE 2021-22 report itself gives only B.Tech + B.E. enrolment trends for 2017-18 to 2021-22.
- **AISHE 2022-23.** A figure of about 7.85 lakh engineering graduates for 2022-23 circulates in an earlier project draft, attributed to Avanti Fellows. We could not verify it against an AISHE 2022-23 report, and it is not in the CSV.

## 3. How many CS-family BTech graduates does India produce per year, and why do sources disagree?

### Takeaway
The defensible range is about 2.2 lakh in 2021-22 (AISHE observed lower bound), rising to about 2.5–3.2 lakh per year for the 2025–2026 batches. The 2024-25 entering cohort of 3.9 lakh points to about 3.1–3.5 lakh graduates in 2028. Total BE/BTech graduates are about 8–8.5 lakh per year, not the "15 lakh engineers" often quoted.

### Cited Findings
- **AISHE out-turn:** 8.47 lakh BE + BTech and 8.30 lakh UG E&T in 2021-22, with Computer Engineering plus AI/DS at about 2.18 lakh [A]. — [AISHE 2021-22](https://educationforallinindia.com/wp-content/uploads/2024/04/AISHE_Report_2021-22_Ministry_of_Education.pdf)
- **AICTE pass-outs (degree + diploma combined):** 10.7–14.0 lakh a year in 2012-13 to 2016-17 [A]. Combining diploma with degree is one source of the "15 lakh" figure. — [AICTE/AIU](https://www.aiu.ac.in/documents/meetings/Zonal%20Meet%2019-20/PPT/CENTRAL/Dr.%20RAVINDRA.KUMAR.%20Soni,%20Director,AICTE%20Presentation.pdf)
- **2024-25 entering cohort:** 3,90,245 CS and allied BTech students, out of 12.53 lakh [C]. — [EducationPost](https://educationpost.in/news/education/aicte-data-shows-btech-seat-enrolment-hits-eightyear-high-as-computer-science-drives-growth)
- **Intake-based "seat" figures** of 24–31 lakh (all levels) are often confused with graduates [C]. — [Careers360](https://news.careers360.com/btech-admission-27-percent-drop-engineering-enrollment-seats-aicte-stop-new-colleges-education-ministry-dharmendra-pradhan/amp)

### Inferences
- **Estimate for 2025-26 (our calculation):**
  - Low: 8.0 lakh BE/BTech out-turn × 31% CS share ≈ 2.5 lakh.
  - High: 8.8 lakh × 36% ≈ 3.2 lakh.
  - The share bounds come from the AICTE 2024-25 entry share (31%) and the AISHE 2021-22 enrolment-stock share (36%).
- **2028 projection:** 3.90 lakh × 80–90% completion ≈ 3.1–3.5 lakh. These are labelled "estimated" or "projected" in the CSV.
- **Why sources disagree:**
  1. Intake vs enrolment vs out-turn. Seats are about 1.2–1.9 times enrolment.
  2. Scope. Some figures mix UG, PG and diploma, or add MCA, MTech and BCA.
  3. Branch definitions. "CS and allied" may include ECE-hybrids or cyber security, and AISHE may fold IT into other categories.
  4. AISHE counts are based on actual response (non-response undercounts).
  5. Dropout and delayed graduation.
  6. Press recycling of old consultancy numbers.

### Gaps
- No official CS-branch pass-out series exists in anything we accessed. AICTE branch-wise pass-outs would close this gap but were not accessible.

## 4. Employability assessments: Aspiring Minds/SHL, Wheebox ISR, Mercer-Mettl and academic tests

### Takeaway
These studies measure **test performance, not employment**. Their findings conflict sharply:
- Aspiring Minds' coding-specific tests consistently found that only single-digit percentages of engineers could write correct code (4.7–4.77% in 2017–2019).
- Wheebox's general-aptitude WNET shows BTech "employability" rising from about 47–57% (2014–2021) to 70–72% (2025–2026), with CS at 80% in 2026.
- The peer-reviewed Loyalka et al. study found Indian CS seniors about 0.76–0.88 SD below US seniors.

### Cited Findings
- **Aspiring Minds National Employability Report 2019 [C]** — [DT Next](https://www.dtnext.in/national/2019/03/21/employability-for-newage-jobs-on-average-is-mere-17-percent-report)
  - Over 80% of engineers were not employable for knowledge-economy jobs.
  - 3.84% had the skills for software jobs in startups.
  - Employability for "new-age" jobs was 1.7%; 3% had new-age tech skills.
  - 4.7% of Indian IT job applicants could write correct code, vs 18.8% in the US.
  - Sample: 170,000+ students from 750+ colleges.
  - Only 40% had done internships; 60% of faculty did not discuss industry applications.
  - The report says the "unemployability" figures have been stubborn since the first study in 2010.
- **Aspiring Minds Automata, April 2017 [C]** — [Business Standard (via search excerpt; page returned 403)](https://www.business-standard.com/article/companies/95-engineers-in-india-unfit-for-coding-jobs-study-117042000495_1.html)
  - Sample: 36,000+ IT-branch students from 500+ colleges.
  - Only 4.77% could write correct logic for a programme; about two-thirds could not write code that compiles.
  - Headline claim: "95% of engineers unfit for software development jobs".
  - T.V. Mohandas Pai called the study "total rubbish" (same excerpt).
- **Wheebox India Skills Report, BE/BTech "employability"** (share of WNET test-takers above benchmark, by edition year) [B]:

  | Edition | BE/BTech | Source |
  |---|---|---|
  | 2014 | 51.74% | [ISR 2014](https://wheebox.com/assets/pdf/ISR_Report_2014.pdf) |
  | 2015 | 54.00% | [ISR 2021 trend table](https://wheebox.com/assets/pdf/ISR_Report_2021.pdf) |
  | 2016 | 52.58% | ISR 2021 trend table |
  | 2017 | 50.69% | ISR 2021 trend table |
  | 2018 | 51.52% | ISR 2021 trend table |
  | 2019 | 57.09% | ISR 2021 trend table |
  | 2020 | 49% | ISR 2021 trend table |
  | 2021 | 46.82% | ISR 2021 trend table |
  | 2022 | 55.15% | [ISR 2022](https://wheebox.com/assets/pdf/ISR_Report_2022.pdf) |
  | 2024 | 64.67% (IT domain 68.44%, CS 66.00%) | [ISR 2024](https://wheebox.com/assets/pdf/ISR_Report_2024.pdf) |
  | 2025 | 71.50% (national 54.81%; about 6.5 lakh candidates) | [ISR 2025](https://wheebox.com/assets/pdf/ISR_Report_2025.pdf) |
  | 2026 | 70.15% (CS 80%, IT 78%; national 56.35%) | [ISR 2026](https://wheebox.com/assets/pdf/ISR_Report_2026.pdf) |

  The ISR 2018 text gives 52%, and ISR 2020 states 49% vs 57% the previous year. ISR 2025 says "over 50% of Indian graduates are now employable … from 33% a decade ago". [ISR 2025](https://wheebox.com/assets/pdf/ISR_Report_2025.pdf)
- **Loyalka et al., PNAS 2019 [A]** — [Loyalka et al., "Computer science skills across China, India, Russia, and the United States", PNAS 2019](https://doi.org/10.1073/pnas.1814646116)
  - A standardised CS test of final-year CS undergraduates.
  - US seniors outperform China, India and Russia by 0.76–0.88 SD.
  - Elite US seniors outperform elite seniors in the other three countries by about 0.85 SD.
  - US seniors score comparably with elite-institution seniors in the other countries.

### Inferences
- **The Wheebox rise is not evidence of better outcomes.** Its jump from about 47% (2021) to 70–72% (2025–26) coincides with the collapse in IT fresher hiring (section 9) and with PLFS unemployment of 29–36% for 22–24-year-old engineering graduates (section 5). It is more consistent with changes in sample (self-selected online test-takers, partner institutions) and benchmark than with improved labour-market outcomes. Treat it as non-comparable across editions.
- **Aspiring Minds measures something else.** Its coding-specific single-digit shares are closer to the size of the well-paid layer seen in PLFS (about 4.4% of 22–24-year-old engineering graduates in formal jobs paying ₹6 LPA or more). But it is a skills test of AMCAT takers, not a census.

### Gaps
- **Missing report editions:**
  - SHL/Aspiring Minds NER 2011 and 2016 primary reports. The Business Standard 2016 PTI story returned 403, so their figures are not verified here.
  - The Wheebox ISR 2023 edition (PDF 404).
- **Mercer-Mettl Graduate Skill Index:** not accessed because the search budget was exhausted. An earlier project draft cites "42.6% of all graduates employable (ThePrint)", which is unverified.
- **Loyalka et al., Nature Human Behaviour 2021** ("Skill levels and gains in university STEM education in China, India, Russia and the United States"): we confirmed the title via Crossref, but the abstract and findings were not retrieved.

## 5. Actual outcomes: unemployment, formal jobs, tier gaps, IIT/NIT placements, underemployment and higher studies

### Takeaway
Household survey data (PLFS) show a weak entry market for engineering graduates in 2025:
- 29–36% unemployment at ages 22–24.
- Only about 35% in formal work.
- A median first-year formal wage of ₹25,000 a month (take-home).

Youth unemployment among technical degree holders rose from 18.3% (2005) to 29.4% (2022). About half of formally employed engineering graduates aged 21–34 work in software/IT, which implies the other half are in non-computing or non-engineering functions. Even the IITs had about 38% of registered students unplaced at a spring-2024 snapshot.

### Cited Findings
- **ILO/IHD India Employment Report 2024 (PLFS) [A]** — [ILO/IHD India Employment Report 2024](https://www.ilo.org/sites/default/files/2024-08/India%20Employment%20-%20web_8%20April.pdf)
  - Youth (15–29) unemployment for technical degree holders: 18.3% in 2005, 29.4% in 2022.
  - Graduate-level diploma holders: 22.5% to 31.1%.
  - All youth graduates in 2022: 29.1%.
  - The report notes unemployment rose more sharply for technical degree holders than for other groups.
- **PLFS calendar year 2025 unit data, Avanti Fellows tabulation [B]** — [Avanti Fellows, Engineering degrees](https://docs.avantifellows.org/analyses/plfs/entry/engineering/)
  - Unemployment among engineering degree holders by age: 35.7% at 22, 29.1% at 23, 33.1% at 24, 24.5% at 25, 10.5% at 26, 6.6% at 30.
  - Ages 22–24: 34.6% in formal work, 16.7% studying, 43.3% neither working nor studying. Sample n=1,042 (1.16 million weighted).
  - Formal wage at under one year of tenure: median ₹25,000 a month, p75 ₹35,000, p90 ₹50,000; 11.2% earn ₹50,000 or more.
  - Only 4.42% of the 22–24 cohort (range 3.6–4.4%) hold formal jobs at ₹6 LPA or more. That cell has only n=34.
- **Engineering graduates aged 21–34 in PLFS 2025 [B]** — [Avanti Fellows, Rung 07](https://docs.avantifellows.org/analyses/plfs/rungs/07-degree-engineering/)
  - 15.46% are unemployed and seeking work (share of population).
  - 52.58% are in formal work.
  - Among the formally employed, 51.63% are in the Software & IT function (median ₹42,000) and 45.8% are software/application developers.
  - 21.27% are in engineering/science/technical work. The rest are in clerical (5.76%), sales (4.79%) and management (4.65%) roles, among others.
- **Tier gaps in NIRF self-reports, by rank band [B]** — [Avanti Fellows, NIRF × PLFS](https://docs.avantifellows.org/analyses/employability/)
  - Placed share and median salary (median of institute medians):
    - Ranks 1–10: 76.0%, ₹19.5 lakh.
    - 11–25: 80.8%, ₹13.8 lakh.
    - 26–50: 67.1%, ₹9.0 lakh.
    - 51–100: 70.1%, ₹8.1 lakh.
    - 101–150: 73.1%, ₹4.5 lakh.
    - 151–200: 67.6%, ₹4.0 lakh.
  - That is a 4.9× pay gradient while placement rates barely change.
  - Only 263 of 2,897 AICTE engineering colleges (9.1%, covering 27% of graduates) publish NIRF outcomes.
  - NIRF-ranked colleges claim 1.80× more ₹6 LPA+ graduates than PLFS finds nationally.
- **IIT RTI data, spring 2024 snapshot [C]** — [Outlook, 23 May 2024](https://www.outlookindia.com/education/iit-job-crisis-2024-38-percent-across-23-campuses-placements)
  - Across 23 IITs: 21,500 registered, 13,410 placed, about 8,000 (38%) unplaced.
  - Older nine IITs: 37% unplaced (6,050 of 16,400). Newer 14 IITs: 40% (2,040 of 5,100).
  - From 2022 to 2024, unplaced students grew 2.1× at the old IITs (registrations 1.2×) and 3.8× at the new IITs (registrations 1.3×).
  - The data come from RTIs filed by Dheeraj Singh. They are snapshots taken before the season ended.
- **IIT Bombay 2024-25 [C]** — [NewsX](https://www.newsx.com/education/iit-bombay-placement-report-2025-placement-rate-declines-to-70-percent-but-average-salary-rises-to-rs-2645-lakh-222564/)
  - 2,469 registered, 2,040 participated, 1,402 placed. That is 68.7% of participants and 56.8% of registrants, down from 75% the year before.
  - Median ₹20 lakh; average ₹26.45 lakh.
  - CSE placed 258 of 277 participants (about 93%).
- **2025 claims of a repeat 38% IIT unplaced figure** come from a social-media post (CA Nitin Kaushik on X) relayed without verification. The same article puts IIT Bombay at about 6.1% unplaced on "official data" [D]. — [Business Today, 28 Sep 2025](https://www.businesstoday.in/amp/latest/trends/story/dream-job-bubble-financial-expert-reveals-poor-campus-placement-reality-in-2025-496051-2025-09-28)

### Inferences
- **Tier sorting is mostly about pay, not placement status.** The tier gap is primarily a wage gap: NIRF placement rates are 68–81% in every band, while medians fall about 5×. Among IIT students, CSE places far better (about 93% at IIT Bombay) than the institute average.
- **Added 22 December 2026:** all 23 IITs told Parliament how many registered and how many were placed. On those replies about 29% were not placed in 2023-24, not 38%, and the share placed fell from 80.5% (2021-22) to 72.7% (2024-25). See the [December 2026 update](refresh_dec_2026.md) and contradiction C21.
- **The 2024 IIT "38% unplaced" figure overstates final outcomes but shows the trend.** It is a pre-season-end snapshot of registrants, so it overstates the final unplaced share. Even so, the 2022→2024 growth in unplaced counts is a real deterioration signal.
- **Underemployment.** About half of formally employed engineering graduates aged 21–34 work outside Software & IT. Clerical, sales and similar functions (about 15%) are the clearest underemployment signal. A third-party estimate of 25.3% "unemployed or underemployed" among engineering graduates in PLFS 2023-24 exists, from IISPPR (unreviewed, grade D, not fetched). [IISPPR](https://iisppr.org.in/underemployment-among-engineering-and-technical-graduates-in-india-evidence-from-the-periodic-labour-force-survey-plfs-2023-24/)
- **"Studying" absorbs part of the cohort.** 16.7% of 22–24-year-old engineering graduates are studying in PLFS 2025. That is evidence that higher study (GATE/MTech, MBA, MS abroad) acts as a buffer.

### Gaps
- PLFS figures are for all engineering graduates, not the CS branch. PLFS does not record degree branch.
- **Not accessed:**
  - Unstop and Naukri campus surveys.
  - TeamLease EdTech Career Outlook.
  - IIT unplaced percentages for 2025 and 2026 from primary RTI replies.
  - NIT and IIIT system-wide placement series.
- **MS-abroad and MBA flows for CS graduates:** these could not be quantified because the search budget ran out. Indian students abroad reportedly fell from 9.08 lakh (2023) to 6.26 lakh (2025) in an earlier project draft, but this is unverified here.

## 6. Salaries: mass-recruiter stagnation, real decline, and the elite tail

### Takeaway
Mass-recruiter fresher CTC has been nearly flat in nominal terms for about 18 years, at about ₹3.1–3.2 LPA in 2007–08 and about ₹3.0–3.4 LPA in 2026. India's CPI rose 2.33× from 2010 to 2025, so the real entry wage fell by roughly 43–58% from 2010 to 2025, with a central estimate of about 55%. At the top, quant and HFT firms paid ₹1–2.4 crore (and ₹4.3 crore in one Hong Kong case) to a few dozen IIT students. The distribution is strongly bimodal.

### Cited Findings
- **Mass-recruiter nominal pay:**
  - TCS Assistant Systems Engineer Trainee: about ₹3.16 LPA in 2007 (Business Today citing a Reddit post) and about ₹3.36 LPA in 2026 (citing Careers360) [C/D]. The same article cites unattributed "estimates" of a 50–60% drop in real purchasing power. — [Business Today, 9 Feb 2026](https://www.businesstoday.in/amp/latest/trends/story/rs-316-lpa-in-2007-rs-336-lpa-in-2026-indias-it-fresher-pay-freezes-even-as-revenues-double-515211-2026-02-09)
  - Former employees recall about ₹3.1 lakh at TCS and about ₹2.8 lakh at Infosys in 2008. Current TCS and Infosys entry pay is about ₹3–3.1 lakh, and bands have been "effectively fixed" since 2008 [D]. — [People Matters, 11 Feb 2026](https://www.peoplematters.in/news/business/tcs-and-infosys-still-offer-rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362)
- **India CPI (2010 = 100):** 74.32 (2007), 80.53 (2008), 100 (2010), 108.91 (2011), 119.24 (2012), 154.05 (2016), 182.99 (2020), 205.27 (2022), 227.60 (2024), 233.06 (2025) [A]. — [World Bank WDI FP.CPI.TOTL](https://api.worldbank.org/v2/country/IND/indicator/FP.CPI.TOTL?format=json&date=2007:2025)
- **PLFS 2025 take-home pay** for formal engineering graduates with under one year of tenure: median ₹25,000 a month (about ₹3 lakh a year), p90 ₹50,000 [B]. — [Avanti Fellows](https://docs.avantifellows.org/analyses/plfs/entry/engineering/)
- **NIRF bands (CTC, self-reported):** ₹19.5 lakh median in ranks 1–10 vs ₹4.0 lakh in ranks 151–200 [B]. — [Avanti Fellows](https://docs.avantifellows.org/analyses/employability/)
- **Quant and HFT, 2026-27 season [C]** — [Business Today, 7 Dec 2026](https://www.businesstoday.in/india/story/quant-giants-bypass-ai-hiring-slump-with-rs2-crore-packages-in-campus-placements-for-iit-engineers-571578-2026-12-07)
  - QuadEye: up to ₹2.4 crore for 40 IIT students, nearly double the previous year.
  - Seven IIT graduates had offers of ₹2 crore or more.
  - Mid-tier quant firms: ₹1–1.5 crore. Da Vinci: €200,000+, up 15%.
  - Banks pay fresh IIT hires ₹10–25 lakh.
- **Further quant reports (search excerpts, not opened) [C]:**
  - Base pay within such packages is reported at only ₹50–70 lakh. — [Business Today, 2 Dec 2026](https://www.businesstoday.in/education/story/iit-placements-students-get-crore-plus-packages-as-nk-securities-offers-rs2-6-crore-quadeye-rs2-3-crore-570812-2026-12-02)
  - Jane Street made a ₹4.3 crore Hong Kong offer to an IIT Madras student in the 2024-25 season. — [Outlook Business](https://www.outlookbusiness.com/news/from-iit-madras-to-wall-street-student-gets-a-massive-rs-43-crore-job-offer)

### Inferences
- **Real-wage calculation (ours; CPI from the World Bank; 2025 CPI used for 2026 pay because 2026 CPI is not yet available):**

  | Scenario | Real change |
  |---|---|
  | ₹3.16 LPA (2007) → ₹3.36 LPA (2026) | −66% |
  | TCS: ₹3.1 LPA (2008) → ₹3.36 LPA (2026) | −64% |
  | ₹3.2 LPA (2010, not confirmed) → ₹3.36 LPA (2025) | −55% |
  | ₹3.0 → ₹4.0 LPA (2010→2025), best case | −43% |
  | ₹3.6 → ₹3.5 LPA (2010→2025), worst case | −58% |

  The 2010 nominal anchors are brackets based on the 2007–08 reported values and "fixed since 2008". No primary 2010 offer letter was retrieved.
- **The distribution is bimodal.** One mode is at about ₹3–4.5 LPA, covering mass recruiters and lower-band NIRF colleges, and matching the PLFS median of about ₹3 lakh take-home. A thin tail runs from ₹20 lakh (IIT Bombay median) to ₹1–4 crore (a few dozen quant offers). Quant crore-plus offers are well under 0.1% of CS graduates: dozens to low hundreds against 2.5–3.2 lakh graduates.

### Gaps
- **Mohandas Pai's 2011→2024 statement** (₹3.2 lakh → ₹3.5–3.7 lakh) appears in search summaries, but we could not open the primary source. It is excluded from the CSV.
- **Official company disclosures of fresher CTC by year**, such as TCS Ninja/Digital/Prime or Infosys SE/DSE/SP, were not retrieved.
- **No CPI-deflated series of median fresher pay by tier over time** was found. NIRF time series by institution would allow it but were not compiled.

## 7. Curriculum, quality and institutional supply-side reform

### Takeaway
The supply side contracted in 2019–22: 5.63 lakh seats were cut and a moratorium was imposed. Closures continue: 342 AICTE technical institutions closed between 2024-25 and 2026-27. AICTE's internship push is large in raw counts (about 8 million internships listed) but says little about quality. Aspiring Minds found only 40% of students had done internships in 2019.

### Cited Findings
- **Seat reductions and closures:** 5,62,886 seats were reduced, closed or cancelled in 2019-20 to 2021-22, and there was a moratorium on new engineering colleges until 2022 [B]. — [Careers360 / Lok Sabha](https://news.careers360.com/5.62-lakh-engineering-seats-cut-btech-diploma-aicte-dharmendra-pradhan-lok-sabha-education-ministry)
- **AICTE-approved technical institutions closed (all disciplines) [B]:** 83 (2024-25), 124 (2025-26), 135 (2026-27), 342 in total. Maharashtra had 57, UP 54, MP 53 and Tamil Nadu 45. Total AICTE enrolment still rose from 22.1 lakh (2023-24) to 29.6 lakh (2025-26). — [Careers360 reporting Lok Sabha reply, 3 Aug 2026](https://news.careers360.com/342-aicte-approved-technical-institutions-shut-lok-sabha-reply)
- **AICTE internship portal [B]:** 79,57,193+ internships listed and 83,170 companies, against a target of 1 crore internships by 2027. AI/ML is described as the most-applied domain of 2026. — [AICTE Internship Portal](https://internship.aicte-india.org/)
- **Internship and industry exposure in 2019 [C]:** 40% of engineering students had internships, 7% had multiple internships, 36% had done projects beyond coursework, and 60% of faculty did not discuss industry applications. — [DT Next / Aspiring Minds 2019](https://www.dtnext.in/national/2019/03/21/employability-for-newage-jobs-on-average-is-mere-17-percent-report)
- **NIRF reporting coverage:** only 9.1% of AICTE engineering colleges (263 of 2,897) publish NIRF outcomes [B]. — [Avanti Fellows](https://docs.avantifellows.org/analyses/employability/)

### Inferences
- **Recovery is concentrated in CS.** Capacity is consolidating among weaker institutions while total intake is recovering. That pattern is consistent with seat conversion from core branches into CS/AI/DS rather than new high-quality capacity.
- **The internship portal count is not an outcome measure.** It is cumulative listings, not unique students, paid internships or conversions.

### Gaps
- **Not retrieved (searches ran out):**
  - Engineering-specific closure counts by year for 2016-17 to 2023-24. A search excerpt gave 55 (2016-17), 47 (2017-18) and 26 (2018-19), but the source was not opened, so these are excluded.
  - The share of NBA-accredited programmes.
  - Faculty vacancy and shortage data.
  - The NEP 2020 changes relevant to engineering curricula, such as multiple entry/exit, mandatory internships and the AICTE model curriculum.

## 8. Competition from non-CS graduates entering IT

### Takeaway
IT services formally opened entry-level hiring to BCA, BSc and BVoc graduates. TCS's Smart Hiring/Ignite programme, launched in 2021, is the clearest example. The non-engineering CS pipeline is large: 1.46 lakh BCA graduates in 2021-22, with BCA enrolment up 32% from 2017-18 to 2021-22. MCA (48,016) and MTech (48,490) graduates add further competition.

### Cited Findings
- **TCS Smart Hiring, October 2021 [C]:** open to BCA, BSc (Maths, Statistics, Physics, Chemistry, Electronics, Biochemistry, CS, IT) and BVoc (CS/IT) graduates of 2020–2022. Top performers can enter "TCS Ignite" ("Science to Software"). No volumes or salaries were disclosed. — [Careers360, 18 Oct 2021](https://news.careers360.com/tcs-skips-campus-placement-adopts-smart-hiring-program-for-bca-bsc-math-statistics-electronics/amp)
- **The programme continues for the 2025 and 2026 batches** under the name "TCS BSc Ignite and Smart Hiring" (official careers page, search result only) [B]. — [TCS careers](https://tcs.com/careers/india/tcs-bsc-ignite-and-smart-hiring-2025)
- **AISHE 2021-22 [A]:** BCA out-turn 1,45,878 and enrolment 6,22,697. A separate non-E&T "IT & Computer" UG discipline had 2,58,203 graduates. MCA out-turn was 48,016 and MTech 48,490. — [AISHE 2021-22](https://educationforallinindia.com/wp-content/uploads/2024/04/AISHE_Report_2021-22_Ministry_of_Education.pdf)
- **Non-CS engineering branches feed IT too [B].** In PLFS 2025, 51.6% of all formally employed engineering graduates (all branches) work in Software & IT. That implies many mechanical, civil, ECE and EE graduates compete for the same software roles. — [Avanti Fellows Rung 07](https://docs.avantifellows.org/analyses/plfs/rungs/07-degree-engineering/)

### Inferences
- **The entry-level software labour pool is larger than CS-family BTech alone.** Each year it includes 2.5–3.2 lakh CS-family BTech graduates, plus about 2.6 lakh "IT & Computer" non-engineering graduates (BCA/BSc-type, 2021-22), plus MCA, plus a large share of non-CS engineers. That pool is plausibly 6–8 lakh or more a year. This is a rough estimate (ours) and is not in the CSV.

### Gaps
- No figures were found on Infosys's hiring of BCA/BSc graduates, or on the share of TCS freshers without engineering degrees.

## 9. Supply–demand balance and absorption ratio over time

### Takeaway
In FY22, IT services alone hired about 6 lakh freshers, roughly 2.3–2.7 times the number of CS-family BTech graduates. By FY25 that had fallen to about 1.2 lakh, or roughly 0.4–0.5 times. Assuming CS-family graduates take 50–70% of those seats, IT services absorbed only about 20–35% of CS-family graduates in FY25. GCCs, product firms, startups and non-IT employers must take the rest, or graduates go into further study, unemployment or non-computing work. PLFS 2025 is consistent with this: only about 35% of 22–24-year-old engineering graduates hold formal jobs.

### Cited Findings
- **IT sector fresher hiring (Xpheno) [C]:** about 6,00,000 in FY22 (peak) and about 1,20,000 in FY25 (−80%). FY26 is expected to be "only marginally higher". — [Business Today, 21 Mar 2026](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21)
- **Company plans for FY26 [C]:** Infosys targeted 20,000 freshers and had onboarded 18,000 by March 2026. Wipro cut its guidance to 7,500–8,000 from 10,000. Tech Mahindra had about 1,000 candidates awaiting joining letters. — [Business Today, 21 Mar 2026](https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21)
- **Supply:** about 2.18 lakh CS-family graduates in 2021-22 [A] ([AISHE](https://educationforallinindia.com/wp-content/uploads/2024/04/AISHE_Report_2021-22_Ministry_of_Education.pdf)) and 3.90 lakh CS and allied entrants in 2024-25 [C] ([EducationPost](https://educationpost.in/news/education/aicte-data-shows-btech-seat-enrolment-hits-eightyear-high-as-computer-science-drives-growth)).
- **Outcome check from PLFS 2025 [B]:** 34.6% of 22–24-year-old engineering graduates are in formal work, and 4.42% hold formal jobs paying ₹6 LPA or more. — [Avanti Fellows](https://docs.avantifellows.org/analyses/plfs/entry/engineering/)

### Inferences
- **Absorption ratios (ours, labelled "estimated" in the CSV):**

  | Measure | FY22 | FY25 |
  |---|---|---|
  | All-degree IT fresher hiring ÷ CS-family BTech graduates | 6.0L / 2.2–2.6L ≈ 2.3–2.7 | 1.2L / 2.5–3.2L ≈ 0.38–0.48 |
  | CS-family share of IT seats (assumed 50–70%) ÷ CS-family graduates | — | ≈ 0.19–0.34 |

- **The bottleneck has moved from IT services to everything else.** Supply is rising: the 2024-25 entrants imply about 3.1–3.5 lakh CS-family graduates in 2028. IT-services fresher demand is about 80% below its peak. Unless GCC and product hiring of freshers scales substantially, the absorption ratio will stay below about 0.5 through 2027–28.
- **Main uncertainties:**
  - The Xpheno series counts all freshers, not CS graduates, and it is a private estimate.
  - It is unclear whether hiring counts offers or joiners.
  - GCC and startup fresher intake is unmeasured here.
  - AISHE undercounts graduates because it is based on actual response.

### Gaps
- **No verified series for:**
  - FY23–FY24 industry fresher hiring.
  - GCC fresher hiring.
  - Startup or product-company fresher intake.
  - NASSCOM fresher-hiring estimates. These were not accessed because the search budget ran out.

  Other project researchers covering IT services and GCCs should supply these to complete the demand side.
- **Sources we could not access:**
  - AICTE dashboard (404, dynamic).
  - ThePrint (Cloudflare).
  - Business Standard and YourStory (403).
  - Careers360 engineering articles (410).
  - Historical AISHE PDFs (404).
  - Wheebox ISR 2023 (404).
  - Avanti Fellows NIRF sub-pages (404).
  - The full Loyalka et al. 2021 paper.
- **The web search budget was exhausted mid-task**, so these topics remain uncovered: Mercer-Mettl, TeamLease EdTech, Unstop, Naukri, NBA accreditation, faculty vacancies, NEP 2020 and MS-abroad flows.
