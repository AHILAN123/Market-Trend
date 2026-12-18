BAIN_T="India Venture Capital Report 2026"; BAIN_O="Bain & Company / IVCA"; BAIN_U="https://www.bain.com/globalassets/noindex/2026/bain_report_india_venture_capital_report_2026.pdf"
N3="Fig.3 p14; VC/growth incl. real estate & infra deals per Fig.2 note; excludes undisclosed-value deals; data PitchBook/Venture Intelligence/AVCJ/VCCEdge"
rows=[]
def r(sid,name,geo,per,val,unit,status,title,org,url,grade,notes): rows.append([sid,name,geo,per,val,unit,status,title,org,url,grade,"2026-12-19",notes])
inv={2014:4.6,2015:6.3,2016:4.8,2017:4.7,2018:6.6,2019:11.1,2020:10.0,2021:38.5,2022:25.7,2023:9.6,2024:13.7,2025:16.2}
deals={2014:684,2015:987,2016:854,2017:589,2018:571,2019:756,2020:809,2021:1545,2022:1611,2023:880,2024:1270,2025:1385}
avg={2014:6.8,2015:6.4,2016:5.6,2017:8.1,2018:11.5,2019:14.7,2020:12.4,2021:24.9,2022:16.0,2023:10.9,2024:10.8,2025:11.7}
for y in inv:
    r("BAIN_IN_VC_USD","India VC/growth investment (Bain-IVCA)","India",y,inv[y],"USD bn","observed",BAIN_T,BAIN_O,BAIN_U,"A",N3+"; values read from chart labels; later Bain editions may revise")
    r("BAIN_IN_VC_DEALS","India VC/growth deal count (Bain-IVCA)","India",y,deals[y],"count","observed",BAIN_T,BAIN_O,BAIN_U,"A",N3)
    r("BAIN_IN_VC_AVGDEAL","India VC/growth average deal size (Bain-IVCA)","India",y,avg[y],"USD mn","observed",BAIN_T,BAIN_O,BAIN_U,"A",N3)
stg={"Seed":((756,2),(803,3)),"Series A":((286,6),(315,8)),"Series B":((110,23),(147,24)),"Series C":((47,30),(51,39)),"Series D+":((71,97),(69,84))}
for s,(a,b) in stg.items():
    k=s.upper().replace(" ","_").replace("+","PLUS")
    for y,(n,av) in ((2024,a),(2025,b)):
        r("BAIN_IN_DEALS_"+k,f"India VC/growth deals, {s} (Bain-IVCA)","India",y,n,"count","observed",BAIN_T,BAIN_O,BAIN_U,"A",f"Fig.6 p17; avg deal ~USD {av}M; Series D+ = D to K; source Bain/PitchBook")
for y,v in {2021:38.5,2022:25.7,2023:9.6,2024:13.7,2025:16.2}.items(): pass
for g,(a,b) in {"World":(349,550),"Asia-Pacific":(75,81),"United States":(209,375),"United Kingdom":(15,15),"China":(37,43),"India":(14,16)}.items():
    for y,v in ((2024,a),(2025,b)):
        r("BAIN_VCGROWTH_GEO","VC/growth investment by geography (Bain, approx.)",g,y,v,"USD bn","observed",BAIN_T,BAIN_O,BAIN_U,"A","Fig.2 p13; '~' approximate values; includes real estate & infra; PitchBook-based; India share of global ~3% (2025), of APAC ~20%")
exv={2018:5.0,2019:4.4,2020:1.4,2021:14.3,2022:3.9,2023:6.6,2024:6.8,2025:7.0}
exn={2018:170,2019:116,2020:73,2021:78,2022:89,2023:83,2024:142,2025:102}
for y in exv:
    r("BAIN_IN_VC_EXITS_USD","India VC/growth exit value (Bain-IVCA)","India",y,exv[y],"USD bn","observed",BAIN_T,BAIN_O,BAIN_U,"A","Fig.24 p42; approx ('~'); excludes undisclosed exits; public market incl. IPO share 2025 67%")
    r("BAIN_IN_VC_EXITS_N","India VC/growth number of exits (Bain-IVCA)","India",y,exn[y],"count","observed",BAIN_T,BAIN_O,BAIN_U,"A","Fig.24 p42")
for y,v in {2021:3.4,2022:8.0,2023:4.0,2024:2.7,2025:5.4}.items():
    r("BAIN_IN_VC_FUNDRAISE","India-focused VC fund-raises (Bain-IVCA)","India",y,v,"USD bn","observed",BAIN_T,BAIN_O,BAIN_U,"A","Fig.22 p38; India-dedicated funds only; closed raises incl. interim closes; 2025 domestic funds ~USD 4bn; maiden funds 45 (2025) vs 15 (2024)")
r("BAIN_IN_SECTOR_FINTECH_X","India fintech VC deal value multiple vs prior year (Bain)","India",2025,2.2,"x (2025/2024)","observed",BAIN_T,BAIN_O,BAIN_U,"A","Fig.7 p20; sector chart values not labelled in USD")
r("BAIN_IN_SECTOR_SAAS_AI_X","India software/SaaS incl. AI/GenAI VC value multiple vs prior year (Bain)","India",2025,1.5,"x (2025/2024)","observed",BAIN_T,BAIN_O,BAIN_U,"A","Fig.7 p20; AI/GenAI 1.5x and traditional SaaS 1.5x")
