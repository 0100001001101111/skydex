"""The same prediction code on TESS data (must give 0), on QLP, and the plain-shape centre for Gaia and TESS."""
import warnings;warnings.filterwarnings('ignore')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gdip import *
import cut,ecl
from bend import tr
def pred(t):
    y=2000+(t+2457000-2451545)/365.25-2017.5;return ((t-2433.4)*86400-ltt(b[:7],y,b[7])[0]-p[0])     # seconds, = cycles*p1 at shape phase 0
def off(t,y,s,w=.155,g=.5,F=np.arange(-40,40.1,1.),dc=None):      # plain two-dip shape; zero = centre c
    v=[]
    for o in F:
        z=(pred(t)-o*60)/p[1]-dc;A=np.c_[np.ones(len(t)),t-t.mean(),(t-t.mean())**2,tr(((z+.5)%1-.5)*.98289,w,g),tr((z%1-.5)*.98289,w,g)];q=np.ones(len(t))
        for _ in range(8):c_=np.linalg.lstsq(A*q[:,None]**.5,y*q**.5,rcond=None)[0];r=y-A@c_;q=1/(1+(r/s/2.5)**2)
        v.append(np.sum(6.25*np.log(1+(r/s/2.5)**2)))
    v=np.array(v);return F[v.argmin()],F[v<v.min()+1].min(),F[v<v.min()+1].max(),c_[3:]
O=cut.lcs('a',(14,15,41,55,75,82),2.3);T_=np.concatenate([a[1] for a in O]);Y_=np.concatenate([a[2] for a in O])
print('TESS, all sectors, plain shape around phase %.4f: offset'%c,off(T_,Y_,1700,dc=c)[:3])
for s_,tt,yy in O:print('   S%d'%s_,off(tt,yy,1700,dc=c)[:3])
for s_,tt,yy in ecl.lc('99313842'):print('   QLP S%d'%s_,off(tt,yy,1700,dc=c)[:3])
gy=f[:,1]/np.median(f[:,1])*1e6-1e6
print('Gaia, plain shape:',off(t,gy,1724,dc=c))
for lab,k in(('before 2017',t<750),('2017-18',(t>=750)&(t<1480)),('2019-20',t>=1480)):print('  Gaia',lab,k.sum(),off(t[k],gy[k],1724,dc=c)[:3])
