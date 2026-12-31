"""Do the speeds of the star change? Gaia DR4 visit speeds (python3 rv.py). Limits on a companion that goes round with the period of the dip."""
import csv,numpy as np
rng=np.random.default_rng(3)
STAR={'3226':('2076657232110609664',4.2939203,2455662.1202,1.38),'7770':('2101484312045064704',3.5483014,2455692.2329,1.30)}
for n,(s,P,T0,M) in STAR.items():
    R=[r for r in csv.DictReader(open('d/EPOCH_PARAMETERS_RVS_SINGLE.'+s)) if r['rv_validity_flag']=='true']
    t=np.array([float(r['obs_time_rv']) for r in R]); v=np.array([float(r['radial_velocity']) for r in R]); e=np.array([float(r['radial_velocity_error']) for r in R])
    t0=t-(T0-2455197.5); med=np.median(v); far=np.abs(v-med)>5*np.maximum(e,1.4826*np.median(np.abs(v-med)))
    print('\nKOI-%s: %d usable visits, %d left out as wild (%s)'%(n,len(v),far.sum(),', '.join('%.0f'%x for x in v[far]))); t0,v,e,t=t0[~far],v[~far],e[~far],t[~far]
    w=1/e**2; m=(w*v).sum()/w.sum(); print('  mean %.1f km/s, scatter %.1f km/s, typical error %.1f, chi2 %.1f for %d'%(m,v.std(ddof=1),np.median(e),(((v-m)/e)**2).sum(),len(v)-1))
    k=np.flatnonzero(np.diff(t)<.1); d=v[k+1]-v[k]; de=np.hypot(e[k],e[k+1]); print('  %d pairs taken 1.8 hours apart: chi2 of their differences %.1f; differences'%(len(k),((d/de)**2).sum()),np.round(d,1))
    def nl(j,A,y): 
        W=1/(e**2+j*j); c=np.linalg.solve((A*W[:,None]).T@A,(A*W[:,None]).T@y); r=y-A@c; return .5*(r*r*W).sum()-.5*np.log(W).sum(),c
    J=np.arange(0,30,.5); one=np.ones(len(v)); best=min((nl(j,one[:,None],v)[0],j) for j in J); print('  extra scatter needed: %.1f km/s'%best[1])
    def gain(y,P,kind):     # best gain of a circular orbit with (kind 1) the phase set by the dip, or free phase (2)
        ph=2*np.pi*t0/P; A=np.c_[one,-np.sin(ph)] if kind==1 else np.c_[one,np.sin(ph),np.cos(ph)]; b=min((nl(j,A,y)[0],j) for j in J[::2]); o=min(nl(j,one[:,None],y)[0] for j in J[::2]); return o-b[0],nl(b[1],A,y)[1],b[1]
    g,c,j=gain(v,P,1); K=np.arange(-40,40,.1); ph=2*np.pi*t0/P; L=np.array([min(nl(jj,one[:,None],v+k*np.sin(ph))[0] for jj in J[::2]) for k in K]); p=np.exp(L.min()-L); p/=p.sum(); mu=(p*K).sum(); sd=(p*(K-mu)**2).sum()**.5; pos=p*(K>=0); up=K[np.searchsorted(np.cumsum(pos)/pos.sum(),.9973)]
    kj=28.4329/1000*(P/365.25)**(-1/3)*M**(-2/3); print('  swing in step with the dip: K = %.1f +- %.1f km/s, 3-sigma upper limit %.1f km/s = %.0f Jupiter masses (one Jupiter mass: %.3f km/s)'%(mu,sd,up,up/kj,kj))
    real=gain(v,P,2)[0]; F=np.arange(1/300,1/.8,1/2500/4); PP=1/F[::1]
    print('  free phase at the dip period: gain in ln L %.1f'%real)
    # any period: weighted sine power with the fitted extra scatter, against the same speeds in shuffled order
    W=1/(e**2+best[1]**2)
    def scan(y,w):
        y=y-(w*y).sum()/w.sum(); o=[]
        for f0 in np.array_split(F,20):
            a=2*np.pi*f0[:,None]*t0; C,S=np.cos(a),np.sin(a); c1=(w*C).sum(1)/w.sum(); s1=(w*S).sum(1)/w.sum(); C=C-c1[:,None]; S=S-s1[:,None]
            cc,ss,cs,yc,ys=(w*C*C).sum(1),(w*S*S).sum(1),(w*C*S).sum(1),(C*w)@y,(S*w)@y; o.append(.5*(yc**2*ss+ys**2*cc-2*yc*ys*cs)/(cc*ss-cs**2))
        return np.concatenate(o)
    z=scan(v,W); i=z.argmax(); N=[]
    for _ in range(60): k=rng.permutation(len(v)); N.append(scan(v[k],W[k]).max())
    print('  any period from 0.8 to 300 days: strongest %.3f d, gain %.1f; shuffled speeds: median %.1f, highest %.1f; %d of 60 as strong'%(1/F[i],z[i],np.median(N),max(N),sum(np.array(N)>=z[i])))
R=[r for r in csv.DictReader(open('d/twins.csv')) if r['rv_renormalised_gof']]; g=np.array([float(r['rv_renormalised_gof']) for r in R]); a=np.array([float(r['rv_amplitude_robust']) for r in R])
print('\n%d other stars with like brightness, heat and line width (DR3): goodness number median %.1f, middle two thirds %.1f to %.1f; %.0f%% at or above 6.6; speed range median %.0f km/s, %.0f%% at or above 39.7'%(len(R),np.median(g),*np.percentile(g,[16,84]),100*(g>=6.57).mean(),np.median(a),100*(a>=39.7).mean()))
