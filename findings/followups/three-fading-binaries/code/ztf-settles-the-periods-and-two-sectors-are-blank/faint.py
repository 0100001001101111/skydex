from base import *
for k,p,t0 in (('9893',420.3340645/1440,2941.5369589),('5185',508.9715629/1440,4328.1449483),('5185',508.8888587/1440,4328.1456073)):
    t,m,e,f,c=ztf(k,True); print(k,'period',p*1440,'ZTF points',len(t)); o=np.argsort(-m)
    for i in o[:6]: print('   %.4f %s %+.2f +- %.2f flag %d  %.1f min from mid-eclipse'%(t[i],f[i],m[i],e[i],c[i],dt(t[i],p,t0)))
    q=np.abs(dt(t,p,t0))<12; print('   points within 12 min of mid:',[(round(float(dt(t[i],p,t0)),1),f[i],round(float(m[i]),2)) for i in np.where(q)[0]])
    g=gaia(k); q=np.abs(dt(g[:,0],p,t0))<15; print('   Gaia within 15 min:',[(round(float(dt(a[0],p,t0)),1),round(float(a[1]),2)) for a in g[q]])
