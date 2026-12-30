"""WISE catalogue around the star in tiles, single exposures of the star"""
import requests,time
from concurrent.futures import ThreadPoolExecutor as T
Q={'neo':"select mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w1flux,w1sigflux,w2flux,w2sigflux,qual_frame,qi_fact,saa_sep,moon_masked,cc_flags,ra,dec,sigra,sigdec from neowiser_p1bs_psd where contains(point('ICRS',ra,dec),circle('ICRS',70.076173,-7.749252,0.0008))=1"}
for i,a in enumerate((68.6,69.6,70.6,71.6)):
    for j,d in enumerate((-9.25,-8.25,-7.25,-6.25)): Q[f'aw_{i}{j}']=f"select ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w3mpro,w3sigmpro,w3snr,ext_flg,cc_flags from allwise_p3as_psd where contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},0.45))=1 and w2mpro<15.8 and w1mpro-w2mpro>0.8"
def g(k):
    for _ in range(3):
        try:
            r=requests.post('https://irsa.ipac.caltech.edu/TAP/async',data=dict(QUERY=Q[k],FORMAT='csv',PHASE='RUN',LANG='ADQL',REQUEST='doQuery'),timeout=40,allow_redirects=False); u=r.headers['Location']
            for _ in range(90):
                p=requests.get(u+'/phase',timeout=30).text
                if p in('COMPLETED','ERROR','ABORTED'): break
                time.sleep(4)
            if p=='COMPLETED': t=requests.get(u+'/results/result',timeout=60).text; open(k+'.csv','w').write(t); return k,len(t.splitlines())
        except Exception as e: err=e
    return k,'failed'
with T(5) as p: 
    for r in p.map(g,Q): print(*r,flush=True)
