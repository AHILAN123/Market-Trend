# Global → India transmission analysis

*This is a detailed report. For the short version, read the [5-minute explanation](../explanation.md) or the [one-page summary](executive_synthesis.md).*

*How global events reached Indian CS graduates. Each row runs event → mechanism → Indian response → CS-graduate effect, with a confidence grade. **Our own simple tests have too few years to prove any of these links** ([results](../analysis/outputs/econometrics_summary.md)), so the grades rest on timing.*

## Bottom line
- Transmission is **conditional and asymmetric**. Tightening from near-zero rates (2022–23) coincided with large falls in capital and hiring, with a **lag of about 12–18 months**.
- Easing in 2024–25 **did not** bring Indian funding or fresher hiring back.
- After 2023, three things explain more than rates do: **AI capital concentration**, **investor selectivity**, and **client capex shifting from services to AI infrastructure**.
- The weak rupee is a consistent partial offset.

## 1. Event matrix
| Event | Mechanism | Indian response | CS-graduate effect | Confidence |
|---|---|---|---|---|
| **Post-GFC ZIRP, 2008–15** | Cheap capital, steady US/EU outsourcing demand | IT net adds ~200k/yr FY11–16 | Mass campus hiring at ~₹3–3.6 lakh | MODERATE |
| **Taper tantrum, 2013** | USD up, INR 45.7 → 58.5 | Exporters' INR margins up | No measured hiring effect | HIGH (FX); LOW (hiring) |
| **COVID, 2020** | GDP shock, then emergency easing (Fed 0.25%) | EPFO adds negative Apr–May 2020, recovered by Sep | Short shock, not regime change | HIGH |
| **Liquidity boom, 2020–21** | Near-zero rates; Nasdaq to 15,645; VC flood | Indian funding $42bn (2021); net adds 450k (FY22); attrition >22% | Peak fresher demand; FY22 net adds ≈ 2x CS cohort | HIGH |
| **Fed tightening, 2022–23 (+525bp)** | Valuations ↓ (Nasdaq −33%), crossover/late-stage VC ↓ | Indian funding → ~$10bn (2023); startup layoffs ~18k (2022), ~17k (2023) | Startup route shrinks; IT fresher intake −60–80% by FY24–25 | LOW for funding (correlation −0.20 over nine years, 2014–2025); MODERATE for timing |
| **GenAI shock, Nov 2022 →** | Capital reallocated to AI; junior tasks automated | AI/ML hiring +81% since 2024; IT flat; AI >10% of TCS/Infosys revenue | Fewer junior seats per $ of revenue (elasticity ~0.38) | MODERATE |
| **Big Tech efficiency layoffs, 2022–25** | Budgets shift from headcount to AI capex | Client services budgets squeezed | Fewer entry roles at services firms and India R&D centres | MODERATE |
| **2024–25 easing** | Cheaper money, but VC flows to US AI megadeals | Indian funding flat at $11–12bn; SoftBank/Tiger zero India deals (2025) | No rebound in startup fresher hiring | MODERATE |
| **US tariffs up to 50%, 2025–26** | Goods only; uncertainty for exporters' IT budgets | Cut in 2026; deal pending | Indirect, small | MODERATE (event); LOW (hiring) |
| **H-1B $100k fee, Sep 2025 →** | Onsite route costlier | Six Indian IT majors' H-1B registrations −92% | Onsite route closes; offshore work may rise | LOW–MODERATE (net effect) |
| **Hormuz oil shock, Mar 2026 →** | Oil ↑ (Brent avg $96.2), inflation ↑ | RBI repo 5.25% → 6.00%; CPI 6.17% | Higher cost of capital for startups into 2027 | HIGH (macro); INSUFFICIENT (hiring, not yet observed) |
| **2026 global re-tightening** | Fed 4.25%, ECB 2.50% | Client budgets (BFSI, retail) pressured | Headwind for 2027 | MODERATE (forecast) |
| **Rupee depreciation, 2022–26** | INR 73.9 (2021) → 94.0 (2026) | Export and GCC cost arbitrage improves | Partial offset; supports GCC growth | HIGH (FX); LOW (hiring) |

Sources: [FRED DFEDTARU](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU); [FRED NASDAQCOM](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM); [FRED DEXINUS](https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXINUS); [Crunchbase 2023](https://news.crunchbase.com/venture/global-funding-data-analysis-ai-eoy-2023/); [Inc42 funding](https://inc42.com/features/indian-startup-funding-decline-8-yoy-to-11-bn-in-2025/); [Inc42 layoffs](https://inc42.com/features/indian-startups-sacked-more-than-9000-employees-in-2024); [Business Standard, FY22](https://business-standard.com/article/companies/indian-it-crosses-200-bn-revenue-mark-hits-227-bn-in-fy22-nasscom-122021500828_1.html); [NewKerala/ANI](https://www.newkerala.com/news/a/ai-hiring-india-rises-29-2026-despite-flat-705.htm); [Business Today, H-1B](https://businesstoday.in/nri/visa/story/h-1b-visa-registrations-plunge-92-percent-as-top-six-indian-it-firms-cut-down-filing-report-558420-2026-09-29); [World Bank, Hormuz](https://blogs.worldbank.org/en/opendata/strait-of-hormuz-disruption-sends-oil-prices-surging); [RBI](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116); [DGE, EPFO](https://dge.gov.in/sites/default/files/2025-04/Revised_Employment_situation_08_11.pdf).

## 2. Channel map
| Channel | Sign | Lag | Confidence |
|---|---|---|---|
| US rates ↑ → valuations ↓ → late-stage VC into India ↓ → startup freezes/layoffs | − | 6–18 months | MODERATE (2022–23 strongest) |
| US rates ↑ → USD ↑ / INR ↓ → exporters' INR margins ↑ | + offset | immediate | HIGH (FX); LOW (hiring) |
| Client demand → IT deal ramps → fresher onboarding | + | ~2–4 quarters | MODERATE; weakened by AI (elasticity ~0.4) |
| AI capex substitution → services budget squeeze → fewer entry roles | − | contemporaneous | MODERATE |
| Oil/inflation → RBI hikes → domestic cost of capital ↑ | − | 2026 → 2027 | MODERATE (macro); INSUFFICIENT (hiring) |
| Visa restrictions → onsite ↓, offshore ↑ | ambiguous | 1–2 years | LOW–MODERATE |

## 3. Why headline global numbers mislead
- **IT spending +14.5% (2026) vs Indian tech revenue +6.1% (FY26):** the spending boom is in data-centre hardware and AI software ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion)).
- **Global VC at a record vs Indian funding flat:** AI and US concentration ([Crunchbase](https://news.crunchbase.com/venture/q3-2026-global-startup-funding-ai-billion-dollar-rounds-exits-data/)).
- **US software postings +15% since Feb 2025, but 71% of the increase was senior** ([Indeed Hiring Lab](https://hiringlab.indeed.com/?p=20708)).

## 4. Alternative explanations kept in view
- Over-hiring in 2021, then a pyramid correction.
- EdTech normalising after schools reopened.
- Domestic factors: IPO exits, domestic LPs replacing foreign capital.
- AI automation of junior tasks, independent of rates.
- Measurement differences between Tracxn and Inc42.

## 5. Implication for 2027 (forecast)
- The 2027 starting point is tightening: Fed median 4.6% at end-2027, RBI 6.00% and rising, oil high until Hormuz reopens.
- Expect continued **weak startup-route fresher demand** and **moderate IT services growth with low labour elasticity**.
- The weak rupee and H-1B-driven offshoring are partial offsets.
- See `reports/forecast_report_2027.md`.

## Data gaps
- No VAR/panel estimate linking Fed rates to Indian VC or IT hiring.
- No quarterly Indian funding series to estimate lags.
- HIRE Act status, US–China trade war and chip-control effects unverified (LOW/INSUFFICIENT).
