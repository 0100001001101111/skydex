"""GALEX NUV (GUVcat, VizieR II/335) for single dwarfs within 200 pc in four fields (4 degrees radius) -> dwnuv.csv. Relation: NUV-G and absolute G against colour."""
import requests,pandas as pd,numpy as np,os
from concurrent.futures import ThreadPoolExecutor
F=['180.0+60.0','200.0+30.0','30.0-60.0','330.0-50.0']
def get(k):
    f=f'ga{k}.tsv'
    if not os.path.exists(f): open(f,'w').write(requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'II/335/galex_ais','-c':F[k],'-c.rd':'4','NUVmag':'<20.5','-out.max':'200000','-out':'RAJ2000,DEJ2000,NUVmag,e_NUVmag,Nafl'},timeout=100).text)
    X=[l.split('\t') for l in open(f) if l[0].isdigit()]; n=pd.DataFrame(X).iloc[:,:5].apply(pd.to_numeric,errors='coerce').to_numpy(); d=pd.read_csv(f'dw{k}.csv'); y=10.
    r=d.ra-d.pmra*y/3.6e6/np.cos(np.radians(d.dec)); e=d.dec-d.pmdec*y/3.6e6; o=[]
    for i in range(len(d)):
        s=np.hypot((n[:,0]-r[i])*np.cos(np.radians(e[i])),n[:,1]-e[i])*3600; j=np.nanargmin(s)
        if s[j]<4: o.append((d.source_id[i],d.parallax[i],d.g[i],d.bp_rp[i],*n[j,2:]))
    return pd.DataFrame(o,columns='source_id parallax g bp_rp nuv enuv fl'.split()),len(n)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as p: R=list(p.map(get,range(4)))
    print('GALEX sources',[r[1] for r in R]); d=pd.concat([r[0] for r in R]); d.to_csv('dwnuv.csv',index=False); d=d[(d.fl==0)&(d.enuv<.15)&(d.nuv>15)]; d['M']=d.g+5*np.log10(d.parallax/100); d['c']=d.nuv-d.g; print('dwarfs',len(d))
    for a in np.arange(.55,1.5,.1):
        k=d[d.bp_rp.between(a,a+.1)]; k=k[abs(k.M-k.M.median())<.7]
        if len(k)>3: print('%.2f'%(a+.05),len(k),'M_G %.2f'%k.M.median(),'NUV-G %.2f (%.2f %.2f)'%tuple(np.percentile(k.c,[50,16,84])))
