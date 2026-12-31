"""How often does Gaia DR4 list a faint second source beside a star as bright as C (G 9.0-9.9)?"""
import pandas as pd,numpy as np,glob
d=pd.concat([pd.read_csv(f) for f in sorted(glob.glob('br[0-9].csv'))]).drop_duplicates('source_id'); d['pix']=d.source_id//2**35; o=[]; N=0
for _,g in d.groupby('pix'):
    for a in g[g.g.between(9.0,9.9)].itertuples():
        N+=1
        for b in g[g.source_id!=a.source_id].itertuples():
            dx=(b.ra-a.ra)*np.cos(np.radians(a.dec))*3600; dy=(b.dec-a.dec)*3600; s=np.hypot(dx,dy)
            if s<5: o.append((a.source_id,a.g,b.g,b.g-a.g,s,np.degrees(np.arctan2(dx,dy))%360,b.p,a.p,b.n,b.vp))
x=pd.DataFrame(o,columns='star g g2 dg sep pa plx2 plx n vp'.split()).sort_values('sep'); print('stars',N); print(x.round(2).to_string(index=False))
k=x[(x.sep<1.5)&(x.dg>4.5)]; print('fainter by >4.5 mag and within 1.5 arcsec:',len(k),'stars',k.star.nunique()); 
bg=x[(x.sep.between(2,5))&(x.dg.between(4.5,7.5))]; print('4.5-7.5 mag fainter at 2-5 arcsec: %d, so chance within 1.5 arcsec per star %.4f'%(len(bg),len(bg)/N*1.5**2/21))
