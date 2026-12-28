"""HD 18220: one orbit for the Gaia scan positions and speeds; light share = 1 - (light-centre orbit / giant's orbit)."""
import csv,sys,numpy as np
csv.field_size_limit(10**9)
from orbit import reduce_epochs,kepler
from scipy.optimize import least_squares
ID='5065286383666887680';AU=4.740470464
d=reduce_epochs(list(csv.DictReader(open('EA.csv'))))
V=[r for r in csv.DictReader(open(f'rv_{ID}.csv')) if r['rv_validity_flag']=='True']
tv=np.array([2010+float(r['obs_time_rv'])/365.25 for r in V])-2017.5;v=np.array([float(r['radial_velocity']) for r in V]);ev=np.array([float(r['radial_velocity_error']) for r in V])
S,C=np.sin(d['psi']),np.cos(d['psi']);print('scans',len(d['t']),'speeds',len(v),'span',d['t'][[0,-1]].round(2),np.sort(tv)[[0,-1]].round(2))
def res(p,zp=0.,j=(0,0),full=False):
    P,e,Tp,K,w,g,i,O,q,plx,x0,y0,mx,my=p
    a=K*P*np.sqrt(1-e*e)/(2*np.pi*AU)/np.sin(i)*(plx+zp)*q
    A=a*(np.cos(w)*np.cos(O)-np.sin(w)*np.sin(O)*np.cos(i));B=a*(np.cos(w)*np.sin(O)+np.sin(w)*np.cos(O)*np.cos(i))
    F=a*(-np.sin(w)*np.cos(O)-np.cos(w)*np.sin(O)*np.cos(i));G=a*(-np.sin(w)*np.sin(O)+np.cos(w)*np.cos(O)*np.cos(i))
    E=kepler(2*np.pi*(((d['t']-Tp)/P)%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
    r1=(d['y']-(S*(x0+mx*d['t']+B*X+G*Y)+C*(y0+my*d['t']+A*X+F*Y)+d['f']*plx))/np.hypot(d['s'],j[0])
    E=kepler(2*np.pi*(((tv-Tp)/P)%1),e);nu=np.arctan2(np.sqrt(1-e*e)*np.sin(E),np.cos(E)-e)
    r2=(v-(g+K*(np.cos(nu+w)+e*np.cos(w))))/np.hypot(ev,j[1])
    return (r1,r2) if full else np.r_[r1,r2]
def fit(zp=0.,j=(0,0),q=None,keep=None):
    best=None
    for O in(1.6,1.6+np.pi):
        for i in(1.45,1.69):
            for T in(0,.25):
                x=[209.66/365.25,.243,(2016+0-2017.5)+31.1/365.25+T*0,33.07,np.radians(333.5),-12.7,i,O,1. if q is None else q,2.98,0,0,3.85,-1.8]
                x[2]+=T*0.574*0
                lo=[.55,0,-3,20,3,-30,.8,-2,.5,1,-20,-20,-20,-20];hi=[.6,.6,1,45,8,0,2.3,8,1.5,5,20,20,20,20]
                if q is not None:lo[8],hi[8]=q-1e-6,q+1e-6
                s=least_squares(res,x,args=(zp,j),bounds=(lo,hi),x_scale=[.001,.01,.01,.1,.05,.1,.05,.1,.02,.05,.1,.1,.1,.1],max_nfev=300)
                if best is None or s.cost<best.cost:best=s
    return best
def show(n,s,zp,j):
    e=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac)));p=s.x;r=res(p,zp,j,True)
    print(f"{n}: chi2 {2*s.cost:.1f} (scan {np.sum(r[0]**2):.0f}/{len(r[0])}, speed {np.sum(r[1]**2):.0f}/{len(r[1])}) P {p[0]*365.25:.3f}+-{e[0]*365.25:.3f} e {p[1]:.4f} K {p[3]:.2f}+-{e[3]:.2f} i {np.degrees(p[6]):.1f}+-{np.degrees(e[6]):.1f} parallax {p[9]:.3f}+-{e[9]:.3f} centre/giant {p[8]:.4f}+-{e[8]:.4f}");return p,e
def main():
    s=fit();j=(0.,0.)
    for _ in range(4):
        r=res(s.x,0.,j,True);a,b=r[0]*np.hypot(d['s'],j[0]),r[1]*np.hypot(ev,j[1])
        f=lambda e,x,m:[t for t in np.arange(0,3,.002) if np.sum(x**2/(e**2+t**2))<=m][0]
        j=(f(d['s'],a,len(a)-10),f(ev,b,len(b)-5));s=fit(j=j)
    print('extra noise mas, km/s',j)
    for zp in(0.,.03,.063):
        p,e=show(f'parallax +{zp}',fit(zp,j),zp,j)
        K,P,ec,i,q=p[3],p[0]*365.25,p[1],p[6],p[8];fm=1.0361e-7*K**3*P*(1-ec*ec)**1.5
        for M1 in(1.23,1.8):
            m=2.
            for _ in range(200):m=(fm*(M1+m)**2)**(1/3)/np.sin(i)
            B=m/(M1+m);print(f"   giant {M1}: companion {m:.2f}, light share {100*(1-q)*B:.1f}+-{100*e[8]*B:.1f} %")
        for f_ in(.03,):
            show('   forced 3% light',fit(zp,j,1-f_/.61),zp,j)
    np.save('kap.npy',s.x)
if __name__=='__main__':main()
