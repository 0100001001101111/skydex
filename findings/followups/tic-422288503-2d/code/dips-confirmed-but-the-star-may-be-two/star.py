"""Is the red dwarf a normal single star? Height above nearby red dwarfs of the same colour, and radius from its infrared light."""
import numpy as np,pandas as pd
b=pd.read_csv('tm.csv').iloc[0]; d=pd.read_csv('nbx.csv').drop_duplicates('source_id'); mu=5*np.log10(d.parallax/100); d['c']=d.bp_rp; d['MG']=d.phot_g_mean_mag+mu; d['MK']=d.ks_m+mu; d['GK']=d.phot_g_mean_mag-d.ks_m; d=d[d.ruwe<1.4]
r=np.random.default_rng(1); D=100/(b.parallax+r.normal(0,b.parallax_error,4000)); 
for ebv in (0.,.04):
    m=5*np.log10(b.parallax/100); G=b.phot_g_mean_mag+m-2.0*ebv; K=b.ks_m+m-.31*ebv; c=b.bp_rp-1.2*ebv; gk=b.phot_g_mean_mag-b.ks_m-1.7*ebv; print('dust',ebv,'M_G %.2f M_K %.2f colour %.2f G-K %.2f'%(G,K,c,gk))
    for y,v,x,u in (('MG',G,'c',c),('MK',K,'c',c),('MK',K,'GK',gk)):
        s=d[abs(d[x]-u)<.08]; s=s[np.isfinite(s[y])]; p=np.polyfit(s[x]-u,s[y],1)
        for _ in range(4): z=s[y]-np.polyval(p,s[x]-u); g=abs(z)<1; p=np.polyfit((s[x]-u)[g],s[y][g],1)
        z=s[y]-np.polyval(p,s[x]-u); h=p[1]-v; print('  ',y,'at same',x,'n',len(s),'brighter by %.2f, scatter %.2f, share as high %.2f'%(h,np.std(z[g]),np.mean(-z>=h)))
    for nm,k in (('one star',K),('two equal stars, each',K+.753)): print('  ',nm,'radius %.3f'%(1.9515-.3520*k+.01680*k*k))   # Mann et al. (2015)
