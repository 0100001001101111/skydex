"""Which of the two stars 6.2 arcsec apart has the eclipses? Gaia DR4 sees each one alone: brightness and speed on the TESS clock."""
import csv,numpy as np
from lc import load,flat
from scipy.optimize import minimize
t,y,s=load('TARS'); z=flat(t,y,s); k=np.isfinite(z); t,z=t[k],z[k]
def trap(x,T14,T12): return np.clip((T14/2-np.abs(x))/T12,0,1)
def ph(t,P,T0): return (t-T0+P/2)%P-P/2
P0=9.5314; T00=P0*np.floor(2700/P0)+.384*P0
def model(p,t): return 1-p[2]*trap(ph(t,p[0],p[1])*24,p[4],p[5])-p[3]*trap(ph(t,p[0],p[1]+p[6]*p[0])*24,p[4],p[5])
def cost(p): r=(z-model(p,t))/.004; return (2*(np.sqrt(1+(r/2)**2)-1)).sum()
p0=[P0,T00,.009,.009,5,2,.5]; o=minimize(cost,p0,method='Nelder-Mead',options=dict(maxfev=1500,xatol=1e-7,initial_simplex=np.vstack([p0,p0+np.diag([4e-4,.03,.003,.003,1,.7,.01])])))
P,T0,d1,d2,T14,T12,f=o.x
if __name__=='__main__':
    print('TESS clock: P %.6f T0 %.4f depth %.4f %.4f length %.2f h ingress %.2f h second at %.5f'%tuple(o.x))
    for nm,g in (('TIC star (tested by the entry)',1636535307469148544),('neighbour',1636535307469149056)):
        print(nm,g)
        for b in 'g','bp','rp':
            v=np.array([(float(r[f'{b}_obs_time'])-1802.5,float(r[f'{b}_flux']),float(r[f'{b}_flux_error'])) for r in csv.DictReader(open(f'd/EPOCH_PHOTOMETRY_{g}.csv')) if r[f'{b}_flux'] and r[f'{b}_obs_time']]); v=v[np.isfinite(v).all(1)]; F=v[:,1]/np.median(v[:,1])-1
            S=trap(ph(v[:,0],P,T0)*24,T14,T12)+trap(ph(v[:,0],P,T0+f*P)*24,T14,T12); sd=1.4826*np.median(np.abs(F-np.median(F)))
            def dep(S): m=S.mean(); a=((S-m)**2).sum(); return (-(S-m)@(F-F.mean())/a,a) if a>0 else (np.nan,0)
            d,a=dep(S); rng=np.random.default_rng(1); Z=[]
            for x in rng.uniform(.03,.47,3000): q=dep(trap(ph(v[:,0],P,T0+x*P)*24,T14,T12)+trap(ph(v[:,0],P,T0+(f+x)*P)*24,T14,T12)); Z.append(q[0]*np.sqrt(q[1]))
            Z=np.array(Z); Z=Z[np.isfinite(Z)]; print('  %-2s visits %d in dip %d depth %.2f +- %.2f%%; wrong clocks as strong %d of %d'%(b,len(v),(S>.4).sum(),100*d,100*sd/np.sqrt(a),(Z>=d*np.sqrt(a)).sum(),len(Z)))
            if b=='g': print('     in dip:',[(round(float(x[0]),2),round(100*float(q),2),round(float(w),2)) for x,q,w in zip(v,F,S) if w>.1])
        v=np.array([(float(r['obs_time_rv'])-1802.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open(f'd/EPOCH_PARAMETERS_RVS_SINGLE_{g}.csv')) if r['rv_validity_flag'].lower()=='true']); w=1/v[:,2]**2
        def K(T): A=np.c_[np.ones(len(v)),-np.sin(2*np.pi*(v[:,0]-T)/P)]*np.sqrt(w)[:,None]; c,*_=np.linalg.lstsq(A,v[:,1]*np.sqrt(w),rcond=None); r=v[:,1]*np.sqrt(w)-A@c; return c[1],np.linalg.inv(A.T@A)[1,1]**.5,r@r
        k,e,c=K(T0); c0=(w*(v[:,1]-np.average(v[:,1],weights=w))**2).sum(); print('  speeds %d: swing at the eclipse clock %+.1f +- %.1f km/s, chi2 %.0f -> %.0f; values'%(len(v),k,e,c0,c),[(round(float(a),2),round(float(b)),round(float(x))) for a,b,x in sorted(zip(((v[:,0]-T0)/P)%1,v[:,1],v[:,2]))])
