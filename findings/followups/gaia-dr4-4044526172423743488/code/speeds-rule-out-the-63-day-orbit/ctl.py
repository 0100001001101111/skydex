"""Control: other hot stars. (1) spectroscopic binaries with K 45-90 km/s, (2) stars whose sky orbit (dark companion) predicts K > 30 km/s. How calm are ten of their Gaia speeds?"""
import csv,math,os,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
import rv
A=[r for r in csv.DictReader(open('sb.csv')) if r['vbroad'] and 12<float(r['vbroad'])<60 and float(r['phot_g_mean_mag'])>11.3][:18]
B=[]
for r in csv.DictReader(open('sky.csv')):
    if float(r['significance'])<12:continue
    P,e=float(r['period']),float(r['eccentricity']);w=float(r['parallax'])-float(r['tentative_parallax_bias'] or 0)
    if w<.3:continue
    k=29.785*float(r['semi_major_axis'])/w*math.sin(math.radians(float(r['inclination'])))/(P/365.25)/math.sqrt(1-e*e);r['K']=k
    if k>25:B.append(r)
B=sorted(B,key=lambda r:-r['K'])[:18]
ids=[r['source_id'] for r in A+B];todo=[i for i in ids if not os.path.exists(f'rv_{i}.csv')]
with ThreadPoolExecutor(12) as t:list(t.map(lambda s:rv.safe(int(s)),todo))
rng=np.random.default_rng(1)
def calm(i):
    try:R=[(float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open(f'rv_{i}.csv')) if r['radial_velocity'] not in('','nan') and r['radial_velocity_error'] not in('','nan')]
    except Exception:return None
    if len(R)<10:return None
    v,s=np.array(R).T;o=[]
    for _ in range(500):
        j=rng.choice(len(v),10,False);x,y=v[j],1/np.maximum(s[j],1e-9)**2;c=[]
        for k in range(10):m=np.arange(10)!=k;g=np.sum(y[m]*x[m])/y[m].sum();c.append(np.sum(y[m]*(x[m]-g)**2))
        o.append(min(c))
    return len(v),np.median(s),np.median(o),100*np.mean(np.array(o)<=10.2)
for nm,L in(('spectroscopic binaries',A),('sky orbits',B)):
    print(nm);Z=[]
    for r in L:
        c=calm(r['source_id'])
        if c:k=float(r.get('K') or r['semi_amplitude_primary']);Z.append(c[3]);print('  %s G %.1f P %.1f K %.0f | speeds %d error %.1f | chi2 of the calmest nine of ten: %.0f, <= 10.2 in %.1f%%'%(r['source_id'],float(r['phot_g_mean_mag']),float(r['period']),k,*c))
    print('  stars',len(Z),'mean share as calm %.1f%%'%np.mean(Z) if Z else '')
