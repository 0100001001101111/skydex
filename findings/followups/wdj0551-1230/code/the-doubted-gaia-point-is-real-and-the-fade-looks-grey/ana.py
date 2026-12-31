"""1) every passage; 2) changes inside one visit (under 0.4 d) against comparison stars; 3) colour of the fade from BP and RP fluxes"""
import pandas as pd,numpy as np,glob,sys
S='2998557775919008384'
def load(f):
    d=pd.read_csv(f); 
    for c in d.columns:
        if c.endswith(('time','flux','flux_error','_mag')): d[c]=pd.to_numeric(d[c],errors='coerce')
    return d[d.g_flux>0]
def pairs(d):
    d=d.sort_values('g_obs_time'); t,f,e=d.g_obs_time.values,d.g_flux.values,d.g_flux_error.values; o=[]
    for i in range(len(t)):
        for j in range(i+1,len(t)):
            if t[j]-t[i]<.4: o.append((t[i],t[j]-t[i],-2.5*np.log10(f[j]/f[i]),1.086*np.hypot(e[i]/f[i],e[j]/f[j])))
    return np.array(o).reshape(-1,4)
w=load('gp/%s.csv'%S); m=w[w.g_obs_time>2000]; q=w[w.g_obs_time<2000]
print('normal G %.3f, scatter %.4f, median error %.4f, passes %d'%(m.g_mag.median(),1.4826*np.median(abs(m.g_mag-m.g_mag.median())),1.086*(m.g_flux_error/m.g_flux).median(),len(m)))
N={b:(m[b+'_flux'].median(),1.4826*np.median(abs(m[b+'_flux'].dropna()-m[b+'_flux'].median()))) for b in ('g','bp','rp')}; print({k:(round(a,1),round(b,1)) for k,(a,b) in N.items()})
R=[]
for r in q.itertuples():
    v=[getattr(r,b+'_flux')/N[b][0] for b in ('g','bp','rp')]; s=[max(N[b][1],getattr(r,b+'_flux_error'))/N[b][0] for b in ('g','bp','rp')]; R.append((r.g_obs_time,*v,*s)); print('%.3f  G %.3f+-%.3f | BP %.2f+-%.2f | RP %.2f+-%.2f  (share of normal light) n_ccd %s'%(r.g_obs_time,v[0],1.086*0+r.g_flux_error/N['g'][0],v[1],s[1],v[2],s[2],r.g_n_obs))
R=np.array(R); 
for nm,k in (('all',R[:,0]>0),('Oct 2014',(R[:,0]>1740)&(R[:,0]<1800)),('Feb-Mar 2015',R[:,0]>1800),('without Sep 2014',R[:,0]>1740)):
    x=R[k]; o=[]
    for c in (2,3):
        g=np.isfinite(x[:,c]); wt=1/x[g,c+3]**2; o.append((np.average(x[g,c],weights=wt),wt.sum()**-.5,np.average(x[g,1],weights=wt)))
    print('%-18s BP share %.3f+-%.3f (G %.3f) | RP share %.3f+-%.3f (G %.3f) | BP minus RP share %.2f+-%.2f'%(nm,*o[0],*o[1],o[0][0]-o[0][2]-o[1][0]+o[1][2],np.hypot(o[0][1],o[1][1])))
p=pairs(w); f=p[p[:,0]<2000]; print('pairs in the fade: ',[(round(a,2),round(b*24,1),round(c,3),round(e,3)) for a,b,c,e in f]); n=p[p[:,0]>2000]; print('normal pairs %d: rms %.4f, largest %.3f'%(len(n),1.4826*np.median(abs(n[:,2])),abs(n[:,2]).max()))
A=[];E=[]
for g in glob.glob('gp/*.csv'):
    if S in g: continue
    d=load(g); mg=d.g_mag.median(); x=pairs(d)
    if len(x): A.append(np.c_[x,np.full(len(x),mg)])
    for r in d.itertuples(): 
        if r.g_obs_time<2000: E.append((r.g_obs_time,r.g_mag-mg,mg))
A=np.vstack(A); E=np.array(E); print('comparison stars',len(glob.glob('gp/*.csv'))-1)
for lo,hi,nm in ((1600,1800,'Sep-Oct 2014'),(1860,1910,'Feb-Mar 2015'),(2000,4000,'later')):
    x=A[(A[:,0]>lo)&(A[:,0]<hi)]; 
    if len(x): print('%s comparison pairs %d: rms %.4f, 95%% %.3f, largest %.3f, share >= 0.149: %d'%(nm,len(x),1.4826*np.median(abs(x[:,2])),np.percentile(abs(x[:,2]),95),abs(x[:,2]).max(),(abs(x[:,2])>=.149).sum()))
for t in (1720.61,1756.50,1756.58,1873.74,1873.82,1902.48,1902.55):
    x=E[abs(E[:,0]-t)<.03]; print('%.2f comparison stars %d: median offset %+.3f, scatter %.3f, largest %+.3f'%(t,len(x),np.median(x[:,1]),1.4826*np.median(abs(x[:,1]-np.median(x[:,1]))),x[np.argmax(abs(x[:,1])),1]) if len(x) else t)
