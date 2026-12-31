"""Real doubles found by sharp images (Furlan et al. 2017, KOI stars): what do Gaia DR4's image flags say about them?"""
import pandas as pd,numpy as np,glob
g=pd.concat([pd.read_csv(f) for f in glob.glob('d/kg_*.csv')]).drop_duplicates('source_id'); n=pd.read_csv('koi_doubles.csv'); o=[]
for _,r in n.iterrows():
    d=3600*np.hypot((g.ra-r.ra)*np.cos(np.radians(r.dec)),g.dec-r.dec); q=g[d<2.2].sort_values('phot_g_mean_mag')
    if not len(q) or abs(q.phot_g_mean_mag.iloc[0]-r.koi_kepmag)>.8: continue
    b=q.iloc[0]; dd=3600*np.hypot((g.ra-b.ra)*np.cos(np.radians(b.dec)),g.dec-b.dec); o.append(dict(koi=r.KOI,sep=r.Sep,pa=r.PA,dm=r.dm,G=b.phot_g_mean_mag,ruwe=b.ruwe,amp=b.ipd_gof_harmonic_amplitude,ph=b.ipd_gof_harmonic_phase,high=b.ipd_frac_high_gof,multi=b.ipd_frac_multi_peak,split=int(((dd<1.35)&(dd>.01)).any())))
o=pd.DataFrame(o); o.to_csv('koi_flags.csv',index=False)
if __name__=='__main__':
    print(len(o),'doubles; Gaia lists both stars for',o.split.sum())
    q=o[(o.G>12)&(o.G<15.8)]; print('single entries, by separation (12<G<15.8)')
    for a,b in ((0,.05),(.05,.1),(.1,.15),(.15,.2),(.2,.3),(.3,.45),(.45,.7),(.7,1.3)):
        for lo,hi in ((-1,1),(1,2.5),(2.5,4),(4,9)):
            z=q[(q.sep>=a)&(q.sep<b)&(q.dm>=lo)&(q.dm<hi)]
            if len(z): print('%.2f-%.2f" dm %g-%g n %2d split %2d | high median %5.1f (max %3.0f) amp %.2f ruwe %.2f multi %.0f'%(a,b,lo,hi,len(z),z.split.sum(),z.high.median(),z.high.max(),z.amp.median(),z.ruwe.median(),z.multi.median()))
    m=q[(q.high.between(35,90))&(q.multi<=1)]; print('like TIC 423270845 (35-90% bad images, never a second peak):'); print(m.sort_values('sep').round(2).to_string())
    m=q[(q.split==0)&(q.amp>.5)&(q.sep<.45)]; df=(m.ph-m.pa+90)%180-90; print('phase minus true direction:',np.sort(df.round(0).values))
