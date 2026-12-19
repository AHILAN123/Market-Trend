#!/usr/bin/env python3
"""Build Questions/README.md from Questions/questions.csv.

The CSV is written by hand: one row per question that people asked online, with a short answer from this repo.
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
MAX_WORDS = 45
CONFIDENCE = {"HIGH": "high", "MODERATE": "moderate", "LOW": "low", "NO DATA": "we have no data on this"}


def files(row) -> list[str]:
    return [f.strip() for f in row["evidence_file"].split(";") if f.strip()]


def links(row) -> list[str]:
    return [row[c] for c in ("link_1", "link_2", "link_3") if row[c]]


def problems(q: pd.DataFrame) -> list[str]:
    out = [f"{i}: id used twice" for i in q.loc[q["id"].duplicated(), "id"]]
    out += [f"{i}: question asked twice" for i in q.loc[q["question"].str.lower().str.strip().duplicated(), "id"]]
    for r in q.to_dict("records"):
        if len(r["answer"].split()) > MAX_WORDS:
            out.append(f"{r['id']}: answer has {len(r['answer'].split())} words")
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
        unknown = sorted(numbers(r["answer"]) - known)
        if unknown:
            out.append(f"{r['id']}: {unknown} not in {files(r)}")
    return out


def site(url: str) -> str:
    host = re.sub(r"^(www|old|m)\.", "", url.split("/")[2])
    sub = re.search(r"reddit\.com/(r/\w+)", url)
    return sub.group(1) if sub else "Quora" if host.endswith("quora.com") else {"news.ycombinator.com": "Hacker News", "teamblind.com": "Blind"}.get(host, host)


def page(q: pd.DataFrame) -> str:
    topics = list(dict.fromkeys(q["topic"]))
    anchor = {t: re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-") for t in topics}
    hosts = Counter("Reddit" if "reddit.com" in u else "Quora" if "quora.com" in u else site(u)
                    for r in q.to_dict("records") for u in links(r))
    top = ", ".join(h for h, _ in hosts.most_common(4))
    unread = [n for n, d in (("Reddit", "reddit.com"), ("X (Twitter)", "x.com/"), ("LinkedIn", "linkedin.com"))
              if not q[["link_1", "link_2", "link_3"]].apply(lambda c: c.str.contains(d, regex=False)).any().any()]
    unanswered = int((q["confidence"] == "NO DATA").sum())
    out = ["# Questions people ask about CS jobs in India", "",
           f"{len(q)} real questions from {top} and other public sites, each with a short answer from "
           f"the data in this repo (up to {CUTOFF_TEXT}).", "",
           "- Every question links to a place where someone asked it. Some are reworded to be shorter.",
           "- Every answer that uses our data links to the file it comes from. \"How sure\" is how strong the evidence is.",
           f"- {unanswered} questions have no answer in our data, and we say so instead of guessing.",
           f"- Most links ({hosts['Quora']} of {sum(hosts.values())}) are to Quora. We collected the question titles, not the replies, and some threads are years old.",
           "- This is not every question on the internet."
           + (f" We could not read {', '.join(unread)}, so nothing here links to them. [How we collected them](how_collected.md)." if unread else ""),
           "- Numbers describe groups of people. They can't tell you what will happen to you.", "",
           "**Jump to:** " + " | ".join(f"[{t}](#{anchor[t]}) ({(q['topic'] == t).sum()})" for t in topics), ""]
    for t in topics:
        out += [f"## {t}", ""]
        for r in q[q["topic"] == t].to_dict("records"):
            asked = ", ".join(f"[{site(u)}]({u})" for u in links(r))
            proof = ", ".join(f"[{Path(f).parent.name + '/' if Path(f).name == 'README.md' and '/' in f else ''}{Path(f).name}](../{f})" for f in files(r))
            out += [f"**{r['question']}**<br>", f"{r['answer']}<br>",
                    f"<sub>Asked on: {asked}" + (f". {'Related data' if r['confidence'] == 'NO DATA' else 'Data'}: {proof}" if proof else "") + f". How sure: {CONFIDENCE[r['confidence']]}.</sub>", ""]
    out += ["---", "", "Missing a question? Add a row to [questions.csv](questions.csv) and run "
            "`python analysis/python/build_questions.py`, or open an issue. See [CONTRIBUTING](../CONTRIBUTING.md).", ""]
    return "\n".join(out)


def main() -> None:
    q = pd.read_csv(FOLDER / "questions.csv", dtype=str, keep_default_na=False)
    bad = problems(q)
    if bad:
        sys.exit("Questions not built:\n  - " + "\n  - ".join(bad))
    (FOLDER / "README.md").write_text(page(q), encoding="utf-8")
    print(f"Questions/README.md: {len(q)} questions")


if __name__ == "__main__":
    main()
