"""Many starts; classes: forward (mutual tilt<90), backward (>90), flat, and light time only. With and without the constant-tilt condition"""
from nb import *
import sys
def mut(p): i=np.radians(p[5]); return np.degrees(np.arccos(np.sin(i)*np.cos(np.radians(p[6]))))   # inner orbit: i=90, node 0
ST=.047/1411
def res(p,tilt=True,D=(oc,er)):
    try: o,b=sky(p,ep)
    except Exception: return np.full(len(ep)+1,1e3)
    r=lin(o,*D); a=(G*(mA+mB)*(P/2/np.pi)**2)**(1/3); g=np.degrees(np.polyfit(ep*P,b/a,1)[0]); r=np.append(r,g/ST if tilt else 0.); return np.where(np.isfinite(r),r,1e3)
lo=np.array([.003,250,-.85,-.85,-20,0,-360.]);hi=np.array([3,290,.85,.85,20,180,360.])
def go(a):
    p0,tilt=a
    try: r=least_squares(res,p0,args=(tilt,),bounds=(lo,hi),x_scale=[.03,2,.1,.1,.3,8,8],max_nfev=45,diff_step=1e-5); return (2*r.cost,list(r.x),mut(r.x),tilt)
    except Exception as e: return (1e9,list(p0),0,tilt)
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); J=[]
    for k in range(int(sys.argv[2])):
        i3=np.degrees(np.arccos(rng.uniform(-.8,.8))); Om=rng.uniform(-180,180); J.append(([rng.uniform(.05,.25),rng.uniform(266,274),*rng.uniform(-.4,.4,2),rng.uniform(-3.1,3.1),i3,Om],k%4!=0))
    with Pool(9) as pl: R=sorted(pl.imap_unordered(go,J),key=lambda r:r[0])
    json.dump(R,open(f'fit_{sys.argv[1]}.json','w'))
    for t in(True,False):
        for n,c in(('forward',lambda m:m<90),('backward',lambda m:m>=90)):
            q=[r for r in R if r[3]==t and c(r[2])][:5]; print('tilt condition' if t else 'times only',n); [print('  chi2 %.1f mutual %.0f'%(r[0],r[2]),np.round(r[1],3)) for r in q]
