"""How far above the line of single dwarfs does the star sit, compared with neighbours at the same distance and behind the same dust? Compared with what the two cases predict."""
import numpy as np,pandas as pd
from light import m,L
d=pd.read_csv('nb2.csv'); d=d[d.source_id!=5291458055806647168]; C0=dict(bp_rp=1.4176,GK=15.790-13.239); d['GK']=d.phot_g_mean_mag-d.ks_m; d['M']=d.phot_g_mean_mag-5*np.log10(100/d.parallax); MS=15.790-5*np.log10(100/1.2816); print('neighbours',len(d),'star M_G %.2f +- %.2f (dust not removed)'%(MS,2.17*.022/1.28)); rs=np.random.default_rng(1)
def line(q,col,c0):  # brightness of the single-star ridge at colour c0: densest value of M - slope*(colour-c0)
    k=(abs(q[col]-c0)<.12)&q.M.between(4.5,9); x=q[k]; sl=S[col]; r=np.sort((x.M-sl*(x[col]-c0)).values); g=np.arange(5,8.5,.01); return g[np.argmax([np.exp(-.5*((r-a)/.12)**2).sum() for a in g])],r
S={}
for col,f in (('bp_rp',lambda a:-2.5*np.log10(a[1]/a[2])),('GK',lambda a:-2.5*np.log10(a[0]/a[5]))):
    a,b=L(.70),L(.80); S[col]=(-2.5*np.log10(a[0]/b[0]))/(f(a)-f(b)); c0=C0[col]; best,r=line(d,col,c0); bs=[line(d.sample(frac=1,replace=True,random_state=i),col,c0)[0] for i in range(60)]; h=best-MS
    print('%s: slope %.2f, line of single stars at the star\'s colour M_G %.2f +- %.2f from %d stars; star is %.2f mag above it; share of neighbours at least this high: %.2f; ridge half-width %.2f'%(col,S[col],best,np.std(bs),len(r),h,np.mean(r<best-h),np.percentile(abs(r[r>best-.35]-best),68)))
    grid=np.linspace(.3,1.1,801); T=np.array([L(x) for x in grid]); co=np.array([f(t) for t in T]); MGg=-2.5*np.log10(T[:,0])
    for nm,F in (('dark body + 0.69 pair',2*L(.69)),('K dwarf 0.79 + 0.47 pair',L(.79)+2*L(.47)),('K dwarf 0.85 + 0.50 pair',L(.85)+2*L(.50))): print('    predicted height, %-26s %.2f mag'%(nm,np.interp(-f(F),-co,MGg)-(-2.5*np.log10(F[0]))))
    pd.DataFrame(dict(x=d[col].round(4),y=d.M.round(3)))[lambda q:q.y.between(4.5,8.5)].sample(400,random_state=1).to_csv('cm_%s.csv'%col,index=False)
