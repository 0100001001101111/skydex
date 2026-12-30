"""Nightly ASAS-SN g magnitude of each star against the entry's comparison stars, per camera, zeroed on 2023-07 to 2025-06.
Leave-one-out for comparison stars, so their scatter is the real noise. blue stars are extra controls."""
import pandas as pd,numpy as np,glob,sys
S=2274129833990167680; BL=[2273302382771505024,2276592430799302912,2274076297221555968]
L=[]
for f in glob.glob('as/*.csv'):
    d=pd.read_csv(f,comment='#',low_memory=False); d['id']=int(f[3:-4]); L.append(d)
d=pd.concat(L); d['mjd']=d.bjd-2400000.5
d=d[(d.band=='g')&(d.detected==1)&(d.quality==0)&(d.mag_err<0.1)]
if len(sys.argv)>1: print(d.groupby(['id','camera']).mjd.agg(['size','min','max']).round(1).to_string())
d['n']=np.floor(d.mjd+0.4).astype(int)
g=d.groupby(['id','camera','n']).mag.median().unstack(0)
C=[c for c in g if c!=S and c not in BL]
base=(g.index.get_level_values('n')>=60130)&(g.index.get_level_values('n')<60850)
z=g-g[base].groupby('camera').median().reindex(g.index.get_level_values('camera')).values
out={}
for s in [S]+C+BL:
    r=z[[c for c in C if c!=s]]; ok=r.notna().sum(axis=1)>=5
    out[s]=(z[s]-r.median(axis=1))[ok]
o=pd.DataFrame(out).reset_index(); o.to_csv('asassn_nightly.csv',index=False,float_format='%.4f')
W=[('before',58000,58313),('drop 2018',58313,58450),('2019',58450,58850),('2020',58850,59180),('Dec 2020',59180,59250),('2021-22',59250,60130),('base',60130,60850),('Jul-Dec 2025',60850,61040),('Jan-Jun 2026',61040,61222),('Jul-Sep 2026',61222,61314),('Oct 2026',61314,61345),('Nov 2026',61345,61375),('Dec 2026',61375,61420)]
R=[]
for cam,q in list(o.groupby('camera'))+[('all',o)]:
    for w,a,b in W:
        t=q[(q.n>=a)&(q.n<b)]
        if len(t)<4: continue
        f=lambda x:(x.median(),1.253*1.4826*(x-x.median()).abs().median()/np.sqrt(max(1,x.notna().sum())))
        m,e=f(t[S]); cs=[t[c].median() for c in C]; bs=[t[c].median() for c in BL]
        R.append((cam,w,len(t),m,e,np.std(cs),np.max(np.abs(cs)),*bs))
R=pd.DataFrame(R,columns='camera window nights star err comp_sd comp_maxabs blue1 blue2 blue3'.split()).round(4); R.to_csv('asassn_windows.csv',index=False); print(R.to_string(index=False))
