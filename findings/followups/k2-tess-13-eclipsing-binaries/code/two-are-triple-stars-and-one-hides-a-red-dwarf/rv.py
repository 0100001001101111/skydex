"""Do the velocities swing in step with the eclipses? v = c - K sin(2 pi phase), phase 0 = main eclipse: only c and K are free. K > 0: the visible star is the one hidden in the main eclipse."""
import pandas as pd,numpy as np,csv
C=pd.read_csv('ent/catalog.csv'); out=[]; P0=[]
def fit(ph,v,e,j):
    w=1/np.sqrt(e**2+j**2); X=np.c_[np.ones(len(v)),-np.sin(2*np.pi*ph)]; A=np.linalg.inv((X*w[:,None]).T@(X*w[:,None])); b=A@((X*w[:,None]).T@(v*w)); return b,A[1,1]**.5,(((v-X@b)*w)**2).sum()
for r in C.itertuples():
    d=pd.read_csv('gp/%s_rv.csv'%r.epic); n0=len(d); g=d[(d.rv_validity_flag.astype(str)=='true')|(d.rv_validity_flag==True)]; g=g[g.radial_velocity.notna()&(g.radial_velocity_error>0)]
    t=g.obs_time_rv.values+2455197.5; v=g.radial_velocity.values; e=g.radial_velocity_error.values
    if len(v)<4: print(r.epic,n0,len(v),'too few'); continue
    ph=((t-r.main_eclipse_bjd_tdb)/r.period_d)%1; b,s,c=fit(ph,v,e,0); w=1/e**2; c0=(w*(v-np.average(v,weights=w))**2).sum()
    # jitter so that chi2 = dof, for an honest error on K
    j=0
    for q in np.arange(0,80,.25):
        bb,ss,cc=fit(ph,v,e,q)
        if cc<=len(v)-2: j=q; break
    rng=np.random.default_rng(3); z=[]
    for _ in range(500): z.append(fit(rng.permutation(ph),v,e,j)[0][1])
    ecc=fit((2*ph)%1,v,e,0)[2]
    print('%d G%.1f P %.3f passes %d/%d scatter %.1f err %.1f | flat chi2 %.0f -> orbit %.0f (dof %d) K %+.1f +- %.1f, extra noise %.1f, shuffled |K| 95%% %.1f; twice-frequency chi2 %.0f'%(r.epic,r.gmag,r.period_d,len(v),n0,v.std(),np.median(e),c0,c,len(v)-2,bb[1],ss,j,np.percentile(np.abs(z),95),ecc))
    for a,x,y in zip(ph,v,e): P0.append((r.epic,round(a,4),round(x,2),round(y,2)))
    out.append((r.epic,len(v),bb[0],bb[1],ss,j,c0,c))
pd.DataFrame(out,columns='epic n c K K_err extra chi2_flat chi2_orbit'.split()).to_csv('rv_fit.csv',index=False); pd.DataFrame(P0,columns='epic phase rv err'.split()).to_csv('rv_phase.csv',index=False)
