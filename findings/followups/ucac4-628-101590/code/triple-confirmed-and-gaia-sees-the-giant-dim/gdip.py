"""Does the giant itself dim in Gaia's own photometry at the predicted eclipse times? (Gaia separates it from the neighbours that TESS blends.) Control: the same test at 2000 wrong clocks."""
from triple import *
x0=np.load('x.npy');d=get();b=x0[:9];p=etv(b[:7],d,b[7])[1];R=list(csv.DictReader(open(f'ep/{ID}.csv')));f=np.array([[float(r[k] or 'nan') for k in('mjd','g_flux','bp_flux','rp_flux')] for r in R]);f=f[np.isfinite(f[:,:2]).all(1)]
S=np.loadtxt('shape_a_cut_1.6.csv',delimiter=',');S0=np.loadtxt('shape_a_cut_2.3.csv',delimiter=',');dT=0
t=f[:,0]-56999.5     # every pass on its own
y=2000+(t+2457000-2451545)/365.25-2017.5;dl=ltt(b[:7],y,b[7])[0]
O=np.array(d['Te']);X,M=S0.T
# main dip centre in the shape
k=(X>=0)&(X<1);w=M[k]<.6*M[k].min();c=np.angle(np.sum(-M[k][w]*np.exp(2j*np.pi*X[k][w])))/2/np.pi;print('main dip centre at shape phase %.4f'%c)
ph=lambda off=0.,use=1:(((t-2433.4)*86400-use*dl-p[0])/p[1]+off)%1
def test(q):
    m=np.interp(q,X,M);L=np.array([np.ones(len(t)),t-t.mean(),(t-t.mean())**2,-m/-M.min()]).T;y=f[:,1]/np.median(f[:,1])*1e6;ok=np.ones(len(t),bool)
    for _ in range(3):
        c_=np.linalg.lstsq(L[ok],y[ok],rcond=None)[0];r=y-L@c_;s=1.48*np.median(abs(r[ok]));ok=abs(r)<4*s
    C=np.linalg.inv(L[ok].T@L[ok]);return -c_[3],np.std(r[ok])*C[3,3]**.5*np.sqrt(ok.sum()/(ok.sum()-4)),r+L[:,3]*c_[3],m,s
D,e,r,m,s=test(ph());print('passes',len(t),'G noise %.0f ppm'%s,'| dip in G %.0f +- %.0f ppm at full depth (TESS %.0f)'%(D,e,-M.min()))
for j in np.where(m<-2500)[0]:print('  BTJD %.2f shape %.0f ppm, Gaia G %.0f ppm'%(t[j],m[j],r[j]))
D2,e2,*_=test(ph(use=0));print('clock without the delay: %.0f +- %.0f'%(D2,e2))
rng=np.random.default_rng(1);z=np.array([test(ph(o))[0:2] for o in rng.uniform(.08,.42,1000)]+[test(ph(o))[0:2] for o in rng.uniform(.58,.92,1000)]);v=z[:,0]/z[:,1];print('wrong clocks as strong: %d of 2000 (this one %.1f sigma)'%((v>=D/e).sum(),D/e))
