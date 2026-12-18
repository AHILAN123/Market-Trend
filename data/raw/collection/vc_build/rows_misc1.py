from rows_bain import r
TX_U="https://cxotoday.com/others/tracxn-9m-2026-report-india-tech-funding-rises-7-to-10-3b-despite-38-drop-in-deal-volume/"; TX_T="Tracxn 9M 2026 Report: India Tech Funding Rises 7% to $10.3B (press coverage)"; TX_O="Tracxn via CXOToday"
n="Tracxn 'India Tech' scope; period 1 Jan-21 Sep 2026; press coverage of Tracxn report"
for sid,name,per,v,u,nt in [
 ("TRACXN_IN_TECH_USD","India tech startup funding (Tracxn)","2026-01-01 to 2026-09-21",10.3,"USD bn",n+"; 9M 2025 = USD 9.7bn; 9M 2024 = USD 10bn"),
 ("TRACXN_IN_TECH_USD","India tech startup funding (Tracxn)","2025-01-01 to 2025-09 (9M)",9.7,"USD bn","Comparison figure quoted in Tracxn 9M 2026 report"),
 ("TRACXN_IN_TECH_ROUNDS","India tech funding rounds (Tracxn)","2026-01-01 to 2026-09-21",1134,"count",n+"; 9M 2025 = 1,838 (-38%)"),
 ("TRACXN_IN_TECH_ROUNDS","India tech funding rounds (Tracxn)","2025-01-01 to 2025-09 (9M)",1838,"count","Comparison figure"),
 ("TRACXN_IN_SEED_USD","India tech seed-stage funding (Tracxn)","2026-01-01 to 2026-09-21",0.698,"USD bn",n+"; -37% y/y"),
 ("TRACXN_IN_EARLY_USD","India tech early-stage funding (Tracxn)","2026-01-01 to 2026-09-21",4.2,"USD bn",n+"; +27% y/y"),
 ("TRACXN_IN_LATE_USD","India tech late-stage funding (Tracxn)","2026-01-01 to 2026-09-21",5.4,"USD bn",n+"; roughly flat y/y"),
 ("TRACXN_IN_NEW_UNICORNS","India new unicorns (Tracxn)","2026-01-01 to 2026-09-21",6,"count",n+"; 9M 2025 = 4"),
 ("TRACXN_IN_TECH_IPOS","India tech IPOs (Tracxn)","2026-01-01 to 2026-09-21",29,"count",n+"; same as 9M 2025 and 9M 2024"),
 ("TRACXN_IN_ACQ","India tech acquisitions (Tracxn)","2026-01-01 to 2026-09-21",91,"count",n+"; 9M 2025 = 131"),
 ("TRACXN_IN_FINTECH_USD","India fintech funding (Tracxn)","2026-01-01 to 2026-09-21",2.2,"USD bn",n+"; +13% y/y"),
 ("TRACXN_IN_ENTAPPS_USD","India enterprise applications funding (Tracxn)","2026-01-01 to 2026-09-21",3.5,"USD bn",n+"; +49% y/y"),
 ("TRACXN_IN_AIINFRA_USD","India AI infrastructure funding (Tracxn)","2026-01-01 to 2026-09-21",1.2,"USD bn",n),
 ("TRACXN_IN_FIRSTTIME_COS","India first-time funded tech companies (Tracxn)","2026-01-01 to 2026-09-21",338,"count",n+"; -30% y/y"),
]: r(sid,name,"India",per,v,u,"observed",TX_T,TX_O,TX_U,"B",nt)
T25="India Tech Annual Funding Report 2025 (press coverage)"; U25="https://techcrunch.com/2025/12/27/india-startup-funding-hits-11b-in-2025-as-investors-grow-more-selective"
for sid,name,v,u,nt in [("TRACXN_IN_TECH_USD","India tech startup funding (Tracxn)",10.5,"USD bn","Data 1 Jan-15 Dec 2025; -17% vs 2024, -4% vs 2023; India ranked 3rd globally"),
 ("TRACXN_IN_EARLY_USD","India tech early-stage funding (Tracxn)",3.9,"USD bn","2025 to 15 Dec; +7% y/y"),
 ("TRACXN_IN_NEW_UNICORNS","India new unicorns (Tracxn)",5,"count","Netradyne, Drools, Porter, Fireflies AI, Jumbotail; cumulative 123 unicorns"),
 ("TRACXN_IN_TECH_IPOS","India tech IPOs (Tracxn)",42,"count","2024 = 36; 2023 = 26"),
 ("TRACXN_IN_ACQ","India tech acquisitions (Tracxn)",136,"count","2024 = 127; 2023 = 153"),
 ("TRACXN_IN_100M_ROUNDS","India tech USD100M+ rounds (Tracxn)",14,"count","2024 = 19")]:
    r(sid,name,"India",2025,v,u,"observed",T25,"Tracxn via TechCrunch/CXOToday",U25,"B",nt)
for y,v in ((2024,36),(2023,26)): r("TRACXN_IN_TECH_IPOS","India tech IPOs (Tracxn)","India",y,v,"count","observed",T25,"Tracxn via TechCrunch",U25,"B","Comparison figures in Tracxn 2025 annual report")
for y,v in ((2024,127),(2023,153)): r("TRACXN_IN_ACQ","India tech acquisitions (Tracxn)","India",y,v,"count","observed",T25,"Tracxn via TechCrunch",U25,"B","Comparison figures")
r("TRACXN_IN_UNICORNS_CUM","India cumulative unicorns (Tracxn)","India","2025-12",123,"count","observed",T25,"Tracxn via TechCrunch",U25,"B","Combined valuation >USD 365bn")
FY="https://www.analyticsinsight.net/news/indian-startup-funding-falls-18-to-117b-in-fy26-tracxn-report"
for sid,name,per,v,nt in [("TRACXN_IN_TECH_USD_FY","India tech startup funding, fiscal year (Tracxn)","FY26 (Apr 2025-Mar 2026)",11.7,"-18% vs FY25; CONFLICT: one snippet cites USD 10.9bn"),
 ("TRACXN_IN_TECH_USD_FY","India tech startup funding, fiscal year (Tracxn)","FY25 (Apr 2024-Mar 2025)",14.3,"Comparison figure"),
 ("TRACXN_IN_SEED_USD_FY","India tech seed funding, fiscal year (Tracxn)","FY26 (Apr 2025-Mar 2026)",1.3,"-15%"),
 ("TRACXN_IN_EARLY_USD_FY","India tech early-stage funding, fiscal year (Tracxn)","FY26 (Apr 2025-Mar 2026)",4.8,""),
 ("TRACXN_IN_LATE_USD_FY","India tech late-stage funding, fiscal year (Tracxn)","FY26 (Apr 2025-Mar 2026)",5.6,"FY25 = USD 9.2bn"),
 ("TRACXN_IN_LATE_USD_FY","India tech late-stage funding, fiscal year (Tracxn)","FY25 (Apr 2024-Mar 2025)",9.2,"Comparison figure")]:
    r(sid,name,"India",per,v,"USD bn","observed","Indian Startup Funding Falls 18% to $11.7B in FY26: Tracxn Report","Tracxn via Analytics Insight",FY,"C",nt+"; secondary press summary, Tracxn report not directly fetched")
# Inc42 2026 interim
I42="https://inc42.com/buzz/indian-startup-funding-slips-9-to-5-2-bn-in-h1-2026/"
r("INC42_IN_FUNDING","Indian startup funding (Inc42)","India","2026-H1",5.2,"USD bn","observed","Indian Startup Funding Slips 9% To $5.2 Bn In H1 2026","Inc42",I42,"C","501 deals; H1 2025 = USD 5.7bn; late-stage USD 2.2bn (-27%); 5 new unicorns")
r("INC42_IN_DEALS","Indian startup funding deals (Inc42)","India","2026-H1",501,"count","observed","Indian Startup Funding Slips 9% To $5.2 Bn In H1 2026","Inc42",I42,"C","+7% y/y")
r("INC42_IN_FUNDING","Indian startup funding (Inc42)","India","2026-Q1",2.3,"USD bn","observed","Inc42 Q1 2026 funding report (via search summary)","Inc42","https://inc42.com/features/indian-startup-funding-slips-9-to-5-2-bn-in-h1-2026/","C","271 deals; -26% y/y")
r("INC42_IN_FUNDING","Indian startup funding (Inc42)","India","2026-Q3",2.2,"USD bn","observed","Startup Funding Crawls Up 5% YoY To $2.2 Bn In Q3","Inc42","https://inc42.com/buzz/startup-funding-crawls-up-5-yoy-to-2-2-bn-in-q3-2026-as-investors-get-picky/","C","Q3 2025 = USD 2.1bn; Bengaluru 64%")
r("INC42_IN_NEW_FUNDS","New India-focused VC funds launched (Inc42)","India",2026,10.2,"USD bn","observed","60 Funds, $10.2 Bn: Deeptech, AI Emerge As Clear Favourites in 2026","Inc42","https://inc42.com/buzz/60-funds-10-2-bn-deeptech-ai-emerge-as-clear-favourites-in-2026/","C","60 funds/vehicles (announced corpus, not final close); 2025 = >USD 12.1bn; year-to-date at publication")
for k,v in (("LOW",11.5),("HIGH",13.8)): r("INC42_IN_FUNDING_FCST_"+k,f"Indian startup funding forecast 2026, {k.lower()} end (Inc42)","India",2026,v,"USD bn","projected","Indian Startups In 2026: Trends & Predictions","Inc42","https://inc42.com/?p=543603","C","Range forecast 11.5-13.8bn made end-2025; H1 2026 actual 5.2bn suggests low end at risk")
# IPOs Moneycontrol
MC="https://lapaasvoice.com/new-age-ipo-fundraising-falls-42-to-%e2%82%b923000-crore-in-2026-as-listing-count-remains-steady/"
r("MC_IN_NEWAGE_IPOS","India new-age tech IPO count (Moneycontrol analysis)","India",2026,14,"count","observed","New-age IPO fundraising falls 42% to Rs 23,000 crore in 2026","Lapaas Voice citing Moneycontrol",MC,"C","As of 30 Nov/10 Dec 2026; incl. Zetwerk, Fractal, Shadowfax, Amagi, Shiprocket, RentoMojo, Moneyview, Kissht, Turtlemint etc.; YourStory counts 17 startup IPOs in 2026")
r("MC_IN_NEWAGE_IPOS","India new-age tech IPO count (Moneycontrol analysis)","India",2025,15,"count","observed","New-age IPO fundraising falls 42% to Rs 23,000 crore in 2026","Lapaas Voice citing Moneycontrol",MC,"C","Inc42 counts 18 for 2025")
r("MC_IN_NEWAGE_IPO_PROCEEDS","India new-age tech IPO proceeds (Moneycontrol analysis)","India",2026,23000,"INR crore","observed","New-age IPO fundraising falls 42% to Rs 23,000 crore in 2026","Lapaas Voice citing Moneycontrol",MC,"C","Fresh ~11,100; OFS ~11,900")
r("MC_IN_NEWAGE_IPO_PROCEEDS","India new-age tech IPO proceeds (Moneycontrol analysis)","India",2025,40000,"INR crore","observed","New-age IPO fundraising falls 42% to Rs 23,000 crore in 2026","Lapaas Voice citing Moneycontrol",MC,"C","'nearly/more than' 40,000; fresh >18,000, OFS >20,000")
r("INC42_IN_NEWAGE_IPOS","India new-age tech IPO count (Inc42)","India",2025,18,"count","observed","Market Scorecard: 18 Startups Raised INR 41K Cr Via IPOs In 2025","Inc42","https://inc42.com/?p=542062","C","")
r("INC42_IN_NEWAGE_IPO_PROCEEDS","India new-age tech IPO proceeds (Inc42)","India",2025,41283.2,"INR crore","observed","Market Scorecard: 18 Startups Raised INR 41K Cr Via IPOs In 2025","Inc42","https://inc42.com/?p=542062","C","OFS 21,474.3; fresh 19,809.6")
