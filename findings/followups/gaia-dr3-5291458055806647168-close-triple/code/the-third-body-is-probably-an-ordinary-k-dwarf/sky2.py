"""Gaia's wobble measured with the true three-body motion of the entry's fit, run back from 2023 to the 78 Gaia passes. Free: size and direction on the sky (view fixed near edge-on)."""
import ctypes as ct,numpy as np,json
import sky as S
from gaia_ecl import V as V9,E as E9
D=ct.c_double; Lb=ct.CDLL('./path.so'); N=len(S.b); o=np.argsort(S.b); tt=(D*N)(*S.b[o])
def path3(v,m12=1.4,dt=.02):
    x,z=(D*N)(),(D*N)(); Lb.path(D(2450.),N,tt,D(m12),D(v[4]),D(v[0]),D(v[1]),D(v[2]),D(v[3]),D(v[5]),D(v[6]),D(v[7]),D(v[8]),D(dt),x,z); X,Z=np.empty(N),np.empty(N); X[o]=np.array(x); Z[o]=np.array(z); a=((m12*(1+v[4]))*(v[5]/365.25)**2)**(1/3); return X/a,Z/a
def run(v,inc=90,m12=1.4,free=False):
    x,z=path3(v,m12); S.path=lambda vv,i,t=None:(x,z*np.cos(np.radians(i))); return S.fit(None,inc,free)
if __name__=='__main__':
    for inc in (90,86,94,82,98):
        a,ea,x2,x0,n,k,p,C=run(V9,inc); print('view %d: wobble %.3f +- %.3f mas, parallax %.3f, gain %.1f, extra noise %.3f'%(inc,a,ea,p[2],x0-x2,n))
    a,ea,x2,x0,n,k,p,C=run(V9,0,free=True); print('free view: gain %.1f'%(x0-x2),p[5:].round(3),'extra noise %.3f'%n)
    print('phase turned (third body mean longitude, parts of an orbit):'); 
    for f in (-.2,-.1,-.05,-.02,0,.02,.05,.1,.2,.5): v=V9.copy(); v[8]+=2*np.pi*f; q=run(v); print('  %+.2f gain %.0f size %.3f'%(f,q[3]-q[2],q[0]))
    g=np.random.default_rng(1); D2=np.array([(lambda q:(q[0],q[3]-q[2]))(run(V9+E9*g.normal(size=9),g.normal(90,4))) for _ in range(60)]); print('with errors of the eclipse fit: size %.3f spread %.3f; gain %.0f +- %.0f'%(D2[:,0].mean(),D2[:,0].std(),D2[:,1].mean(),D2[:,1].std()))
