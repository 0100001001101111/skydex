"""Do light single white dwarfs (0.35-0.50 Suns) show the pattern by themselves? Uses a wider sample."""
import numpy as np,pandas as pd,sys
import ctl as K
from ctl import *
from concurrent.futures import ProcessPoolExecutor as PE
off=np.load('off.npy')[:8]; v={l.split('\t')[0].strip():l.split('\t') for l in open('vin.tsv')}
e=pd.read_csv('low.csv'); e=e[e.u_sdss_mag.notna()&(e.eu<.05)&(e.source_id!=tid)]; ids=e.source_id.astype(str).values; da=np.array([i in v and v[i][1].strip()=='DA' and float(v[i][2])>.9 for i in ids]); e=e[da]; ids=ids[da]
K.Y=e[['g3','bp','rp','u_sdss_mag','g_sdss_mag','r_sdss_mag','i_sdss_mag','z_sdss_mag']].values; K.E=np.hypot(np.c_[np.full((len(e),3),.004),e[['eu','eg','er','ei','ez']].values*1.086],[.01,.01,.01,.03,.01,.01,.01,.015]); K.dm=5*np.log10(100/(e.parallax.values+.03))
def f(i): return K.one(i,off)
if __name__=='__main__':
    with PE(8) as ex: R=np.array(list(ex.map(f,range(len(e)),chunksize=4)))
    obs=np.load('obs.npy'); res0=np.load('res.npy'); C=np.cov(res0.T)+np.diag(np.full(8,2e-6)); Ci=np.linalg.pinv(C,rcond=1e-6); D=np.array([.007,.009,-.013,-.114,.025,.007,-.012,-.026]); z=np.array([(r@Ci@D)/(D@Ci@D) for r in R[:,3:]*K.E]); k=(R[:,0]>.35)&(R[:,0]<.5)&(R[:,1]>13500)&(R[:,1]<20000); q=e.assign(m=R[:,0],T=R[:,1],z=z)[k]
    print('light hydrogen white dwarfs, 0.35-0.50 Suns, 13,500-20,000 K:',k.sum()); print('pattern strength: middle %.2f, scatter %.2f; at least 0.95: %d; LDS 191 B %.2f'%(np.median(q.z),1.4826*np.median(abs(q.z-np.median(q.z))),(q.z>=.95).sum(),(obs@Ci@D)/(D@Ci@D))); print(np.sort(q.z.values).round(2).tolist()); print('with quiet position (ruwe<1.05): middle %.2f of %d'%(q.z[q.ruwe<1.05].median(),(q.ruwe<1.05).sum()))
