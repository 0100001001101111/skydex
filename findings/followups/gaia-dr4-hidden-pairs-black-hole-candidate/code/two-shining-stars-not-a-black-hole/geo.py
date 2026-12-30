# two discs, eccentric orbit, third light: what sizes, tilt and stretch give both TESS eclipses (shape, length, phase)?
import json,numpy as np
from concurrent.futures import ProcessPoolExecutor
from shape import overlap,dist,P
J=json.load(open('shape.json')); a,b=[np.array(J[k]) for k in 'ab']; c0,c2=J['out']['main'][0],J['out']['second'][0]; C=np.pi/2*(J['phase']-.5)
def model(p):  # r1 (star hidden in the main eclipse), r2, impact, e sin w, light of star 1 and star 2 (share of all TESS light)
    r1,r2,cosi,es,l1,l2=p; e=np.hypot(C,es); w=np.arctan2(es,C)%(2*np.pi); i=np.arccos(np.clip(cosi,0,1)); x1=a[:,0]-c0; x2=b[:,0]-c2; f=[]
    for x,wh,ra,rb,l in((x1,1,r1,r2,l1),(x2,2,r2,r1,l2)):
        y=0
        for o in(-.0104,0,.0104): y=y+overlap(dist(x+o,wh,e,w,i,P)[0],ra,rb)/3
        f.append(l*y)
    return f
def res(p): f,g=model(p); return np.r_[(f-a[:,1])/np.hypot(a[:,2],2e-4),(g-b[:,1])/np.hypot(b[:,2],2e-4),]
def go(s):
    from scipy.optimize import least_squares
    r=np.random.default_rng(s); lo=[.01,.01,0,-.5,.03,.002]; hi=[.3,.3,.35,.5,1,1]; p0=[r.uniform(.03,.15),r.uniform(.03,.15),r.uniform(0,.2),r.uniform(-.3,.3),r.uniform(.05,.4),r.uniform(.01,.4)]
    try: q=least_squares(res,p0,bounds=(lo,hi),x_scale=[.02,.02,.02,.05,.05,.05]); return 2*q.cost,list(q.x)
    except Exception: return 1e9,p0
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: R=sorted(ex.map(go,range(90)))
    print('points',len(a)+len(b)); json.dump(R[:60],open('geo.json','w'))
    for c,p in R[:25]: print('chi2 %.0f  r1 %.3f r2 %.3f cos i %.3f e sin w %+.3f  light1 %.3f light2 %.3f  J2/J1 %.2f'%(c,*p,p[5]/p[4]*(p[0]/p[1])**2))
