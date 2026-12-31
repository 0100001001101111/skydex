"""How firm is the 32.39-day solution? Best fit for each fixed ratio of the radii, plus size, light and speeds that follow."""
import numpy as np,csv
from multiprocessing import Pool
from scipy.optimize import least_squares
import model as m
from speeds import shape,fit,t as tv,y as yv,e as ev
Pd=m.P
def one(a):
    k,seed=a; g=np.random.default_rng(seed); best=None
    for es0 in (.5,.3,0,-.3):
        p0=np.array([0,.07 if es0>0 else .06,.04,-.017,es0,g.uniform(.1,1.2),.4]); f=lambda q:m.res([q[0],q[1],k,*q[2:]])
        lo=[-.02,.02,0,-.1,-.8,.001,0]; hi=[.02,.35,.3,.1,.8,30,.7]
        try: o=least_squares(f,p0,bounds=(lo,hi),x_scale=[.005,.02,.02,.01,.1,.1,.1],loss='soft_l1',max_nfev=60)
        except Exception: continue
        if best is None or 2*o.cost<best[0]: best=(2*o.cost,o.x)
    return k,best[0],best[1]
if __name__=='__main__':
    K=np.array([.4,.55,.65,.7,.75,.8,.9,1,1.1,1.2,1.35,1.5,2,2.5,3.5,5])
    with Pool(9) as p: R=p.map(one,[(k,s) for k in K for s in range(3)],chunksize=1)
    out=open('range.csv','w'); out.write('ratio,chi2,sum_radii,ecc,surface,light_ratio,foreign\n')
    for k in K:
        c,x=min(((r[1],r[2]) for r in R if r[0]==k),key=lambda q:q[0]); e=np.hypot(x[3],x[4]); w=np.arctan2(x[4],x[3]); S=shape(tv,Pd,e,w); q=fit(S,yv,5.2)
        a=4.2083*(Pd**2*4.2)**(1/3); s=x[1]*a; r1=s/(1+k); print('R2/R1 %.2f chi2 %.0f sum/a %.4f tilt %.2f e %.3f surface %.2f light ratio %.2f foreign %.2f | for 4.2 Suns in all: R %.1f %.1f | one-star speed swing K %.1f +- %.1f km/s'%(k,c,x[1],np.degrees(np.arccos(x[2])),e,x[5],x[5]*k*k,x[6],r1,s-r1,q[0],q[1])); out.write('%.2f,%.1f,%.4f,%.3f,%.3f,%.3f,%.3f\n'%(k,c,x[1],e,x[5],x[5]*k*k,x[6]))
    n=len(m.t); print('points',n,'; no second eclipse in the model (surface 0):'); 
