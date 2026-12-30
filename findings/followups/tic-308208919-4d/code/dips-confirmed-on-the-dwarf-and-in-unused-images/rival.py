"""The strongest rival signals of the blind search, tested like the dwarf: per sector, how many dips are dark, share of the strongest three dips."""
import numpy as np,glob
SEC=[2,29,69,96,106,107]; Z={s:dict(np.load(f'cube_s{s}.npz')) for s in SEC}; Zs=[np.load(f) for f in sorted(glob.glob('blind_p?.npz'))]; q=np.stack([z['q'][:,0] for z in Zs]); F=np.stack([z['f'][:,0] for z in Zs]); pos=Zs[0]['pos']; b=q.max(0); f=F[q.argmax(0),np.arange(len(b))]
def test(dy,dx,p):
    best=None
    for ph in np.arange(0,p,.1/24):
        a=w=0
        for s in SEC:
            z=Z[s]; h=np.abs((z['t']-ph+p/2)%p-p/2)*24; u=h<.25; y=z['S'][:,int(z['iy'])+dy,int(z['ix'])+dx]; n=1.4826*np.median(np.abs(y)); a-=np.clip(y[u]/n,-4,4).sum(); w+=u.sum()
        v=a/max(w,1)**.5
        if best is None or v>best[0]: best=(v,ph)
    ph=best[1]; out=[]; D=[]
    for s in SEC:
        z=Z[s]; c=np.round((z['t']-ph)/p); h=np.abs(z['t']-ph-c*p)*24; u=h<.25; y=z['S'][:,int(z['iy'])+dy,int(z['ix'])+dx]; n=1.4826*np.median(np.abs(y)); y=-np.clip(y/n,-4,4); out.append(round(y[u].sum()/max(u.sum(),1)**.5,1)); D+=[(y[u&(c==k)].sum()/(u&(c==k)).sum()**.5) for k in np.unique(c[u])]
    D=np.sort(D)[::-1]; D2=D[3:]; r=(best[0],min(out),D2.sum()/len(D2)**.5); print((int(dy),int(dx)),'P %.4f'%p,'strength %.1f'%best[0],'by sector',[float(x) for x in out],'dips',len(D),'dark',sum(D>0),'| without its three strongest %.1f'%(D2.sum()/len(D2)**.5),flush=True); return r
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(9) as pool: R=np.array(pool.starmap(test,[(*pos[i],1/f[i]) for i in range(len(b))]))
    for n,k in (('strength',0),('weakest sector',1),('without the three strongest dips',2)): print(n,'dwarf %.1f'%R[0,k],'| best of the',len(R)-1,'other places',np.sort(R[1:,k])[::-1][:4].round(1))
