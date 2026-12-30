"""WISE brightness by visit, and the place of the light in W1 and W2 images"""
import pandas as pd,numpy as np
d=pd.read_csv('neo.csv'); d=d[(d.qual_frame>0)&(d.saa_sep>0)&(d.qi_fact>=.5)&(d.moon_masked.astype(str).str.zfill(2)=='00')]; d['v']=((d.mjd-56600)/182.6).round(); z=[]
for v,g in d.groupby('v'):
    if len(g)<6: continue
    r=[v,g.mjd.mean(),len(g)]
    for b in('w1','w2'): f,e=g[b+'flux'],g[b+'sigflux']; k=abs(f-f.median())<4*e; w=1/e[k]**2; m=(w*f[k]).sum()/w.sum(); r+=[m,w.sum()**-.5]
    z.append(r)
z=pd.DataFrame(z,columns='v mjd n f1 e1 f2 e2'.split()); print(z.round(1).to_string(index=False))
for a in'12': f,e=z['f'+a],z['e'+a]; w=1/e**2; m=(w*f).sum()/w.sum(); t=(z.mjd-z.mjd.mean())/3652.5; b=(w*t*(f-m)).sum()/(w*t*t).sum(); print(f'W{a}: chi2 of a constant {(w*(f-m)**2).sum():.1f} for {len(z)-1}, change per 10 years {100*b/m:+.1f} ± {100*(w*t*t).sum()**-.5/m:.1f} %')
z.to_csv('visits.csv',index=False)
