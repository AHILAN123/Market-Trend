from rows_bain import r
T="Private Equity and Venture Capital Trendbook 2026"; O="EY / IVCA (data: VCCEdge; unicorns: Venture Intelligence)"; U="https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/insights/private-equity/documents/ey-private-equity-and-venture-capital-trendbook-2026.pdf"
q={"2023-Q1":(2257,137),"2023-Q2":(1496,112),"2023-Q3":(1921,108),"2023-Q4":(2854,119),"2024-Q1":(1643,151),"2024-Q2":(3206,172),"2024-Q3":(2340,159),"2024-Q4":(2832,163),"2025-Q1":(2805,171),"2025-Q2":(4089,201),"2025-Q3":(3116,204),"2025-Q4":(3512,191)}
for p,(v,d) in q.items():
    r("EY_IN_STARTUP_USD_Q","India PE/VC 'start-up' investments, quarterly (EY-IVCA)","India",p,v,"USD mn","observed",T,O,U,"A","Exhibit 23 p29; EY 'start-up' = companies <10 years old (all PE/VC investors); VCCEdge data")
    r("EY_IN_STARTUP_DEALS_Q","India PE/VC 'start-up' deals, quarterly (EY-IVCA)","India",p,d,"count","observed",T,O,U,"A","Exhibit 23 p29")
for y,v,d in ((2021,29100,861),(2022,None,817),(2023,8527,476),(2024,10021,645),(2025,13521,767)):
    if v: r("EY_IN_STARTUP_USD","India PE/VC 'start-up' investments, annual (EY-IVCA)","India",y,v,"USD mn","observed",T,O,U,"A","Exhibit 23/text p28; 2021 = record (USD 29.1bn per text); 2023 -55% y/y")
    r("EY_IN_STARTUP_DEALS","India PE/VC 'start-up' deals, annual (EY-IVCA)","India",y,d,"count","observed",T,O,U,"A","p28 text/Exhibit 23")
for y,v,d in ((2021,77543,1274),(2022,55273,1277),(2023,53437,880),(2024,56148,1353),(2025,60699,1475)):
    r("EY_IN_PEVC_USD","India total PE/VC investments incl. RE & infra (EY-IVCA)","India",y,v,"USD mn","observed",T,O,U,"A","Exhibit 3 p14; includes real estate, infrastructure, credit, PIPE, buyouts - NOT a startup measure")
    r("EY_IN_PEVC_DEALS","India total PE/VC deals (EY-IVCA)","India",y,d,"count","observed",T,O,U,"A","Exhibit 3 p14")
uni={2011:1,2012:1,2013:1,2014:1,2015:4,2016:2,2017:0,2018:8,2019:9,2020:10,2021:44,2022:22,2023:2,2024:5,2025:6}
for y,v in uni.items():
    r("VI_IN_NEW_UNICORNS","India new unicorns per year (Venture Intelligence via EY-IVCA)","India",y,v,"count","observed",T,O,U,"A","Exhibit 29 p31; EY analysis of Venture Intelligence data; 2017 shown as '-' (zero)")
for s,v,d in (("Financial services",3433,121),("E-commerce",2615,79),("Technology",1660,141),("Infrastructure",1311,None),("Retail and consumer products",764,72),("Real estate",644,None)):
    r("EY_IN_STARTUP_SECTOR_USD",f"India start-up investment by sector: {s} (EY-IVCA)","India",2025,v,"USD mn","observed",T,O,U,"A","Exhibit 26/27 p30; deals="+(str(d) if d else "n/a")+"; fintech alone USD 2.2bn; e-commerce 2024 = 3,154")
for s,v in (("Financial services",1850),("E-commerce",3154),("Technology",1186),("Infrastructure",203)):
    r("EY_IN_STARTUP_SECTOR_USD",f"India start-up investment by sector: {s} (EY-IVCA)","India",2024,v,"USD mn","observed",T,O,U,"A","Exhibit 26 p30 (2024 comparison bars)")
r("EY_IN_STARTUP_USD_M","India PE/VC 'start-up' investments, monthly (EY-IVCA)","India","2026-01",1279,"USD mn","observed",T,O,U,"A","Exhibit A; 83 deals; Dec 2025 = 806 (58 deals)")
r("EY_IN_PEVC_EXITS_USD","India PE/VC exits (EY-IVCA)","India",2021,39.6,"USD bn","observed",T,O,U,"A","Record; 279 transactions")
