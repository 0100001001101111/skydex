"""Is there another Kepler star with the same clock? (python3 clock.py) KOI table and the Kepler eclipsing binary catalogue; periods in ratios 1/4 to 4"""
import csv,numpy as np
S=[]
for r in csv.DictReader(open('d/koi.csv')):
    if r['koi_period'] and r['koi_time0bk']: S.append((int(r['kepid']),r['kepoi_name'],float(r['koi_period']),float(r['koi_time0bk']),float(r['koi_depth'] or 0),float(r['ra']),float(r['dec'])))
nk=len(S)
for l in open('d/eb.tsv'):
    f=[x.strip() for x in l.rstrip('\n').split('\t')]
    try:
        t=float(f[2]); t=t-2454833 if t>2.4e6 else (t-54833 if t>5e4 else t)
        S.append((int(f[0]),'EB',float(f[1]),t,0.,float(f[3]),float(f[4])))
    except Exception: pass
print(nk,'KOI and',len(S)-nk,'eclipsing binaries')
for n,k,P,T,ra,de in(('KOI-3226.01',5544450,4.2939203,2455662.1202-2454833,294.897338,40.798157),('KOI-7770.01',6198256,3.5483014,2455692.2329-2454833,289.711456,41.529687)):
    near=0
    for s in S:
        if s[0]==k: continue
        sep=np.hypot((s[5]-ra)*np.cos(np.radians(de)),s[6]-de)
        near+=sep<.5
        for a,b in((1,1),(1,2),(2,1),(1,3),(3,1),(1,4),(4,1),(2,3),(3,2)):
            p=s[2]*a/b
            if abs(p/P-1)<1.5e-4:
                d=[abs((T-s[3]+j*P+s[2]/2)%s[2]-s[2]/2)*24 for j in range(4)]
                print('  %s: %s KIC %d period %.5f (x%d/%d), %.0f ppm, %.2f deg away, dips miss each other by %.1f h'%(n,s[1],s[0],s[2],a,b,s[4],sep,min(d)))
    print(n,'- listed stars within half a degree:',near)
