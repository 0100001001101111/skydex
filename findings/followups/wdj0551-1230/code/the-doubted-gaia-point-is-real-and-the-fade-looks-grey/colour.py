"""Colour of the fade: dimming in magnitudes = A(t) x (0.59 um / wavelength)^b. b = 0 grey, b about 1.5 normal interstellar dust.
A(t) is any smooth curve (Gaussian process); all Gaia and Pan-STARRS points of the event together. Also run on planted fades."""
import pandas as pd,numpy as np
from ana_tools import load,S
from scipy.linalg import cho_factor,cho_solve
w=load('gp/%s.csv'%S); m=w[w.g_obs_time>2000]; q=w[w.g_obs_time<2000]; WL=dict(g=.59,bp=.505,rp=.77,i=.755,z=.87); D=[]
for r in q.itertuples():
    for b in ('g','bp','rp'):
        v=getattr(r,b+'_flux')
        if np.isfinite(v): n=m[b+'_flux']; D.append((r.g_obs_time,b,v/n.median(),max(1.4826*np.nanmedian(abs(n-n.median())),getattr(r,b+'_flux_error'))/n.median()))
e=pd.read_csv('ent/epochs.csv'); e=e[e.survey.str.contains('Pan')&e.mjd.between(56940,57060)&e.band.isin(['i','z'])]
for r in e.itertuples(): f=10**(-.4*r.off); D.append((r.mjd+.5-55197.5+2400000-2400000,r.band,f,f*np.hypot(r.err,.02)/1.086))
D=pd.DataFrame(D,columns='t b f s'.split()); print(D.round(3).to_string())
def like(D,b,ell,amp=.5,A0=.6,jit=.03):
    k=np.array([(.59/WL[x])**b for x in D.b]); t=D.t.values; A=np.full(len(D),A0)
    for _ in range(12):  # linearise the flux share around the current curve
        f0=10**(-.4*k*A); J=-.921*k*f0; y=D.f.values-f0+J*A; K=amp**2*np.exp(-.5*((t[:,None]-t)/ell)**2)+jit**2*(abs(t[:,None]-t)<.01)
        C=(J[:,None]*K*J)+np.diag(D.s.values**2); c=cho_factor(C); r=y-J*A0; a=cho_solve(c,r); N=A0+K@(J*a); 
        if abs(N-A).max()<1e-4: break
        A=np.clip(.5*A+.5*N,-.2,3)
    return -.5*r@a-np.log(np.diag(c[0])).sum(),A
B=np.arange(-2,4.01,.1); E=(5,10,20,40,80)
def post(D):
    L=np.array([[like(D,b,l)[0] for l in E] for b in B]); M=np.log(np.exp(L-L.max()).mean(1)); p=np.exp(M-M.max()); c=np.cumsum(p)/p.sum(); return M,[B[np.searchsorted(c,x)] for x in (.16,.5,.84)],L
if __name__=='__main__':
    for nm,d in (('all',D),('Gaia only',D[D.b.isin(['g','bp','rp'])]),('G and Pan-STARRS',D[~D.b.isin(['bp','rp'])])):
        M,p,L=post(d); print('%-17s slope b %.1f (%.1f to %.1f); ln odds grey against dust (1.5): %+.2f'%(nm,p[1],p[0],p[2],M[np.argmin(abs(B))]-M[np.argmin(abs(B-1.5))]))
    print('per smoothing time',[(l,round(B[L.argmax(0)[i]],1)) for i,l in enumerate(E)])
    # planted fades with known slope on the same dates and errors
    rng=np.random.default_rng(5); _,A=like(D,0.,20)
    for b in (0,1.5):
        o=[]
        for _ in range(12):
            d=D.copy(); d['f']=10**(-.4*np.array([(.59/WL[x])**b for x in D.b])*A)+rng.normal(0,D.s); o.append(post(d)[1][1])
        print('planted slope %.1f -> found median %.1f, spread %.1f'%(b,np.median(o),np.std(o)))
