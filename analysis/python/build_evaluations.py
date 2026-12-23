#!/usr/bin/env python3
"""Evaluation artifacts (brief §51-53). Honest and not inflated.

Writes
  evaluations/research_quality/research_quality_scorecard.md   (+ scorecard_scores.csv)
  evaluations/research_quality/key_findings_confidence.csv
  evaluations/source_quality/source_coverage_matrix.csv        (built by build_registry.py)
  evaluations/data_quality/data_quality_report.md
  evaluations/model_quality/model_evaluation_report.md
  evaluations/model_quality/forecast_backtesting.csv           (copy of data/forecasts/)
  evaluations/README.md                                        (plain-language guide)
  evaluations/research_limitations.md
  evaluations/unresolved_questions.md
  evaluations/contradictory_evidence_register.csv

The scorecard scores and finding ratings are defined ONCE here. The markdown
and the evaluation charts (make_charts.py) both read the CSVs written here.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (CUTOFF_TEXT, EVALS, FORECASTS, NOTES_DATA, NON_OBSERVATION_FILES, OUTPUTS, PROCESSED, REGISTRY, SCHEMA, TODAY_STR,
                    load_long, md_table, write_csv)

# ------------------------------------------------------------------------------------------------
# Scorecard: 1 = absent/poor, 2 = weak, 3 = adequate with clear gaps, 4 = good, 5 = meets the brief fully.
# ------------------------------------------------------------------------------------------------
SCORES = [
    # dimension, criterion, score, basis
    ("Source quality", "Primary-source coverage", 3, "{official_pct}% of {n_sources} distinct URLs are official/government/central-bank; {ab_pct}% of sources graded A or B; much company data reaches us through C-grade aggregators."),
    ("Source quality", "Global source coverage", 3, "IMF, FRED, World Bank, Crunchbase, Eurostat, NY Fed and Indeed are present; China, Japan and Korea are thin."),
    ("Source quality", "Indian source coverage", 4, "PLFS from the MoSPI API, AISHE 2012-13 to 2023-24, EPFO, RBI and DPIIT, plus filings for the largest IT firms. The AICTE dashboard and TCS's site could not be read directly."),
    ("Source quality", "Academic coverage", 2, "{n_academic} academic/independent sources, mostly US AI-labour papers; little Indian labour-economics literature."),
    ("Source quality", "Industry coverage", 4, "NASSCOM, Zinnov, Naukri, Xpheno, TeamLease, Quess, Gartner, Crunchbase and Tracxn are all represented."),
    ("Source quality", "Independent research coverage", 2, "Few independent Indian studies (Avanti Fellows PLFS tabulation, ILO-IHD); most numbers come from vendors or industry bodies."),
    ("Source quality", "Niche/community sources", 2, "Used sparingly and flagged grade D; no systematic Reddit, Glassdoor or Blind evidence."),
    ("Source quality", "Historical (2010-2015) sources", 2, "The 2010-2015 baselines are thin for every sector except macro and a few company series."),
    ("Source quality", "Source diversity", 3, "Many source types, but concentrated in Business Today, Business Standard and a few relays."),
    ("Source quality", "Independent corroboration", 2, "Most key labour figures rest on one relay of one primary (e.g. Xpheno 600k->120k, Q2 FY27 company headcounts)."),
    ("Data quality", "Completeness", 2, "Core Indian labour series have gaps (TCS FY13-16, FY19; NASSCOM FY17-18, FY20; no annual fresher series)."),
    ("Data quality", "Missingness handling", 4, "Gaps are kept as gaps, gap rows are retained and no interpolation is done anywhere."),
    ("Data quality", "Reliability", 3, "{n_a} grade-A observations (mostly macro), but the employment series are largely B/C; {n_d} grade-D rows are flagged."),
    ("Data quality", "Consistency", 3, "Units and status vocabularies are clean; cross-file restatements exist under different series IDs."),
    ("Data quality", "Comparability", 2, "Multiple breaks: NASSCOM GCC restatement, EUS->PLFS, PLFS CWS revamp, GDP/CPI rebasing, AICTE definitional families, Wipro rounding."),
    ("Data quality", "Definitions documented", 4, "Basis/definition notes are carried per row and per panel; definition families are never spliced."),
    ("Data quality", "Duplicates", 4, "{n_dup} exact duplicates removed with a log; {n_conflict} rows flagged as same-key value conflicts; stable obs_id."),
    ("Data quality", "Units", 4, "Units recorded per row; ranges stored as bounds rather than averaged."),
    ("Data quality", "Outliers", 3, "Suspect values flagged (Cognizant CY2012, AICTE placed > graduates), but there is no systematic outlier screen beyond the YoY z-scores in the data-quality report."),
    ("Data quality", "Temporal coverage", 3, "Macro, graduate supply and official unemployment cover most of 2010-2025; company fresher counts start in FY21."),
    ("Analytical quality", "Statistical assumptions", 3, "Assumptions are stated; small-N and autocorrelation caveats are attached to every test, but most are violated rather than satisfied."),
    ("Analytical quality", "Model suitability", 3, "Simple baselines dominate, as they should at this N; complex models are reported only where backtested."),
    ("Analytical quality", "Causal reasoning", 3, "No causal claims are made from regressions; alternative explanations are listed per event. No identification strategy exists."),
    ("Analytical quality", "Structural-break testing", 3, "Chow, growth-mean Chow, LS segmentation, CUSUM and before/after tests were run on {n_annual} annual series and 1 monthly series, with power caveats."),
    ("Analytical quality", "Forecast backtesting", 3, "Rolling-origin backtests against naive were run for {n_backtested} series; the scenario indicators themselves cannot be backtested."),
    ("Analytical quality", "Uncertainty quantification", 2, "Scenario intervals reflect only the assumption ranges and are narrower than the statistical intervals; the nominal 80% intervals under-cover in backtests."),
    ("Analytical quality", "Inflation adjustment", 2, "Real salary rests on 5-7 sparse nominal anchors of mixed grade; the 2026-27 CPI is IMF-projected."),
    ("Analytical quality", "Robustness checks", 2, "Some checks exist (growth-rate Chow, excluding 2020-21 in E2); there is no systematic sensitivity analysis of the scenario inputs."),
    ("Analytical quality", "Interpretation", 3, "Interpretation is cautious and tied to evidence grades; some judgement-based scenario bounds remain."),
    ("Reporting quality", "Sector coverage", 3, "18 sectors appear in the notes, but the quantitative layer covers IT services, GCCs, startups and macro; sector series are mostly single points."),
    ("Reporting quality", "International coverage", 3, "India is compared with 10 countries on ILO and World Bank definitions, 2010-2025, beside India's own official series. CS-specific international data is still missing."),
    ("Reporting quality", "Temporal separation", 4, "Observed, estimated and projected statuses are enforced; future-dated 'observed' rows are reclassified; a test guards the cut-off."),
    ("Reporting quality", "Positive and negative evidence", 4, "The event matrix carries both effects and alternative explanations for each event."),
    ("Reporting quality", "Forecast labelling", 5, "Every forecast row is status=projected (tested); charts use dashed lines and shading for projections."),
    ("Reporting quality", "Citation completeness", 4, "Every observation carries a URL and grade; the registry has one row per URL. Author and publication date are mostly not recorded."),
    ("Reporting quality", "Visualisation quality", 3, "Charts have titles, units, sources and status encoding; they have not been reviewed by a human."),
    ("Reporting quality", "Reproducibility", 4, "One command (run_all.py) rebuilds everything from raw; versions are pinned in requirements.txt; no R ports."),
    ("Reporting quality", "Limitations stated", 4, "There is a dedicated limitations file plus caveats in every output."),
]

FINDINGS = [
    # finding, confidence, basis, the same in plain words (used in the chart)
    ("India ICT services exports kept growing in 2010-2025 (~9% nominal CAGR, faster after 2020)", "HIGH",
     "World Bank WDI (A), 16 contiguous years",
     "India's tech service exports kept growing from 2010 to 2025"),
    ("FY24 brought the first multi-firm headcount decline at the top Indian IT firms in ~20 years (TCS+Infosys+Wipro -63,759)", "HIGH",
     "Several B-grade outlets consistent with company figures",
     "TCS, Infosys and Wipro shrank in FY24, a first in about 20 years"),
    ("Indian startup funding fell ~75% from its 2021 spike to 2023, back to about its 2017-2020 level (~$10-14bn), and has stayed there", "HIGH",
     "Inc42 and Tracxn agree on the direction and rough level",
     "Startup funding crashed after 2021 and has stayed low"),
    ("US software-development postings fell 73% from February 2022 to March 2025 and were still 64% below that peak in December 2026", "HIGH",
     "Indeed Hiring Lab (B), 83 monthly points (US, not India)",
     "US software job ads fell by almost three-quarters and are recovering slowly"),
    ("Industry revenue now grows ~2.5-3x faster than headcount (elasticity ~0.3-0.4, down from ~0.65-0.75 in FY22-23)", "MODERATE",
     "NASSCOM growth pairs (B); only 4 years; restatement break in FY25",
     "Tech revenue now grows much faster than the number of staff"),
    ("IT-services fresher intake fell roughly 60-80% from the FY22 peak and has been flat since FY25", "MODERATE",
     "Xpheno (C, method undisclosed; the FY26 figure was seen only in a search result) is consistent in direction with company data; the level is uncertain to +/-50%",
     "IT firms hire far fewer freshers than they did in FY22"),
    ("Computer engineering enrolment nearly doubled from 2019-20 (9.4 lakh) to 2023-24 (17.9 lakh), so graduate numbers will keep rising", "HIGH",
     "AISHE (A), 12 years; some of the rise may be better college coverage",
     "Computer engineering enrolment nearly doubled in four years"),
    ("People with advanced education are far more likely to be unemployed in India (13.5%) than in the US, UK or Germany (about 2.5-2.7%), 2024", "HIGH",
     "ILO harmonised surveys (A), same definition; all degrees, not CS only",
     "Graduates are jobless far more often in India than in the US or UK"),
    ("Freshers joining TCS, Infosys, Wipro and HCLTech fell 63% from FY22 (227,000) to FY26 (83,244)", "MODERATE",
     "Company figures via filings and press (A/B); TCS FY22 is disputed (C19), which would make it 59%; all degrees, not CS only",
     "Four big Indian IT firms hired 63% fewer freshers in FY26 than in FY22"),
    ("Mass-recruiter fresher CTC has been ~flat in nominal terms since 2008, a ~64-68% real decline at TCS by 2026", "MODERATE",
     "Direction HIGH (Infosys itself said Rs 3.25 lakh in 2015, A); the 2008 figure is one former fresher's account (C)",
     "Starting pay at the big recruiters lost over half its value since 2008"),
    ("GCCs are the main growth channel (1.9M -> 2.36M, FY24-FY26), but their demand is skewed to experienced hires", "MODERATE",
     "Zinnov-NASSCOM (B); Quess mix data (C)",
     "Global companies' India offices drive growth, but want experience"),
    ("AI/ML postings are rising (+29% in 2026) while IT-services postings are flat", "MODERATE",
     "Naukri JobSpeak (B); postings, not hires",
     "AI job ads are rising while IT services job ads are flat"),
    ("Young engineering graduates face high unemployment (~29-36% at ages 22-24 in PLFS tabulations)", "MODERATE",
     "PLFS unit-data tabulations (B) with small cells",
     "About a third of engineers aged 22 to 24 who want work have none"),
    ("Computer engineering graduates reach about 4.4 lakh in 2026-27 (range 3.7-4.5), up from 2.6 lakh in 2023-24", "MODERATE",
     "Most of these students are already enrolled; the method missed past years by about 11%, on 5 tests",
     "About 4.4 lakh computer engineers will graduate in 2026-27"),
    ("2027 base case: IT fresher hiring about flat to -10% (Xpheno basis ~107-121k in FY27)", "LOW",
     "Scenario arithmetic on C/D-grade anchors and company plans",
     "IT fresher hiring in FY27 will be flat or up to 10% lower"),
    ("2027 base case: NASSCOM net additions of ~70-115k in FY27 (vs 135k in FY26)", "LOW",
     "Elasticity x revenue scenarios; 4 elasticity points",
     "The tech industry will add 70,000 to 115,000 jobs in FY27"),
    ("US rate hikes caused the Indian startup funding collapse", "INSUFFICIENT EVIDENCE",
     "n<10 and no visible association (see econometrics E1); confounded by the 2021 bubble and AI concentration of VC; easing in 2024-25 did not revive funding",
     "US interest rates caused the startup funding crash"),
    ("GenAI is the main cause of the Indian entry-level hiring decline", "INSUFFICIENT EVIDENCE",
     "The decline started in 2022-23, before enterprise GenAI adoption. A World Bank study links AI to fewer entry-level job ads, but ads are not hires and it does not explain the first fall",
     "AI is the main reason fresher hiring fell in India"),
    ("After ChatGPT, ads for entry-level jobs exposed to AI grew more slowly in South Asia (mostly India); ads for senior jobs did not", "MODERATE",
     "World Bank comparison on 28 million ads, 2020-2025 (A). Ads, not hires; ads that need a degree show no change, which pulls the other way",
     "After ChatGPT, beginner job ads fell in work AI can do"),
    ("At the 23 IITs, the share of registered students who were placed fell from 80.5% (2021-22) to 72.7% (2024-25), because more students registered", "MODERATE",
     "Each IIT's own reply to a question in Parliament (B); they count differently, so the trend is safer than the level",
     "A smaller share of IIT students get placed than in 2021-22"),
]

CONTRADICTIONS = [
    dict(id="C01", topic="IT fresher hiring level and trend",
         claim_a="IT-sector fresher hiring fell from ~600,000 (FY22) to ~120,000 (FY25), -80%", source_a="Xpheno via Business Today, 21 Mar 2026", grade_a="B",
         claim_b="Company figures for six firms: 85,529 in FY25 and 90,894 in FY26; TeamLease 2.3 lakh (FY23) -> 1.6 lakh engineering freshers; NASSCOM FY22 net hiring 450k (all roles); a podcast cites 'net IT hiring ~230k' for FY22",
         source_b="Company disclosures via BT/Outsource Accelerator; TeamLease via AIM; NASSCOM via Business Standard", grade_b="B/C",
         nature="definition (gross intake vs net additions vs engineering jobs); undisclosed method; scope ('IT sector')",
         explanation="A gross intake of 600k alongside 450k net additions is internally plausible at FY22 attrition (>22%). A sector total of 120k in FY25 leaves only ~30-40k for all non-top-5 employers, which looks low. The FY22 level is not corroborated bottom-up because FY22 company fresher counts were not retrieved.",
         status="unresolved", treatment="Both kept side by side in fresher_hiring_estimates.csv; forecasts run separately on the Xpheno and HAN definitions; no single series chosen",
         confidence="MODERATE for direction (large fall); LOW for levels"),
    dict(id="C02", topic="NASSCOM FY25 revision and GCC restatement",
         claim_a="FY25 revenue $282.6bn; FY24 headcount 5.43M; FY25 exports $224.4bn (first published)", source_a="NASSCOM SR2025 via Wikipedia / Business Insider", grade_a="C/B",
         claim_b="FY25 revenue revised to $297bn; headcount 5.8M on a base restated to include GCCs; exports ~$233bn on the revised basis; FY25 net additions 133k only from a grade-D reader guide",
         source_b="NASSCOM SR2026 via YourStory / Kotak Neo; MediaVault (D)", grade_b="B (D for net additions)",
         nature="methodology/base change (restatement), not new activity",
         explanation="The ~370k jump in FY25 employment is mostly restatement. Revenue and exports were revised upward in SR2026. Pre- and post-revision values are not comparable.",
         status="explained (method change); FY25 net additions unverified",
         treatment="Panels carry a basis column; CAGR/YoY never cross the break; FY25 net additions flagged grade D; GCCs never added to NASSCOM",
         confidence="HIGH that a break exists"),
    dict(id="C03", topic="BFSI GCC headcount",
         claim_a="~190 BFSI GCCs employ ~540,000 (a quarter of GCC staff)", source_a="Quess BFSI GCC Talent Report 2025 via YourStory", grade_a="B",
         claim_b="BFSI is the largest GCC segment with 755,000 staff within 3.025M total across 2,500 GCCs", source_b="Quess India GCC Landscape 2026 via CXOToday", grade_b="B",
         nature="different editions, coverage and counting (Quess 2,500 GCCs / 3.025M vs Zinnov-NASSCOM 2,117 / 2.36M)",
         explanation="A +40% jump in a year is implausible as hiring; the coverage of the GCC universe changed between editions, and Quess's total exceeds Zinnov-NASSCOM's by ~0.66M.",
         status="unresolved", treatment="Not used quantitatively; Zinnov-NASSCOM totals used for the GCC forecast with a counting-convention caveat",
         confidence="LOW for any BFSI GCC level"),
    dict(id="C04", topic="Semiconductor workforce size",
         claim_a="India has ~20% of the world's semiconductor design workforce; ~85,000 design engineers being trained (target framed first as 'by 2025', later as 10-year)", source_a="MeitY Secretary via AIR News; PIB (45,000+ enrolled)", grade_a="A",
         claim_b="~2.2 lakh design professionals by FY26 (AIM); 100-125k IC design professionals (Entrepreneur); >35,000 'engaged in chip design' (AIM); ~150,000 Indian engineers in the global industry (HCLTech)",
         source_b="AIM; Entrepreneur India; HCLTech", grade_b="C",
         nature="definition (design vs whole industry; India-based vs global diaspora); training targets vs employment",
         explanation="The figures measure different populations and span a ~6x range; the 85,000 figure is a training (supply) target, not employment.",
         status="unresolved", treatment="No semiconductor workforce series built; qualitative only",
         confidence="INSUFFICIENT EVIDENCE for a level"),
    dict(id="C05", topic="H-1B $100,000 fee legal status",
         claim_a="Fee upheld by a court (Dec 2025)", source_a="Fortune", grade_a="B",
         claim_b="Vacated by D. Mass. 8 Jun 2026, stayed 12 Jun, First Circuit action 24 Jul 2026 kept it blocked (accounts differ); separate snippets: re-proposed via rulemaking, 'extended till Sept 2027'",
         source_b="Foley & Lardner (B); Jurist (D, seen only in a search result); global-macro stream snippets (unverified)", grade_b="B/unverified",
         nature="separate cases, fast-moving litigation, and snippets not read in full",
         explanation="Different cases and dates; the research streams disagree on the current state.",
         status="unresolved", treatment="Treated as a scenario wildcard (optimistic: permanently struck down); top-6 H-1B registration fall (-92%) used as the observed effect",
         confidence="LOW"),
    dict(id="C06", topic="IMF India growth: fiscal vs calendar basis",
         claim_a="India 7.0% in FY26-27 and FY27-28 (fiscal-year basis), WEO Oct 2026", source_a="IMF WEO via The Policy Edge; IMF DataMapper", grade_a="A/B",
         claim_b="7.4% (2026) and 7.0% (2027) calendar basis; July vintage 6.4% (2026) / 6.7% (2027)", source_b="Times of Oman, Moneylife (C); Business Today (B)", grade_b="B/C",
         nature="period basis (FY vs CY) and vintage", explanation="IMF reports India on a fiscal-year basis; press converts or quotes earlier vintages.",
         status="explained", treatment="IMF India rows flagged FY-basis in macro_india_annual.csv; the deflator extension notes the FY/CY mismatch",
         confidence="HIGH that it is a basis issue"),
    dict(id="C07", topic="'Rs 1.25 lakh crore Google' figure",
         claim_a="Google's India AI/data-centre investment quoted as Rs 1.25 lakh crore", source_a="Secondary coverage (not primary)", grade_a="C",
         claim_b="Google states only USD 15bn; at the 2026 average of ~94 INR/USD that is ~Rs 1.4 lakh crore (Rs 1.25 lakh crore implies ~83/USD). Rs 1.25 lakh crore is ALSO the Finance Ministry panel figure for ISM 2.0 (approved outlay Rs 1,27,500 crore)",
         source_b="Google statement (per notes); News on AIR / Business Today (ISM 2.0)", grade_b="A/B",
         nature="currency conversion at an unstated rate; possible conflation with the ISM 2.0 figure",
         explanation="The INR figure could not be confirmed from a primary source and coincides with an unrelated semiconductor outlay.",
         status="unresolved", treatment="Not used; only USD 15bn cited", confidence="INSUFFICIENT EVIDENCE"),
    dict(id="C08", topic="Quess figures",
         claim_a="FY27 IT fresher hiring 115-135k; 'record low ~110,000' the year before", source_a="Attributed to Quess (primary not located)", grade_a="D",
         claim_b="Quess: overall FY27 hiring +12-15% vs early-FY27 demand ~-8%; GCC universe 2,500 / 3.025M vs Zinnov-NASSCOM 2,117 / 2.36M",
         source_b="Deccan Herald (D, seen only in a search result); CXOToday (C)", grade_b="C/D",
         nature="unverified attribution; internally inconsistent projections; different GCC universe",
         explanation="The fresher range cannot be traced to a Quess publication. It coincides with this project's base-case range, which is NOT evidence for it.",
         status="unresolved", treatment="Kept in the estimates file flagged UNVERIFIED; excluded from all model inputs", confidence="INSUFFICIENT EVIDENCE"),
    dict(id="C09", topic="Wheebox employability comparability",
         claim_a="BE/BTech 'employability' rose from ~47% (2021) to 70-72% (2025-26); CS 80% (2026)", source_a="Wheebox India Skills Report", grade_a="B",
         claim_b="IT fresher hiring fell 60-80% and PLFS shows ~29-36% unemployment for engineering graduates aged 22-24; AMCAT says 80% 'unemployable' (2019)",
         source_b="Xpheno (C); PLFS tabulations (B); Aspiring Minds (B)", grade_b="B/C",
         nature="test score vs employment outcome; self-selected and changing samples (300k -> 650k); test changes between editions",
         explanation="Wheebox measures performance on a voluntary online test, not employment; the series is not comparable across editions.",
         status="explained (not comparable)", treatment="Not used as a labour-market indicator; shown only with a caveat",
         confidence="HIGH that it is not an employment measure"),
    dict(id="C10", topic="Unverified report of a leadership change at Nvidia (Nov 2026)",
         claim_a="One research stream reported that Nvidia's chief executive had left. UNVERIFIED: the filing it cites was not opened by this project", source_a="current-2026 research stream citing an SEC 8-K URL and TechCrunch", grade_a="A/B as cited, unverified",
         claim_b="No other research stream (global macro, AI automation, sectors) mentions it; a 'Nvidia -48%' report (Decrypt) conflicts with the -12% figure",
         source_b="Absence of corroboration across streams; Decrypt", grade_b="-",
         nature="single-source claim", explanation="Found by only one research stream; this project did not open the filing itself.",
         status="unresolved - SINGLE-SOURCE, UNVERIFIED", treatment="Used only as a named conservative-scenario risk, never as an input; event IE12 rated INSUFFICIENT EVIDENCE",
         confidence="INSUFFICIENT EVIDENCE"),
    dict(id="C11", topic="TCS fresher numbers",
         claim_a="TCS FY27 ~25,000 campus offers (B, Business Today); 'more than 40,000 a year' over FY24-FY26", source_a="Business Today citing Xpheno", grade_a="B",
         claim_b="Same 25k offers graded D in the outlook stream, alongside '~44,000 freshers in FY26'", source_b="Glorytecks blog", grade_b="D",
         nature="grading disagreement between streams; offers vs joiners", explanation="The two streams relay different secondary sources for the same figure.",
         status="partially resolved", treatment="Business Today (B) used; the 44k figure kept as a D-grade alternative", confidence="MODERATE"),
    dict(id="C12", topic="Top-5 H1 FY27 net additions",
         claim_a="H1 FY27 top-5 net additions 24,398 (article headline)", source_a="Lapaas Voice", grade_a="C",
         claim_b="Q1 +5,480 + Q2 +13,918 = 19,398; UnearthInsight 12-13k for all five combined; Masai: TCS alone ~24k freshers in H1", source_b="same article; AIM; Masai", grade_b="C",
         nature="arithmetic error; gross onboarding vs net additions", explanation="Gross fresher onboarding is being mixed with net headcount change.",
         status="resolved", treatment="19,398 used. Headcounts from filings give the same total: TCS +13,537, Infosys +3,948, HCLTech +3,158, Tech Mahindra +4,583, Wipro -5,828", confidence="HIGH"),
    dict(id="C13", topic="Naukri fresher signals",
         claim_a="Freshers (0-3 yrs, all sectors) +8% in 2026; Aug 2026 Naukri fresher index ~+15%", source_a="NewKerala/ANI (B); Glorytecks (D)", grade_a="B/D",
         claim_b="Oct-Nov 2026 freshers 'largely unchanged' or -0.5%; foundit fresher index ~-9% (Aug 2026); IT share of foundit fresher hiring 32% -> 24%",
         source_b="The Morning Voice (C); CareerIndia; Glorytecks (D)", grade_b="C/D", nature="different months, platforms and base periods",
         explanation="Postings indices from different platforms and windows; none measures hires.", status="unresolved",
         treatment="Base-case fresher growth centred slightly below zero for IT", confidence="LOW"),
    dict(id="C14", topic="Startup funding trackers",
         claim_a="Inc42: $12bn (2024), $11bn (2025)", source_a="Inc42", grade_a="C",
         claim_b="Tracxn: $12.7bn (2024), $10.5bn (2025); FY26 $11.7bn vs $10.9bn in another outlet", source_b="TechCrunch/Tracxn; Analytics Insight", grade_b="B/C",
         nature="tracker methodology and fiscal vs calendar year", explanation="Different deal inclusion rules.",
         status="explained", treatment="Trackers kept as separate indicators; the forecast uses the Tracxn basis", confidence="HIGH that the difference is methodological"),
    dict(id="C15", topic="AICTE placement data",
         claim_a="AICTE placements of 6.2 lakh BTech students (2021-22)", source_a="AICTE dashboard via Careers360", grade_a="C",
         claim_b="Placed exceeds graduates in Kerala, Telangana and Delhi (2021-22); placements jump 63% in one year; vacancy 16.36% vs fill rate 75.07%",
         source_b="Same dashboard; EducationPost", grade_b="C", nature="institution self-reporting; definitions",
         explanation="Self-reported placements are unreliable.", status="explained (data unreliable)",
         treatment="Only the 2012-13..2018-19 AICTE degree+diploma family used, as a descriptive ratio", confidence="LOW"),
    dict(id="C16", topic="PM-VBRY beneficiaries",
         claim_a=">60 lakh first-time employees registered", source_a="Angel One (EPFO data)", grade_a="C",
         claim_b="~70 lakh registered, ~10 lakh paid (Cleartax); >15 lakh paid (PIB backgrounder)", source_b="Cleartax; PIB", grade_b="C/A",
         nature="registered vs paid; dates unclear", explanation="Different stages of the scheme and dates.", status="unresolved",
         treatment="Not used quantitatively", confidence="LOW"),
    dict(id="C17", topic="Cognizant CY2012 headcount",
         claim_a="124,100 (below 2011's 137,700 and 2013's 171,400)", source_a="StockAnalysis", grade_a="C",
         claim_b="The 10-K was not consulted", source_b="-", grade_b="-", nature="probable aggregator error",
         explanation="A non-monotonic dip that is inconsistent with company growth at the time.", status="unresolved",
         treatment="Kept and flagged; it affects the Cognizant backtests and break tests", confidence="LOW"),
    dict(id="C18", topic="Freshers hired by GCCs per year",
         claim_a="About 1.5 lakh in FY26 and 1.5-1.7 lakh forecast for FY27; its CEO said about 1.3 lakh in Aug 2026, up from 85,000 a year earlier", source_a="TeamLease Digital (via Gigantum, Sea and Job)", grade_a="C",
         claim_b="About 60,000 forecast for FY27; 15-20% of foundit's projected 2026 GCC hires gives 77,000-102,000", source_b="HAN Digital; project calculation from foundit and Adecco", grade_b="C/D",
         nature="who counts as a fresher (graduates only, 0-2 years or 0-3 years); all degrees, not CS only",
         explanation="The same TeamLease article counts only about 72,000 people with 0-2 years' experience, so its 1.5 lakh probably uses a wider definition.", status="unresolved",
         treatment="Reported as a range, roughly 0.6-1.5 lakh a year, all degrees; not used as a point estimate", confidence="LOW"),
    dict(id="C19", topic="TCS fresher counts, FY22 and FY26",
         claim_a="100,000 in FY22; 44,000 in FY26 (CHRO, Apr 2026)", source_a="Company statements via press", grade_a="B",
         claim_b="78,000 in FY22 (other press); about 42,000 in FY26", source_b="Press reports", grade_b="B",
         nature="different cut-off dates and rounding; TCS's own site blocked access, so no filing was read",
         explanation="With 78,000, the four-firm FY22 total would be about 205,000 and the fall to FY26 about 59%, not 63%.", status="unresolved",
         treatment="100,000 and 44,000 used; the conclusion is the same either way", confidence="MODERATE"),
    dict(id="C20", topic="Indian startup layoffs in 2025",
         claim_a="More than 9,500 at 44 startups", source_a="Inc42", grade_a="B", claim_b="About 3,800", source_b="Other trackers via press (prior-art notes)", grade_b="C",
         nature="which companies count as startups; reported or estimated cuts", explanation="Inc42 includes estimated cuts and the gaming firms hit by the August 2025 ban.",
         status="unresolved", treatment="Inc42 series charted alone; not mixed with other trackers", confidence="LOW"),
    dict(id="C21", topic="IIT students left unplaced in 2024",
         claim_a="38% of registered students were unplaced (21,500 registered, 13,410 placed)", source_a="Right-to-information replies, via Outlook", grade_a="B",
         claim_b="29% were not placed in 2023-24 (17,204 registered, 12,287 placed)", source_b="Our total of the 23 IITs' replies to a question in Parliament, December 2025", grade_b="B",
         nature="date of the count, and which students are counted",
         explanation="The 38% was counted before the season ended. It also covers more students, both registered and placed, so the two do not measure the same group.",
         status="partly explained", treatment="The replies to Parliament are used for the trend; the 38% is quoted only as a mid-season count",
         confidence="MODERATE that the share placed fell after 2021-22; LOW for the exact level"),
    dict(id="C22", topic="Starting pay on TCS's Prime track",
         claim_a="Rs 11 lakh", source_a="Business Standard, 26 Dec 2025", grade_a="B",
         claim_b="Rs 9.09-9.30 lakh for BTech and other undergraduates; Rs 11.59-11.80 lakh for postgraduates", source_b="TCS careers page, batches of 2024 to 2026", grade_b="A",
         nature="one rounded figure for two groups", explanation="The press figure is close to the postgraduate rate. BTech graduates get less.",
         status="resolved", treatment="TCS's own page is used", confidence="HIGH"),
    dict(id="C23", topic="Has AI cut entry-level hiring in India?",
         claim_a="Yes, for job ads: after ChatGPT, ads asking for 0-5 years' experience fell more in jobs exposed to AI. 55% of IT firms also say their entry-level headcount fell in two years", source_a="World Bank, October 2025; ICRIER survey, February 2026 (paid for by OpenAI)", grade_a="A/B",
         claim_b="No clear change: multinationals that adopted GitHub Copilot cut junior hiring in the US by about 40%, but their hiring in India moved by -0.060 with a standard error of 0.189", source_b="Raymond (MIT) and Dillon (Microsoft Research), November 2026", grade_b="B",
         nature="ads, opinions and actual hires are three different things; the India estimate in the last study is too imprecise to rule anything out",
         explanation="All three can be true at once. None of them follows actual fresher hires at Indian IT companies.",
         status="unresolved", treatment="We say AI is linked to fewer entry-level ads, never that it caused the fall in hiring", confidence="MODERATE for ads; LOW for hires"),
]

LIMITATIONS = """# Research limitations

Generated by `analysis/python/build_evaluations.py` on {today}.

## Data
1. **No official fresher-hiring series exists for India.** Every fresher figure is a vendor estimate (Xpheno, TeamLease, HAN Digital), a company disclosure or plan, or a job-board postings index. Levels are uncertain to roughly +/-50%.
2. **Short and broken labour series.** NASSCOM employment has gaps (FY17-18, FY20) and a restatement in FY25 that folds GCCs into the base. Net additions exist for only 9 years, one of them (FY25) from a grade-D source.
3. **Company headcounts are global and come through aggregators.** TCS, Infosys, Wipro and the others report company-wide headcount, not India-only. Most values come through StockAnalysis or press relays (grade C). Wipro is rounded to ~10,000 before FY25; the TechM series has a definition problem.
4. **Comparability breaks in official statistics.** EUS (to 2015-16) and PLFS (2017-18 on) are not comparable; the PLFS monthly CWS series from 2025 is not comparable with the annual usual-status series; GDP moved to base 2022-23 and CPI to 2024=100 during 2026.
5. **Salaries.** There are only 5-7 nominal fresher-CTC anchors (2007-2026), several from C/D sources (one traces to a Reddit post). The real-salary decline is clear in direction, but its magnitude is approximate. The 2026-27 CPI levels are IMF projections.
6. **Snippet-level evidence.** Many primary pages (PIB, MoSPI, Gartner, Naukri, YourStory, Jurist) returned HTTP 403. Their figures come from search snippets or secondary relays and are graded down.
7. **Historical baselines (2010-2015) are thin** for every sector except macro, so the 2010-13 and 2014-16 candidate breaks cannot be tested on labour data.
8. **Comparisons with other countries are not about CS.** India is set beside ten countries on World Bank and ILO definitions (`data/raw/india/india_world_panel.csv`), but those numbers cover all workers and all degrees.
9. **Job ads are not jobs.** Several of the newest figures count ads on portals. One ad can cover many posts, stay up after it is filled, or never lead to a hire.
10. **Questions lean on Quora.** Reddit, X and LinkedIn could not be read, so the Questions folder is not an even sample of what people ask.

## Methods
1. **Small N.** Annual series have 4-17 points. Regression p-values with n=5 are meaningless; HAC standard errors are unreliable below ~30 observations; Chow tests have low power and over-reject when residuals are autocorrelated or the trend is curved.
2. **No proof of cause from our own analysis.** No instrument, natural experiment or credible control group exists for any Indian outcome we tested. All regressions are associations, and the event matrix lists alternative explanations. One outside study does compare Indian job ads before and after ChatGPT (World Bank, 2025). We quote it, but have not repeated it.
3. **Scenarios are assumption-driven.** The 2027 scenario ranges come from cited 2026 forecasts and company plans, combined with judgement. Their P10-P90 bands show the spread of assumptions *within* a scenario. They are narrower than statistical forecast intervals and are not probability statements. The weights on the scenarios (30%, 55% and 15%) and the odds in `thinking.md` are our judgement, not model results.
4. **Backtesting covers the statistical models only.** The scenario indicators (fresher hiring, GCC headcount, NASSCOM net additions) lack the history needed for a backtest.
5. **Interval calibration is poor.** In the backtests the nominal 80% intervals covered 11-100% of outcomes depending on model and series; for the better models they usually came in below 80%.

## Engineering
1. **R deliverables are deferred.** R is not installed in the build environment, so no tidyverse, forecast, urca or fixest ports exist. The Python pipeline is the reference implementation, and `analysis/R/README.md` records the deferral.
2. Package versions are pinned in `requirements.txt` to those used for this build. The charts have not been reviewed by a human designer.
"""

UNRESOLVED = """# Unresolved questions

Generated by `analysis/python/build_evaluations.py` on {today}. Each item lists what would resolve it.

1. **What is the true level of Indian IT fresher hiring, FY22-FY26?** Xpheno says 600k -> 120k; bottom-up company data and TeamLease imply different scales (contradiction C01). *Resolve:* FY22-FY26 fresher counts from TCS, Infosys, Wipro, HCLTech and TechM annual reports, plus Xpheno's methodology.
2. **Is the revenue-headcount decoupling (elasticity ~0.3-0.4) permanent or cyclical?** Only FY24 and FY26 show the low ratio. *Resolve:* FY27 NASSCOM data (Feb 2027) and company H2 FY27 results.
3. **How much of the entry-level decline is AI and how much is demand?** The World Bank (2025) finds that entry-level ads grew more slowly in jobs exposed to AI. But ads are not hires, and the fall in hiring began before AI was widely used at work (contradiction C23). *Resolve:* yearly fresher hires by role from the large employers, or provident-fund joiners by occupation.
4. **What happened to fresher salaries between 2010 and 2022?** Only one firm figure sits in between: Infosys said in October 2015 that it paid Rs 3.25 lakh. A 2010 figure exists but could not be confirmed. *Resolve:* company offer letters, NIRF historical medians or Careers360 tables.
5. **What is the GCC universe?** Zinnov-NASSCOM counts 2,117 GCCs / 2.36M people; Quess counts 2,500 / 3.025M (contradiction C03). *Resolve:* a reconciliation of definitions (parent vs unit; India-only vs global roles).
6. **What was the effect of the H-1B fee and the weighted lottery on offshore hiring in India?** Its legal status is contested (C05). *Resolve:* the court record, plus FY2027/28 cap-season data by employer.
7. **Did the November 2026 AI repricing (and an unverified report about Nvidia's leadership) happen as described, and will it cut 2027 capex?** It is single-source (C10). *Resolve:* the SEC filing and Q4 2026 hyperscaler capex guidance.
8. **How many CS graduates actually look for a job each year?** AISHE counts 262,408 computer engineering graduates in 2023-24 plus 43,611 in IT, but not how many went on to study, changed field or were already placed. *Resolve:* a graduate tracer survey, or PLFS with the branch of study recorded.
9. **Do 2027 campus-season outcomes for tier-2/3 colleges differ from the record IIT Day-1 results?** Only a handful of such colleges report numbers. *Resolve:* state technical-university placement reports.
10. **What do the Q3 FY27 results (January 2027) show?** These are the first observations of the forecast period, and the H2 FY27 net-additions scenario should be re-run against them.
"""


def data_quality_report(df: pd.DataFrame) -> str:
    live = live_counts(df)
    n = len(df)
    st = df["status"].value_counts()
    gr = df["source_grade"].value_counts()
    flags = df["qa_flags"].str.split(";").explode()
    flags = flags[flags != ""].value_counts()
    # completeness of key annual series over their natural window
    windows = [("nasscom_employment", "FY", 2011, 2026), ("nasscom_net_additions", "FY", 2011, 2026),
               ("headcount_tcs", "FY", 2010, 2026), ("headcount_infosys", "FY", 2010, 2026), ("headcount_wipro", "FY", 2010, 2026),
               ("headcount_hcltech", "FY", 2010, 2026), ("headcount_cognizant", "CY", 2010, 2025),
               ("ict_services_exports_usd_wb", "CY", 2010, 2025), ("INC42_IN_FUNDING", "CY", 2010, 2025),
               ("fresher_sector_xpheno", "FY", 2010, 2026), ("gcc_employees", "FY", 2010, 2026),
               ("AICTE_ENGG_DD_PASSED", "AY", 2013, 2026), ("plfs_ur_youth_us_urban_total", "AY", 2018, 2026),
               ("youth_ur_15_24_ilo_model", "CY", 2010, 2025)]
    comp = []
    for sid, kind, a, b in windows:
        s = df[(df["series_id"] == sid) & df["value_num"].notna()]
        if kind == "AY":
            yrs = set(pd.to_datetime(s["period_end"]).dt.year)
        else:
            yrs = set(s.loc[s["annual_label"].str.startswith(kind), "annual_label"].str[2:6].astype(int))
        have = sorted(y for y in yrs if a <= y <= b)
        exp = b - a + 1
        miss = [y for y in range(a, b + 1) if y not in yrs]
        comp.append(dict(series=sid, window=f"{kind}{a}-{kind}{b}", expected=exp, present=len(have),
                         completeness_pct=round(len(have) / exp * 100), missing_years=", ".join(map(str, miss))[:90]))
    comp = pd.DataFrame(comp)
    # outlier screen on YoY changes
    yoy = pd.read_csv(OUTPUTS / "yoy_growth.csv")
    out = []
    for sid, g in yoy.groupby("series_id"):
        if len(g) < 6:
            continue
        z = (g["yoy"] - g["yoy"].median()) / (1.4826 * (g["yoy"] - g["yoy"].median()).abs().median() + 1e-9)
        for _, r in g[z.abs() > 3.5].iterrows():
            out.append(dict(series=sid, year=int(r["year"]), yoy=round(r["yoy"], 2), robust_z=round(float(z[r.name]), 1)))
    out = pd.DataFrame(out)
    breaks = pd.DataFrame([
        ("Labour surveys", "NSSO/Labour Bureau EUS (to 2015-16) vs PLFS (2017-18 on)", "Not comparable (Labour Ministry note); series kept separate"),
        ("PLFS revamp", "Monthly CWS estimates from Jan 2025 vs annual usual-status series", "Different reference periods; charts plot them as separate series"),
        ("GDP base", "New base 2022-23 (FY26 PE, FY27 quarters) vs base 2011-12", "WDI and IMF series used for history; NSO new-base points kept separate"),
        ("CPI base", "CPI 2024=100 from late 2026 vs 2012=100", "Deflator uses the World Bank 2010=100 index to 2025, then IMF projections"),
        ("NASSCOM restatement", "FY25 base includes GCCs (5.43M FY24 original -> 5.8M FY25 restated); FY25 revenue revised $282.6bn -> $297bn", "Basis column; no CAGR/YoY across the break"),
        ("GCC double counting", "GCCs (~2.36M) are inside NASSCOM's FY26 5.95M (~40%)", "Never added together; flagged in panels and scenarios"),
        ("Fiscal vs calendar year", "WDI/BoP exports are CY; NASSCOM/RBI are FY (Apr-Mar); IMF India is FY; Accenture FY is Sep-Aug; HCLTech FY ended in June until FY2021", "period_type and annual_label carried per row; Accenture parsed from its parenthetical range"),
        ("Company definitions", "Wipro rounded pre-FY25; TechM FY22-26 likely excludes BPO; LTIMindtree FY22 = LTI only; Cognizant CY2012 suspect", "Flagged; excluded from derived net additions where relevant"),
        ("AICTE families", "Degree+diploma (2012-13..2018-19) vs UG BTech vs Careers360-labelled 'BTech' (likely broader)", "definition_family column; never spliced"),
        ("Startup trackers", "Inc42 vs Tracxn (different inclusion rules)", "Separate indicators"),
        ("Gartner vintages", "IT-spending forecasts revised several times in 2026", "Each vintage kept as its own row"),
    ], columns=["break", "description", "handling"])
    gap_rows = df[df["qa_flags"].str.contains("gap_row")][["series_id", "period", "notes"]]
    lines = [
        "# Data quality report", "",
        f"Generated by `analysis/python/build_evaluations.py` on {TODAY_STR} from `data/processed/observations_long.csv`.", "",
        "## Overview", "",
        f"- Observations: **{n:,}** across {df['series_id'].nunique():,} series and {df['source_url'].nunique()} source URLs.",
        f"- Status: " + ", ".join(f"{k} {v:,}" for k, v in st.items()) + ".",
        f"- Grades: " + ", ".join(f"{k} {v:,} ({v / n * 100:.0f}%)" for k, v in gr.sort_index().items()) + ". Most grade-A rows are machine-pulled macro series (IMF, FRED, WDI, Eurostat); the Indian employment series are predominantly B/C.",
        f"- Numeric values: {df['value_num'].notna().sum():,} ({df['value_num'].notna().mean() * 100:.0f}%); ranges stored as bounds: {df['value_low'].notna().sum()}; non-numeric/gap rows: {(df['value_num'].isna() & df['value_low'].isna()).sum()}.",
        f"- Duplicates: {live['n_dup']} exact duplicates removed; {live['n_conflict']} rows flagged as same-key value conflicts. Cross-file restatements of the same fact under different series IDs remain in the long table by design.",
        "- Series length: " + f"{(df.groupby('series_id').size() == 1).sum():,} of {df['series_id'].nunique():,} series are single observations; "
        + f"{(df.groupby('series_id').size() >= 10).sum()} series have 10 or more observations.", "",
        "## QA flags", "", md_table(flags.rename_axis("flag").reset_index(name="rows")), "",
        "## Completeness of key annual series", "", md_table(comp), "",
        "Fresher hiring (the brief's central outcome) has **4 sector-level estimates in 17 years**, from one vendor with an undisclosed method.", "",
        "## Missingness kept as explicit gap rows", "", md_table(gap_rows), "",
        "## Comparability breaks", "", md_table(breaks), "",
        "## Outlier screen (robust z > 3.5 on YoY changes)", "",
        md_table(out) if len(out) else "No YoY change exceeded the threshold.", "",
        "Flagged changes are kept. Most are real shocks (2020-22) rather than errors; Cognizant CY2012 is the one probable data error.", "",
        "## Verdict", "",
        "The macro layer is reliable (grade A, contiguous, machine-pulled). The labour-market layer, which is what the research question needs, is **thin, broken and mostly secondary**. "
        "It supports statements about direction and rough magnitude, not precise levels. See `research_quality_scorecard.md` (Data quality, mean score in the table there).", ""]
    return "\n".join(lines)


def model_findings(summ: pd.DataFrame) -> list[str]:
    """Which model wins one year ahead, judged only on forecasts that every model made."""
    h1 = summ[summ["horizon"] == 1]
    out = []
    for _, g in h1.groupby("series", sort=False):
        b = g.sort_values("MAE_shared").iloc[0]
        verdict = "nothing beats naive" if b["MAE_skill_vs_naive"] <= 0 else f"{b['model']} is best, {b['MAE_skill_vs_naive'] * 100:.0f}% better than naive"
        out.append(f"- **{b['label']}:** {verdict} ({int(b['n_shared'])} shared forecasts).")
    best = h1.sort_values("MAE_shared").groupby("series").head(1)
    wins = int(best["model"].isin(["naive", "drift", "mean"]).sum())
    return out + [f"- Simple models (naive, drift or mean) win on {wins} of {len(best)} series. With so few forecasts, small differences mean little."]


def model_report(summ: pd.DataFrame) -> str:
    sb = pd.read_csv(OUTPUTS / "structural_breaks.csv")
    sc = pd.read_csv(FORECASTS / "scenarios_2027.csv")
    sf = pd.read_csv(FORECASTS / "statistical_forecasts.csv")
    h1 = summ[summ["horizon"] == 1]
    best = h1.sort_values("MAE").groupby("label").head(1)[["label", "model", "MAE", "MAPE_pct", "coverage_80", "MAE_skill_vs_naive"]]
    naive = h1[h1["model"] == "naive"][["label", "MAE", "MAPE_pct", "coverage_80"]].rename(
        columns={"MAE": "naive_MAE", "MAPE_pct": "naive_MAPE_pct", "coverage_80": "naive_cov80"})
    comp = best.merge(naive, on="label")
    cov = h1.groupby("model")["coverage_80"].mean().round(2)
    chow = sb[sb["test"] == "Chow (growth mean shift)"].pivot_table(index="label", columns="candidate_break", values="p_value").round(3)
    seg = sb[sb["test"].str.startswith("Bai-Perron")][["label", "detected_break"]]
    base = sc[sc["scenario"] == "base"][["indicator", "period", "p10", "p50", "p90", "unit", "confidence"]]
    stat_ict = sf[(sf["series"] == "ict_exports_wdi")][["model", "period", "central", "lo80", "hi80"]]
    lines = [
        "# Model evaluation report", "",
        f"Generated by `analysis/python/build_evaluations.py` on {TODAY_STR}. Inputs: `data/forecasts/forecast_backtesting.csv`, "
        "`analysis/outputs/structural_breaks.csv`, `econometrics_results.csv` and `scenarios_2027.csv`.", "",
        "## 1. Backtests: do the models beat naive?", "",
        "Rolling-origin evaluation: each model is refitted at every origin with at least 6 annual training points (3 for tiny series) and "
        "forecasts 1 and 2 years ahead. MAE is in the series unit (USD bn or persons).", "",
        md_table(comp, floatfmt="{:,.3g}"), "",
        "Findings:",
        *model_findings(summ),
        "- **Bias:** every model under-forecast the post-2020 acceleration in exports (negative bias).",
        "- **Interval calibration is poor.** Mean 80%-interval coverage at h=1 by model: " + ", ".join(f"{k} {v:.0%}" for k, v in cov.items()) +
        ". The intervals are too narrow for most models; treat them as optimistic.", "",
        "## 2. Statistical forecasts versus the scenario ranges (ICT services exports, USD bn)", "",
        md_table(stat_ict, floatfmt="{:,.1f}"), "",
        "The base-scenario P10-P90 band is narrower than the drift model's 80% interval, because scenario bands describe only the assumption spread. "
        "The conservative-to-optimistic envelope is the better guide to uncertainty.", "",
        "## 3. Structural breaks", "",
        "Growth-rate Chow tests (shift in mean YoY growth) at the candidate dates, p-values:", "", md_table(chow.reset_index(), floatfmt="{:.3f}"), "",
        "Least-squares segmentation (BIC-selected):", "", md_table(seg), "",
        "Verdicts (statistical regime description only; causes are not established):",
        "- **2020 (COVID and the boom):** ICT exports growth accelerated (growth-mean Chow p=0.026, which fails Bonferroni; before/after mean growth 5.3% -> 13.6%). LOW-MODERATE.",
        "- **2022-2023 (correction):** company headcount growth slowed sharply (Infosys growth-mean p=0.043 at 2023; mean growth 10.8% -> 1.1%; segmentation picks 2022 for Infosys and Wipro; Cognizant's recursive CUSUM leaves its band in 2023). "
        "Consistent with the FY24 multi-firm decline. MODERATE that a break occurred; none survives a Bonferroni correction.",
        "- **US software postings (monthly):** BIC selects regimes starting 2020-08, 2021-11, 2022-11, 2023-12 and 2025-03. The peak was February 2022, and postings were already 36% lower "
        "in November 2022; ChatGPT came out on the 30th, so it cannot have started the fall. What it added later cannot be separated from the Fed's rate rises. "
        "HIGH that a break occurred; INSUFFICIENT EVIDENCE on its cause.",
        "- **Not testable:** 2010-13, 2014-16 and 2017-19 on Indian labour data (no long series), and NASSCOM net additions or startup funding (too few points; before/after levels only).", "",
        "## 4. Econometrics", "",
        "See `analysis/outputs/econometrics_summary.md`. Only E8 (US postings vs the Fed rate, n=71) has a usable sample, and it is confounded. "
        "The India models have n=4-17. The revenue-headcount elasticity ratios (0.65 FY22, 0.73 FY23, 0.31 FY24, 0.38 FY26) are the most decision-relevant output and feed the scenario elasticity ranges.", "",
        "## 5. Scenario models: base case", "", md_table(base, floatfmt="{:,.3g}"), "",
        "Scenario arithmetic is transparent but **not validated**: none of these indicators has the history needed for an out-of-sample test. "
        "Each row in `scenarios_2027.csv` states its assumptions, sources and confidence.", "",
        "## 6. Overall model-quality verdict", "",
        "Fit for purpose as an **honest, assumption-explicit outlook**, not as a precise forecast. The strongest component is the export forecast "
        "(long A-grade series; drift beats naive). The weakest are fresher hiring and NASSCOM net additions, whose anchors are C/D-grade and whose definitions conflict.", ""]
    return "\n".join(lines)


def live_counts(df: pd.DataFrame) -> dict:
    """Counts quoted in the scorecard, computed from the data so they cannot go stale."""
    reg = pd.read_csv(REGISTRY / "source_registry.csv")
    raw = 0
    for f in NOTES_DATA.glob("*.csv"):
        if f.name not in NON_OBSERVATION_FILES:
            d = pd.read_csv(f, dtype=str)
            raw += len(d) if set(SCHEMA) <= set(d.columns) else 0
    return dict(n_sources=f"{len(reg):,}", official_pct=round(reg["source_type"].str.startswith("official").mean() * 100),
                ab_pct=round(reg["grade"].isin(["A", "B"]).mean() * 100),
                n_academic=int(reg["source_type"].str.startswith("academic").sum()),
                n_a=f"{(df['source_grade'] == 'A').sum():,}", n_d=int((df["source_grade"] == "D").sum()),
                n_dup=raw - len(df), n_conflict=int((df["conflict_group"] != "").sum()),
                n_annual=pd.read_csv(OUTPUTS / "structural_breaks.csv").query("frequency == 'annual' and model != 'none'")["series_id"].nunique(),
                n_backtested=pd.read_csv(FORECASTS / "forecast_backtesting.csv")["series"].nunique())


def guide(df, sc, dim, fd, cr, summ) -> str:
    """evaluations/README.md: what each measure means, for a reader with no statistics background."""
    reg = pd.read_csv(REGISTRY / "source_registry.csv")
    share = (df["source_grade"].value_counts(normalize=True) * 100).round().astype(int)
    h1 = summ[(summ["series"] == "ict_exports_wdi") & (summ["horizon"] == 1)].set_index("model")
    d, nv = h1.loc["drift"], h1.loc["naive"]
    m = dim.set_index("dimension")["mean"]
    conf = fd["confidence"].value_counts()
    pl = pd.read_csv(FORECASTS / "company_plans_vs_actual.csv")
    plain = {"Source quality": "Are the numbers from good places, and do separate sources agree?",
             "Data quality": "Is the data complete, consistent and fairly comparable over time?",
             "Analytical quality": "Are the methods suitable, and are the claims no stronger than the evidence?",
             "Reporting quality": "Is everything labelled, sourced, open about its gaps and repeatable?"}
    L = ["# How to judge this project", "",
         "This page explains every measure we use to check our own work, in plain words. You don't need statistics to read it.", "",
         f"**Short version:** the project scores **{sc['score_1_to_5'].mean():.1f} out of 5**. Trust the direction of the trends more than the exact "
         "numbers, and treat the 2027 figures as informed estimates.", "",
         "## 1. The overall score", "",
         f"We scored the project on {len(sc)} criteria, from 1 (poor) to 5 (does everything the brief asked).", "",
         "| Part | Score | The question it answers |", "|---|---|---|"]
    L += [f"| {k} | {m[k]:.1f} / 5 | {v} |" for k, v in plain.items()]
    L += ["", "![Scorecard](../visualizations/evals/research_quality_scorecard.png)", "",
          "These are our own scores, so be sceptical of them. The reason for each one is in the "
          "[full scorecard](research_quality/research_quality_scorecard.md), so you can disagree with specifics.", "",
          "## 2. Source grades: where did a number come from?", "",
          "| Grade | Meaning | Share of data points |", "|---|---|---|",
          f"| A | Official: government data, regulators, and companies' own filings and results | {share.get('A', 0)}% |",
          f"| B | Industry bodies, job portals, research firms and papers that publish their own counts or explain their method, or good newspapers reporting what a company or government said | {share.get('B', 0)}% |",
          f"| C | Recruitment firms' estimates, data aggregators, smaller news sites, press reports that don't say where a number comes from, one person's account | {share.get('C', 0)}% |",
          f"| D | Could not be checked: blogs, social posts, and figures seen only in a search result. Never used alone for a main finding | {share.get('D', 0)}% |", "",
          f"There are {len(df):,} data points from {len(reg):,} sources. One catch: most grade A data is about the economy (GDP, prices, exports). "
          "The numbers about **fresher hiring** are mostly B and C, because nobody publishes an official count.", "",
          "![Source grades by topic](../visualizations/evals/source_grade_mix.png)", "",
          "## 3. Confidence: how sure are we of each finding?", "",
          "| Rating | What it means | Findings |", "|---|---|---|",
          f"| HIGH | Several good sources agree | {conf.get('HIGH', 0)} |",
          f"| MODERATE | The direction is clear, the exact size is not | {conf.get('MODERATE', 0)} |",
          f"| LOW | A reasonable estimate that could easily be wrong. Most 2027 numbers are here | {conf.get('LOW', 0)} |",
          f"| INSUFFICIENT EVIDENCE | People say it, but the data can't show it | {conf.get('INSUFFICIENT EVIDENCE', 0)} |", "",
          "![Confidence by finding](../visualizations/evals/confidence_by_finding.png)", "",
          "## 4. Observed, estimated or projected?", "",
          "Every data point carries one of three labels. **Observed** means it happened and someone reported it. **Estimated** means it was worked out "
          "from other numbers. **Projected** means it is a forecast. Nothing dated after " + CUTOFF_TEXT + " can be labelled observed, and an automatic test enforces that.", "",
          "## 5. How we tested the forecasts", "",
          "We hid the recent years, asked each model to predict them, and compared its answers with what really happened. "
          "India's ICT exports, one year ahead, as the example:", "",
          "| Measure | In plain words | Example |", "|---|---|---|",
          f"| Average miss (MAE) | How far off, in real units | ${d['MAE']:.1f}bn |",
          f"| Average miss in % (MAPE) | The same, as a share of the true value | {d['MAPE_pct']:.1f}% |",
          f"| Versus a simple guess (naive) | Does it beat assuming next year equals this year? | Yes: {d['MAPE_pct']:.1f}% against {nv['MAPE_pct']:.1f}% |",
          f"| Bias | Does it keep missing in the same direction? | {'Too low' if d['bias'] < 0 else 'Too high'} by ${abs(d['bias']):.1f}bn on average |",
          f"| Coverage | An 80% range should contain the truth 8 times in 10 | It did {d['coverage_80'] * 10:.0f} times in 10 |", "",
          "On most series, simple models did as well as or better than complicated ones, so we rely on the simple ones. **Fresher hiring can't be tested this way** because there "
          "isn't enough history. Its 2027 range comes from stated assumptions instead.", "",
          "We did check one thing: whether IT firms keep their hiring promises. "
          f"In {len(pl)} cases with both a plan and a result, firms hired between {pl['joined_as_pct_of_plan'].min()}% and {pl['joined_as_pct_of_plan'].max()}% of plan. "
          "So a company's plan is a useful hint, not a guarantee.", "",
          "![Plans against results](../visualizations/evals/company_plans_vs_actual.png)", "",
          "![Forecast tests](../visualizations/evals/forecast_backtest_vs_baseline.png)", "",
          "More detail: [model evaluation](model_quality/model_evaluation_report.md).", "",
          "## 6. When sources disagree", "",
          f"We found {len(cr)} important conflicts. Each one is written down with both claims, why they differ and what we did: "
          "[contradictions register](contradictory_evidence_register.csv). The best known is the claim that fresher hiring fell from 600,000 to 120,000. "
          "It comes from one staffing firm that has not published its method, so we report a range instead.", "",
          "## 7. Check a number yourself", "",
          "1. Find it in `dataset_release/observations.csv` (search the series name).",
          "2. Read `source_grade` and `status` in that row.",
          "3. Open `source_url` and compare.",
          "4. Wrong or out of date? Open a **Dispute a figure** issue.", "",
          "## All the files", "",
          "| File | What's in it |", "|---|---|",
          "| [research_quality_scorecard.md](research_quality/research_quality_scorecard.md) | Every score, with its reason |",
          "| [data_quality_report.md](data_quality/data_quality_report.md) | Gaps, odd values and breaks in the data |",
          "| [model_evaluation_report.md](model_quality/model_evaluation_report.md) | Full forecast tests |",
          "| [source_coverage_matrix.csv](source_quality/source_coverage_matrix.csv) | Sources by topic and type |",
          "| [contradictory_evidence_register.csv](contradictory_evidence_register.csv) | Conflicting claims and how each was handled |",
          "| [research_limitations.md](research_limitations.md) | What this project can't tell you |",
          "| [unresolved_questions.md](unresolved_questions.md) | What we still don't know, and what would settle it |", "",
          "*Built by `analysis/python/build_evaluations.py`, so the numbers here always match the data.*", ""]
    return "\n".join(L)


def main():
    df = load_long()
    rq = EVALS / "research_quality"
    sc = pd.DataFrame(SCORES, columns=["dimension", "criterion", "score_1_to_5", "basis"])
    counts = live_counts(df)
    sc["basis"] = [b.format(**counts) for b in sc["basis"]]
    write_csv(sc, rq / "scorecard_scores.csv")
    dim = sc.groupby("dimension", sort=False)["score_1_to_5"].agg(["mean", "min", "max", "count"]).round(2).reset_index()
    write_csv(dim, rq / "scorecard_dimension_means.csv")
    fd = pd.DataFrame(FINDINGS, columns=["finding", "confidence", "basis", "in_plain_words"])
    write_csv(fd, rq / "key_findings_confidence.csv")
    md = ["# Research quality scorecard", "",
          f"Generated by `analysis/python/build_evaluations.py` on {TODAY_STR}. Scale: 1 = absent/poor, 2 = weak, 3 = adequate with clear gaps, "
          "4 = good, 5 = meets the brief fully. The scores are self-assessed by the team that built the pipeline and are deliberately conservative. "
          "An independent reviewer should re-score them.", "",
          "## Dimension means", "", md_table(dim, floatfmt="{:.2f}"), "",
          f"**Overall mean: {sc['score_1_to_5'].mean():.2f} / 5.** Reporting discipline (labelling, provenance, reproducibility) is stronger than the "
          "underlying evidence base (source independence, data completeness, comparability).", ""]
    for d, g in sc.groupby("dimension", sort=False):
        md += [f"## {d}", "", md_table(g[["criterion", "score_1_to_5", "basis"]]), ""]
    md += ["## Confidence in key findings", "", "Ratings: HIGH, MODERATE, LOW, INSUFFICIENT EVIDENCE.", "", md_table(fd[["finding", "confidence", "basis"]]), ""]
    (rq / "research_quality_scorecard.md").write_text("\n".join(md), encoding="utf-8")

    cr = pd.DataFrame(CONTRADICTIONS)
    write_csv(cr, EVALS / "contradictory_evidence_register.csv")
    (EVALS / "data_quality").mkdir(parents=True, exist_ok=True)
    (EVALS / "data_quality" / "data_quality_report.md").write_text(data_quality_report(df), encoding="utf-8")
    summ = pd.read_csv(FORECASTS / "forecast_backtesting.csv")
    mq = EVALS / "model_quality"
    mq.mkdir(parents=True, exist_ok=True)
    shutil.copy2(FORECASTS / "forecast_backtesting.csv", mq / "forecast_backtesting.csv")
    (mq / "model_evaluation_report.md").write_text(model_report(summ), encoding="utf-8")
    (EVALS / "README.md").write_text(guide(df, sc, dim, fd, cr, summ), encoding="utf-8")
    (EVALS / "research_limitations.md").write_text(LIMITATIONS.format(today=TODAY_STR), encoding="utf-8")
    (EVALS / "unresolved_questions.md").write_text(UNRESOLVED.format(today=TODAY_STR), encoding="utf-8")
    print(dim.to_string())
    print(f"overall {sc['score_1_to_5'].mean():.2f}; contradictions {len(cr)}; findings {len(fd)}")


if __name__ == "__main__":
    main()
