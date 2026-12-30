"""Can two ordinary dwarfs hide beside each giant? For every split of the companion mass: their light in G (against the orbit) and in GALEX NUV (against the entry's measurement)."""
import numpy as np,pandas as pd
C=pd.read_csv('src/catalog.csv').set_index('source_id'); G=pd.read_csv('gs.csv').set_index('source_id')
# dwarf sequence (Pecaut & Mamajek, rounded): mass, absolute G, BP-RP
T=np.array([(.40,9.9,2.40),(.50,8.9,2.05),(.57,8.35,1.84),(.63,7.8,1.70),(.70,7.2,1.45),(.73,6.85,1.34),(.78,6.4,1.21),(.82,6.05,1.10),(.86,5.8,1.01),(.88,5.65,.98),(.94,5.18,.90),(.98,4.85,.84),(1.0,4.66,.82),(1.06,4.4,.77),(1.13,4.0,.71),(1.2,3.75,.65),(1.33,3.2,.55),(1.6,2.4,.33),(1.8,2.0,.20)])
d=pd.read_csv('dwnuv.csv'); d=d[(d.fl==0)&(d.enuv<.15)&(d.nuv>15)&(d.g<12.5)]; d['M']=d.g+5*np.log10(d.parallax/100); d['c']=d.nuv-d.g; X=[]
for a in np.arange(.55,1.46,.1): k=d[d.bp_rp.between(a,a+.1)]; k=k[abs(k.M-k.M.median())<.7]; X.append((a+.05,k.c.median(),len(k)))
X=np.array([x for x in X if x[2]>=5]); print('NUV-G of dwarfs by colour:',' '.join('%.2f:%.2f(%d)'%tuple(x) for x in X)); nuvg=lambda c: np.interp(c,X[:,0],X[:,1])+np.where(c>X[-1,0],3.*(c-X[-1,0]),0)-np.where(c<X[0,0],6*(X[0,0]-c),0)
mg=lambda m:np.interp(m,T[:,0],T[:,1]); col=lambda m:np.interp(m,T[:,0],T[:,2])
ct=pd.read_csv('src/galex_control_giants_1707.csv'); r=ct.nuv_excess_mag; print('giants: excess 2.5/16/50/84/97.5%:',np.round(np.percentile(r,[2.5,16,50,84,97.5]),2))
def pair(s,ms):  # light share in G and NUV excess for a list of masses
    M0=G.phot_g_mean_mag[s]-G.ag[s]+5*np.log10((G.parallax[s]-G.tentative_parallax_bias[s])/100); g=[10**(-.4*(mg(m)-M0)) for m in ms]; n0=C.nuv_mag[s]-C.G_mag[s]; n=sum(x*10**(-.4*(nuvg(col(m))-n0)) for x,m in zip(g,ms)); return sum(g),2.5*np.log10(1+n),M0
for s in C.index:
    H=np.load(f'chain_{s}.npy'); m2,lr=H[:,12],H[:,13]; M0=pair(s,[1.])[2]; print(f"\n{C.tyc[s]}: giant absolute G {M0:.2f}, companion {np.median(m2):.2f} ({np.percentile(m2,2.5):.2f}-{np.percentile(m2,97.5):.2f}), light share from orbit {np.median(lr):.4f} +- {lr.std():.4f}, NUV excess measured {C.nuv_excess_mag[s]:+.2f}")
    a=pair(s,[np.median(m2)]); print('  one ordinary star: G share %.3f (%.0f sigma too much)'%(a[0],(a[0]-np.median(lr))/lr.std()))
    for M,n in((np.median(m2),'middle mass'),(np.percentile(m2,16),'low mass (16%)')):
        for q in(1.,.8,.65,.5):
            b=M/(1+q); a=pair(s,[b,M-b]); print('  %s, pair %.2f + %.2f: G share %.4f (%+.1f sigma), NUV excess %.2f, entry %+.2f; giants with a higher excess than the pair: %.0f%%'%(n,b,M-b,a[0],(a[0]-np.median(lr))/lr.std(),a[1],C.nuv_excess_mag[s],100*(r>a[1]).mean()))
    for wd in(.6,.8,1.0): M=np.median(m2)-wd; a=pair(s,[M]); print('  white dwarf %.1f + dwarf %.2f: G share %.4f (%+.1f sigma), NUV excess %.2f'%(wd,M,a[0],(a[0]-np.median(lr))/lr.std(),a[1]))
