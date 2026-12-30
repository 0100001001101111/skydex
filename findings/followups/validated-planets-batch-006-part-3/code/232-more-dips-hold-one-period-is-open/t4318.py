# TOI-4318.01: strength of a dip at every moment (local curves), then every period between 1.125 and 1.144 days with free phase
from full import *; import json
c=C['TOI-4318.01']; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24
def single(a):
    x0,x,y=a; O=loc2(x,y,1e4,x0,dur,.4,4,1/96); return O[0][1:] if O else (0,np.inf)
def table(t,y):
    g=np.arange(t.min(),t.max(),.01); g=g[np.array([(abs(t-a)<.4).sum()>30 for a in g])]; J=[(a,t[k:l],y[k:l]) for a in g for k,l in[(np.searchsorted(t,a-.45),np.searchsorted(t,a+.45))]]
    with ProcessPoolExecutor(5) as ex: R=np.array(list(ex.map(single,J,chunksize=100)))
    return g,R[:,0],1/R[:,1]**2
if __name__=='__main__':
    for s,(t,y) in data(c).items():
        if len(t)<100: continue
        g,d,w=table(t,y); med=np.median(w[w>0]); w=1/(1/np.where(w>0,w,np.nan)+1/med); w=np.nan_to_num(w); print(s,round(t.min()),round(t.max()),'grid',len(g))
        def z(p,q):
            n=np.arange(np.ceil((g[0]-q)/p),np.floor((g[-1]-q)/p)+1); i=np.searchsorted(g,q+n*p); i=np.clip(i,1,len(g)-1); i-=(abs(g[i-1]-q-n*p)<abs(g[i]-q-n*p)); k=abs(g[i]-q-n*p)<.007; W=w[i[k]].sum(); return ((d*w)[i[k]].sum()/W**.5 if W>0 else 0),((d*w)[i[k]].sum()/W if W>0 else 0),int((w[i[k]]>0).sum())
        L=[]; step=.01/ (np.ptp(t)/P)
        for p in np.arange(1.125,1.144,step):
            for a in np.arange(0,p,.012): L.append((z(p,t0+a)[0],p,a))
        L.sort(reverse=True); O=[]
        for q in L:
            if all(abs(q[1]-o[1])>4*step or min(abs(q[2]-o[2]),P-abs(q[2]-o[2]))>.06 for o in O): O.append(q)
            if len(O)>=8: break
        print('  entry',np.round(z(P,t0),1),' best:',[('%.1f'%q[0],'%.5f'%q[1],'%.2f'%q[2]) for q in O])
