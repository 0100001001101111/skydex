"""Oscillations of HD 28426 (TIC 178871420): noise test and mass. Fake light curves have the same times and the same smooth background, but no bell."""
from seis import *
from radius import rk
from multiprocessing import Pool
O=sectors('178871420','qlp');n=len(O)
def gain(Q):W=1/np.array([np.median(q[nu>150]) for q in Q]);return peak((Q*W[:,None]).sum(0)/W.sum(),n)
def bg(p):
    f=nu[(nu>12)&(nu<265)];P=p[(nu>12)&(nu<265)];b=None
    for x in(15,30,50):
        r=minimize(lambda q:(lambda M:np.sum(np.log(M)+P/M))(np.exp(q[0])+np.exp(q[1])/(1+(f/np.exp(q[2]))**4)),np.log([1000,P[f<20].mean(),x]),method='Nelder-Mead')
        if b is None or r.fun<b.fun:b=r
    return np.exp(b.x)
Q=np.array([psd(t,s) for _,t,s in O]);B=[bg(q) for q in Q]
def sim(a):
    seed,num=a;rng=np.random.default_rng(seed);R=[]
    for (k,t,s),(W,A,b) in zip(O,B):
        N=2**14;g=np.fft.rfftfreq(N,1/48.)/.0864;S=W+A/(1+(g/b)**4)
        if num:S=S+1.2*(W+A/(1+(num/b)**4))*np.exp(-.5*((g-num)/(.104*num))**2)
        z=np.fft.irfft(np.fft.rfft(rng.normal(size=N))*np.sqrt(S),N);y=z[np.round((t-t[0])*48).astype(int)];y*=s.std()/y.std();y=y-0;R.append(psd(t,y-np.convolve(y,np.ones(3)/3,'same')*0))
    c,w,h,d,_=gain(np.array(R));return c,h,d
if __name__=='__main__':
    c,w,h,d,_=gain(Q)
    with Pool(9) as p:
        X=np.array(p.map(sim,[(i,0) for i in range(200)]));print(f'real: numax {c:.1f}, gain {d:.0f}; no oscillation: gain median {np.median(X[:,2]):.0f}, 95% {np.percentile(X[:,2],95):.0f}, max {X[:,2].max():.0f}; as good as real {np.sum(X[:,2]>=d)} of 200')
        for q in(27,33,40,50):
            Y=np.array(p.map(sim,[(i,q) for i in range(60)]));print(f'bell planted at {q}: found at median {np.median(Y[:,0]):.1f} (16-84% {np.percentile(Y[:,0],16):.1f}-{np.percentile(Y[:,0],84):.1f}); max {Y[:,0].max():.1f}')
    g=2.216;eg=.02
    for T,A in((4632,.1),(4825,.1),(4766,.1),(4766,.3)):
        R=rk(6.409,g,T,A);print(f'distance {1000/g:.0f} pc, T {T}, dust {A}: radius {R:.2f}, giant '+', '.join(f'{n:.1f} -> {n/3090*R**2*np.sqrt(T/5777):.2f}' for n in(31.1,33.4,35.7,c)))
