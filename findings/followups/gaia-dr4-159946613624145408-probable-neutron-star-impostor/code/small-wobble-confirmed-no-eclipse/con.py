"""con.py <n>: weigh both stars of a stretched giant that shows no eclipse. Inputs: Gaia BP,G,RP brightness on the orbit, Gaia speed K1, and the giant's radius from distance, brightness and temperature.
The companion may shine (free brightness in each colour, any size up to 0.15 of the separation) or be dark. Eclipses are in the model, so tilts that would give eclipses are rejected by the data."""
import sys,csv,numpy as np,emcee
ARGV=list(sys.argv);n=int(sys.argv[1]);mode=sys.argv[2];RS=float(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3][0]!='-' else 1.;sys.argv=['lcfit.py',str(n),mode,'1','x','--gaia']
import lcfit as L
G={r['source_id']:r for r in csv.DictReader(l for k,l in enumerate(open('g4.csv')) if k==0 or not l.startswith('solution_id'))}[L.i]
L.REF=900.;L.PHR=((L.REF-L.T0)/L.P0)%1;eP=L.o['period_error']/L.P0   # count phases from mid-Gaia
f=lambda k:float(G[k]);w=f('parallax')-f('tentative_parallax_bias');T,A=f('teff'),f('ag')
TS={r['gaia_dr4_source_id']:float(r['teff_sed_K']) for r in csv.DictReader(open('entry.csv'))}[L.i]
from radius import rk
KM=[(float(r['K_mag']),2.5*float(r['ebv'])) for r in csv.DictReader(open('entry.csv')) if r['gaia_dr4_source_id']==L.i][0]
R0=(rk(KM[0],w,T,A)+rk(KM[0],w,TS,KM[1]))/2*RS;sR=np.hypot(.07,f('parallax_error')/w)
if '--mask' in ARGV:   # control: hide the eclipses
    for j,(x,y) in enumerate(L.GA):
        ph=((x-L.REF)/L.P0+L.PHR)%.5;k=(ph>.085)&(ph<.415);L.GA[j]=(x[k],y[k])
BM=[0,1,2]
if '--more' in ARGV:
    from extra import add;add(L,BM,tess='--notess' not in ARGV)
for j,(x,y) in enumerate(L.GA):k=abs(y-np.median(y))<.35;L.GA[j]=(x[k],y[k])
k=[j for j in range(len(L.GA)) if len(L.GA[j][0])>20];L.GA[:]=[L.GA[j] for j in k];BM[:]=[BM[j] for j in k]
# flux scale: scatter of each colour from a 4-harmonic fit
SC=[]
for x,y in L.GA:
    ph=2*np.pi*((x-L.REF)/L.P0+L.PHR);H=np.c_[[np.ones(len(ph))]+[g(j*ph) for j in(1,2,3,4) for g in(np.cos,np.sin)]].T;r=y-H@np.linalg.lstsq(H,y,rcond=None)[0];SC.append(max(1.4826*np.median(abs(r-np.median(r))),.003)*np.sqrt(len(y)/(len(y)-9)))
WAVE='--wave' in ARGV   # allow extra waves of any size with periods P and P/3 (spots, pulsation)
MS=np.array([.005,.002,.002]);LOw=L.LO.copy();HIw=L.HI.copy();LOw[0]=np.log(.3);HIw[0]=np.log(12);LOw[1]=np.radians(20);HIw[3]=.15;LOw[8]=-6e-4;HIw[8]=6e-4
LOw=np.r_[LOw,L.K-4*L.eK];HIw=np.r_[HIw,L.K+4*L.eK]
if "--short" in ARGV:pass
def phys(p,rv):
    q,si,k=np.exp(p[0]),np.sin(p[1]),p[9];a=k*(1+1/q)*L.P0/50.5788/si;M=a**3/(L.P0/365.25)**2/215.032**3;return a,M/(1+q),M*q/(1+q),a*rv,a*p[3]
# main-sequence stars: mass, radius, temperature (Pecaut & Mamajek 2013 table, rounded)
MSM=[.5,.7,.88,1.,1.13,1.25,1.38,1.5,1.61,1.75,1.88,2.05,2.3,2.75];MSR=[.5,.7,.85,1.01,1.17,1.36,1.47,1.62,1.73,1.79,1.86,2.0,2.2,2.5];MST=[3750,4450,5270,5770,6050,6350,6640,7000,7220,7800,8080,8840,9700,10700]
def mms(p):
    q,si=np.exp(p[0]),np.sin(p[1]);a=p[9]*(1+1/q)*L.P0/50.5788/si;return a**3/(L.P0/365.25)**2/215.032**3*q/(1+q)
def lp(p,full=False):
    if np.any(p<LOw)|np.any(p>HIw):return (-np.inf,)+(np.nan,)*8
    if mode=='compact':p=np.array(p,float);p[3]=.0101;p[4:7]=-5.9     # neutron star or black hole: no light, too small to cover anything
    if mode=='ms':      # companion = ordinary main-sequence star of its own mass
        p=np.array(p,float);M2=mms(p);
        if M2 is None:return (-np.inf,)+(np.nan,)*8
        a=p[9]*(1+1/np.exp(p[0]))*L.P0/50.5788/np.sin(p[1]);p[3]=np.interp(M2,MSM,MSR)/a;T2=np.interp(M2,MSM,MST);p[4:7]=[np.log((np.exp(1.43878e7/z/T)-1)/(np.exp(1.43878e7/z/T2)-1)) for z in(510.,620.,775.)]
        p[3]=max(p[3],.0101);p[4:7]=np.clip(p[4:7],-5.9,2.99)
    F,l,rv=L.model(p[:9]);P=L.P0*(1+p[8]);c=0;RR=[];AA=[]
    for j,(x,y) in enumerate(L.GA):
        ph=((x-L.REF)/P+L.PHR-p[7])%1;r=y+2.5*np.log10(np.interp(ph,L.pg,F[BM[j]]));s=np.hypot(SC[j],MS[BM[j]]);RR.append(r/s);z=np.ones(len(ph))/s
        AA.append(np.c_[tuple(z*(j==k) for k in range(len(L.GA)))+tuple(z*(j==k)*(x-x.mean())/10 for k in range(3,len(L.GA)) if BM[k]==2)+(tuple(z*g(2*np.pi*m*ph) for m in(1,3) for g in(np.cos,np.sin)) if WAVE else ())])
    r=np.concatenate(RR);A=np.concatenate(AA);u=np.ones(len(r))
    for _ in range(5):co=np.linalg.lstsq(A*u[:,None],r*u,rcond=None)[0];d=r-A@co;u=1/np.sqrt(1+d*d/9)
    c+=np.sum(9*np.log1p(d*d/9))
    a,M1,M2,R1,R2=phys(p,rv);lim=R0*np.sqrt(1-l[1])
    if M1<.12 or M1>5:return (-np.inf,)+(np.nan,)*8
    c+=(np.log(R1/lim)/sR)**2+((p[9]-L.K)/L.eK)**2-2*np.log(np.sin(p[1]))+(p[7]/.006)**2+(p[8]/eP)**2
    return -c/2,M1,M2,a,R1,R2,l[0],l[1],l[2]
if __name__=='__main__':
    rng=np.random.default_rng(3);nw=26;NS=1600
    S0=[]
    if '--seed' in ARGV:   # start around the best fit of cmp.py --save
        b0=np.load(f'par_{n}_{mode}.npy')
        while len(S0)<nw*4:
            p=b0+rng.normal(size=10)*np.array([.04,.01,.01,.004,.1,.1,.1,.0005,1e-5,.5]);v=lp(p)[0]
            if np.isfinite(v):S0.append((v,tuple(p)))
    while len(S0)<nw*4:
        p=np.r_[rng.uniform(np.log(.6),np.log(8)),np.arccos(rng.uniform(.0,.8)),rng.uniform(.6,.99),rng.uniform(.01,.1),rng.uniform(-3,1,3),rng.normal(0,.002),rng.normal(0,3e-5),rng.normal(L.K,L.eK)];v=lp(p)[0]
        if np.isfinite(v):S0.append((v,tuple(p)))
    S0.sort(reverse=True);S=emcee.EnsembleSampler(nw,10,lp,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]);S.run_mcmc(np.array([s[1] for s in S0[:nw]]),NS,skip_initial_state_check=True)
    C=S.get_chain(discard=NS//2,thin=5,flat=True);b=S.get_blobs(discard=NS//2,thin=5,flat=True);b=np.array([[float(z) for z in x] for x in b]) if b.ndim==1 else np.asarray(b,float);lnp=S.get_log_prob()
    np.save(f'con_{L.i[:4]}_{mode}_{RS}{"_w" if WAVE else ""}.npy',np.c_[C,b]);q=lambda x:'%.3g [%.3g, %.3g]'%tuple(np.percentile(x,[50,2.5,97.5]))
    print(L.i,mode,'R(distance) %.1f Rsun from K'%R0,'scatter',np.round(SC,4).tolist(),'points',sum(len(a[0]) for a in L.GA),'best -2lnp %.1f'%(-2*lnp.max()),'accept %.2f'%S.acceptance_fraction.mean(),'halves M1 %.2f %.2f'%tuple(np.median(x) for x in np.array_split(b[:,0],2)))
    for nme,x in zip(['M1','M2','a','R1','R2','share BP','share G','share RP'],b.T):print('  %s %s'%(nme,q(x)),end=';')
    print('  tilt',q(np.degrees(C[:,1])),'; fill',q(C[:,2]),'; P(M2>1.4) %.2f'%np.mean(b[:,1]>1.4))
