"""One moving star against two, in the 45 spectra. Phase of the 9-day motion fixed by the eclipses; phase of the outer orbit by Gaia's positions."""
from spec import *
from concurrent.futures import ProcessPoolExecutor as PE
base=fit(0*t); SC=(base/ (sum(len(d[1]) for d in D)-300))   # noise rescaling
g=lambda c:(base-c)/SC
def one(p): Ko,K9=p; return g(fit(Ko*OU-K9*SI))
def two(p): Ko,f,KB,Kb,off=p; return g(fit(Ko*OU,-KB*OU-Kb*SI+off,f))
def both(p): Ko,K9,f,KB,Kb=p; return g(fit(Ko*OU-K9*SI,-KB*OU-Kb*SI,f))
if __name__=='__main__':
    print('noise scale %.2f'%SC)
    with PE(9) as ex:
        a=[(x,0) for x in np.arange(-20,41,4.)]; b=list(ex.map(one,a)); print('one star, outer motion only: best gain %.1f at Ko %.0f; '%(max(b),a[int(np.argmax(b))][0]),np.round(b,1))
        a=[(x,y) for x in np.arange(-12,33,4.) for y in np.arange(-28,41,4.)]; b=np.array(list(ex.map(one,a))); i=b.argmax(); print('one star, outer and 9-day: best gain %.1f at'%b[i],a[i]); [print('   K9 %3d best %.1f'%(y,max(q for q,w in zip(b,a) if w[1]==y)),end='') for y in np.arange(-28,41,8.)]; print()
        a=[(x,f,KB,Kb,0) for x in (0,4,8,12,16,20) for f in (.05,.1,.15,.2,.3) for KB in (8,16,24) for Kb in (-60,-45,-30,-15,0,15,25,35,45,55,65,80)]; b=np.array(list(ex.map(two,a,chunksize=10))); i=b.argmax(); print('two stars: best gain %.1f at Ko, share, KB, Kb ='%b[i],a[i][:4])
        for Kb in (-60,-45,-30,-15,0,15,25,35,45,55,65,80): j=[k for k,w in enumerate(a) if w[3]==Kb]; k=j[int(np.argmax(b[j]))]; print('   Kb %d: %.1f %s'%(Kb,b[k],a[k][:3]),end=';')
        print()
        for f in (.05,.1,.15,.2,.3): j=[k for k,w in enumerate(a) if w[1]==f]; k=j[int(np.argmax(b[j]))]; print('   share %.2f: %.1f %s'%(f,b[k],a[k]))
