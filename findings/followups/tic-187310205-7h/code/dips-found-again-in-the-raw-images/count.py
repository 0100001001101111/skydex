"""How many orbits lie between the campaigns? One depth, one clock, smooth dip (0.78 h, blurred by the 29.4 min exposures); chi2 for every orbit count, in our light and in the light of the entry; and how often the right count wins in planted data."""
from search import *
from scipy.special import erf
def shape(q): # box of .70 h blurred with the exposure: trapezoid
    a,b=.70/48,.0204/2; return np.clip((a+b-abs(q))/(2*b),0,1)
def tab(D,Ps,Ts):
    """best chi2 gain with a common positive depth. D = list of (t,y,s)"""
    out=np.full((len(Ps),),-1.); best=np.zeros((len(Ps),2))
    pre=[]
    n=512
    for t,y,s in D: pre.append((t,y,s))
    for i,P in enumerate(Ps):
        num=np.zeros(n); den=np.zeros(n)
        g=(np.arange(n)+.5)/n*P; K=shape(((g+P/2)%P)-P/2-0*P); K=np.where(g<P/2,shape(g),shape(P-g)); m=K.sum()/n
        for t,y,s in pre:
            b=((t-T0)%P/P*n).astype(int)%n; a=np.bincount(b,y,n)/s**2; c=np.bincount(b,minlength=n)/s**2
            fk=np.conj(np.fft.rfft(K)); num+=-np.fft.irfft(np.fft.rfft(a)*fk,n); A=np.fft.irfft(np.fft.rfft(c)*fk,n); B2=np.fft.irfft(np.fft.rfft(c)*np.conj(np.fft.rfft(K*K)),n); den+=B2-A*A/c.sum(); num+=A*(a.sum()/c.sum())
        g_=np.where(num>0,num**2/np.maximum(den,1e-30),0); j=g_.argmax(); out[i]=g_[j]; best[i]=(j/n*P,num[j]/den[j])
    return out,best
def ours(): return [(S[c][0],S[c][1]*S[c][2],S[c][2]) for c in(6,17)]
def theirs():
    o=[]
    for f in('entry/light_c06.csv','entry/light_c17.csv'):
        a=np.genfromtxt(f,delimiter=',',names=True); n=a.dtype.names; t=a[n[0]]; y=a[n[1]]; t=t-(2454833 if t[0]>2e6 else 0); y=1e6*(y-np.median(y)) if abs(np.median(y)-1)<.1 else y*(1 if np.std(y)>1 else 1e6); g=np.isfinite(y)&(abs(y)<5*1.48*np.median(abs(y))); o.append((t[g],y[g],np.std(y[g])))
    return o
CEN={k:1/(1/P0-k/958.1) for k in range(-3,4)}   # one orbit more or fewer between the two middles
def counts(D):
    r={}
    for k,Pc in CEN.items(): Ps=Pc+np.arange(-1.2e-5,1.21e-5,4e-7); a,b=tab(D,Ps,None); i=a.argmax(); r[k]=(a[i],Ps[i],*b[i])
    return r
def fake(s):
    r=np.random.default_rng(s); D=ours(); o=[]; 
    # remove the real dip, move the leftover light in blocks, plant 95 ppm at the right clock
    for t,y,sd in D: y2=y+95*shape(ph(t)); y2=shuf(t,y2-np.mean(y2),s+1000); o.append((t,y2-95*shape(ph(t,P0,T0)),sd))
    c=counts(o); m=max(c,key=lambda k:c[k][0]); return m,c[0][0]-max(c[k][0] for k in c if k)
if __name__=='__main__':
    D1,D2=ours(),theirs()
    for n,D in(('ours',D1),('light of the entry',D2)):
        print(n,'scatter',[round(d[2]) for d in D]); c=counts(D); m=max(v[0] for v in c.values())
        for k,v in c.items(): print('   orbits %+d: period %.6f, gain %.1f, worse than best by %.1f, depth %.0f ppm, start %.1f min from the entry clock'%(k,v[1],v[0],m-v[0],v[3],(v[2]+v[1]/2)%v[1]*1440-v[1]*720))
    with Pool(9) as p: R=p.map(fake,range(90),chunksize=2)
    a=np.array([x[0] for x in R]); g=np.array([x[1] for x in R]); print('planted at the claimed count: right count wins in %d of 90; margin middle %.1f, 16-84%% %.1f to %.1f'%((a==0).sum(),*np.percentile(g,[50,16,84])))
