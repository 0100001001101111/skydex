"""TIC 362841715: calcium lines of two stars in 24 faint Gaia spectra stacked along the orbit. Each spectrum = level + slope - a*T(star 1) - b*T(star 2), a and b common."""
import csv,glob,sys,numpy as np
from multiprocessing import Pool
P,T0=21.23428,3118.9503
C0=299792.458; I='5946634872788140416'; g=np.arange(-600,600,4.)
info={r['transit_id']:(float(r['obs_time_rv'])-1802.5,float(r['rad_vel_bary_corr'] or 0)) for r in csv.DictReader(open(f'd/EPOCH_PARAMETERS_RVS_SINGLE_{I}.csv')) if r['obs_time_rv'] not in('','NaN')}
def tem(w,v,s): return sum(d*np.exp(-.5*((w/(l*(1+v/C0))-1)*C0/s)**2) for l,d in ((8500.35,.45),(8544.44,.75),(8664.52,.65)))
def load():
    o=[]
    for f in sorted(glob.glob(f'd/sp_{I}/*.csv')):
        R=list(csv.DictReader(open(f))); tr=R[0]['transit_id']
        if tr not in info: continue
        a=np.array([(float(r['wavelength'])*10,float(r['flux']),float(r['flux_error'])) for r in R if r['flux'] and r['flux_error']]); a=a[np.isfinite(a).all(1)&(a[:,2]>0)&(a[:,0]>8475)&(a[:,0]<8690)]
        if len(a)<300: continue
        r=a[:,1]/np.median(a[:,1]); q=np.abs(r-np.median(r))<6*1.4826*np.median(np.abs(r-np.median(r))); o.append((*info[tr],a[q]))
    return o
def curves(D,s=22):   # for each spectrum: products of data and line pattern for all speeds
    out=[]
    for t,b,a in D:
        w,y=a[:,0],a[:,1]; m=np.median(y); y=y/m; e=1.4826*np.median(np.abs(np.diff(y)))/1.41; B=np.c_[np.ones(len(w)),(w-8580)/100]; Q=np.linalg.qr(B)[0]; T=np.array([tem(w,v,s) for v in g]); T=T-(T@Q)@Q.T; y=y-Q@(Q.T@y); out.append((t,b,-(T@y)/e**2,T@T.T/e**2,1/e))
    return out
def shape(t,ec,es,clock=0):
    e=np.hypot(ec,es); w=np.arctan2(es,ec); f0=np.pi/2-w; E0=2*np.arctan2(np.sqrt(1-e)*np.sin(f0/2),np.sqrt(1+e)*np.cos(f0/2)); M=2*np.pi*((t-T0)/P-clock)+E0-e*np.sin(E0); M=(M+np.pi)%(2*np.pi)-np.pi; E=M+e*np.sin(M)
    for _ in range(40): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(f+w)+e*np.cos(w)
SG=0; KS=np.arange(0,121,6); GA=np.arange(-80,41,4.)
def scan(a):
    U,s=a[:2]; sg=a[2] if len(a)>2 else SG; bc=np.array([sg*u[1] for u in U]); best=(-1,)
    idx=lambda v:np.clip(np.round((v-g[0])/4).astype(int),0,len(g)-1); n=np.arange(len(U)); X=np.array([u[2] for u in U]); M=np.array([u[3] for u in U]); Z=np.zeros((len(KS),len(KS)))
    for ga in GA:
        i1=np.array([idx(ga-k*s-bc) for k in KS]); i2=np.array([idx(ga+k*s-bc) for k in KS]); x1=X[n,i1].sum(1); x2=X[n,i2].sum(1); m1=M[n,i1,i1].sum(1); m2=M[n,i2,i2].sum(1)
        for a1 in range(len(KS)):
            m12=M[n,i1[a1],i2].sum(1); det=m1[a1]*m2-m12**2; ok=det>1e-3*m1[a1]*m2; d=np.where(ok,det,1); A=(x1[a1]*m2-x2*m12)/d; B=(x2*m1[a1]-x1[a1]*m12)/d; q=np.where(ok&(A>0)&(B>0),A*x1[a1]+B*x2,np.maximum(np.where(x1[a1]>0,x1[a1]**2/m1[a1],0),np.where(x2>0,x2**2/m2,0)))
            Z[a1]=np.maximum(Z[a1],q); j=q.argmax()
            if q[j]>best[0]: best=(q[j],KS[a1],KS[j],ga,A[j],B[j])
    return best,Z
if __name__=='__main__':
    ec,es=map(float,sys.argv[1:3]); D=load(); U=curves(D); t=np.array([u[0] for u in U]); print('spectra used',len(U),'median signal/noise per point %.1f'%np.median([u[4] for u in U]))
    for sg in (0,1,-1):
        x=sum(np.interp(g+sg*u[1],g,u[2]) for u in U); m=sum(np.diag(u[3]) for u in U); z=x/np.sqrt(m); print('one fixed star, bary sign %+d: strongest %.1f sigma at %.0f km/s'%(sg,z.max(),g[z.argmax()]))
    s=shape(t,ec,es); pool=Pool(9)
    for sg in (0,1,-1):
        W=[curves(D,w) for w in (12,18,25,35)]; r=pool.map(scan,[(w,s,sg) for w in W]); print('frame sign %+d:'%sg,' | '.join('width %d: gain %.0f K1 %d K2 %d system %d strengths %.2f %.2f, no motion %.0f'%(w,*q[0],q[1][0,0]) for w,q in zip((12,18,25,35),r)))
