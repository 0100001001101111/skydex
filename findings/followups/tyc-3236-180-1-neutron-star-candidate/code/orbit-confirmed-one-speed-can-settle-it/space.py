"""Mass of the giant TYC 8923-1133-1 from its oscillations alone (no distance): numax and the spacing dnu, with a noise test."""
from seis import *
O=sectors('306579232','qlp');Q=np.array([psd(t,s) for _,t,s in O]);n=len(Q);rng=np.random.default_rng(3);c,w=38.2,4.9
F=np.arange(8,270,.02)
def sp(q,g=(3.2,5.6)):
    # power spectrum of the flattened spectrum near numax, finer than the ACF step
    m=abs(nu-c)<15;x=q[m]/gaussian_filter1d(q,60)[m];x=gaussian_filter1d(x,1.5);x=(x-x.mean())*np.exp(-.5*((nu[m]-c)/8)**2);a=np.correlate(x,x,'full')[len(x)-1:];a/=a[0];l=np.arange(len(a))*.1;k=(l>g[0])&(l<g[1]);j=np.where(k)[0][np.argmax(a[k])];y=a[j-1:j+2];d=.5*(y[0]-y[2])/(y[0]-2*y[1]+y[2]);return l[j]+.1*d,a[j]
p=Q.mean(0);D,A=sp(p);b=np.array([sp(Q[rng.integers(0,n,n)].mean(0))[0] for _ in range(400)]);h=[sp(Q[i::2].mean(0)) for i in(0,1)]
sm=gaussian_filter1d(p,60);z=np.array([sp(gaussian_filter1d(sm[None]*rng.exponential(size=(n,len(nu))),1.,axis=1).mean(0))[1] for _ in range(1000)])
print(f'spacing {D:.2f} +- {b.std():.2f} (halves {h[0][0]:.2f}, {h[1][0]:.2f}); strength {A:.2f}; featureless spectra: 99% {np.percentile(z,99):.2f}, max {z.max():.2f} of 1000')
for T in(4604,4679,4800):
    M=(c/3090)**3*(D/135.1)**-4*(T/5777)**1.5;e=np.sqrt((3*.025)**2+(4*max(b.std(),.05)/D)**2+(1.5*90/T)**2)
    print(f'T {T}: mass {M:.2f} +- {M*e:.2f} without correction; {M*.975**4:.2f} with the usual red-giant-branch correction (0.975)')
with open('points_spec.csv','w') as f:
    s=gaussian_filter1d(p,3);f.write('freq,power\n');[f.write(f'{a:.1f},{b_:.0f}\n') for a,b_ in zip(nu[::4],s[::4]) if 15<a<80]
