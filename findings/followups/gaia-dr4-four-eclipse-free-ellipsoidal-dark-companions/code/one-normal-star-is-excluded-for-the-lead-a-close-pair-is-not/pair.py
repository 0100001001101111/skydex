"""Does the published Gaia spectrum of each giant hold the blue light of a hidden pair of normal stars?
Blue light is predicted from the light redward of 500 nm with giants around the target. Then a real pair is added to those giants and measured in the same way."""
import numpy as np,pandas as pd,sys
W=338+10*np.arange(68)+2.   # bin centres, nm
ID=dict(A=2009208966914852096,B=447047241583012736,C=5964684210833080064,D=5337911631850156032)
AK=dict(A=.348,B=.352,C=.418,D=.274); PLX=dict(A=.2592,B=.1873,C=.6085,D=.1106); AG=dict(A=1.779,B=2.435,C=2.277,D=1.581)
MASS=dict(A=(3.1,3.3,3.7,4.1),B=(2.4,2.7,3.0),C=(2.1,2.3,2.5),D=(3.7,4.5,5.9))
M=np.array([1.0,1.2,1.4,1.6,1.8,2.0,2.3,2.8,3.3,3.7,4.5,6.]); V=np.array([4.8,4.1,3.3,2.8,2.3,1.9,1.3,.5,-.2,-.5,-1.0,-1.7]); TE=np.array([5770,6250,6750,7300,8000,8700,9900,12000,13500,14500,16500,19500.])
def ext(l):    # Cardelli, Clayton and Mathis, A(l)/A(V), Rv 3.1
    x=1000/np.asarray(l,float); y=x-1.82
    a=1+.17699*y-.50447*y**2-.02427*y**3+.72085*y**4+.01979*y**5-.77530*y**6+.32999*y**7; b=1.41338*y+2.28305*y**2+1.07233*y**3-5.38434*y**4-.62251*y**5+5.30260*y**6-2.09002*y**7
    return np.where(x>1.1,a+b/3.1,(.574-.527/3.1)*x**1.61)
kl=ext(W); RED=W>500; WIN={'380-420':(W>380)&(W<420),'420-460':(W>420)&(W<460),'460-500':(W>460)&(W<500),'380-460':(W>380)&(W<460)}
def load(k):
    z=np.load(f'xp_{k}.npz'); p=pd.read_csv(f'pool_{k}.csv').drop_duplicates('source_id').set_index('source_id'); m=np.isin(z['id'],p.index); return p.loc[z['id'][m]].reset_index(),z['f'][m],z['e'][m]
def template(T,p,f):     # median spectrum of real main-sequence stars near temperature T with their dust taken off; V=0 scale (W/m2/nm)
    s=(np.abs(p.t/T-1)<.05)&(p.lg>3.8)&(p.ag<1.3)&(p.ruwe<1.3)&(p.parallax/p.parallax_error>15); g=f[s]*10**(.4*np.outer(p.ag[s]/.85,kl)); g=g/g[:,(W>540)&(W<560)].mean(1)[:,None]; return np.median(g,0)*3.63e-11,int(s.sum())
def pairspec(k,mass,AV,n=2,P=None):
    m=mass/n; t,c=template(np.interp(m,M,TE),*P); v=np.interp(m,M,V)-2.5*np.log10(n)+5*np.log10(1000/PLX[k])-5; return t*10**(-.4*(v+AV*kl)),c
class Meter:
    def __init__(s,p,f,e,r,nn=600,nc=8):
        ma=p.gm+5+5*np.log10(np.clip(p.parallax,.02,None)/1000); s.sel=((ma<2.5)&(p.ruwe<1.4)&((p.bp-p.rp-(r.bp-r.rp)).abs()<.45)&(p.gm<14.7)&(p.source_id!=r.source_id)&(p.v!='VARIABLE')).values
        F=f[s.sel]; ok=(F[:,W>400]>0).all(1); s.idx=np.where(s.sel)[0][ok]; F=F[ok]; s.nc=nc; x=s.x(F); s.mu=x.mean(0); u,q,vt=np.linalg.svd(x-s.mu,full_matrices=False); s.vt=vt[:nc]; s.C=s.pc(F); s.sd=s.C.std(0); s.F=F
        d=(((s.C-s.pc(f[p.source_id==r.source_id]))/s.sd)**2)[:,:3].sum(1); s.near=np.argsort(d)[:nn]; s.fit()
    def x(s,F): L=np.log(np.clip(F[:,RED],1e-22,None)); return L-L.mean(1)[:,None]
    def pc(s,F): return (s.x(F)-s.mu)@s.vt.T
    def des(s,C): c=(C-s.C[s.near].mean(0))/s.sd; return np.c_[np.ones(len(c)),c,c[:,:3]**2,c[:,0]*c[:,1]]
    def y(s,F,w): return -2.5*np.log10(np.clip(F[:,w].mean(1),1e-20,None)/F[:,RED].mean(1))
    def fit(s):
        s.b={}; s.sc={}; s.res={}; A=s.des(s.C[s.near])
        for n,w in WIN.items():
            y=s.y(s.F[s.near],w); g=np.ones(len(y),bool)
            for _ in range(6): b,*_=np.linalg.lstsq(A[g],y[g],rcond=None); q=y-A@b; sd=1.4826*np.median(np.abs(q-np.median(q))); g=np.abs(q)<4*sd
            s.b[n]=b; s.sc[n]=sd; s.res[n]=q
    def __call__(s,F): A=s.des(s.pc(F)); return {n:s.y(F,w)-A@s.b[n] for n,w in WIN.items()}
if __name__=='__main__':
    O=[]
    P=load('D')      # least dusty field: templates of normal stars
    for k in 'ABCD':
        p,f,e=load(k); i=np.where(p.source_id==ID[k])[0]
        if len(i)==0: print(k,'no published spectrum'); continue
        i=i[0]; r=p.iloc[i]; m=Meter(p,f,e,r); L=f[i:i+1]; R=m(L); print('\n%s %d G %.2f, %d giants in the pool, nearest %d used'%(k,ID[k],r.gm,len(m.F),len(m.near)))
        G=m.F[m.near]; G=G*(L[:,RED].mean()/G[:,RED].mean(1))[:,None]
        for n,w in WIN.items():
            se=1.0857*np.sqrt((e[i][w]**2).sum())/L[0][w].sum(); q=m.res[n]; print('  %s nm: seen %+.3f mag, scatter of giants %.3f (own noise %.3f), bluer than %d of %d'%(n,R[n][0],m.sc[n],se,(q>R[n][0]).sum(),len(q)))
        for ms in MASS[k]:
            for av in (AG[k]/.79,AK[k]/.114):
                for n in(1,2):
                    s,c=pairspec(k,ms,av,n,P[:2]); B=np.clip(G-s,1e-20,None)+s; share=s/L[0]; q=m(G*1.0+s-0*G); d={a:q[a]-m.res[a] for a in q}; O.append((k,ms,round(av,2),n,c)+tuple(np.median(d[a]) for a in WIN)+(share[WIN['380-460']].mean(),))
                    print('   %.1f suns as %d star(s), A_V %.2f (%d templates): expected '%(ms,n,av,c)+', '.join('%s %+.3f'%(a,np.median(d[a])) for a in WIN)+' | share of light 420-460: %.2f, 540-560: %.2f'%(share[WIN['420-460']].mean(),share[(W>540)&(W<560)].mean()))
    pd.DataFrame(O,columns=['star','mass','AV','n','templates']+list(WIN)+['share']).round(3).to_csv('pair.csv',index=False)
