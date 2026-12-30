"""Do the lines follow the brightness, exposure by exposure?"""
import pandas as pd,numpy as np
d=pd.read_csv('ew.csv'); H=['Hb','Hg','Hd','Ha']; He=['He4471','He4922','He5876','He6678','He5016']
def idx(g,L): 
    q=g[g.line.isin(L)].groupby('time_mjd'); return q.ew.sum(),q.err.apply(lambda e:(e**2).sum()**.5)
for f in('2161-53878-0003','3949-55650-0316'):
    g=d[d.file==f]; a,ae=idx(g,H); b,be=idx(g,He); print(pd.DataFrame(dict(Balmer=a,e=ae,HeI=b,e2=be)).round(1)); 
    n=3; t=np.arange(n)-1.; 
    for nm,v,e in(('Balmer',a,ae),('HeI',b,be)): v,e=v.values[:n],e.values[:n]; w=1/e**2; tb=(w*t).sum()/w.sum(); s=(w*(t-tb)*v).sum()/(w*(t-tb)**2).sum(); se=(w*(t-tb)**2).sum()**-.5; print(f'  {nm} trend over first three exposures {s:+.1f} ± {se:.1f} per exposure = {s/se:+.1f} sigma')
b=pd.read_csv('exposures.csv'); import json; F=json.load(open('fit.json'))
R=[]
for f in('2161-53878-0003','3949-55650-0316'):
    g=d[d.file==f]; (a,ae),(h,he)=idx(g,H),idx(g,He)
    for x in zip(a.index,a.values,ae.values,h.values,he.values): R.append((f,)+x)
R=pd.DataFrame(R,columns='file mjd balmer be he hee'.split()); t=b.hjd_minus_2450000+2450000-F['T0']; p=F['p']['g']; x=2*np.pi*t*F['f']; R['g_pred']=p[1]*np.cos(x)+p[2]*np.sin(x)+p[3]*np.cos(2*x)+p[4]*np.sin(2*x); R['phase']=(t*F['f'])%1
print(R.round(3).to_string()); R.round(4).to_csv('lines_vs_phase.csv',index=False)
for k in(slice(0,3),slice(3,8)):
    q=R[k]; print('mean Balmer',[round(v,1) for v in(np.average(q.balmer,weights=q.be**-2.),)])
for c,e in(('balmer','be'),('he','hee')):
    q=R.iloc[[0,1,2,6,7]]; A=q.iloc[:3];B=q.iloc[3:]; w=lambda z:(np.average(z[c],weights=z[e]**-2.),(z[e]**-2.).sum()**-.5); u,v=w(A),w(B); print(c,'2006 %.1f±%.1f  30 Mar 2011 %.1f±%.1f difference %.1f sigma'%(*u,*v,(u[0]-v[0])/np.hypot(u[1],v[1])), '29 Mar %.1f±%.1f'%w(R.iloc[3:6]))
