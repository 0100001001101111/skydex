"""Does the pull of the Gaia third star explain the measured shifts? Mean likelihood against a steady clock, for the right orbit phase and wrong ones."""
import sys,csv,numpy as np
from multiprocessing import Pool
import nbody as N
from nbody import D,err,simulate,draws
E={(r['kind'],round(float(r['btjd']))):float(r['btjd']) for r in csv.DictReader(open('entry/events.csv'))}
full=~(((D[:,0]==104)&(D[:,1]==1))|((D[:,0]==93)&(D[:,2]==33)))
te=np.array([E.get(('B' if b else 'A',round(x)),np.nan) for b,x in zip(D[:,1],D[:,3])]);he=np.isfinite(te)
SETS={'all nine':(D[:,3],err,np.ones(9,bool)),'seven complete':(D[:,3],err,full),"entry's seven times, 2 min errors":(te,np.where(D[:,0]==66,6,2)/1440,he),'all nine, errors doubled':(D[:,3],2*err,np.ones(9,bool))}
A=np.c_[np.ones(9),D[:,2],D[:,1]]
def chi(t,e,k,T=None):
    y=(t if T is None else t-T)[k];w=1/e[k];a=A[k]*w[:,None];q=np.linalg.lstsq(a,y*w,rcond=None)[0];r=y*w-a@q;return r@r
def job(a):
    s,shift,mode=a;p=list(N.prep(60,s))
    if mode=='nothird':p[3]=np.full(60,1e-4)
    if mode in('flat','shift'):  # nearly the same plane, same or opposite sense left to chance of 0 or 180
        r=np.random.default_rng(s+9);p[4]=np.radians(r.uniform(-30,30,60))
    if mode=='cross':
        r=np.random.default_rng(s+9);p[4]=np.radians(r.choice([-90,90],60)+r.uniform(-20,20,60))
    p[0]=p[0].copy();p[0][:,2]+=shift*p[0][:,0]
    T=simulate(*p);g=np.isfinite(T).all(1);return [[chi(*SETS[k],T[j]) for k in SETS]+[p[4][j],p[0][j,1],p[3][j]] for j in np.where(g)[0]]
if __name__=='__main__':
    c0=[chi(*SETS[k]) for k in SETS];df=[SETS[k][2].sum()-3 for k in SETS];print('steady clock chi2',dict(zip(SETS,np.round(c0,1))),'free',df)
    J=[(s,0,'nothird') for s in range(2)]+[(s,0,'flat') for s in range(100,109)]+[(s,0,'cross') for s in range(100,109)]+[(300+20*int(20*f)+s,f,'shift') for f in np.arange(.1,.95,.1) for s in range(4)]
    with Pool(9) as p:R=p.map(job,J,chunksize=1)
    G={}
    for j,r in zip(J,R):G.setdefault((j[2],round(j[1],1)),[]).extend(r)
    for k,v in G.items():
        v=np.array(v);print(k,len(v),'| median chi2',np.round(np.median(v[:,:4],0),1),'| mean likelihood over steady clock (log10)',np.round([np.log10(np.mean(np.exp(-(v[:,i]-c0[i])/2))) for i in range(4)],1))
    np.save('d/cmp.npy',np.array(G[('flat',0)]))
