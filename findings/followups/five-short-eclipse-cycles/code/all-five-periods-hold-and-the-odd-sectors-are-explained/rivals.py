"""Other cycle counts: TESS strength (each sector folded once, then shifted) and Gaia's gain at the phase TESS demands (+-4 minutes)"""
import json,os,sys; from base import *
for k in P:
    f=json.load(open(f'fit_{k}.json')); p,t0,w=f['p'],f['t0'],f['w']; S=[]; O=np.arange(-p/2,p/2,1.)
    for s in SEC[k]:
        fn=f'own_{k}_s{s}.npz'
        if not os.path.exists(fn) or (k=='4728' and s==96): continue
        z=np.load(fn); t,y=z['t'],z['S'][:,0]; n=1.4826*np.median(np.abs(y)); y=np.clip(y/n,-6,6); a=[];b=[]
        for o in O: x=(np.abs(dt(t,p,t0+o/1440))<w/2).astype(float); x-=x.mean(); a.append(-(x*y).sum()); b.append((x*x).sum())
        S.append((round((np.median(t)-t0)*1440/p),np.array(a),np.array(b)))
    g=gaia(k); sg=np.hypot(g[:,2],.25); span=max(a[0] for a in S)-min(a[0] for a in S)
    def T(dp,o): a=[np.interp((o+c*dp+p/2)%p-p/2,O,A,period=p) for c,A,B in S]; b=[np.interp((o+c*dp+p/2)%p-p/2,O,B,period=p) for c,A,B in S]; return sum(max(x,0)**2/q for x,q in zip(a,b))
    def G(dp,o):
        n=np.round((g[:,0]-t0)*1440/p); q=p+dp; v=0
        for h in (-4,-2,0,2,4): x=np.abs(dt(g[:,0],q,t0+(o+h)/1440))<w/2; v=max(v,max(((x*(1-g[:,1]))/sg**2).sum(),0)**2/max((x/sg**2).sum(),1e-9))
        return v
    step=p/span; R=[]
    for m in np.arange(-6,6.001,.05):
        v=max((T(m*step,o),o) for o in np.arange(-30,31,3.)); R.append((m,v[0],v[1]))
    R=np.array(R); pk=[i for i in range(1,len(R)-1) if R[i,1]>=R[i-1,1] and R[i,1]>R[i+1,1]]; pk.sort(key=lambda i:-R[i,1])
    print(k,'period step %.5f min'%step,'| (change of period in min, TESS strength, Gaia gain):',[(round(float(R[i,0]*step),5),round(float(R[i,1]**.5),1),round(float(G(R[i,0]*step,R[i,2])),1)) for i in pk[:5]],flush=True)
