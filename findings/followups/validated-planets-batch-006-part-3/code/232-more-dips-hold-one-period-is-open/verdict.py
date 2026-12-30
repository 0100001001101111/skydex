import csv,re,glob
rd=lambda p:list(csv.DictReader(open(p)))
P=[]
for f in sorted(glob.glob('cat/*.csv')):
    for r in rd(f): r['batch']=re.search('batch-(.*).csv',f)[1]; P.append(r)
koi={r['kepoi_name']:r for r in rd('arch/koic.csv')}; k25={r['kepoi_name']:r for r in rd('arch/koi.csv')}
toi={r['toi']:r for r in rd('arch/toi.csv')}; tid={}
for r in toi.values(): tid.setdefault(r['tid'],[]).append(r)
k2={}
for r in rd('arch/k2.csv'): k2.setdefault(r['epic_hostname'],[]).append(r)
from collections import Counter
C=Counter()
for r in P:
    n,ids,p=r['object_name'],r['identifiers'],float(r['period_days']); o=[]
    for m in set(re.findall(r'KIC (\d+)',ids)):
        for t,k in (('cum',koi),('dr25',k25)):
            for x in k.values():
                if int(x['kepid'])==int(m): o.append(f"{t} {x['kepoi_name']} {x['koi_disposition']} score {x['koi_score']} P {x['koi_period']} {x['koi_comment'][:80]}")
    m=re.match(r'KOI-(\d+)\.(\d+)',n)
    if m:
        kk='K%05d.%s'%(int(m[1]),m[2])
        for t,k in (('cum',koi),('dr25',k25)):
            if kk in k: x=k[kk]; o.append(f"{t} {x['koi_disposition']} score {x['koi_score']} P {x['koi_period']} R {x['koi_prad']} {x['koi_comment'][:90]}")
    for m in set(re.findall(r'EPIC \d+',ids)):
        for x in k2.get(m,[]): o.append(f"k2 {x['epic_candname'] or x['pl_name']} {x['disposition']} P {x['pl_orbper']} R {x['pl_rade']} {re.sub('<[^>]*>','',x['disp_refname'])[:30]}")
    for m in set(re.findall(r'TIC (\d+)',ids)):
        for x in tid.get(m,[]): o.append(f"toi {x['toi']} {x['tfopwg_disp']} P {x['pl_orbper']} R {x['pl_rade']}")
    for x in o:
        for w in('FALSE POSITIVE','REFUTED',' FP ',' FA ',' APC ','CONFIRMED',' KP ',' CP '): 
            if w in x: C[w]+=1
    s=' ;; '.join(dict.fromkeys(o)); r['v']=s
    if r['batch'][:3] in('005','006','007') or any(w in s for w in('FALSE POSITIVE','REFUTED',' FP ',' FA ',' APC ')): print(r['batch'],n,'P %.4f R %.2f dur %.1f fpp %.4f pub %s |'%(p,float(r['radius_earth']),float(r['duration_hours']),float(r['fpp']),r['fpp_public_triceratops'][:6]),r['first_listed_by'][:40],'|',s[:420])
print(len(P),C)
