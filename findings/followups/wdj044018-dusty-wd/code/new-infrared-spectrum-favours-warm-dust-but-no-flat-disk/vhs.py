"""VHS near-infrared sources (Ks<18.6) in the same tiles, from the ESO archive"""
import requests
from concurrent.futures import ThreadPoolExecutor as T
def q(s,o):
    for _ in range(3):
        try:
            t=requests.post('https://archive.eso.org/tap_cat/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=100000,QUERY=s),timeout=100).text
            if t.upper().startswith('RA2000') or 'RA2000' in t[:80].upper(): open(o,'w').write(t); return o,len(t.splitlines())
            err=t[:200]
        except Exception as e: err=str(e)[:100]
    return o,err
C='SOURCEID,RA2000,DEC2000,YAPERMAG3,JAPERMAG3,JAPERMAG3ERR,KSAPERMAG3,KSAPERMAG3ERR,MERGEDCLASS,PRIORSEC,FRAMESETID,JHLCORSMJRADAS'
if __name__=='__main__':
    J=[(f"select {C} from safcat.VHS_CAT_V3 where RA2000 between {a}-0.46 and {a}+0.46 and DEC2000 between {d}-0.46 and {d}+0.46 and KSAPERMAG3>0 and KSAPERMAG3<18.6",f'vhs_{i}{j}.csv') for i,a in enumerate((68.6,69.6,70.6,71.6)) for j,d in enumerate((-9.25,-8.25,-7.25,-6.25))]
    J.append((f"select {C} from safcat.VHS_CAT_V3 where RA2000 between 70.0755 and 70.0768 and DEC2000 between -7.75 and -7.7485",'vhs_me.csv'))
    with T(6) as p: 
        for r in p.map(lambda a:q(*a),J): print(*r,flush=True)
