# Does your GitHub get you hired, and what has AI done to it?

*Checked on 23 December 2026. Data: [github_and_hiring_2026.csv](../../data/raw/collection/github_and_hiring_2026.csv).*

**Short answer.** Indians who call themselves software engineers have more visible GitHub activity than students, but more than a quarter of them have none at all. AI has made activity easier to produce, so a busy graph says less than it used to. We found no good study showing that a GitHub profile gets freshers in India hired.

## What we measured

We took a random sample of public GitHub accounts that give India as their location and were opened in 2021 to 2023. We compared those that call themselves software engineers (148), students (93), and all accounts (158).

| Year | Any activity: students | Engineers | All | 100+ contributions: students | Engineers | All |
|---|---|---|---|---|---|---|
| 2024 | 48% (38–59) | 73% (66–80) | 58% (50–65) | 9% (4–15) | 30% (23–37) | 13% (8–18) |
| 2025 | 55% (45–64) | 74% (66–81) | 55% (47–63) | 13% (6–20) | 32% (24–40) | 18% (13–24) |
| 2026 | 50% (40–61) | 72% (65–78) | 52% (45–60) | 15% (9–23) | 32% (25–40) | 21% (15–27) |

Brackets show the 95% range. 2026 covers January to November.

![GitHub activity of students and software engineers in India](../../visualizations/india/github_activity.png)

- In 2026, 72% of the engineers and 51% of the students had any visible activity. The two ranges barely miss each other, so there is a real gap, but its size is uncertain.
- Most people do not have a green graph. In both groups, well under half reached 100 contributions in a year.
- We see no clear change between 2024 and 2026 in either group. The sample is too small to say what AI did to Indian accounts.

**What this cannot tell you**

- It does not show that GitHub got anyone a job. Engineers are older, and coding may be part of their work.
- People describe themselves. A "student" may have graduated, and an "engineer" may not have a job.
- Work in private company code is hidden unless the person chooses to show it.
- About a fifth of our searches failed on a slow connection. In 6 of 28 searches for all accounts, GitHub returned only its first 10 matches, which may favour busier accounts.

**Privacy.** We saved group totals only. No usernames, names, links or profile texts were kept. We did not open anyone's LinkedIn profile: LinkedIn does not allow scraping, and matching named freshers across sites would be profiling people who never agreed to it. The script is [github_activity_sample.py](../../scripts/github_activity_sample.py).

## What AI has done to GitHub

- India has about 32 million GitHub developers, second to the US with 38.3 million ([GitHub](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/), B).
- Public contributions reached 2.5 billion in the year to September 2026, up from 1.12 billion ([GitHub](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/), B).
- AI agents now start more than 40% of pull requests, up from 17% in March 2026 ([GitHub](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/), B). GitHub sells AI coding tools.
- In early 2025, AI wrote about 20% of new Python functions in India and 29% in the US ([Complexity Science Hub](https://csh.ac.at/news/ai-is-already-writing-almost-one-third-of-new-software-code/), B).
- Less experienced programmers used AI in 37% of their code, experienced ones in 27%. Only the experienced ones became more productive ([Utrecht University](https://www.uu.nl/en/news/productivity-of-ai-use-in-software-coding-not-equal-among-users), B).

## What AI has done to junior hiring

- In a study of 5,414 multinationals, technical hiring fell 29% a year after they adopted GitHub Copilot, mostly in junior coding roles ([Raymond and Dillon](https://arxiv.org/abs/2611.31083), B). For the same firms in India, the study found no clear change.

## What LinkedIn says

- Members who list AI literacy skills are 78% more likely to be hired, and only 1.2% of members list an AI skill ([PPC Land, from LinkedIn](https://ppc.land/linkedin-members-with-ai-literacy-skills-78-more-likely-to-be-hired/), C). LinkedIn does not say how it worked this out or whether it compared similar people. Do not read it as "add AI to your profile and get hired".

## Do recruiters look?

- We found no survey of recruiters in India that says how it was done and asks about GitHub. A job site says it asked 15 recruiters, who said they look first at pinned projects ([JobRise](https://jobrise.io/blog/github-profile-freshers), D). That is too few to rely on.

## Our view

Two or three projects that run, with a clear README and code you can explain without help, are worth more than a green graph. This is our opinion, not a finding.
