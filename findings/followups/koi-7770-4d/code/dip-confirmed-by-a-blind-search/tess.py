"""Does TESS see the same dips ten years later? python3 tess.py 3226|7770. Same method as gp.py, on 30-minute means of the TESS light."""
import sys,glob,re,numpy as np
from multiprocessing import Pool
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
from astropy.io import fits
KOI=sys.argv[1]; sys.argv=['gp.py',{'3226':'005544450','7770':'006198256'}[KOI],'PDC']
from gp import kern,shape
C={'3226':[('.01',4.2939203,2455662.1202069,1.1e-5),('.02',6.93650854,2454833+133.98309,0)],'7770':[('.01',3.5483014,2455692.2328903,1.67e-5)]}[KOI]
def load(f):
    h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); c=[x.upper() for x in d.columns.names]
    y=np.array(d['PDCSAP_FLUX'] if 'PDCSAP_FLUX' in c else d['SAP_FLUX'],float); Q=np.array(d['QUALITY'])
    ok=np.isfinite(t)&np.isfinite(y)&(Q==0); return t[ok],y[ok]/np.median(y[ok]),np.median(np.diff(t[ok]))*1440
def run(f):
    s=int(re.search(r's(\d{4})',f)[1]); t,y,dt=load(f); y=(y-1)*1e6; b=np.floor(t*48).astype(int); u=np.unique(b); T,Y=[],[]
    for k in u:
        i=b==k
        if i.sum()*dt>=14: z=y[i]; m=np.median(z); g=np.abs(z-m)<=4*1.4826*np.median(np.abs(z-m))+1e-9; T.append(t[i][g].mean()); Y.append(z[g].mean())
    T,Y=np.array(T),np.array(Y); cut=np.r_[0,np.flatnonzero(np.diff(T)>.8)+1,len(T)]; good=np.zeros(len(T),bool)
    for a,z in zip(cut[:-1],cut[1:]):
        if z-a>60: good[a:z]=(T[a:z]>T[a]+.4)     # the first hours after a gap drift
    # one straight line per piece, and points far from their surroundings out
    cid=np.searchsorted(cut,np.arange(len(T)),side='right')
    for c in np.unique(cid[good]): i=good&(cid==c); Y[i]-=np.polyval(np.polyfit(T[i],Y[i],1),T[i])
    T,Y,cid=T[good],Y[good],cid[good]
    for _ in range(4): m=np.median([np.roll(Y,r) for r in(-3,-2,-1,1,2,3)],0); r=Y-m; k=np.abs(r)<4.5*1.4826*np.median(np.abs(r)); T,Y,cid=T[k],Y[k],cid[k]
    sd=Y.std(); wn=1.4826*np.median(np.abs(np.diff(Y)))/2**.5; dT=np.abs(T[:,None]-T[None]); same=cid[:,None]==cid[None]
    def K_(p): K=kern(dT,p)+same*4*sd*sd; K[np.diag_indices_from(K)]+=np.exp(2*p[4]); return K
    def nll(p):
        if not(np.log(.02)<p[3]<p[1]<np.log(30)) or p.min()<-2: return 1e12
        try: c,_=cho_factor(K_(p),lower=True,check_finite=False)
        except Exception: return 1e12
        return np.log(np.diag(c)).sum()+.5*Y@cho_solve((c,_),Y,check_finite=False)
    p0=np.array([np.log(sd),np.log(1.),np.log(max(wn,10)),np.log(.15),np.log(wn*.8)]); p=minimize(nll,p0,method='Nelder-Mead',options=dict(maxfev=200,xatol=.02,fatol=.05,initial_simplex=np.vstack([p0,p0+np.diag([.4,.4,.4,-.5,-.3])]))).x
    Ci=np.linalg.inv(K_(p)); z=Ci@Y; tc=np.arange(T[0],T[-1],.25/24); N=np.zeros(len(tc)); D=N.copy(); n=N.copy()
    for i,c in enumerate(tc):
        j0,j1=np.searchsorted(T,[c-.12,c+.12])
        if j1-j0<3: continue
        x=(T[j0:j1]-c)*24; S=-shape(x,3.5 if KOI=='3226' else 3.2); n[i]=(np.abs(x)<1.6).sum(); N[i]=S@z[j0:j1]; D[i]=S@Ci[j0:j1,j0:j1]@S
    return s,tc,N,D,n,wn
def pick(kind): return sorted(sum([glob.glob('tc/%s_%s_s*.fits'%(KOI,k)) for k in kind],[]))
def main(files,label):
    R=sorted(Pool(9).map(run,files),key=lambda r:r[0]); print('\n### %s: %s'%(label,', '.join('S%d'%r[0] for r in R)))
    def fold(P,T0,drop=()):
        a=[];b=[];s=[]
        for r in R:
            m=np.arange(np.ceil((r[1][0]-T0)/P),np.floor((r[1][-1]-T0)/P)+1); i=np.clip(np.round((T0+m*P-r[1][0])*96).astype(int),0,len(r[1])-1); g=r[4][i]>=5
            for p,t0 in drop: g&=np.abs((r[1][i]-t0+p/2)%p-p/2)>.25
            a+=list(r[2][i[g]]);b+=list(r[3][i[g]]);s+=[r[0]]*g.sum()
        return np.array(a),np.array(b),np.array(s)
    rng=np.random.default_rng(5); T=[(n,P,T0-2457000) for n,P,T0,e in C]
    for n,P,T0 in T:
        dr=[(p,t) for m,p,t in T if m!=n]; a,b,s=fold(P,T0,dr); d,e=a.sum()/b.sum(),b.sum()**-.5; S=[];A=[]
        while len(S)<500:
            p=P*rng.uniform(.9,1.1); x=fold(p,T0+rng.uniform(0,p),[(p,t) for m,p,t in T])
            if len(x[0])>.6*len(a): S.append(x[0].sum()/x[1].sum()**.5); A.append(x[0].sum()/x[1].sum())
        S=np.array(S); print('%s: %d dips, %.0f +- %.0f ppm, %.1f sigma | 500 other clocks: scatter %.2f, mean %.2f, as strong %d'%(n,len(a),d,e,d/e,S.std(),S.mean(),(S>=d/e).sum()))
        print('   by sector: '+', '.join('S%d %.0f+-%.0f (%d)'%(k,a[s==k].sum()/b[s==k].sum(),b[s==k].sum()**-.5,(s==k).sum()) for k in np.unique(s)))
        print('   shifted clock, hours: '+', '.join('%+.1f: %.1f'%(x,(lambda z:z[0].sum()/z[1].sum()**.5)(fold(P,T0+x/24,dr))) for x in(-12,-6,-3,-2,-1,-.5,0,.5,1,2,3,6,12)))
if __name__=='__main__':
    if KOI=='3226':
        sp=pick(['spoc']); have={f[-9:-5] for f in sp}; ffi=[f for f in pick(['ffi']) if f[-9:-5] not in have]; have|={f[-9:-5] for f in ffi}
        main(sp+ffi+[f for f in pick(['qlp']) if f[-9:-5] not in have],'official light first')
    main(pick(['qlp']),'QLP light (raw column)')
