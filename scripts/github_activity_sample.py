"""Public GitHub activity by self-described group, India. No usernames, names, links or bios are requested for storage or written: only group totals."""
import json, random, re, statistics as st, subprocess, time, datetime as dt
from concurrent.futures import ThreadPoolExecutor
random.seed(20261223); T0 = time.time(); LIMIT = 780; YEARS = range(2022, 2027)
Y = " ".join(f'y{y}:contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-{"11-30" if y==2026 else "12-31"}T23:59:59Z"){{contributionCalendar{{totalContributions}}}}' for y in YEARS)
Q = "query($q:String!){search(type:USER,query:$q,first:10){userCount nodes{... on User{bio createdAt %s}}}}" % Y
TERMS = {"student": ("student in:bio", 12), "engineer": ('"software engineer" in:bio', 24), "everyone": ("", 1)}
def group(bio):
    b = (bio or "").lower()
    if re.search(r"student|undergrad|aspiring|intern\b|fresher|b\.?tech", b): return "student"
    if re.search(r"software (engineer|developer)|\bsde\b", b): return "engineer"
    return "other"
start = dt.datetime(2021, 1, 1); hours = 1095 * 24; jobs = []
for _ in range(170):
    for k, (t, w) in TERMS.items():
        a = start + dt.timedelta(hours=random.randrange(hours - w)); b = a + dt.timedelta(hours=w) - dt.timedelta(seconds=1)
        jobs.append((k, f"type:user location:India {t} created:{a:%Y-%m-%dT%H:%M:%SZ}..{b:%Y-%m-%dT%H:%M:%SZ}"))
def run(j):
    if time.time() - T0 > LIMIT: return j[0], None, "not_started"
    for n in range(2):
        try:
            r = subprocess.run(["gh","api","graphql","-f","query="+Q,"-f","q="+j[1]], capture_output=True, text=True, timeout=25)
            if "rate limit" in (r.stdout + r.stderr).lower(): time.sleep(45); continue
            return j[0], json.loads(r.stdout)["data"]["search"], ""
        except Exception: time.sleep(2)
    return j[0], None, "failed"
seen = {k: [] for k in TERMS}; stat = {k: {"windows": 0, "failed": 0, "not_started": 0, "over_10": 0, "matched": 0} for k in TERMS}
def save():
    out = {"note": "Accounts opened 2021-2023, year counted only after the opening year; 2026 is Jan-Nov", "stat": stat, "groups": {}}
    for k, rows in seen.items():
        g = out["groups"][k] = {"n": len(rows), "by_year": {}}
        for i, y in enumerate(YEARS):
            v = [c[i] for o, c in rows if o < y]
            if len(v) < 30: continue
            bs = [random.choices(v, k=len(v)) for _ in range(600)]
            ci = lambda f: [round(f(v), 3)] + [round(x, 3) for x in (lambda s: (s[15], s[584]))(sorted(f(b) for b in bs))]
            g["by_year"][y] = {"n": len(v), "median": ci(st.median), "share_any": ci(lambda z: sum(x > 0 for x in z)/len(z)), "share_100plus": ci(lambda z: sum(x >= 100 for x in z)/len(z))}
    json.dump(out, open("totals.json", "w"), indent=1); return out
with ThreadPoolExecutor(3) as ex:
    for k, s, err in ex.map(run, jobs):
        if s is None: stat[k][err] += 1; continue
        stat[k]["windows"] += 1; stat[k]["over_10"] += s["userCount"] > 10; stat[k]["matched"] += s["userCount"]
        for u in s["nodes"]:
            if u and (k == "everyone" or group(u["bio"]) == k):
                seen[k].append((int(u["createdAt"][:4]), [u[f"y{y}"]["contributionCalendar"]["totalContributions"] for y in YEARS]))
print(json.dumps(save())); print(round(time.time() - T0), "s")
