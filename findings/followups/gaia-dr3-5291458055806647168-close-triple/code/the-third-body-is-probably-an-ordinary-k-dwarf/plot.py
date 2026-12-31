import numpy as np,pandas as pd,both as B
q=np.load('both.npy'); v,inc=q[:9],q[9]; x,z=B.Q.path3(v); z=z*np.cos(np.radians(inc)); s,c=B.S.s,B.S.c; p,C,r=B.ga(v,inc,full=True); w=1/np.hypot(B.S.d['s'],.03); u=p[5:7]/np.hypot(*p[5:7]); pr=u[0]*s+u[1]*c
y=B.yy-B.X0@p[:5]+z*(u[0]*c-u[1]*s)*q[10]; k=abs(pr)>.3; X=x[k]; Y=y[k]/pr[k]; W=(w[k]*pr[k])**2; o=np.argsort(X); g=np.array_split(o,12); a=[(np.average(X[i],weights=W[i]),np.average(Y[i],weights=W[i]),W[i].sum()**-.5) for i in g]
pd.DataFrame([(round(i,3),round(j,3)) for i,j,_ in a],columns=['x','y']).to_csv('p_gaia.csv',index=False); print(k.sum(),'passes; bin errors',np.round([i[2] for i in a],3)); l=np.array([X.min(),X.max()])
for n,f in (('K',.364),('dark',.439)): pd.DataFrame(dict(x=l.round(3),y=(l*f).round(3))).to_csv('p_%s.csv'%n,index=False)
