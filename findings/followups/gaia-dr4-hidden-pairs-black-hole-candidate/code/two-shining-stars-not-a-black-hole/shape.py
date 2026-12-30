# shapes of the two TESS eclipses, stacked: exact times, lengths; then the geometry of two discs with light of a third star
import json,csv,numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import least_squares
from tess import *
def stack(R,c0,P,ref=None):
    X,Y,W,N,S=[],[],[],[],[]
    for s,(T,y,bg) in R.items():
        for n in range(int((T[0]-T0)//P)-1,int((T[-1]-T0)//P)+2):
            c=T0+(n+c0)*P; x=T-c; k=abs(x)<1.
            if (abs(x)<.12).sum()<3 or (x[k]<-.4).sum()<8 or (x[k]>.4).sum()<8: continue
            o=k&(abs(x)>.36); p=np.polyfit(x[o],y[o],2); r=y[k]/np.polyval(p,x[k]); e=np.std(y[o]/np.polyval(p,x[o])); X.append(x[k]); Y.append(1-r); W.append(np.full(k.sum(),e)); N.append(np.full(k.sum(),n)); S.append(np.full(k.sum(),s))
    return [np.concatenate(a) for a in(X,Y,W,N,S)]
def overlap(d,r1,r2):  # share of disc 1 (radius r1) covered by disc 2
    d=np.asarray(d,float); a=np.zeros_like(d); full=d<=abs(r1-r2); a[full]=min(1,(r2/r1)**2); k=(~full)&(d<r1+r2); x=d[k]; c1=np.clip((x*x+r1*r1-r2*r2)/(2*x*r1),-1,1); c2=np.clip((x*x+r2*r2-r1*r1)/(2*x*r2),-1,1); a[k]=(r1*r1*np.arccos(c1)+r2*r2*np.arccos(c2)-.5*np.sqrt(np.clip((-x+r1+r2)*(x+r1-r2)*(x-r1+r2)*(x+r1+r2),0,None)))/(np.pi*r1*r1); return a
def dist(dt,which,e,w,inc,P):  # separation on the sky in units of the orbit, dt days from the eclipse
    nu0=np.pi/2-w if which==1 else 1.5*np.pi-w; E0=2*np.arctan2(np.sqrt(1-e)*np.sin(nu0/2),np.sqrt(1+e)*np.cos(nu0/2)); M=E0-e*np.sin(E0)+2*np.pi*dt/P; E=M.copy()
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); r=1-e*np.cos(E); return r*np.sqrt(1-np.sin(w+nu)**2*np.sin(inc)**2),(E0-e*np.sin(E0))
if __name__=='__main__':
    S=[15,16,55,56,75,76,82,83]
    with ProcessPoolExecutor(8) as ex: R=dict(zip(S,ex.map(lc,[f'tess/{s}.fits' for s in S])))
    A=stack(R,0,P); B=stack(R,.52,P); print('eclipses',len(set(A[3])),len(set(B[3])))
    # scale per sector from the main eclipse
    sc={}; 
    for s in S:
        k=(A[4]==s)&(abs(A[0])<.35); m=shape(A[0][k]); sc[s]=(m*A[1][k]).sum()/(m*m).sum()
    ref=np.median([v for v in sc.values()]); print('depth by sector',{s:round(100*v,2) for s,v in sc.items()})
    def binned(Q):
        y=Q[1]/np.array([sc[s]/ref for s in Q[4]]); b=np.arange(-.5,.501,1/36); return [(round((a+c)/2,4),float(np.mean(y[k])),float(np.std(y[k])/np.sqrt(k.sum()-1))) for a,c in zip(b[:-1],b[1:]) for k in[(Q[0]>=a)&(Q[0]<c)] if k.sum()>4]
    a,b=binned(A),binned(B)
    for n,q in(('main',a),('second',b)): print(n,' '.join('%+.1fh:%.2f'%(24*x,100*y) for x,y,_ in q)); w=csv.writer(open(f'p_{n}.csv','w')); w.writerow(['hours','light','error']); w.writerows([[round(24*x,2),round(100-100*y,4),round(100*z,4)] for x,y,z in q])
    # trapezoid widths and centres, bootstrap by eclipse
    def tri(p,x): t,d,w,c=p; return d/(1+np.exp(2*c*(abs(x-t)-w)))  # w: half width at half depth
    rng=np.random.default_rng(1); out={}
    for n,Q in(('main',A),('second',B)):
        y=Q[1]/np.array([sc[s]/ref for s in Q[4]]); f=lambda k:least_squares(lambda p:tri(p,Q[0][k])-y[k],[0,y[abs(Q[0])<.05].mean(),.13,15],x_scale=[.01,.01,.05,5]).x; U=np.unique(Q[3]); al=np.arange(len(y)); p0=f(al); bs=[f(np.concatenate([np.where(Q[3]==u)[0] for u in rng.choice(U,len(U))])) for _ in range(60)]; e=np.std(bs,0); print(n,'centre %+.4f +- %.4f d, depth %.3f +- %.3f%%, full width at half depth %.2f +- %.2f h'%(p0[0],e[0],100*p0[1],100*e[1],48*p0[2],48*e[2])); out[n]=[*p0,*e]
    ph=.52+(out['second'][0]-out['main'][0])/P; print('phase of the second eclipse %.4f, e cos w = %.4f'%(ph,np.pi/2*(ph-.5)))
    json.dump(dict(a=a,b=b,phase=ph,out=out,eph=float(np.hypot(out['second'][4],out['main'][4])/P)),open('shape.json','w'))
