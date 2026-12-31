"""Plot table: predicted shift (dark companion) against measured shift; and do the neighbour's scan distances matter for the speeds?"""
from joint import *
s=np.load('j_all.npy'); c=np.median(s,0); i=np.argmin((((s-c)/s.std(0))[:,[0,1,3,4,5,9,10]]**2).sum(1)); p=s[i].copy(); print('draw used: F %.2f plx %.3f tilt %.0f P %.0f'%(p[9],p[10],np.degrees(np.arccos(abs(p[7]))),p[0])); d=setup(); b=ya-p[10]*pf-model(p); s2=ea**2+np.exp(2*p[11]); W=d.X/s2[:,None]; q=np.linalg.solve(W.T@d.X+np.diag(d.pr**2),W.T@b); y=ya-p[10]*pf-d.X@q; u=p.copy(); u[9]=1; x=model(u)
o=np.argsort(x); t=[(np.average(x[k],weights=1/s2[k]),np.average(y[k],weights=1/s2[k])) for k in np.array_split(o,14)]; pd.DataFrame(np.round(t,3),columns=['x','y']).to_csv('p_sky.csv',index=False); print(np.round(t,2).tolist()); l=np.array([x.min(),x.max()])
for n,f in (('dark',1.),('star',-.3)): pd.DataFrame(dict(x=l.round(3),y=(l*f).round(3))).to_csv('p_%s.csv'%n,index=False)
r=v-rv(p[:6]); e=np.hypot(ev,2); k=np.array([np.argmin(abs(ta-z)) for z in tv]); z=eta[k]; g=abs(ta[k]-tv)<.05
for n,m in (('neighbour within 200 mas along the scan',g&(abs(z)<200)),('neighbour ahead',g&(z>200)),('neighbour behind',g&(z<-200))): print(n,m.sum(),'mean speed residual %.1f +- %.1f km/s'%(np.average(r[m],weights=1/e[m]**2),(1/e[m]**2).sum()**-.5)) if m.sum() else print(n,0)
