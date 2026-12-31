"""Total light, size of Gaia's wobble and eclipse depth together, for four kinds of third body. Table of normal dwarfs: Mamajek (eem.txt)."""
import numpy as np
from scipy.optimize import least_squares
rows=[]
for l in open('eem.txt'):
    p=l.split()
    if len(p)>30 and p[0][0] in 'AFGKM' and p[0].endswith('V') and not l.startswith('#'):
        try: rows.append([float(p[i]) if '...' not in p[i] else np.nan for i in (30,1,13,11,12,21,22,19,20,23,24)])
        except ValueError: pass
R=np.array(rows); R=R[np.isfinite(R[:,[0,2,3,4,5,6,9,10]]).all(1)]; R=R[np.argsort(R[:,0])]; R=R[np.r_[True,np.diff(R[:,0])>0]]
m,Te,MG,br,grp,MJ,MK,JH,HK,KW1,W12=R.T; MRP=MG-grp; MBP=MRP+br; MH=MK+HK; W1=MK-KW1; W2=W1-W12; MT=MG-(-.00522555*br**3+.0891337*br**2-.633923*br+.0324473)*-1; MT=MG+(-.00522555*br**3+.0891337*br**2-.633923*br+.0324473)
Q=np.array([MG,MBP,MRP,MJ,MH,MK,W1,W2,MT]); L=lambda x:10**(-.4*np.array([np.interp(x,m,q) for q in Q]))
obs=np.array([15.790,16.417,14.999,13.946,13.353,13.239,13.160,13.165]); PX,DP=1.279,.019; kA=np.array([.80,1.02,.61,.29,.18,.12,.065,.05])
AP,EP=.356,.030; q3,eq=.847,.038
def parts(x,kind):
    M3=2*x[0]*x[3]; pair=2*L(x[0])
    third={'K':lambda:L(M3),'dark':lambda:0*pair,'pair':lambda:2*L(M3/2),'uneven':lambda:L(.75*M3)+L(.25*M3)}[kind](); return M3,pair,third
def res(x,kind,grow,full=False):
    M3,pair,third=parts(x,kind); S=10**(-.4*x[4]); F=(pair+third)*S; dm=5*np.log10(100/x[2]); mod=-2.5*np.log10(F[:8])+dm+x[1]*kA; f3=third[0]/(pair+third)[0]
    M=2*x[0]+M3; arel=M**(1/3)*(144.98/365.25)**(2/3)*x[2]; aph=abs(f3-M3/M)*arel; r=np.r_[(obs-mod)/.05,(x[2]-PX)/DP,(x[3]-q3)/eq,x[4]/.15,(aph-AP)/EP]
    if full: return M3,f3,(third/(pair+third))[8],aph,arel,r
    return r
if __name__=='__main__':
    print('third body share of light allowed by wobble: %s'%' or '.join('%.2f+-%.2f'%(s*AP/PX/(1.77**(1/3)*(144.98/365.25)**(2/3))+.458,EP/PX/(1.77**(1/3)*(144.98/365.25)**(2/3))) for s in (-1,1)))
    for kind in ('dark','K','pair','uneven'):
        best=None
        for m0 in (.35,.45,.55,.65,.75,.85):
            for a0 in (.1,.8):
                o=least_squares(res,[m0,a0,PX,q3,0],args=(kind,0),bounds=([.15,0,1.1,.7,-.6],[1.3,2.5,1.5,1.0,.6])); best=o if best is None or o.cost<best.cost else best
        x=best.x; M3,f3,fT,aph,arel,r=res(x,kind,0,True); print('%-7s chi2 %.1f (light %.1f, wobble %.1f) | pair stars %.2f each, third %.2f, A_V %.2f, size offset %+.2f | light of third: G %.2f TESS %.2f | wobble %.3f mas | misfit by band %s'%(kind,2*best.cost,(r[:8]**2).sum(),r[-1]**2,x[0],M3,x[1],x[4],f3,fT,aph,r[:8].round(1)))
