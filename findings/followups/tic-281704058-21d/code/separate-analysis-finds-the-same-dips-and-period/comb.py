"""All comparison dips together, by moment; and which stretch of data each dip has"""
import pandas as pd,numpy as np,glob
f=lambda q:(lambda e:((q.depth/e**2).sum()/(1/e**2).sum(),(1/e**2).sum()**-.5))(np.maximum(q.formal,q.scatter))
c=pd.concat([pd.read_csv(f'dips_{s}.csv') for s in 'ABCDE']); T=pd.read_csv('dips_T.csv'); T=T[T.version=='main']
z=c.depth/np.maximum(c.formal,c.scatter); print('comparison stars: %d dips, %.0f+-%.0f ppm; single values scatter %.2f sigma, highest %.1f'%(len(c),*f(c),z.std(),z.max()))
O=[]
for r in T.itertuples():
    q=c[c.cycle==r.cycle]; m,e=f(q); O.append((r.sector,r.cycle,r.depth,max(r.formal,r.scatter),m,e,len(q)))
o=pd.DataFrame(O,columns='sector cycle star err others err_others n'.split()); print(o.round(0).to_string(index=False)); o.round(1).to_csv('by_dip.csv',index=False)
n=o.star-o.others; e=np.hypot(o.err,o.err_others); w=1/e**2; print('star minus the others at the same moments: %.0f+-%.0f ppm, %.1f sigma'%((n*w).sum()/w.sum(),w.sum()**-.5,(n*w).sum()/w.sum()**.5))
for nm,g in(('odd',T.cycle%2==1),('even',T.cycle%2==0),('sectors before 100',T.sector<100),('sectors from 100',T.sector>100)): print(nm,int(g.sum()),'dips: %.0f+-%.0f ppm'%f(T[g]))
b=pd.read_csv('src/dips.csv'); b=b[b.light=='light_curve']; print('entry, main light curve, minus own: mean %.0f ppm, scatter %.0f'%((b.loss_ppm.values-T.depth.values).mean(),(b.loss_ppm.values-T.depth.values).std()))
