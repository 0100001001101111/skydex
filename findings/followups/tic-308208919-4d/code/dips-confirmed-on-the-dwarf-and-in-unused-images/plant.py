"""Known dips put into the raw images and read back. usage: first 'python maps.py <sector> plant' for all sectors, then python plant.py"""
import numpy as np
P,T0=4.277488,2460054.0906-2457000; FL=10**(.4*(20.44-16.212)); SEC=[2,29,69,96,106,107]
def places():
    r=np.random.default_rng(8); return [(a,b,r.uniform(.2,P-.2)) for a,b in [(-11,-11),(-11,-3),(-11,3),(-11,9),(-7,-11),(-7,11),(-3,-11),(-3,11),(3,-11),(4,5),(4,11),(9,-11),(9,-5),(9,2),(10,9),(-5,4),(-4,-4),(6,-3)]]
if __name__=='__main__':
    A=[]
    for a,b,ph in places():
        r=[]
        for name in ('plant','cube'):
            x=w=0
            for s in SEC:
                z=Zs[name][s] if 'Zs' in globals() else None
                if z is None: Zs={n:{q:dict(np.load(f'{n}_s{q}.npz')) for q in SEC} for n in ('plant','cube')}; z=Zs[name][s]
                c=float(z['cad']); h=np.abs((z['t']-T0-ph+P/2)%P-P/2)*24; g=np.clip(np.minimum(h+c/2,.2)-np.maximum(h-c/2,-.2),0,None)/c; u=g>0; y=z['S'][:,int(z['iy'])+a,int(z['ix'])+b]; n=1.4826*np.median(np.abs(y)); x-=(g[u]*np.clip(y[u],-5*n,5*n)).sum()/n**2; w+=(g[u]**2).sum()/n**2
            r.append(100*x/w/FL)
        A.append(r); print((a,b),'with %.2f %%  without %.2f %%'%tuple(r))
    A=np.array(A); d=A[:,0]-A[:,1]; print('planted 4.00 %%, difference read back %.2f +- %.2f (single place %.2f)'%(d.mean(),d.std()/len(d)**.5,d.std()),'| scatter of the plain values %.2f'%A[:,0].std())
