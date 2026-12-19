import csv,collections,sys
import os
S=os.environ.get('MARKET_TREND_DOWNLOADS','downloads')+'/'  # folder holding the original downloads
OUT=sys.argv[1]; A='2026-12-18'; R=[]
for c,name in [('GB','United Kingdom'),('DE','Germany'),('CA','Canada'),('AU','Australia'),('FR','France')]:
    try:
        m=collections.defaultdict(list)
        for r in csv.DictReader(open(S+f'indeed_{c}.csv')):
            if r['display_name'] in ('Software Development','Software development') and r['variable']=='total postings':
                m[r['date'][:7]].append(float(r['indeed_job_postings_index']))
        ks=sorted(m); 
        if not ks: print(c,'no rows'); continue
        pk=max((max(v),k) for k,v in m.items()); lo=min((min(v),k) for k,v in m.items() if k>pk[1])
        print(c,'peak',pk,'low after peak',lo,'latest',ks[-1],round(sum(m[ks[-1]])/len(m[ks[-1]]),1))
        for k in ks:
            if k[5:] in ('02','08') or k==ks[-1]:
                R.append([f'{c}_INDEED_SWDEV_IDX','Indeed Software Development job postings index (total postings, monthly mean)',name,k,round(sum(m[k])/len(m[k]),1),'index, 1 Feb 2020=100','observed',f'Indeed Hiring Lab job_postings_tracker ({c})','Indeed Hiring Lab','https://github.com/hiring-lab/job_postings_tracker','B',A,'Feb and Aug of each year plus latest month (partial); India not covered by the tracker'])
    except Exception as e: print(c,e)
# salary comparison
fx={'IND':94.0229,'USA':1,'GBR':1/1.3402,'DEU':1/1.1501,'SGP':1.2798,'POL':3.7276}  # LCU per USD, 2026 YTD avg
ppp={'IND':20.024,'USA':1,'GBR':0.661,'DEU':0.719,'SGP':0.788,'POL':1.91}  # IMF PPPEX 2026 (projection)
sal=[('IND','India',1425141,'INR',2047),('USA','United States',141000,'USD',6036),('GBR','United Kingdom',52030,'GBP',512),('DEU','Germany',65771,'EUR',164),('SGP','Singapore',85152,'SGD',334),('POL','Poland',121327,'PLN',94)]
LV='https://www.levels.fyi/t/software-engineer/levels/entry-level/locations/'
slug={'IND':'india','USA':'united-states','GBR':'united-kingdom','DEU':'germany','SGP':'singapore','POL':'poland'}
for c,n,v,cur,cnt in sal:
    u=LV+slug[c]
    R.append(['LEVELS_ENTRY_SWE_TC_LCU','Entry-level software engineer median total compensation (local currency)',n,'2026-12 snapshot',v,cur+'/yr','observed','Levels.fyi entry-level Software Engineer by location','Levels.fyi',u,'C',A,f'Self-reported, n={cnt}; skewed to large tech/product firms; total comp incl. stock/bonus'])
    R.append(['LEVELS_ENTRY_SWE_TC_USD','Entry-level SWE median total comp, nominal USD (2026 YTD avg FX)',n,'2026-12 snapshot',round(v/fx[c]),'USD/yr','estimated','Derived: Levels.fyi / FRED FX','Researcher calculation',u,'C',A,'FX = 2026 Jan-Dec11 average (FRED)'])
    R.append(['LEVELS_ENTRY_SWE_TC_PPP','Entry-level SWE median total comp, PPP intl $ (IMF PPPEX 2026)',n,'2026-12 snapshot',round(v/ppp[c]),'intl $/yr','estimated','Derived: Levels.fyi / IMF PPPEX','Researcher calculation',u,'C',A,'GDP-wide PPP, not tech-worker basket; IMF 2026 PPP is a projection'])
    print(n, v, round(v/fx[c]), round(v/ppp[c]))
v=336000
R.append(['IND_MASS_FRESHER_CTC','Mass-recruiter IT services fresher CTC (TCS ASE trainee)','India','2026',v,'INR/yr','observed','Rs 3.16 LPA in 2007, Rs 3.36 LPA in 2026 (Business Today citing Careers360)','Business Today','https://www.businesstoday.in/latest/trends/story/rs-316-lpa-in-2007-rs-336-lpa-in-2026-indias-it-fresher-pay-freezes-even-as-revenues-double-515211-2026-02-09','C',A,'Range Rs 3-4 LPA across Infosys/Wipro/Accenture'])
R.append(['IND_MASS_FRESHER_CTC_USD','Mass-recruiter fresher CTC nominal USD','India','2026',round(v/fx['IND']),'USD/yr','estimated','Derived','Researcher calculation','https://fred.stlouisfed.org/series/DEXINUS','C',A,''])
R.append(['IND_MASS_FRESHER_CTC_PPP','Mass-recruiter fresher CTC PPP intl $','India','2026',round(v/ppp['IND']),'intl $/yr','estimated','Derived (IMF PPPEX 2026)','Researcher calculation','https://www.imf.org/external/datamapper/PPPEX','C',A,''])
print('mass',round(v/fx['IND']),round(v/ppp['IND']))
with open(OUT,'a',newline='') as fh: csv.writer(fh).writerows(R)
print(len(R))
