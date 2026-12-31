"""Period of J1621+3946 with moonlight and the seasons taken out (free), same for neighbour stars of the same brightness and colour; Gaia light curve on the same period."""
import csv,glob,sys,numpy as np
from multiprocessing import Pool
from ztf import load,nights
SY,YR=29.530589,365.25
def design(t,ks,own,season=True):
    A=[(own==i).astype(float) for i in range(ks)]; u=(t-1600)/1600; A+=[u,u*u]
    for h in (1,2,3): A+=[np.sin(2*np.pi*h*t/SY),np.cos(2*np.pi*h*t/SY)]
    if season: 
        for h in (1,): A+=[np.sin(2*np.pi*h*t/YR),np.cos(2*np.pi*h*t/YR)]
    return np.array(A).T
def prep(N):
    o=[]
    for f in sorted({k[0] for k in N}):
        ks=[k for k in N if k[0]==f]; t=np.concatenate([N[k][:,0] for k in ks]); m=np.concatenate([N[k][:,1] for k in ks]); e=np.concatenate([N[k][:,2] for k in ks]); own=np.concatenate([np.full(len(N[k]),i) for i,k in enumerate(ks)])
        D=design(t,len(ks),own); 
        for _ in range(3): W=D/e[:,None]; q=np.linalg.lstsq(W,m/e,rcond=None)[0]; r=m-D@q; g=np.abs(r)<4*1.4826*np.median(np.abs(r)); t,m,e,D=t[g],m[g],e[g],D[g]
        s=max(1,np.sqrt(((m-D@np.linalg.lstsq(D/e[:,None],m/e,rcond=None)[0])**2/e**2).sum()/(len(m)-D.shape[1]))); e=e*s; Q=np.linalg.qr(D/e[:,None])[0]; y=m/e; o.append((f,t,y-Q@(Q.T@y),e,Q))
    return o
def gain(o,P):
    g=0; amp={}
    for f,t,y,e,Q in o:
        S=np.c_[np.sin(2*np.pi*t/P),np.cos(2*np.pi*t/P)]/e[:,None]; S=S-Q@(Q.T@S); C=S.T@S; c=np.linalg.solve(C,S.T@y); g+=c@(S.T@y); amp[f]=(np.hypot(*c),np.arctan2(c[0],c[1]),np.sqrt(np.linalg.inv(C)[0,0]))
    return g,amp
FR=np.arange(1/900,1/8,1/3000/5)
def scan(f,ra,dec):
    N=nights(load(f,ra,dec)); 
    if sum(len(v) for v in N.values())<300: return None
    o=prep(N); g=np.array([gain(o,1/x)[0] for x in FR]); return o,g
def ctl(a): r=scan(*a); return None if r is None else (r[1].max(),1/FR[r[1].argmax()],r[1][np.argmin(abs(1/FR-190))])
if __name__=='__main__':
    o,g=scan('d/ztf.csv',245.29,39.77572); L=[]
    for j in np.argsort(-g):
        if all(abs(FR[j]-x)>1/1500 for x in L): L.append(FR[j]); a=gain(o,1/FR[j])[1]; print('P %.2f d gain %.0f  '%(1/FR[j],g[j]),{k:'%.3f+-%.3f ph %.2f'%(v[0],v[2],v[1]) for k,v in a.items()})
        if len(L)>5: break
    C=[('d/z_%s.csv'%r['source_id'],float(r['ra']),float(r['dec'])) for r in list(csv.DictReader(open('neigh.csv')))[:30] if r['source_id']!='1380513883206452736']
    with Pool(9) as p: R=[(c[0][4:-4],x) for c,x in zip(C,p.map(ctl,C)) if x]
    print('neighbour stars',len(R),'strongest gains',sorted([(round(x[0]),round(x[1],1)) for _,x in R],reverse=True)[:8],'median %.0f'%np.median([x[0] for _,x in R]))
    G=[r for r in csv.DictReader(open('d/EPOCH_PHOTOMETRY.csv'))]
    for b in 'g','bp','rp':
        v=np.array([(float(r[b+'_obs_time'])+2455197.5-2458000,-2.5*np.log10(max(float(r[b+'_flux']),1e-9)),1.0857*float(r[b+'_flux_error'])/abs(float(r[b+'_flux']))) for r in G if r[b+'_flux'] and r[b+'_obs_time'] and r[b+'_flux_error']]); v=v[np.isfinite(v).all(1)&(v[:,2]<.5)]; s=np.hypot(v[:,2],.01)
        A0=np.c_[np.ones(len(v)),(v[:,0]+500)/1000]; c0=lambda A:(((v[:,1]-A@np.linalg.lstsq(A/s[:,None],v[:,1]/s,rcond=None)[0])/s)**2).sum(); b0=c0(A0); q=np.array([b0-c0(np.c_[A0,np.sin(2*np.pi*x*v[:,0]),np.cos(2*np.pi*x*v[:,0])]) for x in FR]); P1=1/FR[g.argmax()]; A=np.c_[A0,np.sin(2*np.pi*v[:,0]/P1),np.cos(2*np.pi*v[:,0]/P1)]; z=np.linalg.lstsq(A/s[:,None],v[:,1]/s,rcond=None)[0]
        print('Gaia',b,len(v),'scatter %.3f error %.3f'%(v[:,1].std(),np.median(v[:,2])),'best P',[(round(1/FR[j],1),round(q[j])) for j in np.argsort(-q)[:400:80]],'at ZTF period gain %.0f amp %.3f ph %.2f, chi2 without %.0f'%(b0-c0(A),np.hypot(z[2],z[3]),np.arctan2(z[2],z[3]),b0))
