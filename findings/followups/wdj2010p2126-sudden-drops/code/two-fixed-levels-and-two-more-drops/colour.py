"""Depth in g and r from the entry's own neighbour-corrected table (field 592), the same nights in both bands, bright and faint windows; what cooling or dust would give."""
import pandas as pd,numpy as np
z=pd.read_csv('entry_ztf_nights.csv'); z=z[z.field==592]
B=[(59040,59180),(59300,59517),(59700,59892),(60040,60117),(60400,60464)]; F=[(58200,58440),(58570,58810),(59521,59540),(59896,59915),(60134,60220),(60470,60661)]
rng=np.random.default_rng(3); rs=[]
def lev(b,W): return [z[(z.band==b)&z.mjd.between(*w)].corrected_mag.values for w in W]
D={}
for b in 'gr':
    b1,f1=lev(b,B),lev(b,F); D[b]=(b1,f1); print(b,'bright',[round(np.median(x),3) for x in b1],'faint',[round(np.median(x),3) for x in f1])
def dep(b,i,j): return np.mean([np.median(D[b][1][k]) for k in j])-np.mean([np.median(D[b][0][k]) for k in i])
d=[dep(b,range(5),range(6)) for b in 'gr']
for _ in range(4000):
    i=rng.integers(0,5,5); j=rng.integers(0,6,6); rs.append([dep(b,i,j) for b in 'gr'])
rs=np.array(rs); q=rs[:,1]/rs[:,0]; print('depth g %.3f +- %.3f r %.3f +- %.3f ratio r/g %.3f +- %.3f (95%%: %.2f-%.2f)'%(d[0],rs[:,0].std(),d[1],rs[:,1].std(),d[1]/d[0],q.std(),*np.percentile(q,[2.5,97.5])))
bb=lambda l,T:1/(np.exp(1.43878e8/(l*T))-1)
for T in(25000,37000,60000):
    for dT in(.8,.9): g,r=[2.5*np.log10(bb(l,T)/bb(l,T*dT)) for l in(4746,6366)]; print('blackbody %d K cooling to %d: g %.3f r %.3f ratio %.3f'%(T,T*dT,g,r,r/g))
print('grey cover: 1.00; interstellar-like dust (Rv 3.1): %.2f'%(2.32/3.17*1.0))
