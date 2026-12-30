# Gaia sources around every host (20,000 au; dark hosts also at a place 0.3 degrees north, to count chance pairs), by source_id ranges
import csv,os,time,sys,hashlib
from concurrent.futures import ThreadPoolExecutor
from hpx import cover,ranges
from tap import tap
os.makedirs('nb',exist_ok=True); H=sorted(csv.DictReader(open('hosts.csv')),key=lambda r:int(r['source_id'])); B=[]; cur=[]; import numpy as np
def add(p):
    global cur; cur.append(p)
    if sum(map(len,cur))>3500: B.append(np.concatenate(cur)); cur=[]
for r in H:
    ra,de,x=float(r['ra']),float(r['dec']),20*float(r['parallax'])+2; add(cover(ra,de,x))
    if r['dark']=='1': add(cover(ra,de+(.3 if de<89 else -.3),x))
if cur: B.append(np.concatenate(cur))
print('batches',len(B),flush=True)
def go(p):
    Q=ranges(p); f='nb/'+hashlib.md5(p.tobytes()).hexdigest()[:12]+'.csv'
    for _ in range(6):
        if os.path.exists(f) and open(f).readline().startswith('source_id'): return 0
        try: tap("SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag AS g,bp_rp FROM gaiadr4.gaia_source WHERE parallax>1.4 AND phot_g_mean_mag<20.5 AND parallax_error<0.35 AND pmra_error<0.4 AND pmdec_error<0.4 AND ("+" OR ".join(f"source_id BETWEEN {a} AND {b}" for a,b in Q)+")",f,limit=200)
        except Exception as x: print(repr(x)[:80],flush=True)
        time.sleep(3)
    print('failed',f,flush=True); return 1
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else len(B)
    with ThreadPoolExecutor(int(os.environ.get('PAR',3))) as e: print('failed',sum(e.map(go,B[:n])),flush=True)
