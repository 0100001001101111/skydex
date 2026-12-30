"""ASAS-SN g from forced fluxes: each star's flux divided by its own median per camera, minus the median of comparison stars in the same exposure.
Seasons run June to May (split at year + 0.42) as in the entry; zero = season 2018-19 of the same camera. Hot stars are controls the entry did not have."""
import pandas as pd,numpy as np,glob
S=4818044770206932864; A=pd.read_csv('src/asassn_stars.csv'); C=[c for c in A.source_id if c!=S]
L=[]
for f in glob.glob('as/*.csv'):
    x=pd.read_csv(f,comment='#',low_memory=False,usecols=['bjd','flux','flux_err','limit','quality','camera','image_num','band','field']); x['id']=int(f[3:-4]); L.append(x)
d=pd.concat(L); d=d[(d.band=='g')&(d.quality==0)&(d.limit>16.8)]; d['mjd']=d.bjd-2400000.5; d['n']=np.floor(d.mjd-.1).astype(int)
g=d.groupby(['id','camera','n']).flux.median().unstack(0); g=g.reset_index(); y=2000+(g.n-51544.5)/365.25; g['s']=np.floor(y-.42).astype(int); g['y']=y
ids=[c for c in g if c not in('camera','n','s','y')]; H=[i for i in ids if i!=S and i not in C]; C=[c for c in C if c in ids]
z=g.copy()
for c,q in g.groupby('camera'):
    b=q[q.s==2018]
    z.loc[q.index,ids]=q[ids]/b[ids].median().where(b[ids].notna().sum()>=8)
o=z[['camera','n','s','y']].copy()
for i in ids: r=z[[c for c in C if c!=i]]; o[i]=(z[i]/r.median(axis=1)).where(r.notna().sum(axis=1)>=6)
o.to_csv('nightly.csv',index=False,float_format='%.4f'); hot=pd.read_csv('hot.csv').set_index('source_id')
def me(x):
    x=x.dropna()
    if len(x)<5: return np.nan,np.nan,len(x)
    m=x.median(); return -2.5*np.log10(m),1.0857*1.253*1.4826*(x-m).abs().median()/len(x)**.5/m,len(x)
def season(i):   # mean over cameras weighted by error
    R={}
    for s,q in o.groupby('s'):
        v=[me(k[i]) for _,k in q.groupby('camera')]; v=[a for a in v if np.isfinite(a[0]) and a[1]>0]
        if v: v=np.array(v); w=1/(v[:,1]**2+.01**2); R[s]=((v[:,0]*w).sum()/w.sum(),w.sum()**-.5,int(v[:,2].sum()))
    return R
if __name__=='__main__':
    T={i:season(i) for i in ids}; ss=sorted(T[S]); print('season        ',' '.join('%7d'%s for s in ss))
    f=lambda i:' '.join('%+7.3f'%T[i][s][0] if s in T[i] else '      -' for s in ss)
    print('STAR           ',f(S)); print('  error        ',' '.join('%7.3f'%T[S][s][1] for s in ss)); print('  camera-nights',' '.join('%7d'%T[S][s][2] for s in ss))
    for i in C: print('comp',str(i)[-9:],f(i))
    for i in sorted(H,key=lambda i:hot.sep[i]): print('hot G %.1f c %+.2f %.1fdeg %s'%(hot.g[i],hot.bp_rp[i],hot.sep[i]/3600,str(i)[-7:]),f(i))
    rows=[(('star' if i==S else 'comparison' if i in C else 'hot'),i,s,*T[i][s]) for i in ids for s in T[i]]; pd.DataFrame(rows,columns='kind source_id season offset err nights'.split()).round(4).to_csv('seasons.csv',index=False)
