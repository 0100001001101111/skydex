"""Controls for the wobble of 159946613624145408, on real Gaia passes of quiet neighbour stars (nbq.py): (1) nothing added, (2) the wobble of a dark companion added, (3) half of it."""
import glob
from wobf import *
from multiprocessing import Pool
asini=float(np.load('imp.npz')['asini'])
A0=asini*(w+zp)
def one(f):
    global B0,th,S_,C_
    import wobf as I
    r=reduce_epochs(list(csv.DictReader(open(f))))
    if r is None:return None
    I.B0=base(r);I.th=2*np.pi*r['t']/P-ph;I.S_,I.C_=np.sin(r['psi']),np.cos(r['psi']);rng=np.random.default_rng(int(f[-9:-4]))
    W=1/r['s'];p,c=lsq(I.B0,r['y'],W);n=len(W);ex=np.sqrt(max(c/(n-5)-1,0))*np.median(r['s']);W=1/np.hypot(r['s'],ex);out=[]
    for amp in(0,.5,1.):
        for k in range(3 if amp else 1):
            inc=np.degrees(np.arccos(rng.uniform(-np.cos(np.radians(50)),np.cos(np.radians(50)))));O=rng.uniform(0,2*np.pi)
            y=r['y']+amp*A0*I.sky(inc,O);R=I.scan(y,W);R=R[np.where(R[:,1]>0)];j=np.argmin(R[:,0]);dk=(R[:,6]-2*A0*R[:,5]+A0*A0*R[:,4]).min();out.append((amp,R[j,1],R[j,6]-R[j,0],dk-R[j,0]))
    return out
if __name__=='__main__':
    F=sorted(glob.glob('nb/imp_*.csv'))
    with Pool(8) as p:X=[x for x in p.map(one,F,chunksize=1) if x]
    print('neighbour stars',len(X),'dark-companion wobble %.4f mas'%A0)
    for nm,amp in(('none',0),('half',.5),('dark',1.)):
        z=np.sort([o[1] for x in X for o in x if o[0]==amp]);csv.writer(open(f'points_{nm}.csv','w')).writerows([('mas','percent')]+[(round(a,4),round(100*(j+1)/len(z),1)) for j,a in enumerate(z)][::1 if amp==0 else 2])
        v=np.array([o[1:] for x in X for o in x if o[0]==amp]);print('added %.1f of it: found median %.4f mas, 16-84%% %.4f-%.4f, min %.4f max %.4f | as small as the real 0.0528 mas: %d of %d | gain over no wobble: median %.0f max %.0f; real star 59: %d as large | dark case disfavoured by: median %.1f, max %.1f, as much as the real 18.3: %d'%(amp,np.median(v[:,0]),*np.percentile(v[:,0],[16,84]),v[:,0].min(),v[:,0].max(),(v[:,0]<=.0528).sum(),len(v),np.median(v[:,1]),v[:,1].max(),(v[:,1]>=59).sum(),np.median(v[:,2]),v[:,2].max(),(v[:,2]>=18.3).sum()))
