"""Height of HD 28495 B above the middle line of nearby red dwarfs of its colour, and shape of its Gaia image."""
import numpy as np,pandas as pd
a=pd.read_csv('nb.csv').drop_duplicates('source_id'); k=pd.read_csv('nbk.csv').drop_duplicates('source_id'); d=a.merge(k,on='source_id',how='left'); d['c']=d.phot_bp_mean_mag-d.phot_rp_mean_mag; mu=5*np.log10(d.parallax/100); d['MG']=d.phot_g_mean_mag+mu; d['MK']=d.ks_m+mu; d['GK']=d.phot_g_mean_mag-d.ks_m
b=d[d.source_id==476247968312726144].iloc[0]; q=d[d.ruwe<1.4]
print('all',len(d),'quiet',len(q)); print(b[['c','GK','MG','MK','ruwe','ipd_gof_harmonic_amplitude','ipd_frac_multi_peak','vbroad']].to_string())
for col,x in (('MG','c'),('MK','c'),('MG','GK'),('MK','GK')):
    s=q[(abs(q[x]-b[x])<.08)&np.isfinite(q[col])]; p=np.polyfit(s[x]-b[x],s[col],1)
    for _ in range(4): r=s[col]-np.polyval(p,s[x]-b[x]); g=abs(r)<1; p=np.polyfit((s[x]-b[x])[g],s[col][g],1)
    r=s[col]-np.polyval(p,s[x]-b[x]); h=p[1]-b[col]; print(col,'at same',x,': n',len(s),'B higher by %.2f'%h,' scatter %.2f'%np.std(r[g]),' share as high %.3f'%np.mean(-r>=h))
n=d[(d.phot_g_mean_mag.between(10.7,12.8))]; 
for nm,m in (('ruwe<1.4',n.ruwe<1.4),('ruwe 3-6',n.ruwe.between(3,6))): x=n[m].ipd_gof_harmonic_amplitude; print('image shape number,',nm,len(x),'10/50/90%',np.percentile(x,[10,50,90]).round(3),'share >= B %.2f'%(x>=b.ipd_gof_harmonic_amplitude).mean())
v=d[(abs(d.c-b.c)<.12)&(d.vbroad>0)&(d.ruwe<1.4)]; fast=v[v.vbroad>12]; s=d[(abs(d.c-b.c)<.12)&(d.ruwe<1.4)]; p=np.polyfit(s.c,s.MG,1); f=lambda x:np.polyval(p,x.c)-x.MG; print('broad-lined (>12 km/s) stars of this colour, RUWE<1.4:',len(fast),'median height %.2f'%np.median(f(fast)),'slow:',(v.vbroad<=12).sum(),'%.2f'%np.median(f(v[v.vbroad<=12])),'share of the broad at >=1.0: %.2f'%(f(fast)>=1).mean())
