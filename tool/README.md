# The student tool

One page for students who will look for a first tech job in India in 2027. **[Open it now](https://htmlpreview.github.io/?https://github.com/AHILAN123/Market-Trend/blob/main/tool/index.html)** through htmlpreview, a free viewer for pages stored on GitHub. Or download [`index.html`](index.html) and double-click it: it works offline and sends nothing anywhere.

You pick your college type, your branch and the sectors you like. The page then shows:

| Part | What you see | Where it comes from |
|---|---|---|
| Your pay | What people from colleges like yours are typically offered, next to other groups | `research/notes/graduate_supply_outcomes.md`, `research/notes/india_it_gcc_startups.md` |
| Sectors | How easily a fresher gets in, what happened in 2026, what is most likely in 2027, and how sure we are | [`sectors/`](../sectors/README.md) |
| More on pay | Pay by college rank, and the first salary at big IT firms before and after inflation | `data/processed/fresher_salary_real.csv` |
| 2027 | A bad case, the most likely case and a good case, written for your college type and your sectors | [`reports/forecast_report_2027.md`](../reports/forecast_report_2027.md), `data/forecasts/scenarios_2027.csv` |
| What helps | Nine things worth doing, each with its proof and how strong that proof is | research notes and reports |
| What nobody knows | Why the page does not give you your chances, and the biggest gaps in the evidence | [`evaluations/research_limitations.md`](../evaluations/research_limitations.md) |

Every number links to its source and says how good that source is (A to D).

## What it will not do

- **It does not tell you your chance of getting a job.** No public data follows students from college into jobs, and colleges report their own placement figures.
- **It does not make up numbers.** A script checks every figure against the file it came from and stops if the figure is gone.

## Before you rely on it

- **College types are matched to the government ranking (NIRF) by hand:** ranks 1–25, 26–100 and 101–200. It is a rough match. Tier-3 colleges are mostly not in the ranking: only 263 of 2,897 engineering colleges publish results. For them the page shows what the big IT firms pay.
- **Colleges report those salaries themselves.** Nobody audits them.
- **The ratings are our judgement,** made for a new BTech CS graduate. For other branches, and for BCA and BSc, read them as the best case.
- **The 2027 cases were written on 18 December 2026.** Their chances (30, 55 and 15%) are our judgement about the economy, not about you.

## For contributors

| File | What it is |
|---|---|
| `tool/template.html` | The page. Edit this one, not `index.html` |
| `analysis/python/build_tool_data.py` | Collects the numbers, checks them, and writes the two files below |
| `tool/tool_data.json` | The collected data (generated) |
| `tool/index.html` | The finished page (generated) |

Rebuild it from the main folder with `.venv/bin/python analysis/python/build_tool_data.py`. If a figure has changed or moved, the script stops and says which one. Fix the text in the script so that it matches the source.

To add a figure, add an entry with `src(label, url, file, exact words, grade)`. The exact words must appear in that file.
