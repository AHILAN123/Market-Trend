#!/usr/bin/env python3
"""Build data/processed/event_impact_matrix.csv (brief §17) and
data/processed/global_india_transmission_matrix.csv (brief §11).

Inputs: data/raw/global/global_events.csv, data/raw/india/india_policy_timeline.csv,
the processed observation table (for quantified impacts) and judgements drawn
from the research notes. Every row carries evidence, a source URL where one
exists, an evidence-quality grade mix and a confidence level from
{HIGH, MODERATE, LOW, INSUFFICIENT EVIDENCE}. Confidence describes how well the
evidence supports the *employment* link, not whether the event happened.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONFIDENCE_LEVELS, PROCESSED, RAW_GLOBAL, RAW_INDIA, load_long, write_csv


def _v(df, sid, period, col="value_num"):
    s = df[(df["series_id"] == sid) & (df["period"] == period)]
    return float(s.iloc[0][col]) if len(s) else np.nan


def facts(df):
    f = {}
    f["inc42_2021"], f["inc42_2023"] = _v(df, "INC42_IN_FUNDING", "2021"), _v(df, "INC42_IN_FUNDING", "2023")
    f["inc42_2024"], f["inc42_2025"] = _v(df, "INC42_IN_FUNDING", "2024"), _v(df, "INC42_IN_FUNDING", "2025")
    f["vc22"], f["vc23"], f["vc25"] = (_v(df, "CB_GLOBAL_VC", y) for y in ("2022", "2023", "2025"))
    f["aivc22"], f["aivc25"] = _v(df, "CB_GLOBAL_AI_VC", "2022"), _v(df, "CB_GLOBAL_AI_VC", "2025")
    f["top3_fy24"] = _v(df, "netadd_tcs_infy_wipro", "FY2024")
    f["nass_na_fy22"], f["nass_na_fy24"], f["nass_na_fy26"] = (_v(df, "nasscom_net_additions", p) for p in ("FY2022", "FY2024", "FY2026"))
    f["infy_fy22"] = _v(df, "headcount_infosys", "FY2022") - _v(df, "headcount_infosys", "FY2021")
    f["tcs_fy22"] = _v(df, "headcount_tcs", "FY2022") - _v(df, "headcount_tcs", "FY2021")
    f["ict20"], f["ict21"], f["ict22"] = (_v(df, "ict_services_exports_usd_wb", y) / 1e9 for y in ("2020", "2021", "2022"))
    f["ed21"], f["ed23"] = _v(df, "ED_FUNDING_INC42", "2021"), _v(df, "ED_FUNDING_INC42", "2023")
    f["gcc24"], f["gcc26"] = _v(df, "gcc_employees", "FY2024"), _v(df, "gcc_employees", "FY2026")
    f["h1b26"], f["h1b27"] = _v(df, "H1B_REG_TOP6_IN", "FY2026 cap season"), _v(df, "H1B_REG_TOP6_IN", "FY2027 cap season")
    return f


# Per-event enrichment for the 25 global events. Keys: occupations, observed, estimated,
# short, long, mnc (multinational response), policy (Indian policy response),
# corp (Indian corporate response), employment (employment mechanism), intl_sectors,
# quality (grade mix of the evidence), conf (override of the events-file confidence, with reason).
def enrichment(f):
    pct = lambda a, b: (b / a - 1) * 100
    return {
        "GE01": dict(occupations="Software engineers at funded startups; product engineering", observed="Not quantified for India in this project (India 2010-15 funding series not collected)",
                     estimated="Positive but unquantified", short="Positive", long="Built the startup hiring channel; also its funding dependence",
                     mnc="US VC and crossover funds expanded into emerging markets", policy="Startup India (2016) came later", corp="Consumer-internet scale-ups hired aggressively",
                     employment="Cheap capital -> startup formation -> engineering hiring", intl_sectors="VC, consumer internet", quality="A (FRED rate data); no India employment data"),
        "GE02": dict(occupations="IT services delivery (BFSI accounts)", observed="Not quantified", estimated="Small negative on European-account hiring (judgement)",
                     short="Negative", long="Negligible", mnc="European banks cut discretionary IT budgets", policy="None specific", corp="Shift of growth focus to US accounts (judgement)",
                     employment="Client budget cuts -> slower project ramp-ups", intl_sectors="European BFSI, public sector", quality="A (IMF, FRED); no India employment data"),
        "GE03": dict(occupations="IT services (all levels)", observed="Not quantified", estimated="Margin tailwind; hiring effect unknown",
                     short="Mildly positive for exporters", long="Neutral", mnc="None specific", policy="RBI tightening 2013", corp="Exporters benefited from INR depreciation",
                     employment="Currency -> margins -> hiring budgets (weak link)", intl_sectors="EM capital flows", quality="A (FRED DEXINUS)"),
        "GE04": dict(occupations="Economy-wide", observed="Not quantified", estimated="Indirect", short="Positive (lower inflation)", long="Neutral",
                     mnc="Gulf clients trimmed spend", policy="RBI easing 2015-16; inflation targeting adopted 2016", corp="None specific",
                     employment="Macro stability -> domestic demand", intl_sectors="Energy, Gulf economies", quality="A (FRED, IMF)"),
        "GE05": dict(occupations="Startup engineering", observed="Not quantified", estimated="Ambiguous sign", short="Ambiguous", long="Ambiguous",
                     mnc="Strong US demand for outsourcing", policy="None specific", corp="Indian IT growth slowed in this period for reasons not tested here",
                     employment="Two offsetting channels (US demand vs cost of capital)", intl_sectors="US tech, VC", quality="A (FRED)"),
        "GE06": dict(occupations="Onsite consultants; H-1B route for graduates", observed="Not verified with primary data", estimated="Fewer onsite roles; more offshore work",
                     short="Negative for onsite route", long="Offshore shift", mnc="US clients accepted more offshore delivery", policy="None specific", corp="Indian IT increased US local hiring",
                     employment="Visa friction -> onsite-to-offshore substitution", intl_sectors="US IT services", quality="None collected (INSUFFICIENT)"),
        "GE07": dict(occupations="Embedded, ER&D, electronics manufacturing", observed="Not quantified", estimated="Small, long-lag positive for ER&D",
                     short="Negative (uncertainty)", long="Mildly positive (China+1)", mnc="Supply-chain diversification", policy="PLI schemes (2020+)", corp="Electronics assembly expansion",
                     employment="Relocation -> manufacturing/ER&D jobs (mostly non-CS)", intl_sectors="Electronics, semiconductors", quality="A (IMF) for macro only"),
        "GE08": dict(occupations="Startup engineering", observed="None measurable", estimated="Negligible", short="Negligible", long="Negligible",
                     mnc="None", policy="None", corp="None", employment="Liquidity", intl_sectors="Financial markets", quality="A (FRED)"),
        "GE09": dict(occupations="All fresher roles; edtech, e-commerce engineering", observed=f"India ICT exports CY2020 ${f['ict20']:.1f}bn vs CY2021 ${f['ict21']:.1f}bn (WDI); 2020 offers delayed (qualitative)",
                     estimated="Short freeze, then boom", short="Negative (H1 2020)", long="Positive (digital acceleration, remote delivery)",
                     mnc="Cloud/digital programmes accelerated", policy="RBI repo cut; lockdown", corp="Freeze then record hiring in FY22",
                     employment="Freeze -> digital demand surge -> hiring boom", intl_sectors="All", quality="A (IMF, FRED, WDI)"),
        "GE10": dict(occupations="Software engineers, freshers at IT services and startups", observed=f"Inc42 India startup funding ${f['inc42_2021']:.0f}bn (2021); NASSCOM net additions {f['nass_na_fy22']:,.0f} (FY22); TCS FY22 +{f['tcs_fy22']:,.0f}, Infosys FY22 +{f['infy_fy22']:,.0f}",
                     estimated="Peak fresher demand of the period", short="Strongly positive", long="Over-hiring reversed in FY24",
                     mnc="Digital transformation spending; GCC expansion", policy="None specific", corp="Mass campus hiring; salary inflation; attrition >22% (FY22)",
                     employment="Liquidity + digital demand -> record hiring", intl_sectors="VC, cloud, SaaS", quality="B/C (Inc42, NASSCOM via press); C (company headcounts via aggregators)"),
        "GE11": dict(occupations="IT services (Europe accounts)", observed="Not quantified", estimated="Indirect negative", short="Negative", long="Neutral",
                     mnc="European client caution", policy="RBI hikes from May 2022", corp="Cost-takeout deals", employment="Inflation -> rates -> budgets", intl_sectors="Energy, European industry",
                     quality="A (FRED, IMF)"),
        "GE12": dict(occupations="Startup engineers; IT services freshers", observed=f"Inc42 funding ${f['inc42_2021']:.0f}bn (2021) -> ${f['inc42_2023']:.0f}bn (2023), {pct(f['inc42_2021'], f['inc42_2023']):.0f}%; global VC ${f['vc22']:.0f}bn -> ${f['vc23']:.0f}bn ({pct(f['vc22'], f['vc23']):.0f}%); 37,264 startup layoffs (Inc42 tracker to Mar 2024)",
                     estimated="Large negative for startup hiring; IT services effect confounded by over-hiring correction", short="Strongly negative", long="Persistent (funding did not recover with 2024-25 easing)",
                     mnc="Big Tech cost cuts; VC retrenchment", policy="RBI hikes 2022-23", corp="Startup layoffs; delayed onboarding of 2022 offers",
                     employment="Cost of capital -> funding -> startup hiring", intl_sectors="VC, US tech", quality="A (FRED); B (Crunchbase); C (Inc42)"),
        "GE13": dict(occupations="VLSI verification, EDA software, embedded", observed="Not verified with primary data", estimated="Small niche positive",
                     short="Neutral", long="Mildly positive", mnc="Design-centre diversification", policy="ISM 1.0 (Dec 2021)", corp="Design GCC expansion (later 15-22% demand fall in FY25-26)",
                     employment="Geopolitics -> design relocation -> niche jobs", intl_sectors="Semiconductors", quality="None primary (LOW)"),
        "GE14": dict(occupations="Junior coding, testing, BPM; AI/ML engineers", observed=f"NASSCOM FY26 revenue +6.1% vs headcount +2.3%; global AI VC ${f['aivc22']:.0f}bn (2022) -> ${f['aivc25']:.0f}bn (2025); Naukri AI/ML +29% in 2026 while IT flat",
                     estimated="Lower entry-level headcount per $ revenue; demand shift to AI skills", short="Mixed", long="Structural decoupling of hiring from revenue (not yet established beyond 2 years)",
                     mnc="Enterprise AI adoption; 'Human + AI' delivery", policy="IndiaAI Mission (2024)", corp="Pyramid reshaping; AI revenue >10% at TCS and Infosys (Q2 FY27)",
                     employment="Automation of junior tasks; new AI roles concentrated in experienced bands", intl_sectors="Software, AI labs, cloud", quality="A (Naukri); B (NASSCOM, Crunchbase, press)"),
        "GE15": dict(occupations="Startup engineering", observed="Not verified", estimated="Marginal", short="Negative (brief)", long="Negligible",
                     mnc="Banking stress", policy="None", corp="None", employment="Credit stress", intl_sectors="US regional banks", quality="None primary"),
        "GE16": dict(occupations="Freshers in IT services; product-company India R&D", observed=f"Top-3 Indian IT net change FY24 {f['top3_fy24']:,.0f}; NASSCOM net additions FY24 {f['nass_na_fy24']:,.0f} vs FY22 {f['nass_na_fy22']:,.0f}",
                     estimated="Fewer onboarding slots; delayed joining", short="Negative", long="Contributed to the FY24 volume break",
                     mnc="Big Tech layoffs; vendor consolidation", policy="None", corp="First multi-firm headcount declines in ~two decades (FY24)",
                     employment="Client cost-cutting -> lower discretionary demand -> hiring cuts", intl_sectors="US tech", quality="B (Crunchbase, BQ Prime, Business Standard)"),
        "GE17": dict(occupations="Startup engineering", observed=f"Inc42 India funding ${f['inc42_2024']:.0f}bn (2024), ${f['inc42_2025']:.0f}bn (2025) despite easing",
                     estimated="Little or no revival effect", short="Weak", long="Weak", mnc="Capital concentrated in US AI megadeals", policy="RBI cut repo 6.50 -> 5.25 (2025)",
                     corp="Selective hiring", employment="Easing did not transmit to Indian startup hiring", intl_sectors="VC", quality="A (FRED); C (Inc42)"),
        "GE18": dict(occupations="IT for export manufacturers; little direct CS effect", observed="Not quantified", estimated="Small indirect negative (uncertainty)",
                     short="Negative (uncertainty)", long="Unclear", mnc="Sourcing diversification", policy="Trade negotiations", corp="Merchandise exporters cut costs",
                     employment="Goods tariffs do not apply to services; uncertainty channel", intl_sectors="Merchandise trade", quality="C (Al Jazeera timeline)"),
        "GE19": dict(occupations="Onsite consultants; Indian graduates seeking US jobs", observed=f"Top-6 Indian IT H-1B registrations {f['h1b26']:,.0f} (FY2026 cap) -> {f['h1b27']:,.0f} (FY2027 cap)",
                     estimated="Fewer US-route jobs; possible offshore substitution", short="Negative for US route", long="Offshore/GCC shift (hypothesis)",
                     mnc="US clients and firms rely more on offshore and local hiring", policy="Diplomatic engagement; no Indian policy response verified", corp="Cut H-1B filings by 92%",
                     employment="Visa cost -> onsite-to-offshore substitution", intl_sectors="US IT services", quality="C (ET analysis via Business Today); legal status contested (see contradictions register)"),
        "GE20": dict(occupations="All offshore services roles", observed="None (proposal)", estimated="Potentially large if enacted", short="Uncertainty", long="Unknown",
                     mnc="Unknown", policy="None", corp="None", employment="Tax on offshore payments -> demand loss", intl_sectors="US clients", quality="None (status unverified)"),
        "GE21": dict(occupations="Indirect", observed="Not quantified", estimated="Reduced uncertainty", short="Mildly positive", long="Unknown (deal not in force)",
                     mnc="Sourcing decisions pending", policy="Interim trade agreement (14 Dec 2026)", corp="None verified", employment="Sentiment", intl_sectors="Trade", quality="B/C (Al Jazeera)"),
        "GE22": dict(occupations="Economy-wide; Gulf-facing IT/BPM", observed="India CPI 6.1% (Oct 2026); RBI repo 5.25 -> 6.00 (Oct-Dec 2026)", estimated="Headwind for 2027 startup hiring (projection)",
                     short="Negative", long="Depends on Hormuz reopening (IMF assumes Mar 2027)", mnc="Gulf client disruption", policy="RBI hikes Oct and Dec 2026",
                     corp="No verified IT hiring response", employment="Inflation -> rates -> funding/budgets", intl_sectors="Energy, shipping", quality="A (RBI, FRED); B (World Bank blog)"),
        "GE23": dict(occupations="Early-stage startup engineering", observed="Tracxn India funding Jan-Sep 2026 +7% in value but -38% in rounds; seed -37%",
                     estimated="Fewer new startups hiring freshers in 2027 (projection)", short="Negative for early stage", long="Unknown",
                     mnc="Risk aversion outside AI", policy="RBI tightening", corp="Investor selectivity", employment="Cost of capital -> seed funding -> new-firm hiring",
                     intl_sectors="VC", quality="A (Fed, FRED); C (Tracxn via press)"),
        "GE24": dict(occupations="Data-centre ops, cloud, AI engineering; few CS fresher roles per $", observed="Gartner 2026 IT spending ~+14%; NASSCOM FY26 +6.1%; India DC capacity ~1.8-1.9 GW",
                     estimated="Weak elasticity of Indian services hiring to headline IT spend", short="Mixed", long="Positive for AI/cloud niches",
                     mnc="Hyperscaler capex ~$650-725bn (2026)", policy="Budget 2026-27 data-centre tax holiday", corp="AI services revenue growth",
                     employment="Spending concentrated in hardware, not labour-intensive services", intl_sectors="Semiconductors, data centres", quality="A/B (Gartner, KPMG); C (capex press)"),
        "GE26": dict(occupations='Campus recruits; IT services (all levels)', observed='Recruitment paused at large IT firms in 2009; joining dates deferred', estimated='Strongly negative for about a year; not counted', short='Strongly negative', long='Faded by 2010-11', mnc='Banks cut IT budgets', policy='Not researched', corp='Paused hiring; deferred joining', employment='Client budget cuts -> campus hiring paused', intl_sectors='Banking', quality='B (Business Standard)'),
        "GE27": dict(occupations='IT services (UK accounts)', observed='Not quantified', estimated='Small negative (judgement)', short='Slightly negative', long='Unclear', mnc='UK clients delayed large projects', policy='UK-India trade deal came into force in July 2026', corp='Contracts renegotiated after the pound fell', employment='Slower deals -> fewer project starts', intl_sectors='UK banking and public sector', quality='B (NASSCOM)'),
        "GE28": dict(occupations='Chip design and verification; mostly electronics engineers', observed='Not quantified for CS graduates', estimated='Small', short='Neutral', long='Slightly positive for niche roles', mnc='Chip users looked for new suppliers', policy='Semicon India programme, Dec 2021', corp='Chip units announced from 2023', employment='Supply diversification -> Indian chip projects', intl_sectors='Cars, electronics', quality='A (US Commerce Department, read through search results)'),
        "GE29": dict(occupations='AI governance, testing and compliance', observed='Not quantified', estimated='Small positive, mostly for experienced staff', short='Neutral', long='Slightly positive', mnc='Firms selling in the EU set up AI compliance work', policy='None specific', corp='Compliance services', employment='Regulation -> compliance demand', intl_sectors='All sectors using AI in the EU', quality='A (European Commission)'),
        "GE30": dict(occupations='Junior developers and testers (negative); AI engineers (positive)', observed='Not measured for India; US firms that adopted AI employ about 9% fewer juniors than similar firms', estimated='Negative for routine junior work; size unknown in India', short='Negative for routine junior roles', long='Unclear', mnc='Clients expect faster delivery', policy='IndiaAI Mission, 2024', corp='Firms hire for AI skills and need fewer people for routine code', employment='Automation of routine tasks -> fewer junior openings per project', intl_sectors='Software', quality='B (JetBrains survey; Harvard study)'),
        "GE25": dict(occupations="All export-oriented IT/BPM/GCC roles", observed="INR avg 73.9 (2021) -> 94.0 (2026, partial)", estimated="Supports offshore cost competitiveness",
                     short="Positive for exporters", long="Positive for GCC arbitrage", mnc="More offshoring at lower USD cost", policy="RBI FX management", corp="Margin tailwind",
                     employment="Cost arbitrage -> offshore demand", intl_sectors="FX", quality="A (FRED)"),
    }


EXTRA_EVENTS = [
    # India / sectoral / measurement events drawn from the notes
    dict(event_id="IE01", event="Indian IT services headcount contraction (FY24)", date_or_period="2023-04 to 2024-03", origin="India", category="Corporate/labour market",
         scope="indian", global_mechanism="Post-2022 client cost-cutting and over-hiring correction", indian_mechanism="TCS -13,249; Infosys -25,994; Wipro -24,516; HCLTech +1,537",
         indian_sectors_affected="IT services", occupations="Freshers and mid-level delivery staff", positive="Utilisation rose (Infosys 77% -> 82%)", negative="First multi-firm declines in ~two decades; offer delays",
         observed="TCS+Infosys+Wipro net change -63,759 (FY24)", estimated="Volume regime change", evidence="Entrepreneur India; Business Standard; BQ Prime; The Register",
         url="https://india.entrepreneur.com/news-and-trends/indian-it-majors-lost-over-63000-employees-in-fy24/473004", quality="B", confidence="HIGH",
         short="Strongly negative", long="Ended near-automatic net additions at the largest firms", alt="Over-hiring in FY22; utilisation optimisation; GenAI was too early to explain FY24"),
    dict(event_id="IE02", event="Indian IT hiring boom and attrition spike", date_or_period="2021-04 to 2022-09", origin="India", category="Corporate/labour market", scope="indian",
         global_mechanism="Global digital demand + liquidity", indian_mechanism="Record net additions; attrition above 22% (FY22)", indian_sectors_affected="IT services, GCCs, startups",
         occupations="Freshers, software engineers", positive="Peak fresher intake; salary rises for laterals", negative="Over-hiring later reversed",
         observed="NASSCOM net additions 450,000 (FY22); TCS +103,546 and Infosys +54,396 (FY22, derived from levels)", estimated="Cyclical spike, not a durable regime",
         evidence="Business Standard (NASSCOM FY22); The Register (attrition); StockAnalysis (headcounts)", url="https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html",
         quality="B/C", confidence="HIGH", short="Strongly positive", long="Reversed by FY24", alt="Pandemic catch-up demand"),
    dict(event_id="IE03", event="Revenue-headcount decoupling and AI-skewed demand", date_or_period="2025-04 to 2026-12", origin="India/Global", category="Technology/labour market", scope="indian",
         global_mechanism="Enterprise and agentic AI adoption", indian_mechanism="Revenue grows faster than headcount; AI/ML postings grow while IT postings flat",
         indian_sectors_affected="IT services, GCCs", occupations="Junior developers/testers (negative); AI/ML engineers (positive)", positive="AI/ML roles +29% (2026)", negative="IT postings flat; IT -5% YoY Oct-Nov 2026",
         observed="NASSCOM FY26 revenue +6.1%, headcount +2.3%; Naukri 2026 AI/ML +29%, IT flat, freshers (all sectors) +8%", estimated="Structural decoupling (not yet established beyond 2 years)",
         evidence="Kotak Neo/NASSCOM; NewKerala/ANI (Naukri)", url="https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm", quality="A/B",
         confidence="MODERATE", short="Mixed", long="Lower fresher intake per $ of revenue", alt="Weak client demand (CC growth 1.5-2.8%) independent of AI; pyramid optimisation predates GenAI"),
    dict(event_id="IE04", event="NASSCOM restatement of the industry base to include GCCs", date_or_period="2025-02 (SR2025)", origin="India", category="Measurement break", scope="indian",
         global_mechanism="n/a", indian_mechanism="Headcount 5.43M (FY24 original) -> 5.8M (FY25 restated); revenue FY25 $282.6bn -> $297bn (revised)", indian_sectors_affected="All NASSCOM series",
         occupations="n/a", positive="Better coverage of GCCs", negative="Breaks the time series; invites double counting",
         observed="Jump of ~370k in FY25 level is mostly restatement, not hiring", estimated="n/a", evidence="NASSCOM community pages (seen in search results); YourStory; Wikipedia (C)",
         url="https://community.nasscom.in/communities/nasscom-insights/rewiring-growth-changing-tech-landscape-strategic-review-2024?page=14", quality="B/C", confidence="HIGH",
         short="Measurement only", long="FY25+ not comparable with FY24 and earlier", alt="n/a"),
    dict(event_id="IE05", event="EdTech boom and collapse (incl. Byju's)", date_or_period="2020 to 2024", origin="India", category="Sectoral", scope="sectoral",
         global_mechanism="Pandemic demand + liquidity, then normalisation and tightening", indian_mechanism="Funding collapse; mass layoffs", indian_sectors_affected="EdTech",
         occupations="Engineers, sales", positive="Temporary entry channel 2020-22", negative=">7,000 edtech layoffs in 2022; 14,816 edtech layoffs in Inc42 tracker",
         observed="EdTech funding $4.7bn (2021) -> $0.28bn (2023) (Inc42)", estimated="Loss of a fresher channel", evidence="Inc42; TechCrunch",
         url="https://inc42.com/buzz/from-talent-wars-to-mass-layoffs-shutdowns-edtech-startups-fire-7000-employees-in-2022/", quality="B", confidence="HIGH",
         short="Strongly negative (2022-24)", long="Smaller sector", alt="School reopening; governance failures at Byju's"),
    dict(event_id="IE06", event="Real-money gaming ban (Promotion and Regulation of Online Gaming Act)", date_or_period="2025-08", origin="India", category="Policy/sectoral", scope="sectoral",
         global_mechanism="n/a", indian_mechanism="Ban on RMG business model", indian_sectors_affected="Gaming", occupations="Backend, data, product engineers",
         positive="None for RMG; small casual-games market ($1.0-1.5bn)", negative="MPL ~300 of 500 India staff cut; Gameskraft 400+; Games24x7/Baazi ~50% (unconfirmed)",
         observed="Company-level layoffs (see notes); 2 lakh 'at risk' is an industry claim, not a count", estimated="Several thousand CS-relevant roles lost (judgement)",
         evidence="Entrepreneur/Reuters; Outlook Respawn; Business Standard", url="https://india.entrepreneur.com/en-in/news-and-trends/mpl-to-cut-60-of-india-workforce-after-online-paid-gaming/496574",
         quality="B/C", confidence="MODERATE", short="Strongly negative (sector)", long="Sector shrinks", alt="RMG was already under tax pressure (28% GST, 2023)"),
    dict(event_id="IE07", event="GCC expansion", date_or_period="FY2019 to FY2026", origin="India/Global", category="Corporate", scope="indian",
         global_mechanism="Multinationals in-source capabilities offshore", indian_mechanism="GCC count 1,700+ (FY24) -> 2,117 (FY26); employees 1.9M -> 2.36M",
         indian_sectors_affected="GCCs (BFSI largest), ER&D", occupations="SWE, data, QA, cloud, cyber (experience-skewed)", positive="Largest growing channel; higher pay",
         negative="Demand skewed to 4-12 years' experience (~56%); GCC tech demand -3.5% in Q2 FY27 (Quess)",
         observed="GCC employees 1.9M (FY24) -> 2.36M (FY26), ~11% a year", estimated="Partial offset to IT-services fresher decline", evidence="NASSCOM-Zinnov via Business Today; Quess",
         url="https://www.businesstoday.in/technology/news/story/the-big-boom-how-indias-gcc-story-hits-2030-target-4-years-early-530265-2026-05-07", quality="A/B (snippet for FY24)", confidence="MODERATE", short="Positive", long="Positive",
         alt="Counting conventions differ (2,117 parents vs 3,728 units; Quess 3.025M)"),
    dict(event_id="IE08", event="India Semiconductor Mission 1.0 and 2.0", date_or_period="2021-12 and 2026-07", origin="India", category="Industrial policy", scope="indian",
         global_mechanism="Supply-chain diversification", indian_mechanism="Fab/OSAT subsidies; DLI design scheme; ISM 2.0 outlay Rs 1,27,500 crore",
         indian_sectors_affected="Semiconductors", occupations="VLSI/verification (ECE-dominated); ~35% software in design GCCs", positive="Niche design/verification roles",
         negative="Design-GCC demand fell 15-22% (FY25-26); training 85,000 engineers adds supply", observed="Design-GCC open positions 3,760 (May 2024) -> 3,181 (Mar 2025)",
         estimated="Small for mainstream CS", evidence="News on AIR; AIR/MeitY; Entrepreneur India (Careernet)", url="https://newsonair.gov.in/govt-approves-semiconductor-mission-2-0-to-strengthen-manufacturing-self-reliance-meity/",
         quality="A/B", confidence="LOW", short="Neutral", long="Mildly positive for niche roles", alt="Global semiconductor cycle"),
    dict(event_id="IE09", event="RBI 2026 tightening", date_or_period="2026-10 to 2026-12", origin="India", category="Monetary", scope="indian",
         global_mechanism="Oil shock inflation; Fed hikes", indian_mechanism="Repo 5.25 -> 5.50 (Oct) -> 6.00 (Dec 2026)", indian_sectors_affected="Startups, interest-sensitive sectors",
         occupations="Startup engineering", positive="Inflation control", negative="Costlier domestic capital", observed="Repo +75bp in Q3 FY27", estimated="Headwind for 2027 startup hiring (projection)",
         evidence="RBI Monetary Policy Statement 4 Dec 2026", url="https://www.rbi.org.in/scripts/FS_PressRelease.aspx?fn=2752&prid=64116", quality="A", confidence="MODERATE",
         short="Negative", long="Unknown", alt="Global VC trends dominate Indian startup funding more than domestic rates"),
    dict(event_id="IE10", event="PLFS revamp (monthly CWS estimates) and new GDP/CPI bases", date_or_period="2025-01 to 2026", origin="India", category="Measurement break", scope="indian",
         global_mechanism="n/a", indian_mechanism="PLFS monthly CWS from 2025; GDP base 2022-23; CPI base 2024=100", indian_sectors_affected="Statistics",
         occupations="n/a", positive="Higher-frequency data", negative="Series breaks vs usual-status annual PLFS and old bases", observed="n/a", estimated="n/a",
         evidence="MoSPI bulletins and press notes", url="https://www.mospi.gov.in/uploads/release_calendar/1796035887893_Press_Note_on_GDP_Estimates_for_Q2_2026-27.pdf",
         quality="A", confidence="HIGH", short="Measurement only", long="Comparability limits", alt="n/a"),
    dict(event_id="IE11", event="H-1B wage-weighted lottery", date_or_period="2026-02-27", origin="United States", category="Policy/immigration", scope="global",
         global_mechanism="Selection weighted by wage level (1-4 entries)", indian_mechanism="Entry-level (Level I) Indian graduates disadvantaged", indian_sectors_affected="US-route jobs; IT services onsite",
         occupations="Fresh graduates seeking US jobs", positive="May favour offshore delivery", negative="Fewer US entry-level opportunities", observed="Rule in force from FY2027 cap season",
         estimated="Not quantified", evidence="USCIS bulletin", url="https://content.govdelivery.com/accounts/USDHSCIS/bulletins/406da02", quality="A", confidence="MODERATE",
         short="Negative for US route", long="Offshore shift (hypothesis)", alt="Weak US tech labour market reduces demand anyway"),
    dict(event_id="IE12", event="AI share prices fall (Nov 2026)", date_or_period="2026-11", origin="United States", category="Financial/technology", scope="global",
         global_mechanism="AI valuations reprice; Nasdaq ~-12% from October high", indian_mechanism="RBI names 'repricing of AI stock valuations' as a global risk",
         indian_sectors_affected="AI startups, product firms", occupations="AI/ML engineers at startups", positive="None", negative="Possible capex cuts in 2027 (scenario risk)",
         observed="Nasdaq correction (D-grade relay); RBI statement (A)", estimated="Conservative-scenario trigger only",
         evidence="RBI policy statement, 4 Dec 2026, lists a repricing of AI stock valuations as a global risk. The size of the fall comes from a weak source",
         url="https://www.rbi.org.in/scripts/FS_PressRelease.aspx?fn=2752&prid=64116", quality="A (RBI risk statement); D (size of the fall)",
         confidence="INSUFFICIENT EVIDENCE", short="Uncertain", long="Unknown", alt="Ordinary valuation correction after rate hikes"),
    dict(event_id="IE13", event="Digital public infrastructure build-out (Aadhaar, UPI, Digital India)", date_or_period="2009 to 2016 onward", origin="India", category="Policy/infrastructure", scope="indian",
         global_mechanism="n/a", indian_mechanism="India Stack enables fintech and payments engineering", indian_sectors_affected="Fintech, banks, government IT",
         occupations="Backend/payments engineers", positive="Fintech demand; FY26 UPI 24,162 crore transactions", negative="Few direct government CS posts",
         observed="Transaction volumes (not jobs)", estimated="Positive but unquantified", evidence="India policy timeline (NPCI/YourStory; Wikipedia)", url="https://yourstory.com/2026/08/upi-completes-10-years-clocks-nearly-13000-fold-rise-transaction-volume",
         quality="B/C", confidence="LOW", short="Positive", long="Positive", alt="Smartphone and data-price diffusion"),
    dict(event_id='IE14', event='Satyam accounting fraud', date_or_period='2009-01 to 2009-04 (before the study period)', origin='India', category='Corporate', scope='indian', global_mechanism='n/a', indian_mechanism='One of the largest IT employers nearly collapsed', indian_sectors_affected='IT services', occupations='Freshers with offers', positive='None', negative='Joining dates deferred', observed='Satyam deferred joining for about 9,000 freshers from the 2007-08 batch', estimated='Not separable from the global crisis', evidence='Business Standard, Mar 2009', url='https://www.business-standard.com/article/companies/satyam-defers-joining-dates-of-9-000-freshers-109032400199_1.html', quality='B', confidence='MODERATE', short='Negative', long='Faded by 2010', alt='The company also blamed the global slowdown'),
    dict(event_id='IE15', event='Jio launches cheap 4G', date_or_period='2016-09-05', origin='India', category='Technology', scope='indian', global_mechanism='n/a', indian_mechanism='Data at about Rs 50 a GB put hundreds of millions online', indian_sectors_affected='Telecom, startups, payments, e-commerce', occupations='App, payments and backend engineers', positive='Demand for consumer apps and payments', negative='Telecom mergers and job losses in 2016-18', observed='About 40,000 telecom jobs lost in 2016-17 (industry estimate)', estimated='Positive for apps, negative for telecom; not quantified', evidence='Company release, 2 Sep 2016; CIEL estimate via Business Today', url='https://www.ril.com/sites/default/files/2023-01/Media-Release-JIO-02092016.pdf', quality='A/B', confidence='LOW', short='Mixed', long='Positive', alt='Cheaper phones and UPI arrived at the same time'),
    dict(event_id='IE16', event='Indian IT hiring slump of FY18', date_or_period='2017-04 to 2018-03', origin='India', category='Labour market', scope='indian', global_mechanism='Automation, US visa limits, slow client spending', indian_mechanism='Net additions at the four largest Indian IT firms fell by more than three-quarters', indian_sectors_affected='IT services', occupations='Freshers, testers, support staff', positive='Pushed firms to retrain staff', negative='Far fewer net jobs', observed='TCS added 7,775 people in 2017-18 against 33,380 the year before; NASSCOM expected 1.3-1.5 lakh industry jobs, down from its 1.7-1.8 lakh for FY17', estimated='A real but short break in hiring', evidence='The Wire (figures read through search results); Domain-b reporting NASSCOM', url='https://thewire.in/economy/employee-addition-by-indian-information-technologys-big-4-drops-over-76', quality='B', confidence='MODERATE', short='Strongly negative', long='Reversed by FY19-FY22', alt='Firms also used existing staff more fully, so the cause is mixed'),
    dict(event_id='IE17', event='IL&FS default and credit squeeze', date_or_period='2018-09', origin='India', category='Financial', scope='indian', global_mechanism='n/a', indian_mechanism='Non-bank lenders lost access to funding', indian_sectors_affected='Banking, fintech lending', occupations='Fintech engineers', positive='None', negative='Less credit for lenders and startups that lend', observed='Non-bank credit to business fell from Rs 11.60 to 9.34 trillion in FY19', estimated='Small for CS graduates', evidence='RBI annual report via Business Standard', url='https://www.business-standard.com/article/finance/nbfc-funding-to-commercial-sector-plunges-20-in-fy19-rbi-annual-report-119083000032_1.html', quality='B', confidence='LOW', short='Slightly negative', long='Faded', alt='Wider slowdown in 2019'),
    dict(event_id='IE18', event='Engineering colleges: ban on new ones, then lifted', date_or_period='2020 to 2023-03', origin='India', category='Education policy', scope='indian', global_mechanism='n/a', indian_mechanism='AICTE barred new engineering colleges, then lifted the ban and raised intake limits from 2023-24', indian_sectors_affected='Education', occupations='CS undergraduates', positive='More students can study CS', negative='Adds to graduate supply from 2027 onward', observed='Computer engineering enrolment rose from 9.35 lakh (2019-20) to 17.87 lakh (2023-24), mostly before the ban was lifted', estimated='Students admitted after the change graduate from 2027', evidence='Business Standard, Mar 2023; AISHE', url='https://business-standard.com/article/current-affairs/moratorium-on-new-engineering-tech-colleges-to-be-lifted-from-2023-aicte-123032301162_1.html', quality='B', confidence='HIGH', short='None on jobs yet', long='More competition among graduates', alt='Student demand for CS was already rising'),
    dict(event_id='IE19', event='Remote work made permanent for outsourcing firms', date_or_period='2020-11-05', origin='India', category='Policy', scope='indian', global_mechanism='Pandemic closed offices worldwide', indian_mechanism='Telecom rules changed to allow work from anywhere in India', indian_sectors_affected='IT services, BPO', occupations='All delivery roles', positive='Hiring from smaller cities; global remote roles', negative='Less in-person training for juniors', observed='Not measured', estimated='Not quantified', evidence='Department of Telecommunications via PIB', url='https://pib.gov.in/PressReleasePage.aspx?PRID=1670405', quality='A', confidence='LOW', short='Positive', long='Mixed', alt='Offices have since called staff back'),
    dict(event_id='IE20', event='Four labour codes take effect', date_or_period='2025-11-21', origin='India', category='Policy', scope='indian', global_mechanism='n/a', indian_mechanism='One year of service, down from five, now qualifies fixed-term staff for gratuity', indian_sectors_affected='All employers', occupations='Fixed-term and contract staff', positive='Better cover for fixed-term hires', negative='May make fixed-term hiring more common', observed='Not measured', estimated='Too early to tell', evidence='Business Today, Nov 2025', url='https://www.businesstoday.in/latest/policy/story/equal-pay-social-security-night-shift-protections-what-the-new-labour-codes-mean-for-indias-it-workforce-503321-2025-11-23', quality='B', confidence='LOW', short='Unclear', long='Unclear', alt='Detailed rules were still pending when the codes took effect'),
    dict(event_id='IE21', event='TCS announces about 12,000 job cuts', date_or_period='2025-07-27', origin='India', category='Corporate', scope='indian', global_mechanism='n/a', indian_mechanism='First large announced layoff at an Indian IT major', indian_sectors_affected='IT services', occupations='Mostly middle and senior staff', positive='None', negative='Signals that large IT firms are no longer lifetime employers', observed='12,261 planned; headcount fell 23,460 in FY26', estimated='Not a direct cut to freshers', evidence='Business Today', url='https://www.businesstoday.in/technology/news/story/tcs-slashing-jobs-this-year-ceo-krithivasan-says-ai-isnt-why-12000-employees-will-be-let-go-486518-2025-07-28', quality='B', confidence='MODERATE', short='Negative', long='Unclear', alt='The CEO said AI was not the reason'),
    # Forecast-period events (projected, not observed)
    dict(event_id="F01", event="Projected Fed hikes in 2027 (median end-2027 4.6%)", date_or_period="2027 (projected)", origin="United States", category="Monetary (projection)", scope="forecast",
         global_mechanism="Higher US rates", indian_mechanism="Tighter global funding; client budget pressure", indian_sectors_affected="Startups, IT services", occupations="Startup engineering; freshers",
         positive="None", negative="Funding headwind", observed="n/a (projection)", estimated="Input to conservative/base scenarios", evidence="Fed SEP 9 Dec 2026",
         url="https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20261209.pdf", quality="A", confidence="MODERATE", short="Negative", long="Unknown", alt="Projection may not materialise"),
    dict(event_id="F02", event="DPDP full obligations take effect", date_or_period="2027-05-13 (scheduled)", origin="India", category="Regulation (scheduled)", scope="forecast",
         global_mechanism="n/a", indian_mechanism="Compliance and privacy-engineering demand", indian_sectors_affected="Cybersecurity, consulting, BFSI", occupations="Security, privacy, data-governance roles",
         positive="Compliance hiring", negative="Compliance cost for startups", observed="n/a (scheduled)", estimated="Small positive", evidence="DPDP Rules 2025 via PIB; exact day reported as 12, 13 or 14 May",
         url="https://pib.gov.in/PressReleasePage.aspx?PRID=2190655", quality="A", confidence="LOW", short="Positive (niche)", long="Positive (niche)", alt="Deadline slippage"),
    dict(event_id="F03", event="IMF baseline: Strait of Hormuz reopening", date_or_period="2027-03 to 2027-10 (assumed)", origin="Middle East", category="Geopolitics (assumption)", scope="forecast",
         global_mechanism="Energy normalisation", indian_mechanism="Lower inflation; room for RBI to pause", indian_sectors_affected="Whole economy", occupations="Economy-wide",
         positive="Disinflation", negative="Downside if not realised", observed="n/a (assumption)", estimated="Base-case input", evidence="IMF WEO Oct 2026 via The Policy Edge",
         url="https://www.policyedge.in/p/indias-growth-forecast-holds-at-7-as-energy-shock-divides-global-outlook", quality="B", confidence="LOW", short="Positive if realised", long="Unknown", alt="Conflict persistence"),
]


def norm_conf(c: str) -> str:
    c = (c or "").strip().upper()
    if c.startswith("INSUFF"):
        return "INSUFFICIENT EVIDENCE"
    return c if c in CONFIDENCE_LEVELS else "INSUFFICIENT EVIDENCE"


def build():
    df = load_long()
    f = facts(df)
    enr = enrichment(f)
    ge = pd.read_csv(RAW_GLOBAL / "global_events.csv", dtype=str, keep_default_na=False)
    impact, trans = [], []
    for _, e in ge.iterrows():
        x = enr[e["event_id"]]  # every global event needs an entry in enrichment()
        conf = norm_conf(e["confidence"])
        if not e["source_url"] and conf in ("HIGH", "MODERATE"):
            conf = "LOW"
        scope = "global"
        impact.append(dict(
            event_id=e["event_id"], event=e["event"], date=e["date_or_period"], country_or_region=e["origin"],
            event_category=e["category"], event_scope=scope, global_mechanism=e["global_mechanism"],
            indian_mechanism=e["indian_mechanism"], affected_sectors=e["indian_sectors_affected"],
            affected_occupations=x.get("occupations", ""), positive_effects=e["positive_effects"],
            negative_effects=e["negative_effects"], observed_employment_impact=x.get("observed", "Not quantified"),
            estimated_impact=x.get("estimated", ""), evidence=e["evidence"], source_url=e["source_url"],
            evidence_quality=x.get("quality", ""), confidence=conf, short_term_impact=x.get("short", ""),
            long_term_impact=x.get("long", ""), alternative_explanations=e["alternative_explanations"]))
        trans.append(dict(
            event_id=e["event_id"], global_event=e["event"], country_or_region_of_origin=e["origin"],
            event_period=e["date_or_period"], international_economic_mechanism=e["global_mechanism"],
            international_sectors_affected=x.get("intl_sectors", ""), multinational_response=x.get("mnc", ""),
            indian_sectors_affected=e["indian_sectors_affected"], indian_policy_response=x.get("policy", ""),
            indian_corporate_response=x.get("corp", ""), employment_mechanism=x.get("employment", ""),
            undergraduate_cs_relevance=e["undergrad_cs_relevance"], positive_effects=e["positive_effects"],
            negative_effects=e["negative_effects"], evidence=e["evidence"], source_url=e["source_url"],
            confidence=conf, alternative_explanations=e["alternative_explanations"]))
    for x in EXTRA_EVENTS:
        impact.append(dict(
            event_id=x["event_id"], event=x["event"], date=x["date_or_period"], country_or_region=x["origin"],
            event_category=x["category"], event_scope=x["scope"], global_mechanism=x["global_mechanism"],
            indian_mechanism=x["indian_mechanism"], affected_sectors=x["indian_sectors_affected"],
            affected_occupations=x["occupations"], positive_effects=x["positive"], negative_effects=x["negative"],
            observed_employment_impact=x["observed"], estimated_impact=x["estimated"], evidence=x["evidence"],
            source_url=x["url"], evidence_quality=x["quality"], confidence=norm_conf(x["confidence"]),
            short_term_impact=x["short"], long_term_impact=x["long"], alternative_explanations=x["alt"]))
        if x["scope"] in ("global", "forecast") and x["origin"] not in ("India",):
            trans.append(dict(
                event_id=x["event_id"], global_event=x["event"], country_or_region_of_origin=x["origin"],
                event_period=x["date_or_period"], international_economic_mechanism=x["global_mechanism"],
                international_sectors_affected="", multinational_response="", indian_sectors_affected=x["indian_sectors_affected"],
                indian_policy_response="", indian_corporate_response="", employment_mechanism=x["indian_mechanism"],
                undergraduate_cs_relevance=x["occupations"], positive_effects=x["positive"], negative_effects=x["negative"],
                evidence=x["evidence"], source_url=x["url"], confidence=norm_conf(x["confidence"]),
                alternative_explanations=x["alt"]))
    # India policy timeline rows as Indian events (policy scope)
    pol = pd.read_csv(RAW_INDIA / "india_policy_timeline.csv", dtype=str, keep_default_na=False)
    for i, p in pol.reset_index().iterrows():
        unverified = "NOT VERIFIED" in p["date"]
        grade = p["source_grade"]
        conf = "LOW" if grade in ("A", "B") else "INSUFFICIENT EVIDENCE"
        if p["policy_id"].startswith("stat_"):
            conf = "HIGH" if grade == "A" else "MODERATE"
        impact.append(dict(
            event_id=f"IP{i + 1:02d}", event=p["policy"], date=p["date"], country_or_region="India",
            event_category="Policy" if not p["policy_id"].startswith("stat_") else "Measurement break",
            event_scope="indian", global_mechanism="n/a", indian_mechanism=p["objective"],
            affected_sectors=p["ministry"], affected_occupations="", positive_effects=p["cs_employment_relevance"],
            negative_effects="", observed_employment_impact=p["measured_outcomes"] or "Not measured",
            estimated_impact="Not quantified", evidence=p["measured_outcomes"] + ("; DATE NOT VERIFIED" if unverified else ""),
            source_url=p["source_url"], evidence_quality=grade, confidence=conf, short_term_impact="", long_term_impact="",
            alternative_explanations="Attribution of employment outcomes to a single policy is not established"))
    imp = pd.DataFrame(impact)
    tr = pd.DataFrame(trans)
    write_csv(imp, PROCESSED / "event_impact_matrix.csv")
    write_csv(tr, PROCESSED / "global_india_transmission_matrix.csv")
    print(f"event_impact_matrix: {len(imp)} rows; transmission matrix: {len(tr)} rows")
    return imp, tr


if __name__ == "__main__":
    build()
