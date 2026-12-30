# every RACS catalogue at the positions, and their neighbours, from CASDA
import requests,io,csv
from cadc import P
from concurrent.futures import ThreadPoolExecutor
T={'low1':'AS110.racs_dr1_gaussians_galacticcut_v2021_08_v02','low2':'AS110.racs_low2_v02','mid':'AS110.racs_mid_components_v01','high':'AS110.racs_high_components_v01'}
def q(s):
    for _ in range(3):
        try: return requests.get('https://casda.csiro.au/casda_vo_tools/tap/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=s),timeout=50).text
        except Exception as e: x=repr(e)
    return x
def go(a):
    k,t=a; ra,de=P[k]; s=q(f"select * from {T[t]} where 1=contains(point('ICRS',ra,dec),circle('ICRS',{ra},{de},{1.0}))"); open(f'cat/{k}_{t}.csv','w').write(s); return k,t,len(s.splitlines()),s[:80].replace('\n',' ')
if __name__=='__main__':
    import os; os.makedirs('cat',exist_ok=True)
    with ThreadPoolExecutor(6) as p: [print(r) for r in p.map(go,[(k,t) for k in P for t in T])]
    import math
    for k,(ra,de) in P.items():
        for t in T:
            for r in csv.DictReader(open(f'cat/{k}_{t}.csv')):
                try: s=math.hypot((float(r['ra'])-ra)*math.cos(math.radians(de)),float(r['dec'])-de)*3600
                except Exception: break
                if s<15: print(k,t,'%.1f"'%s,'total',r.get('total_flux') or r.get('total_flux_gaussian'),r.get('e_total_flux') or r.get('e_total_flux_gaussian'),'peak',r.get('peak_flux'),r.get('e_peak_flux'),'mjd',r.get('scan_start_mjd') or r.get('obs_start_time') or r.get('sbid'),r.get('field_id'))
