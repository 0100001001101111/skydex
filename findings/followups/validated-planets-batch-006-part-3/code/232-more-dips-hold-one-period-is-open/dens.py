# duration in the entry against the longest one: central transit, circular orbit, star from ExoFOP or the K2 table
import csv,re,numpy as np
from load import cat
T={}
for f in('ctoi.csv','toi.csv'):
    for r in csv.DictReader(open(f)):
        try: T[r['TIC ID']]=(float(r['Stellar Radius (R_Sun)']),float(r['Stellar log(g) (cm/s^2)'] or 0),r['Stellar Eff Temp (K)'],float(r['Stellar log(g) (cm/s^2) err'] or .1) if 'Stellar log(g) (cm/s^2) err' in r else .1)
        except (ValueError,KeyError): pass
K={}
for r in csv.DictReader(open('arch/k2st.csv')):
    if r['st_rad']: K.setdefault(r['epic_hostname'],[]).append((float(r['st_rad']),float(r['st_mass'] or 0),float(r['st_logg'] or 0),r['st_teff']))
O=[];miss=[]
for c in cat():
    P=float(c['period_days']); k=(float(c['depth_ppm'])*1e-6)**.5; Re=float(c['radius_earth'])/109.1/k; m=re.search(r'EPIC \d+',c['identifiers']); rr=[]
    if m and m[0] in K: rr=[(a,b/a**3 if b else 10**(g-4.438)/a) for a,b,g,_ in K[m[0]] if b or g]
    if c['tic'] in T and T[c['tic']][1]: R,g,te,eg=T[c['tic']]; rr.append((R,10**(g-4.438)/R))
    if not rr: miss.append((c['object_name'],round(Re,2))); continue
    D=float(c['duration_hours']); f=[13*(P/365.25)**(1/3)*(rho)**(-1/3)*(1+k) for _,rho in rr]; O.append((D/np.median(f),c['object_name'],P,D,Re,[(round(a,2),round(b,2),round(x,2)) for (a,b),x in zip(rr,f)]))
O.sort(reverse=True); print(len(O),'missing',miss)
for o in O[:28]: print('%.2f %-18s P %.3f D %.2f R_entry %.2f'%o[:5],o[5])
