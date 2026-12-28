"""159946613624145408: orbit from the speeds, then the size of the light's wobble at that period and phase."""
from jf import *
from orbit import base,lsq
d=load('imp');t,v,s=d['tv'],d['v'],d['sv'];P0=12.369/365.25
def f(q,g):
    a=2*np.pi*t[g]/q[0];A=np.array([np.ones(g.sum()),np.sin(a),np.cos(a)]).T/s[g][:,None];p=np.linalg.lstsq(A,v[g]/s[g],rcond=None)[0];return v[g]/s[g]-A@p,p
g=np.ones(len(t),bool)
for it in range(4):
    b=min((least_squares(lambda q:f(q,g)[0],[P0*(1+x)],x_scale=1e-5,loss='soft_l1') for x in np.linspace(-1e-3,1e-3,41)),key=lambda r:r.cost);p=f(b.x,g)[1];a=2*np.pi*t/b.x[0];r=(v-p[0]-p[1]*np.sin(a)-p[2]*np.cos(a))
    print('used',g.sum(),'P %.4f d K %.2f mean %.1f scatter/error %.2f'%(b.x[0]*365.25,np.hypot(p[1],p[2]),p[0],1.48*np.median(abs(r/s))),'largest leftovers',np.round(r[np.argsort(-abs(r/s))[:4]],1));g=abs(r)<5*np.hypot(s,1.5)
P=b.x[0];K=np.hypot(p[1],p[2]);jv=0
while np.sum((r[g]**2)/(s[g]**2+jv**2))>g.sum()-4:jv+=.05
eK=np.sqrt(2/np.sum(1/(s[g]**2+jv**2)));print('extra speed noise %.2f, K %.2f +- %.2f, f(M) %.3f +- %.3f'%(jv,K,eK,K**3*P*365.25*1.0361e-7,3*eK*K*K*P*365.25*1.0361e-7))
ph=np.arctan2(p[1],p[2]) # v=K cos(a-ph): a-ph=0 fastest away. z=K P/2pi sin(a-ph)
asini=K*P/2/np.pi/4.74047 # au
G4r=next(r for r in csv.DictReader(open('g4.csv')) if r['source_id'].startswith('1599'));zp=-float(G4r['tentative_parallax_bias']);w=float(G4r['parallax'])
print('a1 sin i %.4f au; at raw parallax %.3f -> %.4f mas, corrected %.3f -> %.4f mas'%(asini,w,asini*w,w+zp,asini*(w+zp)))
np.savez('imp.npz',P=P,ph=ph,asini=asini,K=K,eK=eK,zp=zp,w=w)
# sky motion: with th=a-ph, along the line of nodes: sin(th+pi/2)=cos -> position on the node line x=-asini*cos(th)/sin i ... (velocity away K cos th => z=sin th); node-line coordinate = -cos th, other = cos i * sin th
B0=base(d);W=1/d['s'];p0,c0=lsq(B0,d['y'],W);n=len(W)
th=2*np.pi*d['t']/P-ph;S_,C_=np.sin(d['psi']),np.cos(d['psi'])
def sky(inc,O,sg=1):
    c=np.cos(np.radians(inc));si=np.sin(np.radians(inc));x=-np.cos(th)/si;y=c*np.sin(th)/si # node line, and across
    de=x*np.cos(O)-y*np.sin(O);ra=x*np.sin(O)+y*np.cos(O);return ra*S_+de*C_
def scan(y,W,sc=None):
    Q,_=np.linalg.qr(B0*W[:,None]);r=y*W;r=r-Q@(Q.T@r);out=[]
    for inc in(50,55,60,65,70,75,80,85,90,95,100,105,110,115,120,125,130):
        for O in np.arange(0,2*np.pi,np.pi/36):
            z=sky(inc,O)*W;z=z-Q@(Q.T@z);a=(z@r)/(z@z);out.append((r@r-a*(z@r),max(a,0) if a>0 else 0,inc,O,z@z,z@r,r@r))
    return np.array(out)
if __name__=='__main__':
    infl=1.
    R=scan(d['y'],W);j=np.argmin(np.where(R[:,1]>0,R[:,0],9e9));ex=0
    while True:
        W=1/np.hypot(d['s'],ex);R=scan(d['y'],W);j=np.argmin(np.where(R[:,1]>0,R[:,0],9e9))
        if R[j,0]<=n-8:break
        ex+=.002
    print('passes',n,'extra noise %.3f'%ex,'no wobble chi2 %.1f'%R[0,6],'best %.1f with a1 sin i = %.4f mas (tilt %.0f)'%(R[j,0],R[j,1],R[j,2]))
    for nm,ww in(('raw',w),('corrected',w+zp)):
        o=[]
        for beta in(0,.3,.4,.5,.6,.7,.8,.9,1.):
            A=beta*asini*ww;c=(R[:,6]-2*A*R[:,5]+A*A*R[:,4]).min();o.append('%.1f:%+.1f'%(beta,c-R[j,0]))
        print(nm,'chi2 against light/giant motion',' '.join(o))
