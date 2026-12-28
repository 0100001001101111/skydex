"""Orbits from Gaia's visit speeds alone: is the light-curve period found, how large is the swing, how often does chance do as well?"""
import csv,numpy as np
E=list(csv.DictReader(open('candidates_summary.csv')));rng=np.random.default_rng(0)
def fit(t,v,s,P):
    P=np.atleast_1d(P);o=np.empty(len(P));best=None
    for k,p in enumerate(P):
        A=np.c_[np.ones(len(t)),np.cos(2*np.pi*t/p),np.sin(2*np.pi*t/p)]/s[:,None];c,*_=np.linalg.lstsq(A,v/s,rcond=None);o[k]=np.sum((v/s-A@c)**2)
        if best is None or o[k]<best[0]:best=(o[k],p,c,np.linalg.inv(A.T@A))
    return o,best
rows=[]
for e in E:
    i=e['gaia_dr4_source_id'];R=[r for r in csv.DictReader(open(f'rv_{i}.csv')) if r['radial_velocity'] not in('','None','nan')];al=len(R);bad=[r for r in R if r['rv_validity_flag']!='True'];R=[r for r in R if r['rv_validity_flag']=='True']
    t=np.array([float(r['obs_time_rv']) for r in R])-1802.5;v=np.array([float(r['radial_velocity']) for r in R]);s0=np.array([float(r['radial_velocity_error']) for r in R]);P0=float(e['P_orb_d'])
    s=np.hypot(s0,3.);Pg=P0*(1+np.linspace(-.004,.004,161));_,b=fit(t,v,s,Pg);j=0
    dof=len(t)-3
    for j in np.arange(0,40,1.):
        s=np.hypot(s0,j);_,b=fit(t,v,s,Pg)
        if b[0]<dof:break
    K=np.hypot(*b[2][1:]);C=b[3];g=b[2][1:]/K;eK=np.sqrt(g@C[1:,1:]@g);P=b[1];ph0=np.arctan2(-b[2][1],b[2][2])/2/np.pi  # speed rises through the mean here: giant nearest
    T=ph0*P;n=np.round((900-T)/P);T0=T+n*P;c0=np.sum(((v-np.average(v,weights=1/s**2))/s)**2);fr=np.arange(1/60,1/2.5,1/12000);o,bb=fit(t,v,s,1/fr);r=(o<b[0]-.0).mean()
    sh=0;N=400
    for _ in range(N):
        q=rng.permutation(len(t));sh+=fit(t,v[q],s[q],Pg[::16])[0].min()<=b[0]
    f=K**3*P/9.6525e6;print(f"{i} visits {al}, valid {len(t)}; P {P:.4f} (entry {P0:.4f}); K {K:.1f}+-{eK:.1f} (entry {e['K1_kms']}+-{e['K1_err_kms']}); extra scatter {j:.0f} km/s; f(M) {f:.3f} (entry {e['fM_Msun']}); chi2 {c0:.0f} -> {b[0]:.1f}; shuffled as good {sh}/{N}; best period blind {bb[1]:.3f} chi2 {bb[0]:.1f}, share of all periods 2.5-60 d that fit better {r:.5f}; gamma {b[2][0]:.1f}; conj BTJD {T0:.3f}")
    rows.append((i,P,abs(Pg[1]-Pg[0]),T0,K,eK))
w=csv.writer(open('orb.csv','w'));w.writerow(['source_id','P','dP','T0','K','eK']);w.writerows(rows)
