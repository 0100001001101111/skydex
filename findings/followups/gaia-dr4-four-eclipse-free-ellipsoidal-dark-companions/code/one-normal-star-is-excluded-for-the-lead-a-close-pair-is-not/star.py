"""Size, mass of the giant and of its companion from distance, colours, speed and tidal wave"""
import numpy as np,pandas as pd
from scipy.interpolate import RegularGridInterpolator as RI
Z=np.load('grid.npz'); f3=[RI((np.log(Z['Q']),Z['F'],Z['I'],Z['B'],Z['L']),Z['R'][...,k]) for k in range(3)]
c=pd.read_csv('src/catalog.csv'); g=pd.read_csv('g.csv').set_index('source_id'); e=pd.read_csv('src/gaia_ep_four_targets.csv'); JK={2009208966914852096:(11.013,10.077,9.829),447047241583012736:(11.085,10.149,9.831),5964684210833080064:(10.170,9.245,8.892),5337911631850156032:(11.248,10.372,10.143)}; rng=np.random.default_rng(1); OUT=[]
def jk0(T): return np.interp(T,[3800,4000,4250,4500,4750,5000,5250],[.98,.88,.77,.67,.59,.53,.48])      # giants, 2MASS system
def bck(T): return np.interp(T,[3800,4000,4250,4500,4750,5000,5250],[2.67,2.58,2.45,2.31,2.16,2.02,1.88])
for r in c.itertuples():
    s=r.source_id; q=e[e.source_id==s]; ph=q.phase_rv_conj.values; y=q.dG_mag.values; A=np.column_stack([np.ones(len(y))]+[h(2*np.pi*k*ph) for k in(1,2,3) for h in(np.cos,np.sin)]); w=np.ones(len(y),bool)
    for _ in range(4): p,*_=np.linalg.lstsq(A[w],y[w],rcond=None); d=y-A@p; sd=1.48*np.median(np.abs(d[w])); w=np.abs(d)<4*sd
    ce=np.sqrt(np.diag(np.linalg.inv(A[w].T@A[w])))*d[w].std(); obs=np.array([p[1],p[3],p[5]]); oe=np.hypot(ce[[1,3,5]],[.004,.004,.003])
    n=400000; T=rng.normal(r.teff_K,150,n); J,H,K=JK[s]; plx=rng.normal(g.parallax[s],np.hypot(g.parallax_error[s],.01),n); ok=plx>.03; E=(J-K)-jk0(T)+rng.normal(0,.05,n); AK=np.clip(.67*E,0,None); MK=K+5+5*np.log10(np.where(ok,plx,1)/1000)-AK+rng.normal(0,.05,n); L=10**(-.4*(MK+bck(T)-4.74)); R=np.sqrt(L)*(5772/T)**2
    P=r.period_d; F=rng.uniform(.6,.995,n); inc=np.arccos(rng.uniform(0,np.cos(np.radians(25)),n)); lq=np.zeros(n)+np.log(2.)
    def eg(q): k=q**(-1/3); return .49*k*k/(.6*k*k+np.log(1+k))
    fm=r.fM_msun
    for _ in range(40):
        q_=np.exp(lq); M1=((R/F/eg(q_)/215.03)**3/(P/365.25)**2)/(1+q_); M1=np.clip(M1,.02,60); qn=np.full(n,2.) if _==0 else q_; 
        x=(fm*(1+q_)**2/M1/np.sin(inc)**3)**(1/3); lq=np.log(np.clip(.5*q_+.5*x,.05,60))
    q_=np.exp(lq); M2=q_*M1; ok&=(q_>.62)&(q_<11.9)&(M1>.15)&(M1<12)
    X=np.c_[np.clip(lq,np.log(.6),np.log(12)),F,inc,rng.uniform(.06,.12,n),rng.uniform(.55,.7,n)]; mod=np.stack([f(X) for f in f3],1); chi=(((mod-obs)/oe)**2).sum(1); W=np.where(ok,np.exp(-.5*(chi-chi[ok].min())),0); W/=W.sum(); I=rng.choice(n,20000,p=W); pc=lambda v:'%.2f (68%% %.2f to %.2f; 95%% %.2f to %.2f)'%tuple(np.percentile(v[I],[50,16,84,2.5,97.5]))
    if len(OUT)==0:
        j=np.argmin(np.where(ok,chi,1e9)); z=np.linspace(0,1,51); mm=sum(mod[j,k]*np.cos(2*np.pi*(k+1)*z) for k in range(3)); pd.DataFrame(dict(x=z,y=100*(10**(-.4*mm)-1))).round(3).to_csv('p_model.csv',index=False); pd.DataFrame(dict(x=ph,y=100*(10**(-.4*(y-p[0]))-1))).round(3).to_csv('p_gaia.csv',index=False)
    print('\n%s P %.1f d, TESS/Gaia waves cos1 %+.4f cos2 %+.4f cos3 %+.4f (+-%.3f), sin2 %+.4f; best chi2 %.1f; samples %.0f'%(s,P,*obs,oe[1],p[4],chi[ok].min(),1/(W**2).sum()))
    print('  size of the giant %s suns'%pc(R)); print('  light of the giant %s suns, A_K %.2f, M_K %.2f'%(pc(L),np.median(AK),np.median(MK))); print('  mass of the giant',pc(M1)); print('  mass of the companion',pc(M2)); print('  filling',pc(F),' tilt',pc(np.degrees(inc)))
    LO=(R/215.03)**3/(P/365.25)**2/.0986; 
    print('  share of samples: giant below 0.6 suns %.3f, companion below 1.4 suns %.4f, below 2.2: %.3f, above 3: %.3f'%tuple(np.mean(v) for v in(M1[I]<.6,M2[I]<1.4,M2[I]<2.2,M2[I]>3)))
    a=((M1+M2)*(P/365.25)**2)**(1/3)*215.03; print('  a companion the size of a point would be hidden behind the giant in %.0f%% of the samples'%(100*np.mean((R/a>np.cos(inc))[I]))); OUT.append((s,P,*np.percentile(R[I],[16,50,84]),*np.percentile(M1[I],[2.5,16,50,84,97.5]),*np.percentile(M2[I],[2.5,16,50,84,97.5]),np.median(MK),np.median(AK)))
pd.DataFrame(OUT,columns='source_id P R16 R50 R84 M1_2 M1_16 M1_50 M1_84 M1_97 M2_2 M2_16 M2_50 M2_84 M2_97 MK AK'.split()).round(3).to_csv('masses.csv',index=False)
