import csv,json,sys
import os
S=os.environ.get('MARKET_TREND_DOWNLOADS','downloads')+'/'  # folder holding the original downloads
OUT=sys.argv[1]; A='2026-12-18'; R=[]
NY='https://www.newyorkfed.org/research/college-labor-market'
for r in csv.DictReader(open(S+'nyfed/college-labor-outcomes-by-major-data.csv')):
    if r['Major'] in ('Computer Science','Computer Engineering','Information Systems & Management','Overall'):
        for col,unit,sid in [('Unemployment Rate','%','UNEMP'),('Underemployment Rate','%','UNDEREMP'),('Median Wage Early Career','USD/yr','WAGE_EARLY'),('Median Wage Mid-Career','USD/yr','WAGE_MID')]:
            R.append([f"US_NYFED_{sid}_{r['Major'].split()[0].upper()}",f"NY Fed recent-grad {col} - {r['Major']}",'United States','2024',round(float(r[col]),2),unit,'observed','The Labor Market for Recent College Graduates - Outcomes by Major (release Feb 2026; ACS 2024)','Federal Reserve Bank of New York',NY,'A',A,'Recent grads aged 22-27; wages full-time bachelor-only; ACS-based; latest available major table in Dec 2026 refers to 2024'])
for r in csv.DictReader(open(S+'nyfed/college-labor-unemployment-data.csv')):
    m,d,y=r['Date'].split('/')
    if int(y)>=2010 and m in ('3','9') or (y=='2026'):
        for col in ['Recent graduates','All workers','College graduates','Young workers']:
            R.append([f"US_NYFED_UR_{col.replace(' ','_').upper()}",f"Unemployment rate - {col}",'United States',f"{y}-{int(m):02d}",r[col],'%','observed','The Labor Market for Recent College Graduates - unemployment data (2026:Q3 release, 2 Nov 2026)','Federal Reserve Bank of New York',NY,'A',A,'CPS/IPUMS, SA, 3-mo moving average; Oct 2025 estimated (missing data, shutdown)'])
for r in csv.DictReader(open(S+'nyfed/college-labor-underemployment-data.csv')):
    m,d,y=r['Date'].split('/')
    if int(y)>=2010 and m in ('3','9') or y=='2026':
        R.append(['US_NYFED_UNDEREMP_RECENT','Underemployment rate - recent graduates','United States',f"{y}-{int(m):02d}",list(r.values())[1],'%','observed','NY Fed college labor market - underemployment data','Federal Reserve Bank of New York',NY,'A',A,'Share in jobs not typically requiring a degree'])
d=json.load(open(S+'imf_pppex.json'))['values']['PPPEX']
for c in ['IND','USA','GBR','DEU','SGP','POL','CHN','JPN','KOR','VNM','PHL','ARE','SAU']:
    for y,v in d[c].items():
        if '2015'<=y<='2026':
            R.append(['IMF_PPPEX','Implied PPP conversion rate (LCU per international $)',c,y,round(v,4),'LCU per intl $','observed' if y<='2024' else ('estimated' if y=='2025' else 'projected'),'IMF World Economic Outlook DataMapper PPPEX','IMF','https://www.imf.org/external/datamapper/PPPEX','A',A,'Used in place of World Bank PA.NUS.PPP (WB API blocked by WAF/502 on access date); both anchored to ICP 2021; 2025-26 are IMF WEO estimates/projections'])
for s,c,unit in [('DEXINUS','IND','INR per USD'),('DEXUSUK','GBR','USD per GBP'),('DEXUSEU','EUR area','USD per EUR'),('DEXSIUS','SGP','SGD per USD'),('CCUSMA02PLM618N','POL','PLN per USD')]:
    rows=[r for r in csv.reader(open(S+f'fred_{s}.csv'))][1:]
    for y in ['2025','2026']:
        v=[float(r[1]) for r in rows if r[0].startswith(y) and r[1] not in ('','.')]
        R.append([f'FX_{s}',f'Exchange rate annual average ({unit})',c,y,round(sum(v)/len(v),4),unit,'observed','FRED series '+s,'Federal Reserve Board / OECD via FRED',f'https://fred.stlouisfed.org/series/{s}','A',A,'2026 = Jan to latest available (Dec 11 2026 daily; Nov 2026 monthly for PLN)'])
with open(OUT,'a',newline='') as fh: csv.writer(fh).writerows(R)
print(len(R))
