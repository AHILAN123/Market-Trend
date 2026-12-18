import csv, sys
out = sys.argv[1]
AD = "2026-12-18"
S = {
 "sa_tcs": ("Tata Consultancy Services employees (stockanalysis)", "StockAnalysis.com (aggregator of company filings)", "https://stockanalysis.com/quote/nse/TCS/employees/", "C"),
 "sa_infy": ("Infosys employees (stockanalysis)", "StockAnalysis.com (aggregator of 20-F/annual filings)", "https://stockanalysis.com/stocks/infy/employees/", "C"),
 "sa_wit": ("Wipro employees (stockanalysis)", "StockAnalysis.com (aggregator of 20-F filings; rounded values)", "https://stockanalysis.com/stocks/wit/employees/", "C"),
 "sa_ctsh": ("Cognizant employees (stockanalysis)", "StockAnalysis.com (aggregator of 10-K filings)", "https://stockanalysis.com/stocks/ctsh/employees/", "C"),
 "sa_techm": ("Tech Mahindra employees (stockanalysis)", "StockAnalysis.com", "https://stockanalysis.com/quote/nse/TECHM/employees/", "C"),
 "sa_ltim": ("LTIMindtree employees (stockanalysis)", "StockAnalysis.com", "https://stockanalysis.com/quote/nse/LTIM/employees/", "C"),
 "daze": ("Number of TCS Employees by Year: FY 2005-2021", "Dazeinfo (citing TCS annual reports)", "https://dazeinfo.com/2020/05/26/number-of-tcs-employees-worldwide-by-year-graphfarm/", "C"),
 "bt_tcs_q2fy27": ("TCS adds 4,258 employees in Q2, marks third quarter of headcount addition", "Business Today", "https://www.businesstoday.in/markets/stocks/story/tcs-adds-4258-employees-in-q2-marks-third-quarter-of-headcount-addition-560460-2026-10-08", "B"),
 "nm_q2fy27": ("IT Companies Headcount Q2 FY27: Top 5 Add 13,918, Wipro Dips", "NaukriMitra (compilation of fact sheets and news)", "https://naukrimitra.in/news/it-companies-headcount-q2-fy27-top-five-net-addition/", "C"),
 "gr_tcs_fy25": ("TCS hires 625 employees in Q4, onboarded 42,000 trainees in FY25", "GoodReturns", "https://www.goodreturns.in/news/tata-hiring-tcs-hires-625-employees-in-q4-onboarded-42-000-trainees-in-fy25-1418425.html", "B"),
 "bt_infy_q4fy26": ("Infosys headcount falls by over 8,400 in Q4, workforce at 328,594", "Business Today", "https://www.businesstoday.in/technology/story/infosys-headcount-falls-by-over-8400-in-q4-workforce-at-328594-527161-2026-04-23", "B"),
 "bt_wipro_q4fy26": ("Wipro adds 135 employees in Q4, attrition eases to 13.8%", "Business Today", "https://www.businesstoday.in/technology/story/wipro-adds-135-employees-in-q4-attrition-eases-to-14-526016-2026-04-16", "B"),
 "bt_wipro_pause": ("'No target for fresher hiring': Wipro CHRO as IT giant adapts to AI", "Business Today", "https://www.businesstoday.in/technology/story/wipro-hits-pause-on-campus-hiring-as-ai-shift-forces-526096-2026-04-17", "B"),
 "pm_hcl_fy26": ("Slower growth, steady attrition and rising AI revenue define HCLTech's FY26 performance", "People Matters", "https://www.peoplematters.in/amp/news/performance-management/slower-growth-steady-attrition-and-rising-ai-revenue-define-hcltechs-fy26-performance-49340", "B"),
 "bt_fy25_3firms": ("TCS, Infosys, Wipro's hiring: Top IT firms hire 13,500 in FY25", "Business Today", "https://www.businesstoday.in/latest/corporate/story/tcs-infosys-wipros-hiring-top-it-firms-hire-13500-in-fy25-infosys-leads-on-wage-hikes-472491-2025-04-17", "B"),
 "bt_xpheno": ("Indian IT's fresher hiring slump signals structural shift, not just slowdown", "Business Today (citing Xpheno)", "https://www.businesstoday.in/technology/story/indian-its-fresher-hiring-slump-signals-structural-shift-not-just-slowdown-521374-2026-03-21", "B"),
 "bt_jun26": ("IT hiring falls to 28-month low, but demand for AI talent remains strong", "Business Today (citing Xpheno, Careernet, Indeed)", "https://www.businesstoday.in/technology/story/it-hiring-falls-to-28-month-low-but-demand-for-ai-talent-remains-strong-535469-2026-06-08", "B"),
 "ob_jun26": ("India Inc's fresher hiring sees steep drop amid AI adoption", "Outlook Business (citing Xpheno, Mint)", "https://www.outlookbusiness.com/corporate/india-incs-fresher-hiring-sees-steep-drop-amid-ai-adoption", "B"),
 "oa_fy25": ("Indian IT giants to hire 90,000 fresh grads in FY25", "Outsource Accelerator (citing Mint/BizzBuzz)", "https://news.outsourceaccelerator.com/indian-it-giants-fresh-grads-fy25/", "C"),
 "aim_collapse": ("The silent collapse of entry-level IT jobs in India", "Analytics India Magazine (citing TeamLease Digital)", "https://analyticsindiamag.com/ai-features/the-silent-collapse-of-entry-level-it-jobs-in-india", "B"),
 "dh_xpheno": ("Fresher hiring to remain muted in 2025-26: data", "Deccan Herald (citing Xpheno) - accessed via search snippet only (403 on fetch)", "https://www.deccanherald.com/india/karnataka/bengaluru/fresher-hiring-to-remain-muted-in-2025-26-data-3832181", "C"),
 "bs_fy25": ("Hiring for FY25 to go into off-campus season", "Business Standard (citing Xpheno) - accessed via search snippet only (403)", "https://www.business-standard.com/companies/news/hiring-for-fy25-to-go-into-off-campus-season-124073101374_1.html", "C"),
 "ys_fy26": ("India tech industry revenue to touch $315B in FY26: NASSCOM", "YourStory (reporting NASSCOM Strategic Review 2026) - via search snippet (403 on fetch)", "https://yourstory.com/enterprise-story/2026/02/india-tech-industry-revenue-to-touch-315-billion-in-fy26-nasscom", "B"),
 "mv_fy26": ("Nasscom's FY26 Strategic Review: A Reader's Guide", "MediaVault Global Magazine (self-described illustrative content)", "https://www.mediavaultglobalmagazine.com/article/nasscom-strategic-review-fy26-reader-guide", "D"),
 "wiki_it": ("Information technology in India", "Wikipedia (citing NASSCOM SR 2025/2026, MeitY)", "https://en.wikipedia.org/wiki/Information_technology_in_India", "C"),
 "bi_fy24": ("Tech industry in India hits $254 bn in revenue in FY24, adds 60K employees", "Business Insider India (reporting NASSCOM SR 2024)", "https://www.businessinsider.in/careers/news/tech-industry-in-india-hits-254-bn-in-revenue-in-fy24-adds-60k-employees/articleshow/107755597.cms", "B"),
 "bs_fy22": ("Indian IT crosses $200 bn revenue mark, hits $227 bn in FY22: Nasscom", "Business Standard (reporting NASSCOM SR 2022) - via search snippet", "https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html", "B"),
 "ys_fy23": ("Indian tech industry's revenue to reach $245B in FY23, adds 2.9 lakh new jobs: NASSCOM", "YourStory (reporting NASSCOM SR 2023) - via search snippet", "https://yourstory.com/2023/03/indian-tech-industry-revenue-reach-245-billion-29-lakh-new-jobs-nasscom", "B"),
 "ibef24": ("IT & BPM (March 2024) sector presentation", "IBEF (India Brand Equity Foundation, citing NASSCOM)", "https://www.ibef.org/download/1716536157_IT-and-BPM-March-2024.pdf", "B"),
 "fpj_fy21": ("Top 5 IT companies to add around 0.96 lakh employees in FY2022; industry added 1.38 lakh people in FY2021: Nasscom", "Free Press Journal (reporting NASSCOM statement) - via search snippet", "https://www.freepressjournal.in/business/top-5-it-companies-to-add-around-1-lakh-employees-in-fy-2022-industry-added-138-lakh-people-in-fy2021-nasscom", "B"),
 "ls": ("Lok Sabha answer: IT-BPM employees 2010-11 to 2013-14", "Parliament of India (eparlib) - via search snippet only; site unreachable", "https://eparlib.nic.in/bitstream/123456789/687459/1/406.pdf", "A"),
 "domainb_fy15": ("IT-BPM segment records revenues of $146 billion in FY 2015", "domain-b (reporting NASSCOM) - via search snippet", "https://www.domain-b.com/infotech/itnews/20150211_segment.html", "C"),
 "scribd_fy12": ("NASSCOM Annual Report 2011-2012", "NASSCOM (via Scribd copy) - via search snippet", "https://www.scribd.com/doc/112291598/NASSCOM-Annual-Report-2011-2012", "B"),
 "nasscom_fy16": ("NASSCOM statement on job creation and hiring in Indian IT-BPM industry", "Communications Today (NASSCOM statement) - via search snippet", "https://www.communicationstoday.co.in/nasscom-statement-job-creation-and-hiring-in-indian-it-bpm-industry/", "B"),
 "nasscom_sr19": ("NASSCOM Strategic Review 2019: Decoding Digital", "NASSCOM - via search snippet only (406 on fetch)", "https://nasscom.in/sites/default/files/uploads/temp/NASSCOM_Strategic_Review_2019_Decoding_Digital_Secured_15032019.pdf", "A"),
 "nasscom_sr13": ("Indian IT-BPM sector in India 2013: a summary", "NASSCOM (SlideShare copy) - via search snippet", "https://es.slideshare.net/sneha_kapoor/indian-it-bpm-sector-in-india-2013-a-summary", "C"),
 "zinnov_mm25": ("Zinnov-nasscom Mid-Market GCCs Report 2025", "Zinnov / NASSCOM - via search snippet", "https://zinnov.com/centers-of-excellence/zinnov-nasscom-mid-market-global-capability-centers-gccs-2025-report/", "A"),
 "nasscom_gcc5": ("India GCC Landscape Report: The 5-Year Journey", "NASSCOM / Zinnov - via search snippet", "https://nasscom.in/knowledge-center/publications/india-gcc-landscape-report-5-year-journey", "A"),
 "bt_gcc26": ("The big boom: how India's GCC story hits 2030 target 4 years early", "Business Today (citing Zinnov-Nasscom India GCC Landscape FY26)", "https://www.businesstoday.in/technology/news/story/the-big-boom-how-indias-gcc-story-hits-2030-target-4-years-early-530265-2026-05-07", "B"),
 "flex_gcc": ("Global capability centers statistics", "Flexiple (aggregator; own salary data)", "https://flexiple.com/gcc/statistics", "C"),
 "nb_gcc": ("Nasscom-Zinnov: GCCs in India employ 2.36 million, plan 3.5 million by 2030", "NewsBytes - headline via search result only", "https://www.newsbytesapp.com/news/business/nasscom-zinnov-gccs-in-india-employ-236-million-plan-35-million-by-2030/tldr", "C"),
 "bw_gcc": ("India's GCC market revenues to touch $99-105 bn by 2030", "BusinessWorld (citing Nasscom-Zinnov) - via search snippet", "https://businessworld.in/article/india%E2%80%99s-gcc-market-revenues-to-touch-99-105-bn-by-2030-532640", "B"),
 "c360_gcc": ("India's GCC workforce expected to create 4 lakh jobs for freshers by 2030: FirstMeridian", "Careers360 / PTI (FirstMeridian statement)", "https://news.careers360.com/indias-gcc-workforce-expected-create-4-lakh-jobs-for-freshers-2030-firstmeridian/amp", "C"),
 "pib_startup": ("Centre recognises record 55,200 startups in FY26 (PIB release)", "Ministry of Commerce & Industry (PIB) - via search snippet (403 on fetch)", "https://pib.gov.in/PressReleasePage.aspx?PRID=2253019", "A"),
 "trib_startup": ("Startup India recognises 2.07 lakh ventures, 21.9 lakh jobs created", "The Tribune (DPIIT data) - via search snippet", "https://www.tribuneindia.com/news/business/startup-india-recognises-2-07-lakh-ventures-21-9-lakh-jobs-created/", "B"),
 "knn_startup": ("DPIIT reports 2.5 lakh startups generating 25.42 lakh jobs", "KNN India - via search snippet; not confirmed against official release", "https://knnindia.co.in/news/newsdetails/sectors/start-up/dpiit-reports-25-lakh-startups-generating-2542-lakh-jobs-47957-compliance-cuts", "C"),
 "inc42_tracker": ("Indian Startup Layoff Tracker", "Inc42", "https://inc42.com/features/indian-startup-layoffs-tracker/", "B"),
 "inc42_2022": ("Indian Startups Restructure, Cut 18,000 Jobs In 2022", "Inc42 - via search snippet", "https://inc42.com/features/indian-startups-restructure-cut-18k-jobs-in-2022-will-2023-bring-stability", "B"),
 "inc42_2024": ("Indian Startups Sacked More Than 9,000 Employees In 2024", "Inc42", "https://inc42.com/features/indian-startups-sacked-more-than-9000-employees-in-2024", "B"),
 "bt_sal": ("Rs 3.16 LPA in 2007, Rs 3.36 LPA in 2026: India's IT fresher pay freezes", "Business Today (citing Reddit post and Careers360)", "https://www.businesstoday.in/latest/trends/story/rs-316-lpa-in-2007-rs-336-lpa-in-2026-indias-it-fresher-pay-freezes-even-as-revenues-double-515211-2026-02-09", "C"),
 "pm_sal": ("TCS and Infosys still offer Rs 3.31 lakh to freshers as entry-level IT salaries remain stuck", "People Matters (citing India Today)", "https://www.peoplematters.in/news/recruiting-and-onboarding/tcs-and-infosys-still-offer-rs-3-31-lakh-to-freshers-as-entry-level-it-salaries-remain-stuck-48362", "B"),
 "c360_sal": ("B.Tech graduates in Wipro, Infosys, TCS earning less than plumbers", "Careers360 - via search snippet (410 on fetch)", "https://engineering.careers360.com/articles/btech-graduates-in-wipro-infosys-tcs-earning-less-plumbers-electricians-brutal-reality", "C"),
 "infy_q2fy27": ("Infosys Q2 FY27 results: AI revenue surges as growth outlook weakens", "DQIndia / Lapaas Voice / Outlook Business - via search snippets", "https://www.dqindia.com/news/infosys-q2-fy27-results-ai-revenue-surges-as-growth-outlook-weakens-12742451", "B"),
 "tcs_layoff": ("TCS to cut more than 12,000 jobs amid AI-led disruptions", "Yahoo Finance / Reuters / Business Today - via search snippets", "https://finance.yahoo.com/news/tcs-cut-more-12-000-091131053.html", "B"),
 "hcl_q3fy26": ("HCLTech Workforce Dips Slightly in Q3FY26, Adds Nearly 2,900 Freshers", "Angel One / People Matters - via search snippet", "https://www.angelone.in/news/stocks/hcltech-workforce-dips-slightly-in-q3fy26-adds-nearly-2-900-freshers", "B"),
}
rows = []
def add(sid, name, geo, period, value, unit, status, src, notes=""):
    t, o, u, g = S[src]
    rows.append([sid, name, geo, period, value, unit, status, t, o, u, g, AD, notes])

# ---- Company headcount (one row per company per FY) ----
H = "headcount_"
for fy, v, src, st, n in [
 ("FY2011", 198614, "daze", "estimated", "Derived: FY2012 238,583 minus FY2012 net addition 39,969 (both stated by Dazeinfo citing TCS annual reports)"),
 ("FY2012", 238583, "daze", "observed", ""),
 ("FY2017", 387223, "daze", "estimated", "Derived: FY2018 394,998 minus 7,775 net addition"),
 ("FY2018", 394998, "daze", "observed", ""),
 ("FY2020", 448464, "daze", "estimated", "Derived: FY2021 488,649 minus ~40,185 net addition"),
 ("FY2021", 488649, "daze", "observed", ""),
 ("FY2022", 592195, "sa_tcs", "observed", ""),
 ("FY2023", 614795, "sa_tcs", "observed", ""),
 ("FY2024", 601546, "sa_tcs", "observed", "Matches GoodReturns Q4FY24 figure"),
 ("FY2025", 607979, "sa_tcs", "observed", "Matches GoodReturns/TCS Q4FY25 figure; Q2FY25 peak 612,724"),
 ("FY2026", 584519, "sa_tcs", "observed", "Down 23,460 YoY; FY26 included ~12,000 announced layoffs. Consistent with BT Q2FY27 back-calculation"),
 ("Q1FY27 (Jun-2026)", 593798, "nm_q2fy27", "observed", "Net +9,279 QoQ"),
 ("Q2FY27 (Sep-2026)", 598056, "bt_tcs_q2fy27", "observed", "Net +4,258 QoQ; latest available as of 2026-12-18 (Q3FY27 due Jan 2027)"),
]:
    add(H+"tcs", "TCS total employees (period end)", "Global (company-wide)", fy, v, "persons", st, src, n)
add(H+"tcs","TCS total employees (period end)","Global (company-wide)","FY2010","","persons","observed","daze","GAP: FY2010, FY2013-FY2016, FY2019 not verified in accessible sources")

infy = {2010:113800,2011:130820,2012:150000,2013:156688,2014:160405,2015:176187,2016:194044,2017:200364,2018:204107,2019:228123,2020:242371,2021:259619,2022:314015,2023:343234,2024:317240,2025:323578,2026:328594}
for y,v in infy.items():
    add(H+"infosys","Infosys total employees (31 March)","Global (company-wide)",f"FY{y}",v,"persons","observed","sa_infy","FY2026 cross-checked with Business Today Q4FY26" if y==2026 else ("FY2012 value appears rounded" if y==2012 else ""))
add(H+"infosys","Infosys total employees (period end)","Global (company-wide)","Q3FY26 (Dec-2025)",337034,"persons","observed","bt_infy_q4fy26","Q4FY26 fell 8,440 QoQ")
add(H+"infosys","Infosys total employees (period end)","Global (company-wide)","Q1FY27 (Jun-2026)",328062,"persons","observed","nm_q2fy27","")
add(H+"infosys","Infosys total employees (period end)","Global (company-wide)","Q2FY27 (Sep-2026)",332542,"persons","observed","nm_q2fy27","Net +4,480 QoQ")

wit = {2010:108000,2011:112000,2012:130000,2013:130000,2014:130000,2015:140000,2016:150000,2017:160000,2018:160000,2019:170000,2020:175000,2021:200000,2022:240000,2023:250000,2024:232000}
for y,v in wit.items():
    add(H+"wipro","Wipro total employees (31 March, rounded)","Global (company-wide)",f"FY{y}",v,"persons","observed","sa_wit","Rounded 'approximately' values from 20-F; precise fact-sheet values not accessed")
add(H+"wipro","Wipro total employees (31 March)","Global (company-wide)","FY2025",233346,"persons","observed","bt_wipro_q4fy26","stockanalysis rounds to 230,000")
add(H+"wipro","Wipro total employees (31 March)","Global (company-wide)","FY2026",242156,"persons","observed","bt_wipro_q4fy26","+135 QoQ; ~+8,810 YoY; stockanalysis rounds to 240,000")
add(H+"wipro","Wipro total employees (period end)","Global (company-wide)","Q1FY27 (Jun-2026)",243044,"persons","observed","nm_q2fy27","")
add(H+"wipro","Wipro total employees (period end)","Global (company-wide)","Q2FY27 (Sep-2026)",236328,"persons","observed","nm_q2fy27","Net -6,716 QoQ")

add(H+"hcltech","HCLTech total employees (31 March)","Global (company-wide)","FY2025",223420,"persons","estimated","pm_hcl_fy26","Derived: FY26 227,181 minus FY26 net addition 3,761")
add(H+"hcltech","HCLTech total employees (31 March)","Global (company-wide)","FY2026",227181,"persons","observed","pm_hcl_fy26","Net +3,761 in FY26")
add(H+"hcltech","HCLTech total employees (period end)","Global (company-wide)","Q1FY27 (Jun-2026)",223889,"persons","observed","nm_q2fy27","Net -3,292 QoQ (Tribune/Latestly report the same decline)")
add(H+"hcltech","HCLTech total employees (period end)","Global (company-wide)","Q2FY27 (Sep-2026)",230339,"persons","observed","nm_q2fy27","Net +6,450 QoQ")
add(H+"hcltech","HCLTech total employees","Global (company-wide)","FY2010-FY2024","","persons","observed","pm_hcl_fy26","GAP: not accessed; note HCLTech fiscal year ended June until FY2021 then moved to April-March")

for y,v in {2022:112654,2023:116331,2024:119911,2025:119343,2026:119337}.items():
    add(H+"techm","Tech Mahindra employees (31 March, per stockanalysis)","Global (company-wide)",f"FY{y}",v,"persons","observed","sa_techm","DEFINITION WARNING: likely excludes BPO/some segments; inconsistent with Q2FY27 total of 152,206")
add(H+"techm","Tech Mahindra total employees (period end)","Global (company-wide)","Q2FY27 (Sep-2026)",152206,"persons","observed","nm_q2fy27","Marked 'reported' (unverified) by source; +5,446 QoQ; also listed by stockanalysis")

for y,v in {2022:44523,2023:84546,2024:81650,2025:84307,2026:87950}.items():
    add(H+"ltimindtree","LTIMindtree employees (31 March)","Global (company-wide)",f"FY{y}",v,"persons","observed","sa_ltim","FY2022 = LTI only (pre-merger with Mindtree, Nov 2022)" if y==2022 else "")
add(H+"ltimindtree","LTIMindtree employees (period end)","Global (company-wide)","Q2FY27 (Sep-2026)",88835,"persons","observed","sa_ltim","")

ctsh = {2010:104000,2011:137700,2012:124100,2013:171400,2014:211500,2015:221700,2016:260200,2017:260000,2018:281600,2019:292500,2020:289500,2021:330600,2022:355300,2023:347700,2024:336800,2025:351600}
for y,v in ctsh.items():
    add(H+"cognizant","Cognizant total employees (31 December; calendar year)","Global (majority India-based)",f"CY{y}",v,"persons","observed","sa_ctsh","SUSPECT: 2012 value lower than 2011 and 2013; not reconciled with 10-K" if y==2012 else "Calendar year, not Indian FY")
add(H+"cognizant","Cognizant total employees (period end)","Global (majority India-based)","Q3CY2026 (Sep-2026)",359900,"persons","observed","sa_ctsh","")
add(H+"accenture_india","Accenture India headcount","India","FY2010-FY2026","","persons","observed","sa_ctsh","GAP: Accenture does not disclose India headcount in filings; no source accessed")

# ---- Attrition / utilisation ----
for sid,name,per,v,src,n in [
 ("attrition_tcs","TCS IT services LTM attrition","FY2025 (Mar-2025)",13.3,"gr_tcs_fy25",""),
 ("attrition_tcs","TCS IT services LTM attrition","Q1FY27",13.6,"bt_tcs_q2fy27",""),
 ("attrition_tcs","TCS IT services LTM attrition","Q2FY27",13.3,"bt_tcs_q2fy27",""),
 ("attrition_infosys","Infosys voluntary LTM attrition","Q4FY25",14.1,"bt_infy_q4fy26",""),
 ("attrition_infosys","Infosys voluntary LTM attrition","Q3FY26",12.3,"bt_infy_q4fy26",""),
 ("attrition_infosys","Infosys voluntary LTM attrition","Q4FY26",12.6,"bt_infy_q4fy26",""),
 ("attrition_infosys","Infosys voluntary LTM attrition","Q2FY27",12.7,"nm_q2fy27",""),
 ("attrition_wipro","Wipro IT services LTM attrition","Q3FY26",14.2,"bt_wipro_q4fy26",""),
 ("attrition_wipro","Wipro IT services LTM attrition","Q4FY26",13.8,"bt_wipro_q4fy26",""),
 ("attrition_wipro","Wipro IT services LTM attrition","Q1FY27",13.9,"nm_q2fy27",""),
 ("attrition_wipro","Wipro IT services LTM attrition","Q2FY27",13.8,"nm_q2fy27",""),
 ("attrition_hcltech","HCLTech LTM attrition","Q2FY27",12.8,"nm_q2fy27",""),
 ("attrition_techm","Tech Mahindra LTM attrition","Q2FY27",11.7,"nm_q2fy27","Marked 'reported' by source"),
 ("utilisation_wipro","Wipro utilisation excl. trainees","Q2FY26",86.4,"bt_wipro_pause",""),
 ("utilisation_wipro","Wipro utilisation excl. trainees","Q4FY26",83.5,"bt_wipro_pause",""),
 ("utilisation_wipro","Wipro utilisation excl. trainees","Q1FY27",83.6,"nm_q2fy27",""),
 ("utilisation_wipro","Wipro utilisation excl. trainees","Q2FY27",83.4,"nm_q2fy27",""),
 ("utilisation_infosys","Infosys utilisation excl. trainees","Q4FY26",83,"bt_infy_q4fy26",""),
 ("utilisation_infosys","Infosys utilisation (management comment)","Q2FY27",85,"infy_q2fy27","Reported management comment; definition unclear"),
]:
    add(sid,name,"Global (company-wide)",per,v,"percent","observed",src,n)

# ---- Net additions ----
for sid,name,per,v,src,st,n in [
 ("netadd_tcs","TCS net headcount change","FY2025",6433,"gr_tcs_fy25","observed",""),
 ("netadd_tcs","TCS net headcount change","FY2026",-23460,"ob_jun26","observed","Includes ~12,000 layoffs announced Jul-2025"),
 ("netadd_tcs","TCS net headcount change","H1FY27",13537,"bt_tcs_q2fy27","observed",""),
 ("netadd_infosys","Infosys net headcount change","FY2026",5016,"bt_infy_q4fy26","estimated","Derived from 323,578 -> 328,594"),
 ("netadd_wipro","Wipro net headcount change","FY2026",8810,"bt_wipro_q4fy26","estimated","Derived from 233,346 -> 242,156"),
 ("netadd_hcltech","HCLTech net headcount change","FY2026",3761,"pm_hcl_fy26","observed",""),
 ("netadd_tcs_infy_wipro","TCS+Infosys+Wipro combined net headcount change","FY2024",-63759,"bt_fy25_3firms","observed",""),
 ("netadd_tcs_infy_wipro","TCS+Infosys+Wipro combined net headcount change","FY2025",13553,"bt_fy25_3firms","observed","TCS 6,433; Infosys 6,388; Wipro 732"),
 ("netadd_top5","Top-5 Indian IT (TCS, Infosys, Wipro, HCLTech, TechM) net change","Q2FY27",13918,"nm_q2fy27","observed","Per source headline; sum of the five QoQ changes"),
]:
    add(sid,name,"Global (company-wide)",per,v,"persons",st,src,n)

# ---- Fresher hiring (company) ----
FH="fresher_"
for sid,name,per,v,unit,st,src,n in [
 (FH+"tcs","TCS freshers onboarded","CY2020",40000,"persons","observed","aim_collapse","'Reportedly hired 40,000 graduates in 2020'"),
 (FH+"tcs","TCS trainees onboarded","FY2025",42000,"persons","observed","gr_tcs_fy25","CHRO statement 'as planned'"),
 (FH+"tcs","TCS fresher hires (annual, past three years)","FY2024-FY2026 avg",40000,"persons (lower bound)","observed","bt_jun26","'more than 40,000 fresher hires annually over the past three years'"),
 (FH+"tcs","TCS fresher offers issued at start of FY27","FY2027",25000,"offers","observed","bt_tcs_q2fy27","Offers, not joiners; Business Today and Xpheno-based reporting"),
 (FH+"tcs","TCS freshers joined by end of Q1FY27","Q1FY27 (cumulative)",14000,"persons","observed","bt_tcs_q2fy27","Joiners"),
 (FH+"tcs","TCS freshers joined H1FY27 (news reports of mgmt comments)","H1FY27",24000,"persons","estimated","nm_q2fy27","~10,000 in Q2; attributed to news reports, not filings; inconsistent with 14,000 by end-Q1 + ~10,000 Q2 only loosely"),
 (FH+"infosys","Infosys freshers onboarded","FY2023",50000,"persons (lower bound)","observed","oa_fy25","'over 50,000'"),
 (FH+"infosys","Infosys freshers onboarded","FY2024",11900,"persons","observed","oa_fy25",""),
 (FH+"infosys","Infosys fresher target (met)","FY2025","15000-20000","persons (range)","observed","bt_fy25_3firms","Company said target met; exact number not disclosed in source"),
 (FH+"infosys","Infosys freshers onboarded (to ~Mar 2026)","FY2026",18000,"persons","observed","bt_xpheno","Target 20,000; CFO 'well on our way'; later reported as met (Outlook Business)"),
 (FH+"infosys","Infosys fresher hiring target","FY2027",20000,"persons","projected","infy_q2fy27","Announced target; >50% achieved by Q2"),
 (FH+"infosys","Infosys freshers onboarded in quarter","Q2FY27",8000,"persons","observed","nm_q2fy27","approx."),
 (FH+"wipro","Wipro planned fresher onboarding","FY2023",38000,"persons","projected","aim_collapse","Plan, not actual"),
 (FH+"wipro","Wipro fresher target","FY2025","10000-12000","persons (range)","projected","oa_fy25","Backlog-clearing focus"),
 (FH+"wipro","Wipro freshers hired","FY2025",10000,"persons","observed","aim_collapse",""),
 (FH+"wipro","Wipro fresher guidance (revised)","FY2026","7500-8000","persons (range)","projected","bt_xpheno","Cut from ~10,000; ~5,000 onboarded by Mar-2026 report"),
 (FH+"wipro","Wipro freshers hired","FY2026",7500,"persons","observed","bt_wipro_pause","'reportedly'; >3,000 joined in Q4"),
 (FH+"wipro","Wipro fresher target","FY2027","none","n/a","observed","bt_wipro_pause","CHRO: 'We don't have any target for fresher hiring'"),
 (FH+"hcltech","HCLTech fresher plan","FY2025",10000,"persons (lower bound)","projected","oa_fy25","'more than 10,000'"),
 (FH+"hcltech","HCLTech freshers added","H1FY26",7180,"persons","observed","pm_hcl_fy26","Storyboard18/People Matters"),
 (FH+"hcltech","HCLTech freshers added","Q3FY26",2852,"persons","observed","hcl_q3fy26","'nearly 2,900'"),
 (FH+"hcltech","HCLTech freshers added","FY2026",11744,"persons","observed","pm_hcl_fy26",""),
 (FH+"hcltech","HCLTech freshers onboarded","Q1FY27",1056,"persons","observed","nm_q2fy27",""),
 (FH+"hcltech","HCLTech freshers onboarded","Q2FY27",6136,"persons","observed","nm_q2fy27",""),
 (FH+"hcltech","HCLTech fresher expectation","FY2027","10000-11000","persons (range)","projected","nm_q2fy27",""),
 (FH+"techm","Tech Mahindra fresher plan","FY2025",6000,"persons","projected","oa_fy25",""),
 (FH+"top5","Top-5 IT firms fresher hiring plans (sum)","FY2025",90000,"persons","projected","oa_fy25","Headline; listed components sum to ~81,000-88,000"),
]:
    add(sid,name,"India (company)",per,v,unit,st,src,n)

# ---- Aggregate fresher estimates ----
for sid,name,per,v,st,src,n in [
 ("fresher_sector_xpheno","IT sector fresher hiring (Xpheno)","FY2022",600000,"estimated","bt_xpheno","Xpheno estimate; methodology undisclosed; scope 'India's IT sector'"),
 ("fresher_sector_xpheno","IT sector fresher hiring (Xpheno)","FY2025",120000,"estimated","bt_xpheno","Xpheno estimate; -80% vs FY22"),
 ("fresher_sector_xpheno","IT sector campus intake outlook (Xpheno)","FY2025","100000-120000","projected","bs_fy25","Mid-2024 outlook"),
 ("fresher_sector_xpheno","Tech fresher absorption outlook (Xpheno)","FY2026",120000,"projected","dh_xpheno","'same as prior year'"),
 ("fresher_eng_teamlease","Freshers finding engineering jobs (TeamLease Digital)","FY2023",230000,"estimated","aim_collapse",""),
 ("fresher_eng_teamlease","Freshers finding engineering jobs (TeamLease Digital projection)","FY2025/26 (as of May-2025)",160000,"projected","aim_collapse","Year label not explicit in source"),
]:
    add(sid,name,"India",per,v,"persons",st,src,n)

# ---- Job openings (Xpheno) ----
for sid,name,per,v,unit,src,n in [
 ("xpheno_active_tech_openings","Active tech job openings (Xpheno)","Mar-2026",119000,"openings","bt_jun26",""),
 ("xpheno_active_tech_openings","Active tech job openings (Xpheno)","Jun-2026",93000,"openings","bt_jun26","28-month low; -17% YoY, -14% MoM"),
 ("xpheno_entry_openings_yoy","Entry-level tech openings YoY change (Xpheno)","Jun-2026",-44,"percent","bt_jun26",""),
 ("xpheno_entry_openings","Entry-level (0-2 yrs) tech openings (Xpheno)","Jun-2026",10000,"openings","ob_jun26","Down from 13,000 prior month"),
 ("xpheno_itservices_openings","IT services active openings (Xpheno)","Jun-2026",36000,"openings","bt_jun26","-16% MoM"),
 ("xpheno_gcc_share","GCC share of active tech demand (Xpheno)","Jun-2026",18,"percent","bt_jun26","GCC openings +31% YoY"),
 ("careernet_campus_gap","Direct campus hiring vs historical levels (Careernet)","mid-2026","-30 to -35","percent","bt_jun26",""),
 ("xpheno_top6_netchange","Top-6 listed IT services net headcount change (Xpheno)","period unspecified (12 months)",-24422,"persons","bt_xpheno","92,000 exits; source via search snippet of The Wire/Latestly; period not verified"),
]:
    add(sid,name,"India",per,v,unit,"observed",src,n)

# ---- Workforce age ----
add("age_u30_tcs","TCS employees aged under 30 (share)","Global (company)","FY2025",48,"percent","observed","ob_jun26","Lowest since FY22")
add("age_u30_infosys","Infosys employees aged 30 and below (share)","Global (company)","FY2025",53,"percent","observed","ob_jun26","Mint analysis of annual reports")
add("age_u30_infosys","Infosys employees aged 30 and below (share)","Global (company)","FY2026",50.7,"percent","observed","ob_jun26","Mint analysis of annual reports")

# ---- TCS layoffs ----
add("layoff_tcs","TCS announced workforce release","Global (company)","FY2026 (announced Jul-2025)",12000,"persons","observed","tcs_layoff","~2% of workforce, mainly mid/senior; Reuters ~12,200")

# ---- NASSCOM industry ----
N="nasscom_"
for per,v,src,st,n in [
 ("FY2011",2.54,"ls","observed","Lok Sabha answer via search snippet; row mapping 2010-11 inferred"),
 ("FY2012",2.78,"ls","observed",""),
 ("FY2013",2.97,"ls","observed","NASSCOM 2013 summary: ~3.0 million"),
 ("FY2014",3.10,"ls","estimated","(E) in Lok Sabha table"),
 ("FY2015",3.5,"domainb_fy15","estimated","NASSCOM reported ~3.5M; via search snippet - NOT directly verified, see notes"),
 ("FY2016",3.7,"nasscom_fy16","observed",""),
 ("FY2019",4.1,"nasscom_sr19","estimated","'about 4.1 million directly'"),
 ("FY2021",4.5,"fpj_fy21","observed","As of March 2021"),
 ("FY2022",5.0,"bs_fy22","observed",""),
 ("FY2023",5.4,"ibef24","estimated",""),
 ("FY2024",5.43,"bi_fy24","estimated","Original SR2024 estimate, pre-GCC restatement"),
 ("FY2025",5.8,"wiki_it","estimated","Restated base incl. GCC restatement (NASSCOM SR2025); MediaVault gives 5.815M (grade D)"),
 ("FY2026",5.95,"ys_fy26","estimated","NASSCOM SR2026 estimate (Feb-2026)"),
]:
    add(N+"employment","Indian tech (IT-BPM) industry direct employment","India",per,v,"million persons",st,src,n)
add(N+"employment","Indian tech (IT-BPM) industry direct employment","India","FY2010, FY2017, FY2018, FY2020","","million persons","observed","nasscom_sr19","GAP: not verified in accessible sources")

for per,v,src,st,n in [
 ("FY2013",188000,"nasscom_sr13","estimated",""),
 ("FY2015",230000,"domainb_fy15","estimated","'~2,30,000' net hirer"),
 ("FY2016",200000,"nasscom_fy16","observed",""),
 ("FY2021",138000,"fpj_fy21","observed",""),
 ("FY2022",450000,"bs_fy22","observed","Other NASSCOM material gives 445K"),
 ("FY2023",290000,"ys_fy23","estimated",""),
 ("FY2024",60000,"bi_fy24","estimated",""),
 ("FY2025",133000,"mv_fy26","estimated","Only from grade-D reader guide; NOT independently verified"),
 ("FY2026",135000,"ys_fy26","estimated","Slowest growth in many years (+2.3%)"),
]:
    add(N+"net_additions","Indian tech industry net employment additions","India",per,v,"persons",st,src,n)

for per,v,src,st,n in [
 ("FY2012",100,"scribd_fy12","observed","'crossed USD 100 billion' (milestone; approximate)"),
 ("FY2015",146,"domainb_fy15","estimated",""),
 ("FY2018",167,"ibef24","estimated","Exports 126 + domestic 41 (IBEF chart)"),
 ("FY2022",227,"bs_fy22","observed","+15.5% YoY"),
 ("FY2023",245,"ys_fy23","estimated",""),
 ("FY2024",253.9,"bi_fy24","estimated","+3.8%; ex-hardware $199B"),
 ("FY2025",282.6,"wiki_it","estimated","Original SR2025 estimate"),
 ("FY2025 (revised)",297,"ys_fy26","estimated","Revised in SR2026"),
 ("FY2026",315,"ys_fy26","estimated","+6.1%"),
]:
    add(N+"revenue","Indian tech industry revenue (incl. hardware unless noted)","India",per,v,"USD billion",st,src,n)

for per,v,src,st,n in [
 ("FY2018",126,"ibef24","observed","IBEF text and chart"),
 ("FY2019",136,"ibef24","estimated","Read from IBEF chart label; mapping inferred"),
 ("FY2020",147,"ibef24","estimated","Read from IBEF chart label; mapping inferred"),
 ("FY2021",150,"ibef24","estimated","Read from IBEF chart label; mapping inferred"),
 ("FY2022",170,"ibef24","estimated","Read from IBEF chart label; mapping inferred"),
 ("FY2023",194,"ibef24","estimated","IBEF text"),
 ("FY2025",224.4,"wiki_it","estimated","Pre-revision"),
 ("FY2026",246,"ys_fy26","estimated","+5.6%"),
]:
    add(N+"exports","Indian tech industry export revenue","India",per,v,"USD billion",st,src,n)
for per,v,src,st,n in [
 ("FY2018",41,"ibef24","estimated","Read from IBEF chart; mapping inferred"),
 ("FY2019",45,"ibef24","estimated","Read from IBEF chart; mapping inferred"),
 ("FY2020",44,"ibef24","estimated","Read from IBEF chart; mapping inferred"),
 ("FY2021",46,"ibef24","estimated","Read from IBEF chart; mapping inferred"),
 ("FY2022",57,"ibef24","estimated","Read from IBEF chart; mapping inferred"),
 ("FY2023",53,"ibef24","estimated","IBEF text"),
 ("FY2025",58.2,"wiki_it","estimated","Pre-revision"),
 ("FY2026",69,"ys_fy26","estimated","+7.9%"),
]:
    add(N+"domestic","Indian tech industry domestic revenue","India",per,v,"USD billion",st,src,n)
add(N+"ai_revenue","Indian tech industry AI-related revenue","India","FY2026","10-12","USD billion","estimated","ys_fy26","Incomplete coverage")
for seg,a,b in [("Core IT services",143,149),("BPM",55,59),("Software products",21,23),("ER&D",59,63),("Hardware",19,21)]:
    add(N+"segment_revenue",f"Indian tech revenue: {seg}","India","FY2025",a,"USD billion","estimated","mv_fy26","Grade D source; not verified against NASSCOM")
    add(N+"segment_revenue",f"Indian tech revenue: {seg}","India","FY2026",b,"USD billion","estimated","mv_fy26","Grade D source; not verified against NASSCOM")

# Derived revenue per employee
for per,rev,emp in [("FY2012",100,2.78),("FY2022",227,5.0),("FY2024",253.9,5.43),("FY2026",315,5.95)]:
    add("derived_rev_per_employee","Indian tech industry revenue per direct employee (derived)","India",per,round(rev*1000/emp,1),"USD thousand","estimated","ys_fy26" if per=="FY2026" else ("bi_fy24" if per=="FY2024" else ("bs_fy22" if per=="FY2022" else "scribd_fy12")),f"Derived: {rev}B / {emp}M; mixes revenue incl. hardware with restated headcount - indicative only")

# ---- GCC ----
G="gcc_"
for sid,name,per,v,unit,st,src,n in [
 (G+"count","GCCs in India (parent organisations)","~FY2019","1300+","GCCs","estimated","nasscom_gcc5","Year not explicit in snippet"),
 (G+"count","GCCs in India (parent organisations)","FY2024","1700+","GCCs","observed","nasscom_gcc5",""),
 (G+"units","GCC units/centres in India","FY2024","2975+","units","observed","nasscom_gcc5",""),
 (G+"employees","GCC employees in India","FY2024",1.9,"million persons","observed","nasscom_gcc5",""),
 (G+"revenue","GCC revenue in India","FY2024",64.6,"USD billion","observed","nasscom_gcc5",""),
 (G+"count","GCCs in India (parent organisations)","FY2026",2117,"GCCs","observed","bt_gcc26","Zinnov-Nasscom India GCC Landscape FY26"),
 (G+"units","GCC units/centres in India","FY2026",3728,"units","observed","flex_gcc",""),
 (G+"employees","GCC employees in India","FY2026",2.36,"million persons","observed","bt_gcc26",""),
 (G+"revenue","GCC revenue in India","FY2026",98.4,"USD billion","observed","bt_gcc26",""),
 (G+"new_last5y","New GCCs added in last five years","FY2021-FY2026","500+","GCCs","observed","bt_gcc26","plus 1,000+ new units"),
 (G+"midmarket_centres","Mid-market GCCs in India","2025","480+","GCCs","observed","zinnov_mm25","680 units; 27% of GCCs"),
 (G+"midmarket_employees","Mid-market GCC employees","2025",210000,"persons","observed","zinnov_mm25",""),
 (G+"ai_talent_share","India share of global GCC AI talent pool","FY2026",28,"percent","observed","bt_gcc26",""),
 (G+"revenue_proj","GCC revenue projection","2030","99-105","USD billion","projected","bw_gcc","Nasscom-Zinnov 2024 projection"),
 (G+"employees_proj","GCC employee plan/projection","2030",3.5,"million persons","projected","nb_gcc","Headline only"),
 (G+"employees_proj","GCC employee projection (earlier nasscom)","2030","2.5+","million persons","projected","flex_gcc","Superseded by FY26 actual of 2.36M"),
 (G+"employees_proj","GCC workforce projection (FirstMeridian)","2030",3.0,"million persons","projected","c360_gcc",""),
 (G+"fresher_jobs_proj","GCC fresher jobs projection (FirstMeridian)","by 2030",400000,"persons","projected","c360_gcc","~1 lakh of 1.5 lakh jobs by 2026 entry-level"),
 (G+"city_bengaluru","Bengaluru share of national GCC market","Feb-2026","34-39","percent","observed","flex_gcc","JLL India via Flexiple"),
 (G+"city_karnataka","Karnataka GCC employees","2026",600000,"persons (lower bound)","observed","flex_gcc","~35% of India GCC workforce; Govt of Karnataka via Flexiple"),
 (G+"city_hyderabad","Hyderabad share of India GCCs","2026",20,"percent","observed","flex_gcc","Telangana Socio Economic Outlook 2026 via Flexiple"),
 (G+"city_pune","Pune share of national GCC activity","2022-2025","15-20","percent","observed","flex_gcc","JLL India via Flexiple"),
 (G+"leasing_share","GCC share of India office leasing","2025",40,"percent","observed","flex_gcc","Colliers; <30% in 2022"),
]:
    add(sid,name,"India",per,v,unit,st,src,n)
for city,a,b in [("Bangalore","15.7","32.5"),("Hyderabad","10.4","24.2"),("Chennai","7.6","19.1"),("Mumbai","9.7","22.8"),("Pune","9.5","22.3"),("Delhi","14.1","24")]:
    add("salary_swe_median_flexiple",f"Software engineer median salary - {city} (Flexiple platform data)","India - "+city,"Aug-2026",a,"INR lakh per annum","observed","flex_gcc","Platform data, not a survey; all experience levels; senior (6+ yrs) median "+b+" LPA")

# ---- Startups ----
for sid,name,per,v,unit,st,src,n in [
 ("dpiit_startups_cum","DPIIT-recognised startups (cumulative)","31-Dec-2025",207135,"startups","observed","trib_startup",""),
 ("dpiit_jobs_cum","Direct jobs reported by DPIIT-recognised startups (cumulative)","31-Dec-2025",2190000,"jobs","observed","trib_startup","Self-reported at recognition"),
 ("dpiit_startups_cum","DPIIT-recognised startups (cumulative)","31-Mar-2026",223000,"startups","observed","pib_startup","'crossed 2.23 lakh'"),
 ("dpiit_jobs_cum","Direct jobs reported by DPIIT-recognised startups (cumulative)","31-Mar-2026",2336000,"jobs","observed","pib_startup","'more than 23.36 lakh'"),
 ("dpiit_startups_new","Startups newly recognised in fiscal year","FY2025",36400,"startups","observed","pib_startup",""),
 ("dpiit_startups_new","Startups newly recognised in fiscal year","FY2026",55200,"startups","observed","pib_startup","+51.6% YoY"),
 ("dpiit_jobs_new","Direct jobs reported by startups recognised in fiscal year","FY2025",366870,"jobs","observed","pib_startup",""),
 ("dpiit_jobs_new","Direct jobs reported by startups recognised in fiscal year","FY2026",499400,"jobs","observed","pib_startup","+36.1% YoY"),
 ("dpiit_startups_cum","DPIIT-recognised startups (cumulative)","Oct-2026",250046,"startups","observed","knn_startup","Not confirmed against official release"),
 ("dpiit_jobs_cum","Direct jobs reported by DPIIT-recognised startups (cumulative)","Oct-2026",2542000,"jobs","observed","knn_startup","Not confirmed against official release"),
 ("startup_layoffs","Indian startup layoffs (Inc42 tracker)","CY2022 (to 8-Dec)",17989,"persons","observed","inc42_2022","52 startups; annual review rounds to 18,000+"),
 ("startup_layoffs","Indian startup layoffs (Inc42)","CY2023",17000,"persons (lower bound)","observed","inc42_2024","'17K+'"),
 ("startup_layoffs","Indian startup layoffs (Inc42)","CY2024",9000,"persons (lower bound)","observed","inc42_2024","'9K+'; Paytm, Ola Electric, BYJU'S, Swiggy >70%"),
 ("startup_layoffs_cum","Indian startup layoffs cumulative since 2022 (Inc42 tracker)","2022-(undated)",37264,"persons","observed","inc42_tracker","130 startups; does not reconcile with annual sums (~44K)"),
 ("startup_funding","Indian startup funding Jan-Nov","CY2024",10,"USD billion (lower bound)","observed","inc42_2024","vs $8.67B Jan-Nov 2023"),
]:
    add(sid,name,"India",per,v,unit,st,src,n)

# ---- Salaries ----
for sid,name,per,v,st,src,n in [
 ("salary_fresher_tcs","TCS fresher (ASE trainee) annual CTC","CY2007",3.16,"observed","bt_sal","From a Reddit post cited by Business Today - low reliability"),
 ("salary_fresher_tcs","TCS fresher annual CTC","CY2008",3.1,"observed","pm_sal","Former fresher via India Today"),
 ("salary_fresher_infosys","Infosys fresher annual CTC","CY2008",2.8,"observed","pm_sal","Former fresher via India Today"),
 ("salary_fresher_infosys","Infosys fresher annual CTC","CY2010",3.25,"observed","c360_sal","Careers360 table via search snippet"),
 ("salary_fresher_infosys","Infosys fresher annual CTC","CY2022",3.6,"observed","c360_sal","Careers360 table via search snippet"),
 ("salary_fresher_tcs","TCS fresher annual CTC","CY2026",3.36,"observed","bt_sal","Attributed to Careers360"),
 ("salary_fresher_tcs_infy","TCS and Infosys mass-hiring fresher annual CTC","CY2026","3.0-3.1","observed","pm_sal",""),
 ("salary_fresher_tcs_infl","TCS 2007 fresher salary inflation-adjusted to 2025","CY2025",7.89,"estimated","c360_sal","Careers360 estimate; actual 3.37 -> ~60% shortfall"),
 ("salary_ai_entry","Entry-level AI/ML role pay (TeamLease Digital)","CY2026","6-12","observed","pm_sal","GenAI niche roles >22 LPA"),
 ("salary_fresher_cost_implied","Implied per-fresher salary cost (Rs 400 cr per 10,000)","CY2026",4.0,"estimated","bt_xpheno","Derived arithmetic"),
]:
    add(sid,name,"India",per,v,"INR lakh per annum",st,src,n)

# ---- AI revenue at firms ----
add("ai_rev_tcs","TCS annualised AI revenue","Global (company)","Q2FY27",3.1,"USD billion","observed","bt_tcs_q2fy27",">10% of revenue")
add("ai_rev_share_infosys","Infosys AI revenue share","Global (company)","Q2FY27",10.5,"percent of revenue","observed","infy_q2fy27","8.2% in Q1FY27; +29% QoQ")
add("guidance_infosys","Infosys FY27 revenue growth guidance (cc)","Global (company)","FY2027","1-2","percent","projected","infy_q2fy27","Cut at Q2FY27; earlier range reported as 1.5-3%")
add("rev_tcs","TCS revenue from operations (quarter)","Global (company)","Q2FY27",73188,"INR crore","observed","bt_tcs_q2fy27","+11.22% YoY")
add("rev_infosys","Infosys revenue from operations (quarter)","Global (company)","Q4FY26",46402,"INR crore","observed","bt_infy_q4fy26","+13.38% YoY while headcount +1.6% YoY")

with open(out,"w",newline="") as f:
    w=csv.writer(f)
    w.writerow("series_id,series_name,geography,period,value,unit,status,source_title,source_org,source_url,source_grade,access_date,notes".split(","))
    w.writerows(rows)
print(len(rows))
