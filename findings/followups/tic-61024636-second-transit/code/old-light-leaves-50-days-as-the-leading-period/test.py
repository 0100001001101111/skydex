"""Which of the possible periods do SuperWASP (2006-2008), Gaia DR4 (2014-2020) and TESS allow?
For period (t2-t1)/n every dip is predicted; the light is compared with 'dip of the TESS shape and depth' and with 'no dip', averaged over the middle times t2 that the HATPI night allows. Result: ln of the odds (positive = dip seen, negative = dip missing).
Noise of a night: single 20-minute means, a level of the whole night and a slope over the night, all measured from the star's own nights."""
import numpy as np,pandas as pd,sys,os
from shape import trap
BAD=float(os.environ.get('BAD','40'))
T1,D,A,B=np.loadtxt('shape.csv',delimiter=',',skiprows=1); X=np.loadtxt('t2.csv',delimiter=',',skiprows=1); G=X[:,0]; W=X[:,1]/X[:,1].sum(); i=W>1e-4; G,W=G[i][::2],W[i][::2]; W/=W.sum()
def wasp(k=0,z=None):
    z=np.load(os.environ.get('BINS','bins.npz')) if z is None else z; t,c,y=z['t'],z['cam'],z['y'][k]; ok=np.isfinite(y)&(z['bad']<BAD); t,c,y=t[ok],c[ok],y[ok]; N=np.floor(t-.2)*10+(c=='228'); u=np.unique(N); md={n:np.median(y[N==n]) for n in u}; out=[]
    lev={}
    for n in u:
        o=[md[m] for m in u if m!=n and m%10==n%10 and abs(m-n)<=200]
        if len(o)>=4: lev[n]=np.median(o)
    dn=[md[n]-lev[n] for n in lev]; sn=1.4826*np.median(np.abs(dn))
    for n in lev:
        i=N==n; v=y[i]-lev[n]; tt=t[i]
        q=np.abs(v-np.median(v))<45
        if q.sum()>=4: out.append((tt[q],v[q]))
    w=np.concatenate([v-np.median(v) for _,v in out]); return out,1.4826*np.median(abs(w)),sn
def prep(out,sw,sn,sl=1.5):          # sl: slope, mmag per hour
    P=[]
    for t,v in out:
        s=max(sw,1.4826*np.median(abs(v-np.median(v)))); h=(t-t.mean())*24; C=np.eye(len(t))*s*s+sn**2+sl**2*np.outer(h,h); I=np.linalg.inv(C); P.append((t,v,I,t.min(),t.max()))
    return P
def lnodds(P,p2,t2,depth,plant=None,detail=False):    # p2 = period for this t2
    s=0; d=[]
    for t,v,I,a,b in P:
        m0=np.round((a-T1)/p2); 
        for m in {m0,np.round((b-T1)/p2)}:
            h=(t-T1-m*p2)*24
            if abs(h).min()>A/2 or m==0: continue
            M=trap(h,depth,A,B); 
            if M.max()<.2*depth: continue
            x=M@I@v-.5*M@I@M; s+=x
            if detail: d.append((m,T1+m*p2,x,(M@I@v)/(M@I@M)*depth,depth/np.sqrt(M@I@M)))
    return (s,d) if detail else s
def odds(P,n,depth,shift=0):
    L=np.array([lnodds(P,(g+shift-T1)/n,g,depth) for g in G]); k=L.max(); return k+np.log((W*np.exp(L-k)).sum())
def gaia():
    d=pd.read_csv('d/EPOCH_PHOTOMETRY'); t=d.g_obs_time.values-1802.5; y=(d.g_mag-d.g_mag.median()).values*1e3; ok=d.g_n_obs.values>=5; t,y=t[ok],y[ok]; s=1.4826*np.median(abs(y)); return [(np.array([a]),np.array([b]),np.array([[1/(max(s,1.)**2+1)]]),a,a) for a,b in zip(t,y)]
def tess():
    P=[]
    for f in ('013_nasa','027_nasa','104_nasa'):
        t,y=np.loadtxt('entry/tess_s%s.csv'%f,delimiter=',',skiprows=1).T; y=-2.5*np.log10(y)*1e3; b=np.floor(t*2/1.0)    # half-day pieces, level and slope free
        for q in np.unique(b):
            i=abs(t-(q+.5)/2)<.6
            if i.sum()<30: continue
            tt,v=t[i],y[i]; keep=abs(tt-T1)>.3
            if keep.sum()<30: continue
            P.append((q,tt[keep],v[keep],b[i][keep]==q))
    return P
if __name__=='__main__':
    out,sw,sn=wasp(); print('SuperWASP nights %d, 20-min noise %.1f, night-to-night %.1f mmag'%(len(out),sw,sn)); P=prep(out,sw,sn); g=gaia(); depth=D*.98
    rng=np.random.default_rng(1)
    E=pd.read_csv('entry/periods.csv').period_d.values; R=[]
    for p in E:
        n=int(round(1051.447/p)); k=np.argmax(W); s,d=lnodds(P,(G[k]-T1)/n,G[k],depth,detail=True); sg,dg=lnodds(g,(G[k]-T1)/n,G[k],depth,detail=True)
        R.append((n,(G[k]-T1)/n,len(d),odds(P,n,depth),odds(g,n,D))); print('n %2d P %8.3f WASP dips covered %d ln odds %7.2f  Gaia %6.2f'%(n,R[-1][1],len(d),R[-1][3],R[-1][4]),' '.join('[%.2f depth %.1f+-%.1f]'%(x[1],x[3],x[4]) for x in d))
    pd.DataFrame(R,columns='n,period_d,wasp_dips_covered,ln_odds_wasp,ln_odds_gaia'.split(',')).to_csv('result.csv',index=False,float_format='%.4f')
