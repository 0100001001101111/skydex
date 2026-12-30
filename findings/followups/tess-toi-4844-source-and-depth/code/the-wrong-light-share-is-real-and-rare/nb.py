"""Gaia neighbours of every star whose header claims nearly all light but whose aperture holds much more"""
import pandas as pd,numpy as np,sys,os
from tap import tap
from concurrent.futures import ThreadPoolExecutor as T
L=[]
for s in(110,109,88):
    d=pd.read_csv('out_%d.csv'%s); d=d[d.tmag>7]; L.append(d)
L=pd.concat(L); u=L.drop_duplicates('tic').reset_index(drop=True); print('stars fainter than 7 with header share above 0.9 and ratio below 0.8:',L.groupby('sector').size().to_dict(),'different stars',len(u))
def go(i):
    q=u.iloc[i:i+15]; o='gn_%d.csv'%i
    if not os.path.exists(o): tap("SELECT source_id,ra,dec,phot_g_mean_mag AS g,phot_rp_mean_mag AS rp,bp_rp FROM gaiadr3.gaia_source WHERE phot_g_mean_mag<16 AND ("+' OR '.join("1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%.6f,%.6f,0.0334))"%(a,b) for a,b in zip(q.ra,q.dec))+")",o,100)
with T(4) as p: list(p.map(go,range(0,len(u),15)))
G=pd.concat([pd.read_csv('gn_%d.csv'%i) for i in range(0,len(u),15)]); G['t']=G.rp.fillna(G.g-.5)
rows=[]
for _,r in L.iterrows():
    x=(G.ra-r.ra)*np.cos(np.radians(r.dec))*3600; y=(G.dec-r.dec)*3600; q=G.assign(sep=np.hypot(x,y)); q=q[q.sep<120]; me=q[q.sep<6]; n=q[q.sep>=6].sort_values('t')
    miss=r.sap*(1/r.ratio-1)*r.ratio  # e/s in the aperture above what the header allows
    fl=r.z*10**(-.4*(r.tmag-10)); ex=r.sap-r.exp*r.z/r.crowdsap
    rows.append(dict(sector=r.sector,tic=r.tic,cam='%d/%d'%(r.camera,r.ccd),tmag=r.tmag,gaia_rp=me.t.min() if len(me) else np.nan,header=round(r.crowdsap,3),seen=round(r.share,3),bkg=round(r.bkg),extra_es=round(ex),nb_mag=n.t.iloc[0] if len(n) else np.nan,nb_sep=round(n.sep.iloc[0],1) if len(n) else np.nan,nb_light=round(float((10**(-.4*(n.t-10))*r.z).sum()))))
R=pd.DataFrame(rows); R['nb_share_needed']=(R.extra_es/R.nb_light).round(3); R.to_csv('neighbours.csv',index=False); print(R.sort_values(['sector','seen']).to_string())
