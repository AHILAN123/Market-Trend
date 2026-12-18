from rows_bain import r
T="NVCA 2026 Yearbook"; O="NVCA / PitchBook"; U="https://nvca.org/wp-content/uploads/2026/04/NVCA-2026-Yearbook-4.9.26.pdf"
val={2015:87.6,2016:83.8,2017:93.5,2018:149.5,2019:156.1,2020:175.6,2021:358.2,2022:236.2,2023:168.8,2024:213.2,2025:339.4}
cnt={2015:12124,2016:11314,2017:12087,2018:12902,2019:13954,2020:14145,2021:19634,2022:18290,2023:15379,2024:15250}
for y,v in val.items():
    r("NVCA_US_VC_USD","US VC deal value (PitchBook-NVCA)","United States",y,v,"USD bn","observed",T,O,U,"A","p18 'US Deal Activity by Year' chart labels, data as of 2025-12-31"+("; CONFLICT: yearbook text and stage pie give USD 320bn for 2025 (pie 22.3+70.1+100.6+126.9=319.9); chart label 339.4 likely a later/different pull" if y==2025 else ""))
for y,v in cnt.items():
    r("NVCA_US_VC_DEALS","US VC deal count (PitchBook-NVCA)","United States",y,v,"count","observed",T,O,U,"A","p18 chart labels; recent years include PitchBook estimated counts")
r("NVCA_US_VC_DEALS","US VC deal count (PitchBook-NVCA)","United States",2025,15352,"count","observed",T,O,U,"A","Yearbook text ('USD 320bn across 15,352 deals'); chart shows a 16,709 label (estimated) - conflict noted")
stage={"PRESEED_SEED":[4632,5140,5344,7405,7005,5658,5510,5049],"EARLY":[4486,4523,4251,6062,5643,4597,4711,5165],"LATER":[3144,3634,3771,5214,4833,4389,4200,4167],"VGROWTH":[626,663,765,948,790,708,786,937]}
for k,vs in stage.items():
    for y,v in zip(range(2018,2026),vs):
        r("NVCA_US_DEALS_"+k,f"US VC deal count by stage: {k} (PitchBook-NVCA)","United States",y,v,"count","observed",T,O,U,"A","p18 table 'US VC Deal Flow by Stage (#)'")
for k,v in (("Pre-seed/Seed",22.3),("Early VC",70.1),("Later VC",100.6),("Venture Growth",126.9)):
    r("NVCA_US_VC_USD_STAGE",f"US VC deal value by stage: {k}","United States",2025,v,"USD bn","observed",T,O,U,"A","p18 pie")
r("NVCA_US_AI_SHARE_VALUE","AI share of US VC deal value","United States",2025,65.4,"percent","observed",T,O,U,"A","AI share of deal count 39.4%")
r("NVCA_US_MEGADEAL_SHARE","Share of US VC value in USD100M+ deals","United States",2025,67,"percent","observed",T,O,U,"A","487 mega-deals = 3.2% of count; remaining ~14,865 deals ~USD 105bn")
r("NVCA_US_EXIT_USD","US VC-backed exit value","United States",2025,217.1,"USD bn","observed",T,O,U,"A","1,463 exits; 2024 USD 97.6bn")
r("NVCA_US_FUNDRAISE","US VC fundraising","United States",2025,67,"USD bn","observed",T,O,U,"A","Lowest in nine years per yearbook")
