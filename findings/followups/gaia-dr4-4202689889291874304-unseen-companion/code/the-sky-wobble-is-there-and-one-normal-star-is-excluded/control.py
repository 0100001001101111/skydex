"""1) gain of an orbit in the positions alone, at the period of the speeds and at wrong periods/phases; 2) planted wobbles with F = 0, 0.3, 0.8, 1.0 in shuffled residuals"""
from joint import *
from rv import best
def linfit(p,m,y=ya,orb=True,n=.12):
    P,K,g,h,k,ph=p; e=np.hypot(h,k); E=kep(ta,P,e,ph*P); X=np.cos(E)-e; Y=np.sqrt(1-e*e)*np.sin(E); M=np.c_[XL,pf,H0]; M=np.c_[M,X*C,X*S,Y*C,Y*S] if orb else M; M=M[m]; M=M[:,np.abs(M).sum(0)>1e-9]; w=1/np.hypot(ea[m],n); A=M*w[:,None]; q=np.linalg.lstsq(A,y[m]*w,rcond=None)[0]; r=y[m]-M@q; return ((r*w)**2).sum(),r,q
def plant(a):
    F,seed=a; g=np.random.default_rng(seed); s=np.load('j_all.npy'); c=np.median(s,0); i=np.argmin((((s-c)/s.std(0))[:,[0,1,3,4,5,9,10]]**2).sum(1)); p=s[i].copy(); d=setup(); b=ya-p[10]*pf-model(p); s2=ea**2+np.exp(2*p[11]); W=d.X/s2[:,None]; q=np.linalg.solve(W.T@d.X+np.diag(d.pr**2),W.T@b); res=b-d.X@q; p[9]=F
    # shuffle whole visits (passes within 3 days stay together) by random sign and exchange
    gr=np.cumsum(np.r_[0,np.diff(ta)>3]); sg=g.choice([-1,1],gr.max()+1)[gr]; y=d.X@q+p[10]*pf+model(p)+res*sg; vv=rv(p[:6])+g.normal(size=len(v))*np.hypot(ev,1); z,_=sample(setup(y=y,vv=vv),n=1300,seed=seed+9); return F,np.percentile(z[:,9],[2.5,16,50,84,97.5]),np.median(z[:,10]),p[10]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as PE
    b=best(np.ones(len(v),bool))
    for nm,m in (('all',np.ones(len(ta),bool)),('clean',~bl)):
        c0=linfit(b,m,orb=False)[0]; print(nm,'passes',m.sum(),'chi2 no orbit %.0f, with orbit of the speeds %.0f'%(c0,linfit(b,m)[0]),'neighbour pull at 30,60,90,120,160,220,320,480 mas:',linfit(b,m)[2][5:13].round(2)if nm=='all' else '')
        for P in (300,450,600,800,1000,1200,1391,1600,1900,2400): q=b.copy(); q[5]=q[5]*q[0]/P; q[0]=P; print('   P %d gain %.0f'%(P,c0-linfit(q,m)[0]),end='')
        print()
    print('expected pull for 3.7%% light, Gaussian image width 45-60 mas: %s'%[(.0374*NODE[1:-1]*np.exp(-NODE[1:-1]**2/4/s**2)).round(2) for s in (45,60)])
    with PE(8) as ex:
        for x in ex.map(plant,[(F,s) for F in (0.,.3,.8,1.) for s in (1,2,3,4)]): print('planted F %.1f: found %.2f (68%% %.2f-%.2f, 95%% %.2f-%.2f), parallax %.3f (planted %.3f)'%(x[0],x[1][2],x[1][1],x[1][3],x[1][0],x[1][4],x[2],x[3]),flush=True)
