"""The entry's own Harvard plate values refolded on the dates measured with ASAS-SN alone. A window as long as the ASAS-SN eclipse;
score = mean fade / its error, compared with the same window at every other place in the orbit. The period is also moved within its error."""
import csv,numpy as np,pandas as pd
F=pd.read_csv('fit.csv'); C=pd.read_csv('ent/rg_catalog.csv').set_index('no'); p=pd.read_csv('ent/rg_plates.csv'); out=[]
for r in F.itertuples():
    q=p[p.no==r.no]; t=q.jd.values; m=q.mag.values-q.mag.median(); s=1.4826*np.median(abs(m)); m=np.clip(m,-4*s,8*s)
    def sc(T,P,L):
        k=abs(((t-T)/P+.5)%1-.5)*P<.4*L; n=k.sum(); return (m[k].mean()/s*np.sqrt(n),m[k].mean(),n) if n>2 else (np.nan,np.nan,n)
    L=r.length; a=sc(r.mid,r.period,L); b=sc(C.tess_mid_bjd[r.no],C.period_d[r.no],C.tess_length_d[r.no])
    ph=np.arange(L/r.period,1-L/r.period,L/r.period/4); z=np.array([sc(r.mid+x*r.period,r.period,L)[0] for x in ph]); z=z[np.isfinite(z)]
    cen=(np.median(t)-r.mid)/r.period
    # free period: best score within 4 sigma, and the same freedom given to the controls
    dP=np.linspace(-4,4,81)*np.hypot(r.period_err,2e-4); g=lambda x:np.nanmax([sc(r.mid+x*r.period,r.period+d,L)[0] for d in dP]); A=g(0); Z=np.array([g(x) for x in ph[::2]])
    out.append((r.no,r.name,len(t),a[2],a[1],a[0],z.std(),z.max(),(z>=a[0]).mean(),b[0],A,Z.max(),(Z>=A).mean(),abs(cen)*r.period_err))
d=pd.DataFrame(out,columns='no name plates n_in depth score ctl_rms ctl_max share_ctl_ge score_entry_dates best_free ctl_free_max share_free_ge drift_d'.split()); d.to_csv('plates_refold.csv',index=False); pd.set_option('display.width',250); print(d.round(3).to_string(index=False))
