"""Is an ordinary star of the needed mass bright enough to shrink the wobble by the measured amount? For each tilt: companion mass, its light share, the wobble it predicts, and how well that fits (chi2 against the best wobble)."""
from wobf import *
from con_ms import MSM,MSR,MST
Gm=float(G4r['phot_g_mean_mag']);AG=float(G4r['ag']);W=1/np.hypot(d['s'],.010);R=scan(d['y'],W);ok=R[:,1]>0;best=R[ok,0].min();A0=asini*(w+zp);fm=K**3*P*365.25*1.0361e-7
def share(M2,ag):
    r,t=np.interp(M2,MSM,MSR),np.interp(M2,MSM,MST);L=r*r*(t/5772)**4;mg=4.66-2.5*np.log10(L)-np.interp(t,[3750,4450,5270,5770,7000,8500,10700],[-1.0,-.42,-.12,0.05,.10,-.05,-.4]) # Gaia G bolometric correction, dwarfs, approximate
    return 10**(-.4*(mg+5*np.log10(100/(w+zp))+ag-Gm))
lim=[]
import sys
if len(sys.argv)>1:AG+=float(sys.argv[1])
print('dimming by dust in G %.2f mag'%AG)
for M1 in(.45,.6,.75,.9):
    for inc in(55,60,65,70,75,90):
        s=np.sin(np.radians(inc));M2=1.
        for _ in range(200):M2=(fm*(M1+M2)**2)**(1/3)/s
        a=(M1+M2)**(1/3)*(P)**(2/3)*215.03;l=share(M2,AG);ratio=abs(1-l*(M1+M2)/M2)   # the sign cannot be seen in positions
        q=[]
        for sg in(inc,180-inc):
            for O in np.arange(0,2*np.pi,np.pi/36):
                B=B0*W[:,None];z=sky(sg,O)*W;Q,_=np.linalg.qr(B);r=d['y']*W;r=r-Q@(Q.T@r);z=z-Q@(Q.T@z);q.append([np.sum((r-b*A0*z)**2)-best for b in(ratio,1.)])
        q=np.min(q,0);print('giant %.2f tilt %d: companion %.2f suns (a = %.1f solar radii), light share as an ordinary star %.2f, wobble/dark wobble %.2f, chi2 +%.1f; dark companion +%.1f; eclipse if tilt above %.0f'%(M1,inc,M2,a,l,ratio,q[0],q[1],np.degrees(np.arccos((8+np.interp(M2,MSM,MSR))/a))))
