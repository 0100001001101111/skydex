"""Is there too much ultraviolet light? Each giant against field giants of the same red and infrared colours"""
import pandas as pd,numpy as np
from scipy.spatial import cKDTree
from viz import P
mad=lambda a:1.4826*np.median(np.abs(a-np.median(a)))
U=dict(A=[('ig','Umag','gmag','rImag','imag')],B=[('ig','Umag','gmag','rImag','imag')],C=[('sm','uPSF','gPSF','rPSF','iPSF'),('sm','vPSF','gPSF','rPSF','iPSF')],D=[('sm','vPSF','gPSF','rPSF','iPSF')])
def run(k,u,g,r,i,s,show=True):
    G=pd.read_csv(f'gf_{s}.csv'); C=pd.read_csv(f'{k}_{s}.csv'); a,b=C.columns[:2]; r0,d0=P[s]; c=np.cos(np.radians(d0)); X=lambda x,y:np.c_[(x-r0)*c*3600,(y-d0)*3600]
    dd,j=cKDTree(X(C[a],C[b])).query(X(G.ra,G.dec)); m=dd<1.; G=G[m].reset_index(drop=True); C=C.iloc[j[m]].reset_index(drop=True); d=pd.concat([G,C],axis=1)
    if 'saturated' in d: d=d[d.saturated==0]
    d=d.dropna(subset=[u,g,r,i]).drop_duplicates('source_id'); d['s']=np.hypot(*X(d.ra,d.dec).T); d['jk']=d.j_m-d.ks_m; d['MK']=d.ks_m+5+5*np.log10(np.clip(d.parallax,.02,None)/1000)
    me=d[d.s<1.5]
    if len(me)==0: print(s,u,'target not matched',len(d)); return
    me=me.iloc[0]; d['c1']=d.bp-d.rp; f=d[(d.s>1.5)&(d.MK<.5)&(d.parallax<1.5)&((d.c1-(me.bp-me.rp)).abs()<.45)&((d.jk-me.jk).abs()<.25)]
    y=f[u]-f[g]; A=np.c_[np.ones(len(f)),f.c1-(me.bp-me.rp),f.jk-me.jk,f[g]-f[r]-(me[g]-me[r])]; w=np.ones(len(f),bool)
    for _ in range(6): p,*_r=np.linalg.lstsq(A[w],y[w],rcond=None); q=y-A@p; w=(q.abs()<3*mad(q[w])).values
    v=me[u]-me[g]; print('%s %s: %s-%s = %.2f | %d field giants of the same colours: %.2f, scatter %.2f | difference %+.2f = %.1f scatters; bluer than %d of %d'%(s,k,u,g,v,len(f),p[0],mad(q),v-p[0],(v-p[0])/mad(q),(q>v-p[0]).sum(),len(f))); print('    most ultraviolet field giants:',np.round(np.sort(q.values)[:6],2)); return s,u,v-p[0],mad(q),len(f)
if __name__=='__main__':
    O=[run(*t,s) for s in U for t in U[s]]; pd.DataFrame(O,columns='star k band diff scatter n'.split()[:1]+['band','diff','scatter','n']).round(3).to_csv('uv.csv',index=False)
