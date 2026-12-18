from rows_bain import r
KT="Venture Pulse Q3'26 (Global Analysis of Venture Funding)"; KO="KPMG Private Enterprise (data: PitchBook)"; KU="https://assets.kpmg.com/content/dam/kpmgsites/xx/pdf/2026/10/venture-pulse-q3-2026.pdf"
data={
"World":"78.5 79.8 105.7 119.4 167.5 181.3 199.5 205.0 179.3 145.5 109.1 94.3 115.4 85.8 84.9 85.1 81.5 92.2 87.6 132.0 130.3 131.0 119.5 129.2 317.0 238.9 170.9",
"United States":"39.2 39.4 49.1 49.5 79.7 87.6 89.9 100.7 79.2 71.3 46.3 39.8 55.7 36.3 36.7 37.3 38.2 48.5 43.7 85.0 89.9 88.9 69.6 71.2 253.5 163.9 98.4",
"Europe":"11.8 11.9 17.4 18.3 28.4 34.7 30.0 31.2 37.1 30.8 20.5 16.9 16.2 16.9 19.6 17.4 16.4 18.2 15.4 16.9 17.5 17.8 20.5 23.2 24.9 26.5 28.4",
"United Kingdom":"3.7 3.7 4.2 7.1 8.4 8.8 10.2 8.6 10.6 9.7 4.9 5.3 4.8 4.7 5.6 4.8 3.8 7.1 4.7 5.4 5.7 4.0 7.8 8.1 9.8 8.5 6.8",
"Israel":"1.2 0.9 1.4 1.5 2.7 2.6 2.4 3.6 3.1 2.3 2.6 1.2 1.2 1.0 1.2 0.9 1.3 1.1 1.1 0.8 1.2 2.3 1.8 1.5 1.7 1.7 2.8",
"Asia":"24.7 26.3 36.6 48.2 54.1 47.7 68.6 63.9 52.8 36.6 36.3 32.6 40.1 28.5 25.2 24.8 23.4 21.6 23.9 26.0 18.2 20.1 23.8 29.4 33.8 44.6 39.8",
"India":"3.0 2.0 4.3 3.4 6.9 4.9 14.4 10.5 10.4 7.8 3.6 3.6 3.5 4.1 2.9 2.2 3.2 6.7 4.3 2.5 2.6 3.7 3.4 4.4 3.5 3.8 2.6",
"China":"13.0 19.5 26.8 38.4 36.5 31.5 40.7 40.2 29.1 18.7 24.4 21.2 28.5 16.1 15.5 17.1 15.0 8.6 12.6 17.4 11.4 10.5 14.9 18.5 23.5 30.2 27.2"}
pages={"World":7,"United States":22,"Europe":51,"United Kingdom":62,"Israel":72,"Asia":77,"India":88,"China":89}
for g,s in data.items():
    vals=[float(x) for x in s.split()]; assert len(vals)==27,g
    sid="KPMG_VC_Q_"+g.upper().replace(" ","_")
    i=0
    for y in range(2020,2027):
        qs=[]
        for q in range(1,5):
            if y==2026 and q==4: break
            v=vals[i]; i+=1; qs.append(v)
            r(sid,f"VC deal value, quarterly (KPMG/PitchBook), {g}",g,f"{y}-Q{q}",v,"USD bn","observed",KT,KO,KU,"A",f"p{pages[g]} chart labels; PitchBook data as of 2026-09-30, pulled 2026-10-14; PitchBook revises history each edition")
        per=str(y) if len(qs)==4 else "2026-Q1-Q3"
        r("KPMG_VC_Y_"+g.upper().replace(" ","_"),f"VC deal value, annual (sum of KPMG/PitchBook quarters), {g}",g,per,round(sum(qs),1),"USD bn","observed",KT,KO,KU,"A","Derived by researcher: sum of the quarterly chart labels in the Q3'26 edition (rounding error up to ~0.2bn)")
for g,v,d in (("World",170.9,8341),("Americas",101.2,3947),("United States",98.4,3626),("Asia",39.8,2698),("Europe",28.4,1497)):
    r("KPMG_VC_DEALS_Q",f"VC deal count, quarterly (KPMG/PitchBook), {g}",g,"2026-Q3",d,"count","observed",KT,KO,KU,"A",f"Deal value USD {v}bn; counts for earlier quarters shown only as unlabeled line")
r("KPMG_VC_YTD","Global VC investment Q1-Q3 2026 (KPMG press release)","World","2026-Q1-Q3",728.3,"USD bn","observed","AI megadeals dominate venture capital... (press release Oct 2026)","KPMG International","https://kpmg.com/xx/en/media/press-releases/2026/10/ai-megadeals-dominate-venture-capital-as-investors-pour-billions-into-fewer-startups.html","A","Press release figure; sum of chart quarters = 726.8 (difference = rounding/data pull)")
r("KPMG_VC_FUNDRAISE","Global VC fundraising YTD (KPMG/PitchBook)","World","2026-Q1-Q3",157.9,"USD bn","observed",KT,KO,KU,"A","1,204 funds; US USD 108.5bn across 699 funds; Europe USD 14.9bn across 111 funds")
r("KPMG_CVC_YTD","Global corporate-participation VC investment YTD (KPMG)","World","2026-Q1-Q3",532.8,"USD bn","observed","AI megadeals dominate venture capital... (press release Oct 2026)","KPMG International","https://kpmg.com/xx/en/media/press-releases/2026/10/ai-megadeals-dominate-venture-capital-as-investors-pour-billions-into-fewer-startups.html","B","Via search summary of press release; deal value of rounds with CVC participation, exceeds prior annual record")
