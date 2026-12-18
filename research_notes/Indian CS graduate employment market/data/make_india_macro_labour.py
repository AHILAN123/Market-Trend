import csv, json, glob, os, sys
OUT = sys.argv[1]; WB = sys.argv[2]
AD = "2026-12-18"
rows = []
def add(sid, name, period, value, unit, status, title, org, url, grade, notes="", geo="India"):
    rows.append([sid, name, geo, period, value, unit, status, title, org, url, grade, AD, notes])

# ---------- World Bank WDI (API pulled 2026-12-18) ----------
wbmeta = {
 "NY.GDP.MKTP.KD.ZG": ("gdp_real_growth_wb","Real GDP growth (WDI)","% y/y","WB year label t = Indian fiscal year t/t+1 (Apr-Mar) for national accounts; NSO base revised to 2011-12 then 2022-23, WDI mixes vintages"),
 "NY.GDP.MKTP.CD": ("gdp_nominal_usd_wb","Nominal GDP (current USD, WDI)","USD","WB year label t = FY t/t+1; converted at WB exchange rate"),
 "NY.GDP.PCAP.CD": ("gdp_pc_usd_wb","GDP per capita (current USD, WDI)","USD","WB year label t = FY t/t+1"),
 "FP.CPI.TOTL.ZG": ("cpi_inflation_wb","Consumer price inflation (WDI)","% y/y annual avg","Calendar year; pre-2014 based on CPI-IW, later CPI-Combined per WDI source notes (methodology break)"),
 "NV.IND.MANF.ZS": ("mfg_share_gdp_wb","Manufacturing value added share of GDP (WDI)","% of GDP","WB year label t = FY t/t+1"),
 "NV.SRV.TOTL.ZS": ("services_share_gdp_wb","Services value added share of GDP (WDI)","% of GDP","WB year label t = FY t/t+1"),
 "NV.AGR.TOTL.ZS": ("agri_share_gdp_wb","Agriculture, forestry, fishing value added share of GDP (WDI)","% of GDP","WB year label t = FY t/t+1"),
 "NV.IND.TOTL.ZS": ("industry_share_gdp_wb","Industry incl. construction value added share of GDP (WDI)","% of GDP","WB year label t = FY t/t+1"),
 "BX.GSR.NFSV.CD": ("services_exports_usd_wb","Service exports (BoP, current USD, WDI)","USD","Calendar year IMF BoP basis; differs from RBI FY BoP"),
 "BX.GSR.CCIS.CD": ("ict_services_exports_usd_wb","ICT service exports (BoP, current USD, WDI)","USD","Calendar year IMF BoP basis; proxy for computer+telecom services exports"),
 "BX.KLT.DINV.CD.WD": ("fdi_net_inflows_usd_wb","FDI net inflows (liabilities, BoP, current USD, WDI)","USD","Calendar year IMF BoP basis; this is gross inward net of disinvestment by foreigners and does NOT net outward FDI -> not equal to RBI 'net FDI'"),
 "SL.UEM.1524.ZS": ("youth_ur_15_24_ilo_model","Youth unemployment rate 15-24 (ILO modelled estimate via WDI)","% of labour force 15-24","ILO modelled estimate, not survey-direct; calendar year"),
 "SL.UEM.ADVN.ZS": ("ur_advanced_educ_ilo","Unemployment with advanced education (ILO via WDI)","% of labour force with advanced education","ILOSTAT harmonised from Indian surveys; sparse years"),
}
for f in sorted(glob.glob(os.path.join(WB,"*.json"))):
    ind = os.path.basename(f)[:-5]
    if ind not in wbmeta: continue
    try: d = json.load(open(f))
    except Exception: continue
    if len(d) < 2 or not d[1]: continue
    sid, nm, unit, note = wbmeta[ind]
    for r in sorted(d[1], key=lambda r: r["date"]):
        if r["value"] is None: continue
        y = int(r["date"])
        hist = "historical 2010-2020" if y <= 2020 else "contemporary 2021-2026"
        v = round(r["value"], 2) if abs(r["value"]) < 1e6 else round(r["value"])
        add(sid, nm, r["date"], v, unit, "observed", f"World Development Indicators: {ind}", "World Bank",
            f"https://api.worldbank.org/v2/country/IND/indicator/{ind}?format=json", "A", f"{note}; period block: {hist}")

N = "observed"
MOSPI_Q2 = "https://www.mospi.gov.in/uploads/release_calendar/1796035887893_Press_Note_on_GDP_Estimates_for_Q2_2026-27.pdf"
# ---------- NSO national accounts ----------
add("gdp_real_growth_nso","Real GDP growth (NSO, base 2022-23)","FY2025-26",7.7,"% y/y","observed","Provisional Estimates of Annual GDP 2025-26 (as reported)","MoSPI/NSO via DD News","https://ddnews.gov.in/en/indias-economy-grows-7-7-in-fy-2025-26-q4-growth-accelerates-to-7-8/","B","Released 5 Jun 2026; FY25 7.1%; later MoSPI table reportedly revised FY26 to 7.8% (not verified)")
add("gdp_real_level_nso","Real GDP level (constant 2022-23 prices)","FY2025-26",323.12,"INR lakh crore","observed","Provisional Estimates 2025-26 (as reported)","MoSPI/NSO via Business Today","https://www.businesstoday.in/amp/latest/economy/story/indias-economy-accelerates-gdp-growth-hits-7-7-in-fy26-fastest-pace-in-two-years-535164-2026-06-05","B","New base year 2022-23")
add("gdp_real_growth_nso","Real GDP growth (NSO, base 2022-23)","FY2025-26 Q4",7.8,"% y/y","observed","PE 2025-26 (as reported)","MoSPI/NSO via DD News","https://ddnews.gov.in/en/indias-economy-grows-7-7-in-fy-2025-26-q4-growth-accelerates-to-7-8/","B","")
add("gdp_real_growth_nso","Real GDP growth (NSO, base 2022-23)","FY2026-27 Q1",7.8,"% y/y","observed","Press Note Q2 2026-27 (reference to prior quarter) / media","MoSPI/NSO","https://news24online.com/business/india-gdp-growth-rises-to-7-9-in-q2-fy27-from-7-8-in-previous-quarter-manufacturing-grows-9-3/958349/","C","Q1 figure from media; may be revised")
for per,val,unit,nm,sid,nt in [
 ("FY2026-27 Q2",7.9,"% y/y","Real GDP growth","gdp_real_growth_nso","vs 8.1% in Q2 FY26"),
 ("FY2026-27 H1",7.9,"% y/y","Real GDP growth","gdp_real_growth_nso","vs 7.5% in H1 FY26"),
 ("FY2026-27 Q2",12.5,"% y/y","Nominal GDP growth","gdp_nominal_growth_nso","vs 8.4% Q2 FY26"),
 ("FY2026-27 Q2",89.84,"INR lakh crore","Nominal GDP level","gdp_nominal_level_nso","Q2 FY26: 79.86"),
 ("FY2026-27 H1",178.11,"INR lakh crore","Nominal GDP level","gdp_nominal_level_nso","H1 FY26: 159.86"),
 ("FY2026-27 H1",162.75,"INR lakh crore","Real GDP level (2022-23 prices)","gdp_real_level_nso","H1 FY26: 150.87"),
 ("FY2026-27 Q2",7.8,"% y/y","Real GVA growth","gva_real_growth_nso",""),
 ("FY2026-27 H1",8.0,"% y/y","Real GVA growth","gva_real_growth_nso",""),
 ("FY2026-27 Q2",9.6,"% y/y","Real GVA growth - secondary sector","gva_secondary_growth_nso",""),
 ("FY2026-27 Q2",9.3,"% y/y","Real GVA growth - manufacturing","gva_mfg_growth_nso","nominal 12%"),
 ("FY2026-27 Q2",8.8,"% y/y","Real GVA growth - tertiary sector","gva_tertiary_growth_nso",""),
 ("FY2026-27 Q2",11.8,"% y/y","Real GVA growth - Financial, Real Estate, IT & Professional Services","gva_fin_re_it_prof_growth_nso","NSO cites IT and professional services as drivers"),
 ("FY2026-27 Q2",6.9,"% y/y","Real GVA growth - Trade, hotels, transport, communication","gva_trade_transport_comm_growth_nso",""),
 ("FY2026-27 Q2",2.1,"% y/y","Real GVA growth - agriculture & allied","gva_agri_growth_nso","adverse weather"),
 ("FY2026-27 Q2",10.4,"% y/y","Real GFCF growth","gfcf_real_growth_nso","vs 7.2% Q2 FY26"),
 ("FY2026-27 Q2",7.1,"% y/y","Real PFCE growth","pfce_real_growth_nso",""),
]:
    add(sid,nm,per,val,unit,N,"Press Note on Quarterly Estimates of GDP for Q2 (Jul-Sep) 2026-27, 30 Nov 2026","MoSPI/NSO",MOSPI_Q2,"A",nt+"; base year 2022-23")
add("gdp_real_growth_rbi_proj","RBI projection: real GDP growth","FY2026-27",7.5,"% y/y","projected","Monetary Policy Statement, 4 Dec 2026","RBI","https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116","A","raised from 7.2%; Q3 7.5, Q4 7.1")
add("gdp_real_growth_rbi_proj","RBI projection: real GDP growth","FY2027-28 Q1",7.2,"% y/y","projected","Monetary Policy Statement, 4 Dec 2026","RBI","https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116","A","")
add("gdp_real_growth_rbi_proj","RBI projection: real GDP growth","FY2027-28 Q2",7.3,"% y/y","projected","Monetary Policy Statement, 4 Dec 2026","RBI","https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116","A","")

# ---------- CPI ----------
add("cpi_headline","CPI headline inflation (base 2024=100)","2026-11",6.17,"% y/y","observed","Press Release CPI November 2026 (as reported)","MoSPI/NSO","https://www.mospi.gov.in/uploads/latestReleases/latest_release_1797244360891_8394876e-f412-48b4-b0b5-0ebbf643aa45_Press_Release_of_CPI_for_November_2026.pdf","B","Provisional; rural 6.74, urban 5.46, food 9.04; new base 2024 replaces 2012 (methodology break); figures from search extracts of the release + media, PDF not parsed")
add("cpi_headline","CPI headline inflation","2026-10",6.09,"% y/y","observed","Media reports of MoSPI CPI","MoSPI via OneIndia/Swarajya","https://swarajyamag.com/economy/indias-retail-inflation-rises-marginally-to-617-per-cent-in-november-remains-above-rbis-upper-tolerance-limit","C","RBI MPS rounds to 6.1")
add("cpi_food","Consumer Food Price inflation","2026-11",9.04,"% y/y","observed","Press Release CPI November 2026 (as reported)","MoSPI/NSO","https://ddindia.co.in/2026/12/indias-retail-inflation-rises-to-6-17-in-november-food-inflation-at-9-04/","B","")
add("cpi_headline","CPI headline inflation (base 2012)","2025-11",0.71,"% y/y","observed","Retail inflation Nov 2025 (as reported)","MoSPI via Business Standard","https://www.business-standard.com/amp/economy/news/retail-inflation-rises-marginally-to-0-71-in-november-from-0-25-in-oct-125121200683_1.html","B","Oct 2025: 0.25%; shows swing from near-zero to >6% in 12 months")
add("cpi_headline","CPI headline inflation (base 2012)","2025-10",0.25,"% y/y","observed","Retail inflation Nov 2025 (as reported)","MoSPI via Business Standard","https://www.business-standard.com/amp/economy/news/retail-inflation-rises-marginally-to-0-71-in-november-from-0-25-in-oct-125121200683_1.html","B","")
add("cpi_core","CPI core inflation (RBI reference)","2026-10",4.5,"% y/y","observed","Monetary Policy Statement, 4 Dec 2026","RBI","https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116","A","core 3.7% at start of 2026")
for per,v in [("FY2026-27",5.3),("FY2026-27 Q3",6.3),("FY2026-27 Q4",6.1),("FY2027-28 Q1",5.8),("FY2027-28 Q2",5.3)]:
    add("cpi_rbi_proj","RBI projection: CPI inflation",per,v,"% y/y","projected","Monetary Policy Statement, 4 Dec 2026","RBI","https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116","A","")

# ---------- Policy rate ----------
FRED="https://fred.stlouisfed.org/series/INTDSRINM193N"
spread = lambda y: 1.0 if y<2016 else (0.5 if y<2019 else 0.25)
for y,br in [(2012,9.5),(2013,8.5),(2014,9.0),(2015,8.5),(2016,7.75),(2017,6.75),(2018,6.25),(2019,6.5),(2020,4.65),(2021,4.25),(2022,4.25)]:
    sp = 1.0 if y<=2016 else (0.5 if y<=2019 else 0.25)
    add("bank_rate_eom","RBI Bank Rate (IMF IFS 'discount rate'), end-March",f"{y}-03",br,"% p.a.","observed","Interest Rates, Discount Rate for India (INTDSRINM193N)","IMF IFS via FRED (St Louis Fed)",FRED,"A","From Feb 2012 Bank Rate aligned with MSF rate")
    add("repo_rate_eom","RBI policy repo rate, end-March (derived)",f"{y}-03",round(br-sp,2),"% p.a.","estimated","Derived: Bank Rate minus MSF-repo corridor spread","Calculation from IMF IFS via FRED",FRED,"B",f"Derived = Bank/MSF rate minus {sp} pp corridor (100bp to Apr-2016, 50bp to Aug-2019, 25bp after); cross-check vs RBI DBIE before publication")
add("repo_rate","RBI policy repo rate (after 4 Dec 2026 decision)","2026-12",6.00,"% p.a.","observed","Monetary Policy Statement 2026-27, 4 Dec 2026","RBI","https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116","A","+50bp; vote 5-1 (Nagesh Kumar for 25bp); stance 'calibrated tightening'")
add("repo_rate","RBI policy repo rate (after Oct 2026 decision)","2026-10",5.50,"% p.a.","observed","Media reports of RBI MPC Oct 2026","RBI via Deccan Herald/Moneylife","https://www.deccanherald.com/business/rbi-mpc-meeting-live-updtaes-repo-rate-hiked-by-50-bps-to-6-4241534","C","+25bp; first hike since Feb 2023")
add("repo_rate","RBI policy repo rate (after Dec 2025 decision)","2025-12",5.25,"% p.a.","observed","Media report of RBI MPC Dec 2025","RBI via Outlook Business","https://www.outlookbusiness.com/economy-and-policy/rbi-reduces-repo-rate-by-25-bps-to-525-maintains-neutral-stance-lifts-fy26-growth-forecast","C","-25bp, neutral stance; 2025 easing cycle 6.50->5.25 (intermediate steps not verified in this session)")

# ---------- Software / services exports (RBI survey) ----------
RBI_SW="https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63625"
for per,items in [("FY2024-25",[("sw_exports_total","Software services exports (excl. commercial presence)",204.7),("sw_exports_incl_mode3","Software services exports incl. commercial presence (Modes 1-4)",218.6),("computer_services_exports","Computer services exports",138.1),("it_services_exports","IT services exports",131.3),("sw_product_dev_exports","Software product development exports",6.8),("ites_exports","ITES exports",66.6),("bpo_exports","BPO services exports",55.8),("engg_services_exports","Engineering services exports",10.8)]),
                  ("FY2025-26",[("sw_exports_total","Software services exports (excl. commercial presence)",221.4),("sw_exports_incl_mode3","Software services exports incl. commercial presence (Modes 1-4)",239.3),("computer_services_exports","Computer services exports",153.4),("it_services_exports","IT services exports",147.0),("sw_product_dev_exports","Software product development exports",6.4),("ites_exports","ITES exports",68.0),("bpo_exports","BPO services exports",56.0),("engg_services_exports","Engineering services exports",12.0)])]:
    for sid,nm,v in items:
        add(sid,nm,per,v,"USD bn","observed","Survey on Computer Software and ITES Exports: 2025-26 (PR 2026-2027/1147), 18 Sep 2026","RBI",RBI_SW,"A","FY26 growth 8.2% (excl) / 9.5% (incl)")
for per,v in [("FY2024-25",52.9),("FY2025-26",54.1)]:
    add("sw_exports_share_us","Share of US in software services exports",per,v,"%","observed","Survey on Computer Software and ITES Exports: 2025-26","RBI",RBI_SW,"A","Europe 32.8->31.8; UK 15.5->15.4")
for per,v in [("FY2024-25",9.3),("FY2025-26",8.3)]:
    add("sw_exports_onsite_share","On-site share of software services exports",per,v,"%","observed","Survey on Computer Software and ITES Exports: 2025-26","RBI",RBI_SW,"A","Off-site 90.7->91.7")

# ---------- FDI (DPIIT) ----------
add("fdi_equity_total_dpiit","FDI equity inflows (DPIIT)","FY2025-26",58.85,"USD bn","observed","DPIIT FDI factsheet (as reported)","DPIIT via India Briefing/Outlook","https://www.india-briefing.com/news/india-fdi-inflows-fy-2025-26-top-countries-sectors-states-45422.html","C","+18% y/y; some outlets 58.84")
add("fdi_equity_comp_sw_hw","FDI equity inflows: computer software & hardware (DPIIT)","FY2025-26",13.9,"USD bn","observed","DPIIT FDI factsheet (as reported)","DPIIT via India Briefing","https://www.india-briefing.com/news/india-fdi-inflows-fy-2025-26-top-countries-sectors-states-45422.html","C","Top sector; FY25 7.8; one outlet gives 13.94 labelled Apr-Dec (conflict)")
add("fdi_equity_comp_sw_hw","FDI equity inflows: computer software & hardware (DPIIT)","FY2024-25",7.8,"USD bn","observed","DPIIT FDI factsheet (as reported)","DPIIT via India Briefing","https://www.india-briefing.com/news/india-fdi-inflows-fy-2025-26-top-countries-sectors-states-45422.html","C","")
add("fdi_equity_services_dpiit","FDI equity inflows: services sector (DPIIT)","FY2025-26",10.01,"USD bn","observed","DPIIT FDI factsheet (as reported)","DPIIT via Tradebrains/India Briefing","https://tradebrains.in/money/fdi-report-fy-2025-26-top-10-countries-and-sectors-driving-foreign-investment-in-india/","C","FY25 9.35")
add("fdi_equity_total_dpiit","FDI equity inflows (DPIIT)","FY2026-27 H1",42.33,"USD bn","observed","DPIIT data (as reported Dec 2026)","DPIIT via ThePrint/Deccan Chronicle","https://theprint.in/economy/fdi-equity-inflows-rise-20-pc-to-usd-42-33-bn-in-apr-sep-dpiit-data/3120078/","C","+20% y/y")
add("fdi_equity_comp_sw_hw","FDI equity inflows: computer software & hardware (DPIIT)","FY2026-27 H1",10.10,"USD bn","observed","DPIIT data (as reported Dec 2026)","DPIIT via ThePrint/Deccan Chronicle","https://theprint.in/economy/fdi-equity-inflows-rise-20-pc-to-usd-42-33-bn-in-apr-sep-dpiit-data/3120078/","C","services sector 11.08 led in H1")

# ---------- Digital economy ----------
add("digital_econ_share","Digital economy share of national income","FY2022-23",11.74,"% of GDP","observed","Estimation and Measurement of India's Digital Economy (MeitY, Jan 2025)","MeitY (with ICRIER per secondary reports)","https://pib.gov.in/PressReleasePage.aspx?PRID=2097125","B","INR 31.64 lakh crore (~USD 402 bn); PIB fetch blocked (403), figure from search extract")
add("digital_econ_share","Digital economy share","FY2024-25",13.42,"% of GDP","projected","MeitY digital economy report (as summarised)","MeitY via IndBiz","https://indbiz.gov.in/indias-digital-economy-to-outpace-national-growth-by-2030","B","")
add("digital_econ_share","Digital economy share","FY2029-30",20,"% of GVA","projected","MeitY digital economy report","MeitY","https://pib.gov.in/PressReleasePage.aspx?PRID=2097125","B","Sources mix GVA/GDP and 2029-30 vs 2030")

# ---------- UPI ----------
add("upi_volume","UPI transaction volume","FY2025-26",24161.69,"crore transactions","observed","Ministry of Finance release on UPI (as reported)","MoF/NPCI","https://pib.gov.in/PressReleasePage.aspx?PRID=2257087","B","=~241.6 bn; PIB fetch blocked; conflicting earlier provisional figure 21,860 crore (Business Today 31 Mar 2026)")
add("upi_volume","UPI transaction volume","FY2024-25",18586.60,"crore transactions","observed","Ministry of Finance release on UPI (as reported)","MoF/NPCI","https://pib.gov.in/PressReleasePage.aspx?PRID=2257087","B","")
add("upi_value","UPI transaction value","FY2025-26",314.23,"INR lakh crore","observed","Ministry of Finance release on UPI (as reported)","MoF/NPCI","https://pib.gov.in/PressReleasePage.aspx?PRID=2257087","B","+21% y/y")
add("upi_value","UPI transaction value","FY2024-25",260.56,"INR lakh crore","observed","Ministry of Finance release on UPI (as reported)","MoF/NPCI","https://pib.gov.in/PressReleasePage.aspx?PRID=2257087","B","")
add("upi_volume","UPI transaction volume","FY2016-17",1.78,"crore transactions","observed","UPI 10-year coverage","NPCI via Deccan Herald/YourStory","https://yourstory.com/2026/08/upi-completes-10-years-clocks-nearly-13000-fold-rise-transaction-volume","C","Other reports give ~2 crore; ~13,000-fold rise to FY26")
add("upi_volume_month","UPI monthly volume (record at the time)","2025-12",2163,"crore transactions","observed","Ministry of Finance release (as reported)","MoF/NPCI","https://pib.gov.in/PressReleasePage.aspx?PRID=2257087","B","later 2026 monthly peaks reported inconsistently (2,264-2,366 crore)")

# ---------- Startups ----------
add("startups_recognised_cum","DPIIT-recognised startups (cumulative)","2026-03-31",223000,"count (>2.23 lakh)","observed","PIB release on Startup India FY26 (as reported)","DPIIT/MoCI","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","B","PIB fetch blocked; via Inc42/Entrackr/Angel One; unverified later figure 2,50,046 (Oct 2026)")
add("startups_recognised_year","DPIIT-recognised startups added in year","FY2025-26",55200,"count","observed","PIB release on Startup India FY26 (as reported)","DPIIT/MoCI","https://entrackr.com/news/india-adds-over-55000-startups-in-fy26-highest-since-startup-india-launch-11739317","B","+51.6% vs FY25")
add("startups_recognised_year","DPIIT-recognised startups added in year","FY2024-25",36400,"count","observed","PIB release on Startup India FY26 (as reported)","DPIIT/MoCI","https://entrackr.com/news/india-adds-over-55000-startups-in-fy26-highest-since-startup-india-launch-11739317","B","")
add("startups_direct_jobs_cum","Direct jobs reported by recognised startups (cumulative, self-reported)","2026-03-31",2336000,"jobs (>23.36 lakh)","observed","PIB release on Startup India FY26 (as reported)","DPIIT/MoCI","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","B","Self-reported at recognition; 4.99 lakh in FY26; not a net employment measure")

# ---------- PLFS youth 15-29 usual status (annual, Jul-Jun) ----------
DGE="https://dge.gov.in/sites/default/files/2025-05/Employment_Indicators_In_India.pdf"
yrs=["2017-18","2018-19","2019-20","2020-21","2021-22","2022-23","2023-24"]
series={("Rural+Urban","Total"):[17.8,17.3,15.0,12.9,12.4,10.0,10.2],("Rural+Urban","Male"):[17.8,17.2,15.1,13.0,12.6,9.7,9.8],("Rural+Urban","Female"):[17.9,17.7,14.6,12.5,11.8,10.6,11.0],
        ("Urban","Total"):[20.6,20.2,19.9,18.5,17.2,15.7,14.7],("Urban","Male"):[18.7,18.7,18.2,16.6,15.8,13.8,12.8],("Urban","Female"):[27.2,25.7,24.9,24.9,21.6,21.7,20.1],
        ("Rural","Total"):[16.6,16.0,12.9,10.7,10.6,8.0,8.5]}
for (sec,sex),vals in series.items():
    for y,v in zip(yrs,vals):
        add(f"plfs_ur_youth_us_{sec.lower().replace('+','_')}_{sex.lower()}",f"PLFS unemployment rate, age 15-29, usual status (ps+ss), {sec}, {sex}",f"PLFS {y} (Jul-Jun)",v,"%","observed","Employment Indicators in India (compiled from PLFS annual reports)","DGE, Ministry of Labour & Employment / MoSPI",DGE,"A","Methodology break vs Labour Bureau EUS and NSSO EUS; "+("historical period" if y<="2019-20" else "contemporary period"))
for y,v in [("2017-18",49.7),("2023-24",57.5)]:
    add("plfs_wpr_graduate","PLFS worker-population ratio, graduates (15+, usual status)",f"PLFS {y}",v,"%","observed","Employment Situation in the Country (DGE note)","DGE, MoLE","https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf","A","")
for y,v in [("2017-18",60.0),("2023-24",66.2)]:
    add("plfs_lfpr_graduate","PLFS labour force participation rate, graduates (15+, usual status)",f"PLFS {y}",v,"%","observed","Employment Situation in the Country (DGE note)","DGE, MoLE","https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf","A","")
for y,v in [("2017-18",67.8),("2023-24",71.0)]:
    add("plfs_lfpr_pg","PLFS LFPR, postgraduate & above (15+, usual status)",f"PLFS {y}",v,"%","observed","Employment Situation in the Country (DGE note)","DGE, MoLE","https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf","A","")
for y,v in [("2017-18",57.9),("2023-24",62.2)]:
    add("plfs_wpr_pg","PLFS WPR, postgraduate & above (15+, usual status)",f"PLFS {y}",v,"%","observed","Employment Situation in the Country (DGE note)","DGE, MoLE","https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf","A","")
# Derived graduate UR = 1 - WPR/LFPR
for y,l,w in [("2017-18",60.0,49.7),("2023-24",66.2,57.5)]:
    add("plfs_ur_graduate_derived","Derived unemployment rate, graduates 15+ (1-WPR/LFPR)",f"PLFS {y}",round(100*(1-w/l),1),"%","estimated","Calculated from DGE LFPR/WPR","Own calculation from DGE/PLFS","https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf","B","Cross-check: search extract of DGE doc gives 17.2 (2017-18) and 13.0 (2023-24)")
for y,v in [("2017-18",17.2),("2023-24",13.0)]:
    add("plfs_ur_graduate","PLFS unemployment rate, graduates, age 15+ (usual status)",f"PLFS {y}",v,"%","observed","DGE document (search extract)","DGE, MoLE / MoSPI PLFS","https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf","B","Search-extract value; consistent with derived 1-WPR/LFPR")
for y,v in [("2017-18",14.6),("2023-24",12.4)]:
    add("plfs_ur_pg","PLFS unemployment rate, postgraduate & above, age 15+ (usual status)",f"PLFS {y}",v,"%","observed","DGE document (search extract)","DGE, MoLE / MoSPI PLFS","https://dge.gov.in/sites/default/files/2025-05/Employment_Indicators_In_India.pdf","B","Derived from DGE LFPR/WPR gives 14.6 (2017-18) and 12.4 (2023-24) - consistent")
# PLFS calendar year 2024 vs 2023 (15+)
K24="https://www.mospi.gov.in/sites/default/files/publication_reports/Key_employment_unemployment_indicators_PLFS_2024_final.pdf"
for per,us,cws,uus,ucws in [("CY2023",3.1,5.0,5.2,6.7),("CY2024",3.2,4.9,5.0,6.7)]:
    add("plfs_ur_15plus_us","PLFS UR 15+, usual status, all-India",per,us,"%","observed","Key Employment Unemployment Indicators, PLFS 2024","MoSPI/NSO",K24,"A","Calendar-year series")
    add("plfs_ur_15plus_cws","PLFS UR 15+, CWS, all-India",per,cws,"%","observed","Key Employment Unemployment Indicators, PLFS 2024","MoSPI/NSO",K24,"A","")
    add("plfs_ur_15plus_urban_us","PLFS UR 15+, usual status, urban",per,uus,"%","observed","Key Employment Unemployment Indicators, PLFS 2024","MoSPI/NSO",K24,"A","")
    add("plfs_ur_15plus_urban_cws","PLFS UR 15+, CWS, urban",per,ucws,"%","observed","Key Employment Unemployment Indicators, PLFS 2024","MoSPI/NSO",K24,"A","")
# Monthly PLFS 2026
MB="https://www.mospi.gov.in/uploads/publications_reports/publications_reports1797330065513_2b33cfec-5b9e-4518-8091-9a50c8b04506_Monthly_Bulletin_Nov_2026.pdf"
mon=["2026-07","2026-08","2026-09","2026-10","2026-11"]
mser={"youth_15_29_ru_person":[15.6,15.1,15.2,14.7,14.0],"youth_15_29_ru_male":[14.2,13.9,14.0,13.8,12.9],"youth_15_29_ru_female":[19.5,18.5,18.5,17.4,16.8],
      "youth_15_29_urban_person":[18.6,18.7,19.0,18.3,16.9],"youth_15_29_urban_female":[27.2,26.4,26.6,25.1,23.8],"youth_15_29_urban_male":[15.9,16.2,16.4,15.9,14.5],
      "youth_15_29_rural_person":[14.1,13.3,13.2,13.0,12.5],"15plus_ru_person":[5.1,5.0,5.0,4.9,4.7],"15plus_urban_person":[6.7,6.8,6.9,6.7,6.3],"15plus_rural_person":[4.5,4.1,4.2,4.2,3.9]}
for k,vals in mser.items():
    for m,v in zip(mon,vals):
        add(f"plfs_monthly_ur_cws_{k}",f"PLFS monthly UR (CWS) {k.replace('_',' ')}",m,v,"%","observed","PLFS Monthly Bulletin November 2026 (Statement 3)","MoSPI/NSO",MB,"A","Revamped PLFS from Jan 2025; CWS (7-day) not comparable with usual-status annual series")
add("plfs_monthly_lfpr_cws_15plus","PLFS monthly LFPR (CWS) 15+ all-India","2026-11",56.3,"%","observed","PLFS Monthly Bulletin November 2026","MoSPI/NSO",MB,"A","rural 59.0, urban 50.9")

# ---------- Historical pre-PLFS ----------
add("eus_ur_15plus_us","Labour Bureau EUS UR 15+, usual status","EUS 2015-16",3.7,"%","observed","Parliament answer citing Labour Bureau 5th EUS","Labour Bureau / MoLE via Parliament","https://eparlib.sansad.in/bitstream/123456789/695032/1/46666.pdf","B","Not comparable with PLFS (sampling/coverage differ)")
add("eus_ur_graduate","Labour Bureau EUS UR, graduate & above (age group not confirmed)","EUS 2015-16",18.4,"%","observed","Rajya Sabha answer Feb 2019 (search extract)","Labour Bureau via Rajya Sabha","https://rsdebate.nic.in/bitstream/123456789/693151/2/PQ_247_02012019_U2347_p282_p286.pdf","C","Snippet truncated: age group/status unverified - treat cautiously")
add("eus_ur_youth_18_29","Labour Bureau EUS UR, youth 18-29 (all-India)","EUS 2015-16",5.1,"%","observed","Lok Sabha answer 2019 (search extract)","Labour Bureau via Parliament","https://eparlib.nic.in/bitstream/123456789/767112/1/AU352_13_16.pdf","C","Search extract; status/definition unverified")

# ---------- ILO-IHD ----------
ILO="https://www.ilo.org/media/534736/download"
for y,v in [("2000",5.7),("2019",17.5),("2022",12.1)]:
    add("ihd_youth_ur","Youth (15-29) unemployment rate, IHD-ILO computation from NSSO/PLFS",y,v,"%","observed","India Employment Report 2024 - Executive Summary","ILO & Institute for Human Development",ILO,"A","Computed by IHD from unit data; not identical to official PLFS tables")
add("ihd_youth_ur_graduate","Youth unemployment rate, graduates","2022",29.1,"%","observed","India Employment Report 2024 - Executive Summary","ILO & IHD",ILO,"A","vs 3.4% for youth who cannot read/write")
add("ihd_youth_ur_secondary_plus","Youth unemployment rate, secondary or higher","2022",18.4,"%","observed","India Employment Report 2024 - Executive Summary","ILO & IHD",ILO,"A","")
add("ihd_youth_ur_illiterate","Youth unemployment rate, cannot read/write","2022",3.4,"%","observed","India Employment Report 2024 - Executive Summary","ILO & IHD",ILO,"A","")
add("ihd_youth_share_unemployed","Youth share of all unemployed","2022",82.9,"%","observed","India Employment Report 2024 (as quoted)","ILO & IHD via The Hindu/Outlook","https://www.outlookindia.com/national/report-illiterate-youth-more-likely-to-be-employed-than-graduates-women-worst-affected","B","Not in executive summary text parsed; from press")
add("ihd_educated_share_unemployed","Share of educated youth (secondary+) among unemployed (youth)","2022",65.7,"%","observed","India Employment Report 2024 (as quoted)","ILO & IHD via The Hindu/Outlook","https://www.outlookindia.com/national/report-illiterate-youth-more-likely-to-be-employed-than-graduates-women-worst-affected","B","2000 base reported as 35.2% (Gktoday) or 54.2% (Outlook) - conflict")
add("ihd_youth_ur_graduate_female","Youth unemployment rate, graduates, female","2022",34.5,"%","observed","India Employment Report 2024 (as quoted)","ILO & IHD via Gktoday","https://www.gktoday.in/india-employment-report-2024/","C","male 26.4")
add("ihd_youth_ur_graduate_male","Youth unemployment rate, graduates, male","2022",26.4,"%","observed","India Employment Report 2024 (as quoted)","ILO & IHD via Gktoday","https://www.gktoday.in/india-employment-report-2024/","C","")

# ---------- EPFO ----------
ES="https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf"
for y,v in [("FY2017-18 (from Sep-17)",1552940),("FY2018-19",6112223),("FY2019-20",7858394),("FY2020-21",7708375),("FY2021-22",12234625),("FY2022-23",13851689),("FY2023-24",13148204)]:
    add("epfo_net_payroll_all","EPFO net payroll additions, all ages",y,v,"persons","observed","Employment Situation in the Country (DGE note)","DGE / EPFO",ES,"A","Provisional, revised continuously; reflects formalisation + re-joining, not only new jobs")
for m,v in [("2024-04",1345007),("2024-05",1419660),("2024-06",1494609),("2024-07",1734372),("2024-08",1853191)]:
    add("epfo_net_payroll_all","EPFO net payroll additions, all ages",m,v,"persons","observed","Employment Situation in the Country (DGE note)","DGE / EPFO",ES,"A","Provisional")
add("epfo_net_payroll_18_25","EPFO net payroll additions, age 18-25","2025-06",972000,"persons (~9.72 lakh)","observed","MoLE PIB release on EPFO payroll June 2025 (as reported)","EPFO/MoLE","https://pib.gov.in/PressReleasePage.aspx?PRID=2158341","B","+11.41% m/m; PIB fetch blocked")
add("epfo_net_payroll_18_25","EPFO net payroll additions, age 18-25","2025-07",913000,"persons (~9.13 lakh)","observed","MoLE PIB release on EPFO payroll July 2025 (as reported)","EPFO/MoLE","https://www.epfindia.gov.in/site_docs/PDFs/EPFO_PRESS_RELEASES/EPFO_RecordsAdditionOf21.04%20LakhNetMembersDuring%20uly2025.pdf","B","+4.09% y/y; total net 21.04 lakh")
add("epfo_new_members_share_18_25","Share of 18-25 in new EPFO members","2026-06",59.14,"%","observed","Business Today report on EPFO June 2026","EPFO via Business Today","https://www.businesstoday.in/amp/personal-finance/news/story/epfo-adds-over-19-lakh-members-in-june-rolls-out-easier-online-update-facility-536695-2026-06-13","C","Total net additions >19 lakh")

# ---------- Policy outcome metrics ----------
add("pmvbry_first_time_registered","PM-VBRY first-time employees registered (since Aug 2025)","2026 (date unclear)",6000000,"persons (>60 lakh)","observed","Angel One report on EPFO data","EPFO via Angel One","https://www.angelone.in/news/economy/pm-vbry-registers-60-lakh-first-time-employees-since-august-2025-more-than-18-lakh-women-benefit","C","18.04 lakh women; Cleartax gives ~70 lakh - undated, conflicting")
add("indiaai_gpus_onboarded","IndiaAI compute portal GPUs onboarded","2026-03",38231,"GPUs","observed","Lok Sabha reply (MoS Jitin Prasada) as reported","MeitY via Lokmat/Devdiscourse","https://www.lokmattimes.com/technology/indiaai-mission-onboards-38231-gpus-190-projects-approved-jitin-prasada-1/amp","B","~INR 65/GPU-hr; 45,000+ by Jun-2026 (unverified)")
add("ism_projects_approved","ISM approved semiconductor manufacturing units (cumulative)","2026",12,"projects","observed","Media reports of MeitY statements","MeitY via Telangana Today/Wikipedia","https://telanganatoday.com/india-approves-12-semiconductor-projects-with-rs-1-64-lakh-crore-investment-pipeline","C","~INR 1.64 lakh crore committed")
add("ism_investment_committed","ISM committed investment (cumulative)","2026",164000,"INR crore","observed","Media reports of MeitY statements","MeitY via Telangana Today","https://telanganatoday.com/india-approves-12-semiconductor-projects-with-rs-1-64-lakh-crore-investment-pipeline","C","")
add("startup_jobs_fy26","Direct jobs reported by startups recognised in FY26","FY2025-26",499000,"jobs","observed","PIB release on Startup India FY26 (as reported)","DPIIT","https://pib.gov.in/PressReleasePage.aspx?PRID=2253019","B","self-reported")
add("rdi_proposals","RDI scheme proposals received by TDB (Feb-Apr 2026)","2026-04-30",124,"proposals (>INR 25,000 crore)","observed","Media report quoting TDB Secretary","TDB/DST via Asianet Newsable","https://newsable.asianetnews.com/business/rdi-scheme-gets-proposals-worth-rs-25000-cr-in-3-months-tdb-secy-articleshow-kz2pbe3","C","~INR 10,000 crore sought from scheme")

with open(OUT,"w",newline="") as f:
    w=csv.writer(f); w.writerow("series_id,series_name,geography,period,value,unit,status,source_title,source_org,source_url,source_grade,access_date,notes".split(","))
    w.writerows(rows)
print(len(rows),"rows")
