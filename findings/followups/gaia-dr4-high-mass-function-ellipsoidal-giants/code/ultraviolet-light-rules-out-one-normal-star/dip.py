"""Model-free look at phase 0 (giant in front): smooth tidal wave with 3 harmonics, with and without a narrow dip at phase 0 and 0.5. Each survey on its own. Dip significance from shifted phases."""
import sys;n=sys.argv[1];sys.argv=['con.py',n,'compact','--more']+sys.argv[2:]
import con as C,numpy as np
L=C.L;g=[0,1,2];nm=['Gaia BP','Gaia G','Gaia RP']+['ZTF g','ZTF r'][:sum(b<2 for b in C.BM[3:])]+['TESS']*sum(b==2 for b in C.BM[3:])
def sm(P,s0):
    o=0
    for (x,y),s in zip(L.GA,C.SC):
        ph=((x-L.REF)/P+L.PHR-s0)%1;A=np.c_[[np.ones(len(ph))]+[np.cos(2*np.pi*j*ph) for j in(1,2,3,4)]].T;r=(y-A@np.linalg.lstsq(A,y,rcond=None)[0])/s;o+=np.sum(9*np.log1p(r*r/9))
    return o
b=min((sm(L.P0*(1+d),q),d,q) for d in np.linspace(-1e-3,1e-3,41) for q in np.linspace(-.02,.02,17));P=L.P0*(1+b[1]);L.PHR-=b[2]   # period and phase from all surveys, wave symmetric about phase 0
def run(x,y,P,c0,w):
    ph=((x-L.REF)/P+L.PHR)%1
    if (abs((ph-c0+.5)%1-.5)<.05).sum()<3:return np.nan,np.nan,0
    H=np.c_[[np.ones(len(ph))]+[f(2*np.pi*j*ph) for j in(1,2) for f in(np.cos,np.sin)]+[np.cos(6*np.pi*ph)]].T;d=abs((ph-c0+.5)%1-.5);D=np.clip(1-d/w,0,1);A=np.c_[H,D];u=np.ones(len(y))
    for _ in range(15):
        c=np.linalg.lstsq(A*u[:,None],y*u,rcond=None)[0];r=y-A@c;s=1.48*np.median(abs(r));u=1/np.sqrt(1+(r/s/3)**2)
    cov=np.linalg.pinv((A*u[:,None]).T@(A*u[:,None]))*s*s;return c[-1],np.sqrt(cov[-1,-1]),(D>0).sum()
print(L.i,'P %.4f, shift %+.4f'%(P,b[2]))
for (x,y),k in zip(L.GA,nm):
    print('  %-8s'%k,'  '.join('phase %.1f: dip %+.0f +- %.0f mmag (%d)'%(c0,*[1e3*v for v in run(x,y,P,c0,.07)[:2]],run(x,y,P,c0,.07)[2]) for c0 in(0,.5)),' other phases: ',' '.join('%+.1f'%(lambda z:z[0]/z[1])(run(x,y,P,c0,.07)) for c0 in(.12,.25,.37,.63,.75,.88)))
