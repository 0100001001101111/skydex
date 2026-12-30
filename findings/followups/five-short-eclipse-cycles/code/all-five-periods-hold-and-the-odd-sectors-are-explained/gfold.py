from base import *
for k in P:
    g=gaia(k); d=dt(g[:,0],P[k],T0[k]); print(k,'P %.5f width %.1f'%(P[k],WID[k]),len(g),'visits, quartiles of light',np.round(np.percentile(g[:,1],[5,25,75,95]),2)); q=np.where(np.abs(d)<12)[0]
    print('   within 12 min:',[(round(float(d[i]),1),round(float(g[i,1]),2),round(float(g[i,0]),1)) for i in q[np.argsort(d[q])]]); o=np.argsort(g[:,1])[:8]; print('   faintest:',[(round(float(g[i,1]),2),round(float(d[i]),1),round(float(g[i,0]),1)) for i in o])
