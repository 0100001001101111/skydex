"""Third light, timing, speeds and masses of TIC 230133616, from the tables next to this file. No download is needed. usage: python fit.py"""
import csv,os,numpy as np,multiprocessing as mp
from scipy.optimize import minimize
H=os.path.dirname(os.path.abspath(__file__)); P,T0=23.752981,3465.0115; GMS=1.32712440018e11; RAD=np.pi/180
# First Skydex entry: period and mid-transit. Gaia DR4 ap_rvs: radius (FLAME) of the light as one star
P1,EP1,T1,ET1=23.753045,.000046,3465.01326,.00106; RALL,ERALL=2.523,.114
# Mass and radius (Suns) of low-mass stars at 5 Gyr: Baraffe et al. 2015, A&A 577, A42
MR=np.array([(.07,.090),(.075,.091),(.08,.099),(.09,.113),(.1,.124),(.11,.135),(.13,.156),(.15,.175),(.17,.192),(.2,.218),(.3,.299),(.4,.377)])
def table(n): r=list(csv.DictReader(open(f"{H}/{n}.csv"))); return {k:np.array([float(x[k] or "nan") for x in r]) for k in r[0]}
q3=lambda x,f="%.2f":(f+" ("+f+" to "+f+")")%tuple(np.percentile(x,[50,16,84]))
# --- Gaia positions: five normal parameters, and extra scatter along one direction
def passes():
    d=table("positions"); y=[];A=[];psi=[];yr=[];inside=[]
    for i in np.unique(d["pass"]):
        k=d["pass"]==i
        if k.sum()<3: continue
        a=np.mean(d["scan_angle_deg"][k])*RAD; t=np.mean(d["year"][k])-2017.5; y.append(np.average(d["position_mas"][k],weights=d["error_mas"][k]**-2)); A.append([np.sin(a),np.cos(a),np.mean(d["parallax_factor"][k]),t*np.sin(a),t*np.cos(a)]); psi.append(a); yr.append(t+2017.5); inside.append(np.std(d["position_mas"][k],ddof=1))
    return map(np.array,(y,A,psi,yr,inside))
def sig(v,psi,axis=True): return np.sqrt(.03**2+np.exp(2*v[0])+(np.exp(2*v[1])*np.cos(psi-v[2])**4 if axis else 0*psi))
def lsq(A,y,s): return np.linalg.lstsq(A/s[:,None],y/s,rcond=None)[0]
def nll(v,A,y,psi,axis=True): s=sig(v,psi,axis); r=y-A@lsq(A,y,s) if A is not None else y; return (np.log(s)+.5*(r/s)**2).sum()
def best(A,y,psi): return min((minimize(nll,[np.log(.1),np.log(.5),a*RAD],args=(A,y,psi),method="Nelder-Mead",options=dict(maxiter=2000)) for a in (0,45,90,135)),key=lambda r:r.fun)
def one(A,y,psi): return minimize(lambda v:nll(v,A,y,psi,False),[np.log(.3)],method="Nelder-Mead").fun
def position_fit():
    y,A,psi,yr,ins=passes(); b=best(A,y,psi); p=lsq(A,y,sig(b.x,psi)); return y,A,psi,yr,ins,b,y-A@p,p
# --- Gaia speeds, with period and mid-transit fixed
def ecc(M,e):
    E=M+e*np.sin(M)
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def mean(nu,e): E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2)); return E-e*np.sin(E)
def wave(t,e,w): E=ecc(np.mod(2*np.pi*(t-T0)/P+mean(np.pi/2-w,e),2*np.pi),e); n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(n+w)+e*np.cos(w)
def speeds():
    d=table("speeds"); t=d["bjd_tdb"]-2457000; v=d["km_s"]; W=d["error_km_s"]**-2; E,O=[a.ravel() for a in np.meshgrid(np.arange(0,.9,.01),np.arange(0,360,2.)*RAD,indexing="ij")]; F=wave(t[None],E[:,None],O[:,None]); m=(W*v).sum()/W.sum(); F0=F-((F@W)/W.sum())[:,None]; a=(F0**2)@W; K=F0@(W*(v-m))/a; c0=(W*(v-m)**2).sum(); return t,v,1/np.sqrt(W),E,O,np.maximum(K,0),a**-.5,c0-np.where(K>0,K*K*a,0),c0,m-K*((F@W)/W.sum())
def mass(K,e,M1):
    y=P*86400*K**3*(1-e*e)**1.5/(2*np.pi*GMS); m=np.full(np.shape(K),.1)
    for _ in range(100): m=(y*(M1+m)**2)**(1/3)
    return m
# --- shape of the main dip with a share f of foreign light
GX,GW=np.polynomial.legendre.leggauss(24); OFF=(np.arange(5)-2)/5*.0045
def blocked(z,k,u1,u2):
    lo=np.maximum(z-k,0); w=np.maximum(np.minimum(z+k,1)-lo,0)/2; th=(GX+1)*np.pi/2; r=lo[:,None]+w[:,None]*(1-np.cos(th)); c=(r*r+z[:,None]**2-k*k)/np.maximum(2*r*z[:,None],1e-12); m=np.sqrt(np.maximum(1-r*r,0)); return ((1-u1*(1-m)-u2*(1-m)**2)*r*2*np.arccos(np.clip(c,-1,1))*w[:,None]*np.sin(th)*np.pi/2)@GW/(np.pi*(1-u1/3-u2/6))
def dip(hours,v,f): k,b,la,u1,u2=v; a=np.exp(la); ph=2*np.pi*(hours[:,None]/24+OFF)/P; z=a*np.sqrt(np.sin(ph)**2+(b/a*np.cos(ph))**2); return 1-(1-f)*blocked(z.ravel(),k,u1,u2).reshape(z.shape).mean(1)
def chain(f):
    """k = size ratio, b = impact parameter, a/R; and the bright star's mean density (Sun = 1.41 g/cm3) for a round orbit"""
    d=table("fold")
    def lp(v): return -9e9 if not(0<v[0]<.3 and 0<=v[1]<1 and 1<v[2]<5 and v[3]>0 and v[4]>-.2 and v[3]+v[4]<1) else -.5*(((d["brightness"]-dip(d["hours"],v,f))/d["error"])**2).sum()-.5*((v[3]-.24)/.07)**2-.5*((v[4]-.29)/.07)**2
    r=np.random.default_rng(int(f*100)); v=np.array([.0735/np.sqrt(1-f),.3,3.,.24,.29]); l=lp(v); L=np.diag([.0005,.05,.02,.04,.04]); C=[]; top=l; at=v
    for i in range(16000):
        n=v+L@r.normal(size=5); m=lp(n)
        if np.log(r.uniform())<m-l: v,l=n,m
        if l>top: top,at=l,v
        C.append(v)
        if i in (1500,3000,5000): L=np.linalg.cholesky(np.cov(np.array(C[i//2:]).T)+1e-12*np.eye(5))*.95
    C=np.array(C[6000:]); return f,C[:,0],np.exp(C[:,2])**3*3*np.pi/(6.674e-8*(P*86400)**2),-2*top,at
SH=(0.,.1,.2,.3,.4,.5,.6)
def main():
    y,A,psi,yr,ins,b,r,p=position_fit(); n=len(y); c=abs(np.cos(psi-b.x[2])); g=one(A,y,psi)-b.fun; rng=np.random.default_rng(1)
    f=lambda x:minimize(lambda v:nll([v[0],v[1],x],A,y,psi),b.x[:2],method="Nelder-Mead").fun; h=.15; ea=h/np.sqrt(f(b.x[2]+h)+f(b.x[2]-h)-2*b.fun)/RAD
    sh=[]
    for _ in range(200): k=rng.permutation(n); sh.append(one(None,r[k],psi)-best(None,r[k],psi).fun)
    print(f"1. Gaia DR4 positions: {n} passes, {yr.min():.1f} to {yr.max():.1f}, parallax {p[2]:.3f} mas"); print(f"   extra scatter {np.exp(b.x[1]):.2f} mas along {b.x[2]/RAD%180:.0f} +- {ea:.0f} deg, and {np.exp(b.x[0]):.2f} mas in every direction"); print(f"   gain in log-likelihood {g:.1f}; largest of 200 runs with shuffled angles {max(sh):.1f}")
    print(f"   scatter inside one pass (about 40 s): {np.median(ins[c>.7]):.2f} mas along that direction ({(c>.7).sum()} passes), {np.median(ins[c<.4]):.2f} mas across it ({(c<.4).sum()} passes)")
    d=table("image_shape"); sid=[int(l.split(",")[0]) for l in open(H+"/image_shape.csv").read().split("\n")[1:] if l]; me=np.array(sid)==1649273145380855936; a4,a3,ru=d["amplitude_dr4"],d["amplitude_dr3"],d["ruwe_dr4"]
    print(f"   Gaia's own image-shape values (all_source_astrometry): ipd_gof_harmonic_amplitude {a4[me][0]:.3f}, ipd_gof_harmonic_phase {d['phase_dr4'][me][0]:.1f} deg, RUWE {ru[me][0]:.2f}; in DR3 {a3[me][0]:.3f}, {d['phase_dr3'][me][0]:.0f} deg, {d['ruwe_dr3'][me][0]:.2f}")
    print(f"   an amplitude this high in DR4: {(a4[~me]>=a4[me][0]).sum()} of {(~me).sum()} other stars of similar brightness within 1.5 deg, {(a4[~me&(ru<1.2)]>=a4[me][0]).sum()} of the {(~me&(ru<1.2)).sum()} with RUWE below 1.2, {(a4[~me&(ru>=4)]>=a4[me][0]).sum()} of the {(~me&(ru>=4)).sum()} with RUWE above 4. Median DR3 amplitude {np.nanmedian(a3[ru<1.2]):.3f} and {np.nanmedian(a3[ru>=4]):.3f} for the same two groups")
    d=table("dips"); N,T,E=d["orbit"],d["btjd_tdb"],d["error_min"]; X=np.column_stack([np.ones(len(N)),N])/E[:,None]; C=np.linalg.inv(X.T@X); s=C@(X.T@(T*1440/E)); o=T*1440-s[0]-s[1]*N; print(f"2. Main dips: {len(N)} full dips, period {s[1]/1440:.6f} +- {C[1,1]**.5/1440:.6f} d, mid-dip BTJD {s[0]/1440:.4f} +- {C[0,0]**.5/1440:.4f}, scatter {o.std():.1f} min, median error {np.median(E):.1f} min, chi2 {((o/E)**2).sum():.0f} for {len(N)-2}")
    k=d["sector"]<27; w=E[k]**-2; z=(T-T1-P1*N)[k]*1440; m=(z*w).sum()/w.sum(); ep=1440*np.hypot(ET1,EP1*abs(N[k]).mean()); print(f"   sectors 16 to 26: {k.sum()} full dips, on average {m:+.1f} +- {w.sum()**-.5:.1f} min from the times that the first entry predicts (prediction error {ep:.1f} min); largest distance from the joint period {abs(o[k]).max():.0f} min, errors {E[k].min():.0f} to {E[k].max():.0f} min")
    t,v,e,EE,O,K,sK,chi,c0,_=speeds(); w=np.exp(-.5*(chi-chi.min()))*sK*(K>0); r=np.random.default_rng(2); M=100000; j=r.choice(len(w),M,p=w/w.sum()); KS=abs(K[j]+r.normal(size=M)*sK[j]); es,om=EE[j],O[j]; i=int(chi.argmin()); print(f"3. Gaia DR4 speeds: {len(v)}, chi2 {c0:.1f} for a constant speed, {chi[i]:.1f} for the orbit; K {q3(KS,'%.1f')} km/s, eccentricity {q3(es)}")
    print("4. A third star that gives a share of the light, assumed as warm as the bright star and steady in speed"); r=np.random.default_rng(3); RT=r.normal(RALL,ERALL,M); M1=np.clip(r.normal(1.35,.15,M),.9,1.9)   # assumed mass of the bright star
    with mp.get_context("fork").Pool(min(len(SH),os.cpu_count() or 1)) as pool: R=pool.map(chain,SH)
    for f,k,rho,x2,_ in R:
        k,rho=r.choice(k,M),r.choice(rho,M)*(1-es**2)**1.5/(1+es*np.sin(om))**3; R1=RT*np.sqrt(1-f); m=mass(KS/(1-f),es,M1); R2=k*R1; print(f"   share {f:.1f}: dip fit chi2 {x2:.0f} for {len(table('fold')['hours'])-5}; bright star {np.median(R1):.2f} Suns wide, its mass from the dip's length {q3(rho/1.41*R1**3,'%.1f')}; companion mass from the speeds {q3(m)}, above 0.075 in {np.mean(m>.075)*100:.0f}%; companion {q3(R2,'%.3f')} Suns wide, so a mass of {q3(np.interp(R2,MR[:,1],MR[:,0]))}")
if __name__=="__main__": main()
