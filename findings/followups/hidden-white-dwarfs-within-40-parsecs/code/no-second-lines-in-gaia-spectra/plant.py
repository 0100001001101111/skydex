# how bright must a hidden pair of red dwarfs be in Gaia's spectra, would we have seen it, and how far would it pull the speeds?
import csv,json,sys,numpy as np
FAINT=float(sys.argv[1]) if len(sys.argv)>1 else 1.  # worst case: pair fainter by this factor
from concurrent.futures import ProcessPoolExecutor
from pair import *
NR=[r for r in csv.DictReader(open('near.csv')) if r['grvs_mag'] and r['bp_rp'] and float(r['ruwe'] or 9)<1.4]; MG=np.array([float(r['g'])+5*np.log10(float(r['parallax'])/100) for r in NR]); CR=np.array([float(r['g'])-float(r['grvs_mag']) for r in NR]); GR={r['source_id']:r for r in csv.DictReader(open('grvs.csv'))}
MSt=np.array(sorted((float(r['mass']),float(r['abs_g'])) for r in csv.DictReader(open('src/main_sequence.csv')))); 
def off(m): k=np.argsort(abs(MG-m))[:15]; return float(np.median(CR[k]))
def absG(m): return float(np.interp(m,MSt[:,0],MSt[:,1]))
def star(s): r=GR[s]; M=float(r['g'])+5*np.log10(float(r['parallax'])/100); o=float(r['g'])-float(r['grvs_mag']) if r['grvs_mag'] else off(M); return M,o
def expect(s,m2,n):  # light in G and in the spectra, against the star
    M,o=star(s); g=absG(m2/n); return n*10**(-.4*(g-M)),n*10**(-.4*((g-off(g))-(M-o)))
def orbit_rel(s,v):
    n=N[s]; m1,m2=MASS(s); f=lambda k:float(n[k] or 0); A=np.c_[np.ones(len(v)),orb(v[:,0],f('period'),936.875+f('t_periastron'),f('eccentricity'),np.radians(f('arg_periastron')),1.,0.)]; q=1/np.hypot(v[:,2],.3); p=np.linalg.lstsq(A*q[:,None],v[:,1]*q,rcond=None)[0]; mo=A@p-p[0]; return mo,-mo*(1+m1/m2),m1,m2
def ccf(y,w,T,lag=np.arange(-6,7)):  # speed of y against T by least squares on a fine grid
    X=np.arange(-12,12.1,1.); c=[(w*y*shift(T,x)).sum()/np.sqrt((w*shift(T,x)**2).sum()) for x in X]; j=int(np.clip(np.argmax(c),1,len(X)-2)); a,b,d=c[j-1],c[j],c[j+1]; return X[j]+.5*(a-d)/(a-2*b+d)
def MASS(s): r=S.get(s) or CM.get(s); return float(r['m1']),float(r['m2'])
def run(s):
    Y,W,v=coadd(s); mo,rel,m1,m2=orbit_rel(s,v); one=s not in S; nn=1 if one else 2; lg,lr=[x*(1 if one else FAINT) for x in expect(s,m2,nn)]; out=dict(s=s,G=lg,R=lr,share=lr/(1+lr),rows=[]); rng=np.random.default_rng(int(s)%2**31); F=(Y*W).sum(0)/np.maximum(W.sum(0),1e-9)
    names=('1.85','2.1') if one else('2.3','2.5','2.7'); al={}
    for t in names: T=template(TEM[t]); a,ea=fit(Y,W,rel,T); sd=np.std([fit(Y,W,rng.permutation(rel),T)[0] for _ in range(16)]); al[t]=(a,max(ea,sd))
    out['seen']=al; sh=lr/(1+lr); w0=np.where(np.arange(len(LG))>150,1.,0)*(np.arange(len(LG))<len(LG)-150)
    if one:
        T=template(TEM['2.1']); dv=np.array([ccf(F*(1-sh)+sh*shift(T,d),w0,F) for d in rel]); pull=float(np.polyfit(mo,dv,1)[0]); k=m2/(m1+m2); f=lg/(1+lg); app=k*(1-(1-f/k)/(1+pull)); out['pull']=[pull,app/(1-app)]; return out
    for vi in(0,10,20,30,45,60,90):  # inner speed of each red dwarf along the line of sight; phase at random in every visit
        rec,pul=[],[]
        for t in names:
            T=template(TEM[t]); TB=broad(T,vi)
            for rep in range(3):
                ph=rng.uniform(0,2*np.pi,len(rel)); add=np.array([(shift(T,d+vi*np.sin(p))+shift(T,d-vi*np.sin(p)))/2 for d,p in zip(rel,ph)]); Y2=Y+sh*(add-F); a,ea=fit(Y2,W,rel,TB); a0,_=fit(Y,W,rel,TB); nul=np.std([fit(Y,W,rng.permutation(rel),TB)[0] for _ in range(8)]); rec.append((a-a0,a0,max(ea,nul)))
                if rep==0:
                    dv=np.array([ccf(F*(1-sh)+sh*x,w0,F) for x in add]); pul.append(np.polyfit(mo,dv,1)[0])
        rec=np.array(rec); pull=float(np.mean(pul)); k=m2/(m1+m2); f=lg/(1+lg); ratio=(1-f/k)/(1+pull); app=k*(1-ratio); app=app/(1-app)  # light that Gaia would derive from the pulled speeds
        out['rows'].append([vi,*[float(x) for x in rec.mean(0)],pull,float(app)])
    return out
if __name__=='__main__':
    P7=['HD 23052','HD 1815','HIP 6339','HD 34540','HD 193216','HD 110743','HD 217135']; L=[s for s in S if ready(s) and S[s]['name']!='G 203-47']+[c for c in CM if c not in S and ready(c) and float(CM[c]['m2'])<.8]
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(run,L))
    json.dump(R,open('plant.json' if FAINT==1 else 'plant_faint.json','w')); print('spectra minus G colour of red dwarfs, by absolute G:',{m:round(off(m),2) for m in(4,5,6,7,8,9,10,11,12)})
    for r in R:
        s=r['s']; c=S.get(s) or CM[s]; print(S[s]['name'] if s in S else 'control '+s,'light expected in G %.2f%%, in the spectra %.2f%% | Gaia %.2f+-%.2f%% |'%(100*r['G'],100*r['share'],100*float(c['light']),100*float(c['light_error'])),'seen',' '.join('%s: %.2f+-%.2f'%(k,100*a,100*b) for k,(a,b) in r['seen'].items()))
        if 'pull' in r: print('    simulated: speeds pulled %+.1f%%, Gaia light would be %.2f%%'%(100*r['pull'][0],100*r['pull'][1]))
        for q in r['rows']: L_,eL=float(c['light']),float(c['light_error']); z1=(q[1]-q[2])/q[3]; z2=(q[5]-L_)/eL; print('    inner speed %2d: planted pair recovered %.2f%%, really seen %.2f+-%.2f%% (%.1f sigma short) | speeds pulled %+.1f%%, Gaia light would be %.2f%% (%.1f sigma above the real value) | both %.1f'%(q[0],100*q[1],100*q[2],100*q[3],z1,100*q[4],100*q[5],z2,np.hypot(max(z1,0),max(z2,0))))
        if r['rows']:
            c_=float(c['light']); e_=float(c['light_error']); b=min(np.hypot(max((q[1]-q[2])/q[3],0),max((q[5]-c_)/e_,0)) for q in r['rows']); print('    WEAKEST over all inner speeds: %.1f sigma'%b)
