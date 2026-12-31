"""MACHO light of 26996 and two known eclipsing stars from the same images: depth at the OGLE eclipse phases, planted eclipses, blind period search"""
import numpy as np,lc
from multiprocessing import Pool
def med(b): 
    t,y,e=lc.macho(b); t2,z,e2=lc.macho(b,'b'); return t,y,e,t2,z,e2
def comb(seq):
    """red and blue of the same exposure averaged"""
    t,y,e=lc.macho(seq); t2,z,e2=lc.macho(seq,'b'); T=np.union1d(t,t2); a=np.full((4,len(T)),np.nan); i=np.searchsorted(T,t); a[0,i]=y; a[1,i]=1/(e**2+.01**2); i=np.searchsorted(T,t2); a[2,i]=z; a[3,i]=1/(e2**2+.01**2)
    w=np.nansum(a[[1,3]],0); return T,np.nansum([a[0]*a[1],a[2]*a[3]],0)/w,w**-.5
def dep(t,y,P,T0,c,h=.025,rng=(.14,.32)):
    p=((t-T0)/P)%1; k=np.abs((p-c+.5)%1-.5)<h; o=(p>rng[0])&(p<rng[1]); s=1.4826*np.median(np.abs(y[o]-np.median(y[o]))); return np.median(y[k])-np.median(y[o]),1.25*s/np.sqrt(max(k.sum(),1)),k.sum()
def scan(a):
    t,y,F=a; o=[]
    for f in F:
        p=(t*f)%1; b=np.floor(p*40).astype(int); n=np.bincount(b,minlength=40); s=np.bincount(b,y,minlength=40); s=s+np.roll(s,-1); n=n+np.roll(n,-1); o.append(np.max(np.where(n>4,s/np.sqrt(np.maximum(n,1)),-9)))
    return np.array(o)
if __name__=='__main__':
    for nm,q,P,T0,c in (('26996',974,3.8479193,10002.2889,(0,.45)),('01431',978,1.6353283,10000.7513,(0,.5)),('01484',995,11.6943253,10003.0056,(0,.5))):
        t,y,e=comb(q); print(nm,'exposures',len(t),'years %.1f-%.1f'%(1995.8+t.min()/365.25,1995.8+t.max()/365.25),'scatter %.3f'%(1.4826*np.median(np.abs(y-np.median(y)))))
        ed=[-1100,-500,0,500,1000,1600]
        for lo,hi in [(-1100,1600)]+list(zip(ed[:-1],ed[1:])):
            k=(t>=lo)&(t<hi); print('   %.1f-%.1f'%(1995.8+lo/365.25,1995.8+hi/365.25),' '.join('phase %.2f: %.3f+-%.3f (%d)'%(x,*dep(t[k],y[k],P,T0,x)) for x in c))
    t,y,e=comb(974); P=3.8479193; q=np.array([dep(t,y,P,10002.2889,x)[0] for x in np.arange(0,1,.01)]); print('26996 depth in windows all round the orbit: largest five',[(round(i/100,2),round(q[i],3)) for i in np.argsort(-q)[:5]])
    F=np.arange(1/20,1/1.2,1/2620/8); z={}
    for nm,q in (('26996',974),('01431',978),('01484',995)):
        t,y,e=comb(q); y=np.clip(y/np.std(y),-4,4)
        with Pool(8) as p: s=np.concatenate(p.map(scan,[(t,y,f) for f in np.array_split(F,32)]))
            
        g=np.random.default_rng(1)
        with Pool(8) as p: N=[x.max() for x in p.map(scan,[(t,g.permutation(y),F) for _ in range(24)])]
        i=np.argsort(-s)[:6]; print(nm,'best periods',np.round(1/F[i],4),np.round(s[i],1),'shuffled max %.1f'%max(N))
        if q==974: k=np.abs(F-1/P)<1/2620; print('   at the known period',s[k].max().round(2),'rank',(s>s[k].max()).sum()+1,'of',len(F))
