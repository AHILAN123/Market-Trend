import json,csv,collections,sys
import os
S=os.environ.get('MARKET_TREND_DOWNLOADS','downloads')+'/'  # folder holding the original downloads
OUT=sys.argv[1]
A='2026-12-18'
rows=[]
for f,unit,sid in [('eurostat_ict.json','thousand persons','EU_ICT_SPEC_EMP'),('eurostat_ict_pc.json','% of total employment','EU_ICT_SPEC_SHARE')]:
    d=json.load(open(S+f)); dims=d['id']; sz=d['size']
    inv={k:{v:kk for kk,v in d['dimension'][k]['category']['index'].items()} for k in dims}
    for k,v in d['value'].items():
        k=int(k); c={}
        for dim,s in zip(reversed(dims),reversed(sz)):
            c[dim]=inv[dim][k%s]; k//=s
        if int(c['time'])>=2012:
            rows.append([sid,'Employed ICT specialists (broad ISCO-08 definition)',c['geo'],c['time'],v,unit,'observed','Eurostat isoc_sks_itspt','Eurostat','https://ec.europa.eu/eurostat/databrowser/view/isoc_sks_itspt/default/table','A',A,'EU-LFS based; series break 2021 (IESS regulation) - compare levels across 2020/2021 with caution'])
m=collections.defaultdict(list)
for r in csv.DictReader(open(S+'indeed_us_sector.csv')):
    if r['display_name']=='Software Development' and r['variable']=='total postings':
        m[r['date'][:7]].append(float(r['indeed_job_postings_index']))
for k in sorted(m):
    rows.append(['US_INDEED_SWDEV_IDX','Indeed Software Development job postings index (total postings, 7-day avg, monthly mean of daily values)','United States',k,round(sum(m[k])/len(m[k]),1),'index, 1 Feb 2020=100','observed','Indeed Hiring Lab job_postings_tracker (job_postings_by_sector_US.csv)','Indeed Hiring Lab','https://github.com/hiring-lab/job_postings_tracker','B',A,'Seasonally adjusted daily index averaged by month by researcher; 2026-12 partial month (to 4 Dec)'])
with open(OUT,'a',newline='') as fh: csv.writer(fh).writerows(rows)
print(len(rows))
