from rows_bain import r
CT="CB Insights State of Venture Q1'26 Report"; CO="CB Insights"; CU="https://www.cbinsights.com/reports/CB-Insights_Venture-Report-Q1-2026.pdf"
for y,v,d in ((2022,518.0,53930),(2023,322.3,42019),(2024,342.8,37643),(2025,470.2,33532)):
    r("CBI_GLOBAL_VC_USD","Global venture equity funding (CB Insights)","World",y,v,"USD bn","observed",CT,CO,CU,"A","p15 annual chart, Q1'26 vintage; CB Insights 2025 recap vintage gave different values (e.g. 2023 289.7, 2024 319.6, 2025 469.3) - revisions")
    r("CBI_GLOBAL_VC_DEALS","Global venture equity deals (CB Insights)","World",y,d,"count","observed",CT,CO,CU,"A","p15 annual chart, Q1'26 vintage")
r("CBI_GLOBAL_VC_USD","Global venture equity funding (CB Insights)","World","2026-Q1",285.5,"USD bn","observed",CT,CO,CU,"A","6,599 deals")
iq=[9.4,7.1,2.9,3.1,3.7,2.7,2.1,3.0,2.0,4.1,4.4,2.5,3.1,3.2,3.4,3.3,3.3]; idl=[913,599,549,451,596,418,350,395,606,451,412,361,467,377,459,377,388]
i=0
for y in range(2022,2027):
    for q in range(1,5):
        if i>=len(iq): break
        r("CBI_IN_VC_USD_Q","India venture equity funding, quarterly (CB Insights)","India",f"{y}-Q{q}",iq[i],"USD bn","observed",CT,CO,CU,"A","p179 chart labels")
        r("CBI_IN_VC_DEALS_Q","India venture equity deals, quarterly (CB Insights)","India",f"{y}-Q{q}",idl[i],"count","observed",CT,CO,CU,"A","p179 chart labels")
        i+=1
for y,qs in ((2022,iq[0:4]),(2023,iq[4:8]),(2024,iq[8:12]),(2025,iq[12:16])):
    r("CBI_IN_VC_USD_Y","India venture equity funding, annual (sum of CB Insights quarters)","India",y,round(sum(qs),1),"USD bn","observed",CT,CO,CU,"A","Derived by researcher: sum of quarterly labels")
for y,e,m,l in ((2022,79,7,9),(2023,80,7,7),(2024,77,9,7),(2025,71,11,10)):
    r("CBI_IN_EARLY_SHARE","India share of deals at early stage (CB Insights)","India",y,e,"percent of deals","observed",CT,CO,CU,"A",f"p180; mid-stage {m}%, late-stage {l}% (approx. reading of stacked labels); 2026 YTD early 74%, mid 11%, late 9%")
# Crunchbase historical
r("CB_GLOBAL_VC","Global venture funding (Crunchbase)","World",2019,294.8,"USD bn","projected","The Q4/EOY 2019 Global VC Report","Crunchbase News","https://news.crunchbase.com/data/the-q4-eoy-2019-global-vc-report-a-strong-end-to-a-good-but-not-fantastic-year/","B","Crunchbase projection incl. reporting-lag uplift; ~32,800 deals; seed/angel 15.7bn (20,434 deals), early 48.95bn (9,892), late+growth 165.78bn (2,450); >USD1.5tn invested 2010-2019")
r("CB_GLOBAL_DEALS","Global venture deals (Crunchbase)","World",2019,32800,"count","projected","The Q4/EOY 2019 Global VC Report","Crunchbase News","https://news.crunchbase.com/data/the-q4-eoy-2019-global-vc-report-a-strong-end-to-a-good-but-not-fantastic-year/","B","Projected incl. lag")
r("CB_GLOBAL_LATE","Global late-stage + tech growth venture funding (Crunchbase)","World",2018,204.28,"USD bn","projected","The Q4/EOY 2019 Global VC Report","Crunchbase News","https://news.crunchbase.com/data/the-q4-eoy-2019-global-vc-report-a-strong-end-to-a-good-but-not-fantastic-year/","B","2018 all-time high at the time; early-stage 2018 = 46.07bn (10,367 rounds)")
r("CB_GLOBAL_VC","Global venture funding (Crunchbase)","World",2021,643,"USD bn","observed","Global venture investments reached $643bln in 2021: Crunchbase","Zawya (Reuters) citing Crunchbase","https://www.zawya.com/en/wealth/global-venture-investments-reached-643bln-in-2021-crunchbase-ud442yyz","B","Jan-2022 vintage; later Crunchbase recaps revised 2021 upward (~681bn cited informally, not verified here)")
r("CB_GLOBAL_VC","Global venture funding (Crunchbase)","World",2020,335,"USD bn","observed","Global venture investments reached $643bln in 2021: Crunchbase","Zawya (Reuters) citing Crunchbase","https://www.zawya.com/en/wealth/global-venture-investments-reached-643bln-in-2021-crunchbase-ud442yyz","B","Jan-2022 vintage")
r("CB_GLOBAL_VC_M","Global venture funding, monthly (Crunchbase)","World","2026-11",50,"USD bn","observed","11 companies raised more than half of November's $50B in startup funding","Crunchbase News via AlphaMaven","https://alpha-maven.com/story/venture-capital/11-companies-raised-more-than-half-of-novembers-50b-in-startup-funding-crunchbase-news","C","+18% y/y; AI USD 37bn (75%); US 31bn, Europe 10.7bn, Asia 6bn; Oct 2026 monthly not found")
r("CBI_GLOBAL_AI_SHARE","AI share of global venture funding (CB Insights)","World",2025,48,"percent","observed","State of Venture 2025 recap (via search coverage)","CB Insights","https://cbinsights.com/research/report/venture-trends-2025/","B","AI raised USD 226bn; 2024 AI share 37%")
r("CBI_GLOBAL_AI_SHARE","AI share of global venture funding (CB Insights)","World",2024,37,"percent","observed","State of Venture 2024","CB Insights","https://www.cbinsights.com/research/report/venture-trends-2024","B","17% of deals")
r("CB_GLOBAL_AI_SHARE_Q","AI share of global venture funding, quarterly (Crunchbase)","World","2026-Q3",64,"percent","observed","Q3 2026 global startup funding","Crunchbase News","https://news.crunchbase.com/venture/q3-2026-global-startup-funding-ai-billion-dollar-rounds-exits-data/","B","AI USD 102bn of 159bn")
# Inc42 history and 2025 detail
I1="https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/"
for sid,name,per,v,u,nt,url in [
 ("INC42_IN_FUNDING","Indian startup funding (Inc42)",2014,5.2,"USD bn","300+ deals; Inc42 2014 review","https://inc42.com/features/2014-startup-funding-report/"),
 ("INC42_IN_FUNDING","Indian startup funding (Inc42)",2017,13.5,"USD bn","885 deals; includes very large Flipkart/Paytm rounds - contrast Bain 2017 = 4.7bn","https://inc42.com/datalab/indian-tech-startup-funding-2017"),
 ("INC42_IN_DEALS","Indian startup funding deals (Inc42)",2017,885,"count","","https://inc42.com/datalab/indian-tech-startup-funding-2017"),
 ("INC42_IN_FUNDING","Indian startup funding (Inc42)",2018,11,"USD bn","743 deals; 637+ startups funded","https://inc42.com/datalab/2018-a-landmark-year-for-tech-startups-with-11-bn-in-funding-743-deals-and-11-indian-unicorns"),
 ("INC42_IN_DEALS","Indian startup funding deals (Inc42)",2018,743,"count","","https://inc42.com/datalab/2018-a-landmark-year-for-tech-startups-with-11-bn-in-funding-743-deals-and-11-indian-unicorns"),
 ("INC42_IN_FUNDING","Indian startup funding (Inc42)",2020,11.5,"USD bn","~900+ deals; 11 unicorns; earlier Inc42 projection 12.6bn/778 deals","https://inc42.com/datalab/what-slowdown-startup-funding-in-india-touches-11-bn-in-2020/"),
 ("INC42_IN_FUNDING_CUM","Indian startup funding cumulative 2014-2020 (Inc42)","2014-2020",69.9,"USD bn","5,985 deals; Inc42 later: >USD146bn raised by 9,995 startups 2014-2023","https://inc42.com/datalab/indian-startups-to-record-historical-peak-with-13-7-bn-funding-in-2021"),
 ("INC42_IN_SEED_USD","Indian startup seed-stage funding (Inc42)",2025,0.793,"USD bn","433 deals; -12% y/y",I1),
 ("INC42_IN_GROWTH_USD","Indian startup growth-stage funding (Inc42)",2025,4,"USD bn","269 deals; 2024 = 3.5bn/287 deals",I1),
 ("INC42_IN_LATE_USD","Indian startup late-stage funding (Inc42)",2025,6,"USD bn","122 deals; 2024 = 7bn/150 deals; USD100M+ deals 18 (vs 109 in 2021)",I1),
 ("INC42_IN_GROWTH_USD","Indian startup growth-stage funding (Inc42)",2024,3.5,"USD bn","287 deals",I1),
 ("INC42_IN_LATE_USD","Indian startup late-stage funding (Inc42)",2024,7,"USD bn","150 deals",I1),
 ("INC42_IN_FINTECH_USD","Indian fintech startup funding (Inc42)",2025,2.5,"USD bn",">2.5bn, 120 deals (-42% deals)",I1),
 ("INC42_IN_ENTTECH_USD","Indian enterprise tech/SaaS funding (Inc42)",2025,1.8,"USD bn","82 deals",I1),
 ("INC42_IN_ECOM_USD","Indian e-commerce startup funding (Inc42)",2025,1.7,"USD bn","206 deals",I1),
 ("INC42_IN_HEALTHTECH_USD","Indian healthtech funding (Inc42)",2025,0.7,"USD bn","",I1),
 ("INC42_IN_DEEPTECH_USD","Indian deeptech funding (Inc42)",2025,0.5,"USD bn","approx; 87 deals; AI separately ~0.5bn",I1),
 ("INC42_IN_NEW_UNICORNS","India new unicorns (Inc42)",2025,6,"count","Jumbotail, Fireflies AI, Drools, Porter, Netradyne, Dhan; 126 unicorns at end-2025 (Tracxn: 5 new, 123 total)",I1),
 ("INC42_IN_DEALS","Indian startup funding deals (Inc42)",2025,936,"count","'936+'",I1),
 ("INC42_IN_FUNDING","Indian startup funding (Inc42)",2025,11,"USD bn","~11bn; -8% y/y",I1),
 ("INC42_IN_LAYOFFS_CUM","Indian startup layoffs since 2022, cumulative (Inc42 tracker)","2022-01 to tracker date",37264,"employees","130+ startups; edtech highest; 5,000+ unreported per experts","https://inc42.com/features/indian-startup-layoffs-tracker/"),
]:
    r(sid,name,"India",per,v,u,"observed",name.split(" (")[0]+" - Inc42 report","Inc42",url,"C",nt)
# Government: FFS and DPIIT
for sid,name,per,v,u,st,title,org,url,g,nt in [
 ("FFS_CORPUS","Fund of Funds for Startups (FFS 1.0) corpus","2016-",10000,"INR crore","observed","SIDBI Fund of Funds for Startups (blog)","SIDBI","https://www.sidbi.in/blog/sidbi-fund-of-funds-for-startups","A","Launched 2016; managed by SIDBI"),
 ("FFS_COMMIT_GROSS","FFS gross commitments to AIFs","FY2024-25 (SIDBI AR)",11808,"INR crore","observed","SIDBI Fund of Funds for Startups (blog citing Annual Report 2024-25)","SIDBI","https://www.sidbi.in/blog/sidbi-fund-of-funds-for-startups","A","153 AIFs; gross commitment exceeds corpus (likely incl. recycled/de-committed amounts - unexplained)"),
 ("FFS_AIFS_COMMITTED","AIFs with FFS commitments (full corpus committed)","2026-02",145,"count","observed","PIB release (Cabinet approval of FoF 2.0), via search summary","DPIIT / PIB","https://pib.gov.in/PressReleasePage.aspx?PRID=2227994","B","Entire INR10,000cr corpus committed to 145 AIFs; page returned 403, figure via search snippet"),
 ("FFS_AIF_INV_STARTUPS","Investment by FFS-supported AIFs into startups (cumulative)","2025-10-31",24919.5,"INR crore","observed","Parliamentary reply (PIB-hosted, Dec 2025)","DPIIT","https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/dec/doc2025122714901.pdf","B","1,334 startups; via search summary"),
 ("FFS_AIF_INV_STARTUPS","Investment by FFS-supported AIFs into startups (cumulative)","2025-12-31",25548,"INR crore","observed","Rajya Sabha reply (MoS Jitin Prasada) via Inc42","DPIIT via Inc42","https://inc42.com/buzz/centre-approves-startup-india-fof-2-0-with-an-outlay-of-%e2%82%b910000-cr/","B","1,371 startups in 29 states/UTs"),
 ("FFS_AIF_INV_STARTUPS","Investment by FFS-supported AIFs into startups (cumulative)","2026-03-31",26900,"INR crore","observed","How much has the Fund of Funds for Startups invested? (citing PIB Apr 2026)","productgrowth.in","https://productgrowth.in/numbers/fund-of-funds-for-startups-india/","C",">26,900cr into >1,420 startups; >7,000cr disbursed (drawn down) to >135 AIFs"),
 ("FFS_DISBURSED","FFS amount disbursed (drawn) to AIFs, cumulative","2026-03-31",7000,"INR crore","observed","How much has the Fund of Funds for Startups invested? (citing PIB Apr 2026)","productgrowth.in","https://productgrowth.in/numbers/fund-of-funds-for-startups-india/","C","'more than'; earlier: ~3,400cr disbursed by Dec 2022 (ThePrint)"),
 ("FFS_DISBURSED_WINDOW","FFS disbursed in window 2023-01-01 to 2025-10-31","2023-01 to 2025-10",3107.55,"INR crore","observed","Startup India AIF scheme disburses Rs 3,107 crore in last three years","YourStory (citing govt reply)","https://yourstory.com/2025/12/startup-india-aif-scheme-disburses-rs-3107-crore-70-pc-of-what-was-committed","B","Against 4,452.75cr committed in that window (70%)"),
 ("FFS2_CORPUS","Startup India Fund of Funds 2.0 corpus","2026-04-13",10000,"INR crore","observed","Govt notifies Startup India Fund of Funds 2.0 with Rs 10,000 crore corpus","All India Radio News (newsonair.gov.in)","https://newsonair.gov.in/govt-notifies-startup-india-fund-of-funds-2-0-with-ten-thousand-crore-rupees-corpus/","A","Announced Budget Feb 2025; Cabinet approved Feb 2026; effective 13 Apr 2026; operational guidelines to SIDBI 25 Apr 2026; commitments spread over 16th-17th Finance Commission cycles; no commitment totals published by Dec 2026 (Capria Ventures INR120cr sanction is one example)"),
 ("DPIIT_RECOG_CUM","DPIIT-recognised startups, cumulative","2026-03-31",223000,"count","observed","PIB release 17 Apr 2026 (Startup India FY2025-26)","DPIIT / PIB","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","A","~2.23 lakh; via search summary of PIB"),
 ("DPIIT_RECOG_FY","DPIIT startups recognised in fiscal year","FY2025-26",55200,"count","observed","PIB release 17 Apr 2026","DPIIT / PIB","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","A","'55,200+'; +51.6% y/y; FY2024-25 = 36,400+"),
 ("DPIIT_RECOG_FY","DPIIT startups recognised in fiscal year","FY2024-25",36400,"count","observed","PIB release 17 Apr 2026","DPIIT / PIB","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","A","'36,400+'"),
 ("DPIIT_JOBS_FY","Direct jobs reported by newly recognised startups in fiscal year","FY2025-26",499400,"jobs","observed","PIB release 17 Apr 2026","DPIIT / PIB","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","A","Self-reported at recognition, not net employment; FY2024-25 = 3,66,870+"),
 ("DPIIT_JOBS_FY","Direct jobs reported by newly recognised startups in fiscal year","FY2024-25",366870,"jobs","observed","PIB release 17 Apr 2026","DPIIT / PIB","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","A","Self-reported"),
 ("DPIIT_JOBS_CUM","Direct jobs reported by DPIIT-recognised startups, cumulative","2026-03-31",2336000,"jobs","observed","PIB release 17 Apr 2026","DPIIT / PIB","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","A","'23.36 lakh+' self-reported, gross, since 2016"),
 ("DPIIT_RECOG_CUM","DPIIT-recognised startups, cumulative","2026-10",250046,"count","observed","DPIIT reports 2.5 lakh startups generating 25.42 lakh jobs","KNN India","https://knnindia.co.in/news/newsdetails/sectors/start-up/dpiit-reports-25-lakh-startups-generating-2542-lakh-jobs-47957-compliance-cuts","C","25.42 lakh jobs; underlying PIB release not located"),
 ("XPHENO_STARTUP_WORKFORCE","Workforce of funded Indian startups (Xpheno)","FY2024-25 (end)",590000,"employees","observed","Startups are cautiously hiring again; 80,000 new tech jobs expected in FY26","Xpheno via press (TelecomLive/Business Standard)","https://telecomlive.in/web/?p=944816","C","Covers funded startups; Xpheno primary report not accessed"),
 ("XPHENO_STARTUP_NETADD","Net headcount additions at funded Indian startups (Xpheno)","FY2024-25",60000,"employees","observed","Startups are cautiously hiring again; 80,000 new tech jobs expected in FY26","Xpheno via press","https://telecomlive.in/web/?p=944816","C","Gross hiring ~1.6 lakh incl. ~1 lakh attrition backfills; press says FY24 net additions 'collapsed to pandemic-era lows'; a '1.8 lakh FY23 / 1.2 lakh FY24' comparison is reported but its definition (gross vs net) is unclear"),
 ("XPHENO_STARTUP_NETADD","Net headcount additions at funded Indian startups (Xpheno)","FY2025-26",80000,"employees","projected","Startups are cautiously hiring again; 80,000 new tech jobs expected in FY26","Xpheno via press","https://telecomlive.in/web/?p=944816","C","Projection made mid-2025; workforce to ~6.7 lakh"),
]:
    r(sid,name,"India",per,v,u,st,title,org,url,g,nt)
for y,v,d in ((2021,42,1584),(2022,25,1517),(2023,10,None),(2024,12,993)):
    r("INC42_IN_FUNDING","Indian startup funding (Inc42)","India",y,v,"USD bn","observed","Indian Startup Funding Declines 8% YoY To $11 Bn In 2025","Inc42",I1,"C","Comparison figures in Inc42 2025 annual report (rounded)")
    if d: r("INC42_IN_DEALS","Indian startup funding deals (Inc42)","India",y,d,"count","observed","Indian Startup Funding Declines 8% YoY To $11 Bn In 2025","Inc42",I1,"C","")
CBU23="https://news.crunchbase.com/venture/global-funding-data-analysis-ai-eoy-2023/"; CBU25="https://news.crunchbase.com/venture/funding-data-third-largest-year-2025/"
for y,v,u in ((2022,462,CBU23),(2023,285,CBU23),(2024,328,CBU25),(2025,425,CBU25)):
    r("CB_GLOBAL_VC","Global venture funding (Crunchbase)","World",y,v,"USD bn","observed","Crunchbase annual recap","Crunchbase News",u,"B","Each recap revises earlier years upward (e.g. 2022 first reported 445bn, later 462bn)")
r("CB_GLOBAL_VC","Global venture funding (Crunchbase)","World","2026-Q1-Q3",679,"USD bn","observed","Q3 2026 global startup funding","Crunchbase News","https://news.crunchbase.com/venture/q3-2026-global-startup-funding-ai-billion-dollar-rounds-exits-data/","B","Highest first-three-quarters on record; Q3 = 159bn; Nov 2026 = ~50bn; full-year 2026 not yet published at access date")
r("CB_GLOBAL_VC","Global venture funding (Crunchbase)","World",2012,59,"USD bn","observed","Crunchbase retrospective (via search summary)","Crunchbase News","https://news.crunchbase.com/?p=82913","C","'less than USD 59bn' - upper bound")
