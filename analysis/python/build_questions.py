#!/usr/bin/env python3
"""Build the pages in Questions/ from Questions/questions.csv.

The CSV is written by hand: one row per question that people asked online, with a short answer from this repo and,
where we have one, a line of our own opinion (our_take). This script writes the index (README.md), one page per topic,
and the counted parts of how_collected.md.

The build stops if an answer is too long, cites a file that is missing, or uses a number that is not in that file.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_tool_data import numbers  # noqa: E402
from common import CUTOFF_TEXT, ROOT  # noqa: E402

FOLDER = ROOT / "Questions"
MAX_WORDS, MAX_VIEW_WORDS = 45, 32
CONFIDENCE = {"HIGH": "high", "MODERATE": "moderate", "LOW": "low", "NO DATA": "we have no data on this"}
LINKS = ["link_1", "link_2", "link_3"]

# Topics in page order, each with the line shown under its title.
TOPICS = {
    "Is CS worth it": "Is the degree still a good idea, and what 2027 looks like.",
    "AI and jobs": "What AI has done to jobs so far, and what nobody knows yet.",
    "First job": "Where the starting jobs are and how long it takes to get one.",
    "Still without a job": "Gaps, passing-out years, and what is still open to you.",
    "Choosing a role": "Testing, data, DevOps, AI, security, chips, and jobs without much coding.",
    "Skills, CVs and interviews": "What job ads ask for, and how hiring filters work.",
    "College and tier": "How much your college matters, and how to read its placement numbers.",
    "Pay": "Starting pay, what reaches your bank account, and how it grows.",
    "Offers, joining and bonds": "Late joining dates, cancelled offers, bonds and notice periods.",
    "Choosing an employer": "Service firms, GCCs, product companies and startups.",
    "Life at work": "Hours, the bench, unpaid salary, and life after 40.",
    "Internships": "How to get one, what it pays, and whether it leads to a job.",
    "Branch and degree": "CSE, AI, ECE, BCA, BSc, MCA, MTech and distance degrees.",
    "Higher study and going abroad": "Master's degrees, visas and jobs in other countries.",
    "Government jobs": "NIC, public sector companies, UPSC, SSC and bank exams.",
    "Layoffs and job security": "Who gets cut, why, and what it means for freshers.",
    "Women and fairness": "What the data can and can't say about bias.",
    "Remote work and cities": "Working from home, and which city to move to.",
    "Courses and scams": "Bootcamps, fake offers, and people who ask you for money.",
}
START = ["Q001", "Q012", "Q022", "Q024", "Q133", "Q038", "Q054", "Q056", "Q087", "Q043", "Q070", "Q130"]
SITES = {"news.ycombinator.com": "Hacker News", "teamblind.com": "Blind", "grapevine.in": "Grapevine", "fishbowlapp.com": "Fishbowl", "careers360.com": "Careers360",
         "forum.freecodecamp.org": "freeCodeCamp forum", "pagalguy.com": "PaGaLGuY", "peoplematters.in": "People Matters", "newsable.asianetnews.com": "news story about a Reddit post",
         "youtube.com": "YouTube", "glassdoor.co.in": "Glassdoor", "glassdoor.com": "Glassdoor", "leetcode.com": "LeetCode", "geeksforgeeks.org": "GeeksforGeeks"}
FILES = {"README.md": "main page", "explanation.md": "plain explanation", "research/notes/refresh_dec_2026.md": "December 2026 research notes",
         "research/notes/company_rules_and_rights.md": "company rules and your rights", "reports/forecast_report_2027.md": "2027 forecast",
         "reports/international_comparative_analysis.md": "comparison with other countries", "docs/COVERAGE_50_QUESTIONS.md": "50 research questions"}


def files(row) -> list[str]:
    return [f.strip() for f in row["evidence_file"].split(";") if f.strip()]


def links(row) -> list[str]:
    return [row[c] for c in LINKS if row[c]]


def problems(q: pd.DataFrame) -> list[str]:
    out = [f"{i}: id used twice" for i in q.loc[q["id"].duplicated(), "id"]]
    out += [f"{i}: question asked twice" for i in q.loc[q["question"].str.lower().str.strip().duplicated(), "id"]]
    out += [f"{i}: listed under 'start here' but missing" for i in START if i not in set(q["id"])]
    for r in q.to_dict("records"):
        for part, limit in (("answer", MAX_WORDS), ("our_take", MAX_VIEW_WORDS)):
            if len(r[part].split()) > limit:
                out.append(f"{r['id']}: {part} has {len(r[part].split())} words, the limit is {limit}")
        if r["topic"] not in TOPICS:
            out.append(f"{r['id']}: unknown topic {r['topic']!r}")
        if r["confidence"] not in CONFIDENCE:
            out.append(f"{r['id']}: unknown confidence {r['confidence']!r}")
        if r["asked_as"] not in ("original", "reworded"):
            out.append(f"{r['id']}: asked_as must be original or reworded")
        if not links(r) or not all(u.startswith("http") for u in links(r)):
            out.append(f"{r['id']}: no link to where it was asked")
        missing = [f for f in files(r) if not (ROOT / f).is_file()]
        if missing:
            out.append(f"{r['id']}: missing file {missing}")
            continue
        if not files(r) and r["confidence"] != "NO DATA":
            out.append(f"{r['id']}: an answer needs an evidence file")
        known = set().union(*(numbers((ROOT / f).read_text(encoding="utf-8")) for f in files(r)), set())
        unknown = sorted(numbers(r["answer"] + " " + r["our_take"]) - known)
        if unknown:
            out.append(f"{r['id']}: {unknown} not in {files(r)}")
    return out


def site(url: str) -> str:
    """The name of the place where a question was asked."""
    host = re.sub(r"^(www|old|m)\.", "", url.split("/")[2])
    for ending, name in (("quora.com", "Quora"), ("stackexchange.com", "Stack Exchange")):
        if host.endswith(ending):
            return name
    return SITES.get(host, host)


def label(path: str) -> str:
    """A readable name for an evidence file."""
    p = Path(path)
    if path in FILES:
        return FILES[path]
    if p.name == "README.md":
        return f"{p.parent.name.replace('_', ' ')} page"
    return "data file" if p.suffix == ".csv" else f"{p.stem.replace('_', ' ')} {'notes' if 'notes' in p.parts else 'report'}"


def filename(topic: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-") + ".md"


def where(row) -> str:
    return f"{filename(row['topic'])}#{row['id'].lower()}"


def entry(r) -> list[str]:
    """One question on a topic page."""
    by_site: dict[str, list[str]] = {}
    for u in links(r):
        by_site.setdefault(site(u), []).append(u)
    asked = ", ".join(f"[{s}]({us[0]})" if len(us) == 1 else f"{s} " + " ".join(f"[{i}]({u})" for i, u in enumerate(us, 1)) for s, us in by_site.items())
    proof = ", ".join(f"[{label(f)}](../{f})" for f in files(r))
    small = [f"How sure: {CONFIDENCE[r['confidence']]}"] + ([f"Data: {proof}"] if proof else []) + [f"Asked on: {asked}"]
    return ([f"<a id=\"{r['id'].lower()}\"></a>", "", f"### {r['question']}", "", r["answer"], ""]
            + ([f"> **Our view:** {r['our_take']}", ""] if r["our_take"] else []) + [f"<sub>{' | '.join(small)}</sub>", ""])


def index(q: pd.DataFrame) -> str:
    rows = q.to_dict("records")
    by_id = {r["id"]: r for r in rows}
    hosts = Counter(site(u) for r in rows for u in links(r))
    levels = Counter(r["confidence"] for r in rows)
    out = ["# Questions people ask about CS jobs in India", "",
           f"{len(q)} real questions from {', '.join(h for h, _ in hosts.most_common(4))} and other public sites. Each one has a short answer from the data in this repo "
           f"(up to {CUTOFF_TEXT}) and one line of our own opinion.", "",
           "**How to read an answer**", "",
           "- The answer comes from data, and links to the file it came from.",
           "- \"Our view\" is opinion. You can disagree with it.",
           f"- \"How sure\" is about the evidence: high ({levels['HIGH']} answers), moderate ({levels['MODERATE']}), low ({levels['LOW']}, a small or one-sided source), "
           f"or no data ({levels['NO DATA']}). When we don't know, we say so.",
           "- Numbers describe groups of people. They can't tell you what will happen to you.", "",
           "New words: a *lakh* is 100,000. *LPA* is lakhs of rupees a year. *Fresher* means a new graduate. *GCC* means a global company's own office in India. *FY26* is April 2025 to March 2026.", "",
           "## Start here", "", "The twelve that come up most, or matter most.", ""]
    for i in START:
        r = by_id[i]
        out += [f"**[{r['question']}]({where(r)})**<br>", r["answer"], ""]
    out += ["## All questions by topic", "", "Click a topic to see its questions.", ""]
    for t, about in TOPICS.items():
        rs = [r for r in rows if r["topic"] == t]
        out += [f"<details><summary><b>{t}</b> ({len(rs)}). {about}</summary>", ""] + [f"- [{r['question']}]({where(r)})" for r in rs] + ["", f"[Read them all on one page]({filename(t)})", "", "</details>", ""]
    out += ["## About this list", "",
            f"- Most links ({hosts['Quora']} of {sum(hosts.values())}) are to Quora. We collected question titles, not the replies, and some threads are years old. This is not every question on the internet. "
            "[How we collected them](how_collected.md).",
            "- The raw list is [questions.csv](questions.csv). To add or fix one, change a row and run `python analysis/python/build_questions.py`, or open an issue. See [CONTRIBUTING](../CONTRIBUTING.md).", ""]
    return "\n".join(out)


def pages(q: pd.DataFrame) -> dict[str, str]:
    """Every built page: file name -> text."""
    names = list(TOPICS)
    out = {"README.md": index(q)}
    for i, t in enumerate(names):
        rs = q[q["topic"] == t].to_dict("records")
        nav = ["[All topics](README.md)"] + ([f"Before: [{names[i - 1]}]({filename(names[i - 1])})"] if i else []) + ([f"Next: [{names[i + 1]}]({filename(names[i + 1])})"] if i + 1 < len(names) else [])
        text = [f"# {t}", "", f"{TOPICS[t]} {len(rs)} question{'s' if len(rs) > 1 else ''}.", "", " | ".join(nav), "",
                "The answers come from data. \"Our view\" is opinion.", ""]
        for r in rs:
            text += entry(r)
        out[filename(t)] = "\n".join(text + ["---", "", " | ".join(nav), ""])
    return out


def counted(q: pd.DataFrame) -> dict[str, str]:
    """The parts of how_collected.md that are counts."""
    rows = q.to_dict("records")
    places = Counter(s for r in rows for s in {site(u) for u in links(r)})
    alone = sum({site(u) for u in links(r)} == {"Quora"} for r in rows)
    none = [r for r in rows if r["confidence"] == "NO DATA"]
    return {
        "counts": f"{len(rows)} questions, {sum(len(links(r)) for r in rows)} links. {sum(r['asked_as'] == 'original' for r in rows)} keep their original title and the rest are reworded.",
        "places": "\n".join(["| Place | Questions |", "|---|---|"] + [f"| {p} | {n} |" for p, n in sorted(places.items(), key=lambda x: (-x[1], x[0].lower()))]
                            + ["", f"{alone} of the {len(rows)} questions rest on Quora alone. This is a Quora-heavy set, not an even sample of the internet."]),
        "unanswered": "\n".join([f"{len(none)} questions. Where we know something nearby, the answer gives that one fact.", ""] + [f"- [{r['question']}]({where(r)})" for r in none]),
    }


def refresh(text: str, q: pd.DataFrame) -> str:
    """how_collected.md with its counted parts filled in again."""
    for name, body in counted(q).items():
        text, n = re.subn(rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)", lambda m: f"{m[1]}{body}\n{m[2]}", text, flags=re.S)
        if n != 1:
            raise ValueError(f"how_collected.md needs one {name} block")
    return text


def main() -> None:
    q = pd.read_csv(FOLDER / "questions.csv", dtype=str, keep_default_na=False)
    bad = problems(q)
    if bad:
        sys.exit("Questions not built:\n  - " + "\n  - ".join(bad))
    built = pages(q)
    for name, text in built.items():
        (FOLDER / name).write_text(text, encoding="utf-8")
    how = FOLDER / "how_collected.md"
    how.write_text(refresh(how.read_text(encoding="utf-8"), q), encoding="utf-8")
    print(f"Questions: {len(q)} questions on {len(built) - 1} topic pages")


if __name__ == "__main__":
    main()
