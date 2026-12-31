"""ASAS-SN V3 (one at a time, 30 per minute allowed) and ZTF (4 at a time) light curves"""
import csv,time,requests,os,sys
from concurrent.futures import ThreadPoolExecutor as TP
R=list(csv.DictReader(open('ent/catalog.csv')))
def z(a):
    r,b=a; o='zt/%s_%s.csv'%(r['epic'],b)
    if os.path.exists(o): return
    try: q=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+%s+%s+0.0006&BANDNAME=%s&FORMAT=CSV&BAD_CATFLAGS_MASK=32768'%(r['ra_deg'],r['dec_deg'],b),timeout=80); open(o,'w').write(q.text); print(o,q.text.count('\n'),flush=True)
    except Exception as e: print(o,'failed',str(e)[:60],flush=True)
if sys.argv[1]=='ztf':
    with TP(4) as ex: list(ex.map(z,[(r,b) for r in R if float(r['dec_deg'])>-30 for b in 'gr']))
else:
  for r in R:
    o='as/%s.csv'%r['epic']
    if os.path.exists(o): continue
    t=time.time(); q=requests.get('https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20'+r['gaia_dr3']+'/lc?format=csv',timeout=90); print(r['epic'],q.status_code,len(q.text),flush=True)
    if q.status_code==200: open(o,'w').write(q.text)
    time.sleep(max(0,2.5-(time.time()-t)))
