#!/usr/bin/env python3
"""Check blog.md against the data and build the website page from it.

    python scripts/build_blog.py                       # only check the numbers, links and references
    python scripts/build_blog.py ~/ahilan123.github.io # check, draw the charts, then write blog.html there

Nothing is written if a check fails. blog.md is the master copy: edit it, not blog.html.
Building the page needs `pip install markdown`.
"""
from __future__ import annotations

import hashlib
import html
import re
import shutil
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BLOB = "https://github.com/AHILAN123/Market-Trend/blob/main/"
SITE = "https://ahilan123.github.io/"
FOUR = ["tcs_freshers_hired_fy", "infy_freshers_hired_fy", "hcl_freshers_hired_fy", "wipro_freshers_hired_fy"]
DESC = ("Four IT companies hired 2.27 lakh freshers in FY22 and 83 thousand in FY26. "
        "Where did the CS jobs go, and what does 2027 look like? Every number has a source.")


def figures() -> dict:
    """The numbers behind the post, read from the data."""
    o = pd.read_csv(ROOT / "data/processed/observations_long.csv", low_memory=False)

    def v(sid, period):
        s = o[(o["series_id"] == sid) & (o["period"] == period) & o["value_num"].notna()]["value_num"]
        assert len(s), f"no data for {sid} {period}"
        return float(s.iloc[0])
    big4 = {2021: v("top4_freshers_hired_fy", "FY2021"), 2022: v("top4_freshers_hired_fy", "FY2022"),
            **{y: sum(v(f, f"FY{y}") for f in FOUR) for y in (2023, 2025, 2026)}}
    sc = pd.read_csv(ROOT / "data/forecasts/scenarios_2027.csv")

    def forecast(text, period):
        s = sc[sc["indicator"].str.contains(text, regex=False) & (sc["period"] == period)].set_index("scenario")["p50"]
        return [float(s[k]) for k in ("conservative", "base", "optimistic")]
    gcc = pd.read_csv(ROOT / "data/processed/india_it_employment_annual.csv").query("indicator == 'gcc_employees'").set_index("fiscal_year")["value"]
    firms = pd.read_csv(ROOT / "data/forecasts/firm_fresher_forecast.csv")
    return dict(
        gcc=[float(gcc[y]) for y in (2024, 2026)], big4=big4, points=len(o), sources=len(pd.read_csv(ROOT / "research/source_registry/source_registry.csv")),
        grads=pd.read_csv(ROOT / "data/forecasts/cs_graduate_supply_forecast.csv").set_index("academic_year"),
        pay=pd.read_csv(ROOT / "data/processed/fresher_salary_real.csv"),
        six=forecast("six large Indian IT firms", "FY2027"), six26=float(firms.drop_duplicates("firm")["fy26_joined"].sum()),
        net=forecast("NASSCOM IT-BPM net headcount", "FY2027"), real=forecast("real change", "CY2027"),
        events=len(pd.read_csv(ROOT / "data/processed/event_impact_matrix.csv")),
        conflicts=len(pd.read_csv(ROOT / "evaluations/contradictory_evidence_register.csv")),
        score=pd.read_csv(ROOT / "evaluations/research_quality/scorecard_scores.csv")["score_1_to_5"].mean(),
        questions=len(pd.read_csv(ROOT / "Questions/questions.csv")), sectors=len(list((ROOT / "sectors").glob("*/README.md"))))


def claims(f: dict) -> list[str]:
    """Sentences the post must contain, with the numbers calculated from the data."""
    b, g, lakh = f["big4"], f["grads"], lambda n, d=1: f"{n / 1e5:.{d}f} lakh"
    k = lambda n: f"{round(n, -3):,.0f}"
    old, new = (f["pay"].query(q)["real_lpa_2025_prices"].iloc[0] for q in ("year == 2008 and employer == 'TCS'", "year == 2026 and employer == 'TCS'"))
    assert new / old < 0.5, "pay is no longer worth less than half of 2008"
    updown = lambda x: f"{'up' if x > 0 else 'down'} {abs(x):.0f}%"
    return [
        f"hired **{lakh(b[2022], 2)} freshers**", f"hired **{b[2026] / 1000:.0f} thousand**", f"That's {(1 - b[2026] / b[2022]) * 100:.0f}% gone",
        f"from {lakh(g.loc['2019-20', 'enrolment'])} to **{lakh(g.loc['2023-24', 'enrolment'])}**",
        f"About {lakh(g.loc['2023-24', 'graduates'])} graduated in 2023-24", f"[**{lakh(g.loc['2026-27', 'graduates'])}**]",
        f"between {g.loc['2026-27', 'low'] / 1e5:.1f} and {g.loc['2026-27', 'high'] / 1e5:.1f})",
        f"{lakh(g.loc['2021-22', 'graduates'])} (2021-22)", f"from {f['gcc'][0] * 10:.0f} lakh to **{f['gcc'][1] * 10:.1f} lakh people**",
        f"hired about {k(f['six26'])} freshers in FY26", f"I get about **{round(f['six'][1], -4):,.0f}**",
        f"| {k(f['six'][0])} | **{k(f['six'][1])}** | {k(f['six'][2])} |", f"| {k(f['net'][0])} | **{k(f['net'][1])}** | {k(f['net'][2])} |",
        f"| {updown(f['real'][0])} | **{updown(f['real'][1])}** | {updown(f['real'][2])} |",
        f"{f['points'] // 100 * 100:,}+ data points from {f['sources'] // 10 * 10:,}+ sources", f"[{f['sectors']} sectors]",
        f"All {f['events']} events", f"[{f['conflicts']} such cases]", f"**{f['score']:.1f} out of 5**",
        f"{f['questions']} questions people actually asked", f"The other {f['questions'] - 5}, with sources", "less than half of what it was back then",
    ]


def problems(text: str) -> list[str]:
    sys.path.insert(0, str(ROOT / "analysis" / "python"))
    from build_tool_data import numbers
    out = [f"not in the post, or the data has changed: {c!r}" for c in claims(figures()) if c not in text]
    body, refs = re.sub(r"(?s)<!--.*?-->", "", text).split("## References")
    used, listed = set(re.findall(r"\[(\d{1,2})\](?!\()", body)), set(re.findall(r"^\| (\d+) \|", refs, flags=re.M))
    out += [f"reference [{n}] is used but not listed" for n in sorted(used - listed, key=int)]
    out += [f"reference [{n}] is listed but never used" for n in sorted(listed - used, key=int)]
    out += [f"missing file: {t}" for t in re.findall(r"\]\((?!https?:|#)([^)#]+)", text) if not (ROOT / t).exists()]
    # Every other number must appear somewhere in the repo's own pages (written in lakh, thousands or percent).
    pages = ["README.md", "explanation.md", "docs/TIMELINE_AND_BREAKS.md", "sectors/README.md", "reports/forecast_report_2027.md"]
    pages += sorted(str(p.relative_to(ROOT)) for p in (ROOT / "Questions").glob("*.md"))
    known = set().union(*(numbers((ROOT / p).read_text(encoding="utf-8")) for p in pages))
    same = lambda n: {f"{float(n) * m:.10g}" for m in (1, 1000, 1e5)} | {f"{float(n) / 1e5:.10g}"}
    plain = re.sub(r"\[\d{1,2}\](?!\()|\]\([^)]*\)|^\d+\. |^#.*$", " ", body, flags=re.M)
    checked = re.sub("|".join(re.escape(re.sub(r"\]\([^)]*\)", " ", c)) for c in claims(figures())), " ", plain)
    out += [f"number not found in the repo: {n}" for n in sorted(numbers(checked)) if not same(n) & known]
    return out


def charts(f: dict) -> None:
    """Four simple charts that stay readable at the width of the text."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 13, "hatch.linewidth": 0.8,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False})
    blue, grey, ink = "#257de0", "#b9c3cf", "#191919"
    folder = ROOT / "visualizations" / "blog"
    folder.mkdir(exist_ok=True)

    def chart(name, title, note, bars, top, unit=""):  # bars: (label, value, colour, low, high); low/high mark a forecast
        fig, ax = plt.subplots(figsize=(8, 4.3))
        fig.subplots_adjust(left=0.03, right=0.98, top=0.82, bottom=0.2)
        fig.text(0.035, 0.91, title, fontsize=17, fontweight="bold", color=ink)
        fig.text(0.035, 0.035, note, fontsize=10.5, color="#666666")
        for i, (_, value, colour, low, high) in enumerate(bars):
            if value is None:
                ax.text(i, top * 0.03, "TCS did\nnot say", ha="center", fontsize=12, color="#666666")
                continue
            ax.bar(i, value, 0.68, color="white" if low else colour, edgecolor=colour, linewidth=1.5, hatch="///" if low else None)
            if low:
                ax.plot([i, i], [low, high], color=ink, lw=2)
            ax.text(i, max(value, high or 0) + top * 0.02, (f"{value:.2f}" if unit == " lakh" else f"{value:.1f}" if top < 20 else f"{value:.0f}") + unit,
                    ha="center", fontsize=14, fontweight="bold" if i == len(bars) - 1 or (colour == blue and len(bars) < 7) else "normal")
        ax.set_xticks(range(len(bars)), [b[0] for b in bars], fontsize=13 if len(bars) < 8 else 12)
        ax.set_yticks([])
        ax.tick_params(length=0)
        ax.set_ylim(0, top)
        fig.savefig(folder / f"{name}.png", dpi=200, metadata={"Software": None})
        plt.close(fig)

    chart("freshers-hired", "Freshers hired by TCS, Infosys, Wipro and HCLTech", "Source: company figures and press. All degrees, India and abroad.",
          [(f"FY{y - 2000}", f["big4"][y] / 1e5 if y in f["big4"] else None, blue if y in (2022, 2026) else grey, None, None) for y in range(2021, 2027)], 2.55, " lakh")
    g = f["grads"].loc["2016-17":]
    chart("graduates", "Computer engineering graduates each year, in lakh", "Source: AISHE, Ministry of Education. Striped bars are my forecast; lines show the range.",
          [(y[2:], r["graduates"] / 1e5, blue, *((r["low"] / 1e5, r["high"] / 1e5) if r["status"] == "projected" else (None, None))) for y, r in g.iterrows()], 5.1)
    p10, p26 = f["pay"].query("year == 2008 and employer == 'TCS'").iloc[0], f["pay"].query("year == 2026 and employer == 'TCS'").iloc[0]
    chart("pay", "TCS starting pay, in lakh a year", "Source: press reports (TCS), World Bank and IMF prices. Blue: in 2025 rupees.",
          [("2008, on paper", p10["nominal_lpa"], grey, None, None), ("2026, on paper", p26["nominal_lpa"], grey, None, None),
           ("2008, real value", p10["real_lpa_2025_prices"], blue, None, None), ("2026, real value", p26["real_lpa_2025_prices"], blue, None, None)], 9.8)
    chart("forecast", "Freshers at the six largest Indian IT firms, in thousands", "Source: company figures; my forecast for FY27 (striped).",
          [("FY26, actual", f["six26"] / 1000, blue, None, None)] + [(n, v / 1000, blue, v / 1000, v / 1000) for n, v in zip(("FY27, bad", "FY27, likely", "FY27, good"), f["six"])], 104)


def page(text: str, shell: str, site: Path) -> str:
    """Turn the post into HTML inside the website's own header and footer (taken from blogs.html)."""
    import markdown
    s = text[text.index("\n# ") + 1:]
    title, s = s.split("\n", 1)
    title = title[2:]
    s = re.sub(r" ?\[(\d{1,2})\](?!\()", r'&nbsp;<sup><a href="#ref-\1">[\1]</a></sup>', s)
    (site / "blog-images").mkdir(exist_ok=True)

    def figure(m):
        for f in (m[2], m[3]):
            shutil.copy(ROOT / f, site / "blog-images" / Path(f).name)
        return (f'<figure>\n  <a href="blog-images/{Path(m[3]).name}"><img src="blog-images/{Path(m[2]).name}" width="1600" height="860" '
                f'alt="{html.escape(m[1])}" loading="lazy" /></a>\n  <figcaption>{html.escape(m[4])}</figcaption>\n</figure>')
    s = re.sub(r"\[!\[([^\]]*)\]\(([^)]+)\)\]\(([^)]+)\)\n\*([^*\n]+)\*", figure, s)
    s = re.sub(r"\]\((?!https?:|#)([^)]+)\)", lambda m: f"]({BLOB}{m[1]})", s)
    b = markdown.markdown(s, extensions=["tables", "sane_lists"]).strip()
    b = re.sub(r"<tr>\n<td>(\d+)</td>", r'<tr id="ref-\1">\n<td>\1</td>', b)
    b = b.replace("<table>", '<div class="table-wrap">\n<table>').replace("</table>", "</table>\n</div>")
    minutes = round(len(re.sub(r"(?s)<!--.*?-->|<[^>]+>", " ", b.split("<h2>References")[0]).split()) / 220)
    b = re.sub(r"^<p><em>(By [^.]+\.)(.*?)</em></p>", rf'<p class="byline">\1 {minutes} min read.\2</p>', b)
    # "# Part" headings become section titles, each with an anchor for the contents list
    slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    parts = re.findall(r"<h1>(.*?)</h1>", b)
    for t in parts:
        b = b.replace(f"<h1>{t}</h1>", f'<h2 class="part" id="{slug(t)}">{t}</h2>')
    b = re.sub(r"<h2>(.*?)</h2>", lambda m: f'<h3 id="{slug(m[1])}">{m[1]}</h3>', b)
    toc = "\n".join(f'  <li><a href="#{slug(t)}">{t.split(": ", 1)[1]}</a></li>' for t in parts)
    first = b.index('<h3 id="the-short-version">')
    b = b[:first] + f'<nav class="toc" aria-label="Contents">\n<strong>Contents</strong>\n<ol>\n{toc}\n</ol>\n</nav>\n' + b[first:]
    b = "\n".join("      " + line if line else line for line in b.splitlines())
    meta = "\n  ".join([f"<title>{html.escape(title)} — Ahilan Bhattacharya</title>", f'<meta name="description" content="{DESC}" />',
                        '<meta property="og:type" content="article" />', f'<meta property="og:title" content="{html.escape(title)}" />',
                        f'<meta property="og:description" content="{DESC}" />', f'<meta property="og:url" content="{SITE}blog.html" />',
                        f'<meta property="og:image" content="{SITE}blog-images/freshers-hired.png" />', '<meta name="twitter:card" content="summary_large_image" />'])
    main = ('<main class="page">\n    <p class="eyebrow"><a href="blogs.html">Blogs/Writeups</a></p>\n    <article class="post">\n'
            f"      <h1>{html.escape(title)}</h1>\n{b}\n    </article>\n  </main>")
    out = re.sub(r"<title>.*?</title>", lambda m: meta, shell)
    return re.sub(r'<main class="page">.*?</main>', lambda m: main, out, flags=re.S)


def stamp(text: str) -> str:
    return f"<!-- Built from Market-Trend/blog.md by scripts/build_blog.py. Edit blog.md, not this file. {hashlib.sha256(text.encode()).hexdigest()[:16]} -->\n"


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--force"]
    text = (ROOT / "blog.md").read_text(encoding="utf-8")
    bad = problems(text)
    if bad:
        print("The blog has problems. Nothing was built:\n  - " + "\n  - ".join(bad))
        return 1
    print("Checks passed: numbers match the data, links work, references are complete.")
    if args:
        site = Path(args[0]).expanduser()
        target = site / "blog.html"
        if target.exists() and "--force" not in sys.argv:
            old = target.read_text(encoding="utf-8")
            head, _, rest = old.partition("\n")
            if head + "\n" != stamp(rest):
                print(f"{target} was edited by hand. Move those edits into blog.md, then run this again with --force.")
                return 1
        f = figures()
        charts(f)
        listing = site / "blogs.html"  # the list of posts quotes three counts; keep them up to date
        cards = listing.read_text(encoding="utf-8")
        cards = re.sub(r"[\d,]+\+ data points from [\d,]+\+ sources", f"{f['points'] // 100 * 100:,}+ data points from {f['sources'] // 10 * 10:,}+ sources", cards)
        cards = re.sub(r"\d+ questions, answered", f"{f['questions']} questions, answered", cards)
        listing.write_text(cards, encoding="utf-8")
        out = page(text, cards, site)
        target.write_text(stamp(out) + out, encoding="utf-8")
        print(f"Built {target} and updated the counts in {listing.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
