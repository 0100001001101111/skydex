# ZTF g and r light curves of our star and of the controls north of -29 degrees
import csv,os,requests,time
from concurrent.futures import ThreadPoolExecutor
L=[('target','272.0762098','-20.5800989')]+[(r['id'],r['ra'],r['dec']) for r in csv.DictReader(open('controls.csv')) if float(r['dec'])>-29.5]
def go(a):
    s,ra,de=a; f=f'zt/{s}.csv'
    for _ in range(3):
        if os.path.exists(f): return 0
        try:
            r=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params=dict(POS=f'CIRCLE {ra} {de} 0.0003',BANDNAME='g,r',FORMAT='CSV',BAD_CATFLAGS_MASK=32768),timeout=60)
            if r.ok and r.text.startswith('oid'): open(f,'w').write(r.text); return 0
        except Exception: pass
        time.sleep(1)
    return 1
if __name__=='__main__':
    print(len(L),flush=True)
    with ThreadPoolExecutor(6) as p: print('missing',sum(p.map(go,L)))
