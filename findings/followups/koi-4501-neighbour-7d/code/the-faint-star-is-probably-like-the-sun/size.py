"""Size of the star and of the object: every model star of the Gaia Universe Model in this patch of sky is weighted by (1) colour, (2) Gaia parallax, (3) how well its density fits the dip. Planted test: model stars of known size, with noise, treated in the same way. -> size.csv, p_*.csv"""
import numpy as np,pandas as pd
m=pd.read_csv('d/gum4.csv',low_memory=False); m['c']=m.mag_bp-m.mag_rp; m=m[m.mass.gt(.05)&m.radius.gt(.05)&np.isfinite(m.c)].reset_index(drop=True)
Z=np.load('dip.npz'); K,B,LR=Z['K'],Z['B'],Z['LR']; dk=np.gradient(np.log(K))
def dipL(o,flat=False): return np.exp(-.5*(o-o.min()))*dk[None,None,:]       # path uniform, size uniform in log
rho=np.log10(m.mass/m.radius**3).values; R=m.radius.values
def post(col=1.128,dust=.12,ec=.06,plx=-.189,epx=.124*1.1,zp=.035,use=('colour','parallax','dip'),light='a',G=19.04,dG=.35,ex=None,seed=0,ecc=0.):
    g=G-2*dust; w=(abs(m.mag_g-g)<dG).astype(float).values
    if 'colour' in use: w=w*np.exp(-.5*((m.c.values-(col-dust))/ec)**2)
    if 'parallax' in use: w=w*np.exp(-.5*((1000/m.barycentric_distance.values-(plx+zp))/epx)**2)
    if ex is not None: w[ex]=0
    if 'dip' not in use: return w,None
    L=dipL(Z[light]); r=rho.copy()
    if ecc: 
        q=np.random.default_rng(seed); e=np.minimum(abs(q.normal(0,ecc,len(r))),.7); o=q.uniform(0,2*np.pi,len(r)); r=r+np.log10((1+e*np.sin(o))**3/(1-e*e)**1.5)
    i=np.clip(np.searchsorted(LR,r),0,len(LR)-1); S=L.sum(1)[i]*(10**rho[:,None])**(-1/3)*((r>LR[0])&(r<LR[-1]))[:,None]; return w,w[:,None]*S
def q(x,w,p=(.025,.16,.5,.84,.975)): i=np.argsort(x); c=np.cumsum(w[i]); return x[i][np.searchsorted(c/c[-1],p)]
def show(n,**k):
    w,S=post(**k); W=w if S is None else S.sum(1); a=q(R,W); s='%-34s stars %4d (weight of %4.0f) | star %.2f (68%%: %.2f to %.2f; 95%%: %.2f to %.2f) suns'%(n,(w>w.max()*.01).sum(),W.sum()**2/(W**2).sum(),a[2],a[1],a[3],a[0],a[4])
    if S is None: print(s); return n,*a,*[np.nan]*7
    x=(R[:,None]*K[None,:]*109.1/11.21*1.0).ravel(); b=q(x,S.ravel()); f=lambda c:S.ravel()[c].sum()/S.sum(); d=q(m.barycentric_distance.values,W); t=q(m.teff.values,W); print(s,'| object %.2f (%.2f to %.2f; %.2f to %.2f) Jupiters, over 2.0: %.3f, under 0.8: %.3f | %.1f kpc, %d K | subgiant or giant (over 1.5 suns) %.2f'%(b[2],b[1],b[3],b[0],b[4],f(x>2.),f(x<.8),d[2]/1e3,t[2],W[R>1.5].sum()/W.sum())); return n,*a,*b,f(x>2.),W[R>1.5].sum()/W.sum()
if __name__=='__main__':
    O=[show('all together')]
    for n,k in (('raw light',dict(light='b')),('without the dip',dict(use=('colour','parallax'))),('without the parallax',dict(use=('colour','dip'))),('without the colour',dict(use=('parallax','dip'))),('only colour',dict(use=('colour',))),('dust offset 0.07',dict(dust=.07)),('dust offset 0.17',dict(dust=.17)),('colour error 0.10',dict(ec=.1)),('parallax errors times 1.5',dict(epx=.124*1.5)),('eccentric orbits (0.2)',dict(ecc=.2))): O.append(show(n,**k))
    pd.DataFrame(O,columns='case,star_2.5,star_16,star_50,star_84,star_97.5,obj_2.5,obj_16,obj_50,obj_84,obj_97.5,chance_over_2_jupiters,chance_star_over_1.5_suns'.split(',')).to_csv('size.csv',index=False,float_format='%.3f')
    # planted: a model star is the truth; colour, parallax and dip shape get noise
    r=np.random.default_rng(4); w,S=post(); W=S.sum(1); T=r.choice(len(m),400,p=W/W.sum()); h1=h2=0; ra=[]
    from numpy import interp
    base=Z['a'].min((1,2)); 
    for t in T:
        # dip likelihood moved so that its best density scatters around the true one by its own width
        P=np.exp(-.5*(base-base.min())); P/=P.sum(); off=r.choice(LR,p=P)-(LR*P).sum(); ww=(abs(m.mag_g.values-m.mag_g.values[t])<.35)*np.exp(-.5*((m.c.values-m.c.values[t]-r.normal(0,.06))/.06)**2)*np.exp(-.5*((1000/m.barycentric_distance.values-1000/m.barycentric_distance.values[t]-r.normal(0,.136))/.136)**2); ww[t]=0
        s=np.interp(rho-(rho[t]+off)+(LR*P).sum(),LR,Z_:=dipL(Z['a']).sum((1,2)),left=0,right=0)*10**(-rho/3); a=q(R,ww*s+1e-300); h1+=a[1]<=R[t]<=a[3]; h2+=a[0]<=R[t]<=a[4]; ra.append(a[2]/R[t])
    print('planted stars: true size inside the 68%% range %d of 400, inside the 95%% range %d of 400; middle ratio %.2f'%(h1,h2,np.median(ra)))
    W0=post(use=('colour',))[0]; e=np.arange(.3,4.01,.1)
    for n,w in (('before',W0),('after',W)): h=np.histogram(R,e,weights=w/w.sum())[0]*100; open('p_%s.csv'%n,'w').write('x,y\n'+''.join('%.2f,%.2f\n'%z for z in zip((e[1:]+e[:-1])/2,h)))
