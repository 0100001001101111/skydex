"""Outside the fade: does the star flicker or repeat? Compared with stars of the same brightness"""
import glob,numpy as np
from ana_tools import load,S
from astropy.timeseries import LombScargle
def st(d): m=d.g_mag; e=1.086*d.g_flux_error/d.g_flux; return 1.4826*np.median(abs(m-m.median())),e.median(),m.median()
w=load('gp/%s.csv'%S); m=w[w.g_obs_time>2000]; print('white dwarf: scatter %.4f, error %.4f, G %.2f'%st(m))
c=[st(d[d.g_obs_time>2000]) for d in map(load,[g for g in glob.glob('gp/*.csv') if S not in g])]; c=np.array([x for x in c if 18.35<x[2]<18.85]); print(len(c),'stars of G 18.35-18.85: scatter median %.4f, range %.4f to %.4f; error %.4f'%(np.median(c[:,0]),c[:,0].min(),c[:,0].max(),np.median(c[:,1])))
k=abs(m.g_mag-m.g_mag.median())<.05; t,y=m.g_obs_time.values[k],m.g_mag.values[k]; f=np.arange(.05,30,1/(t.max()-t.min())/3); p=LombScargle(t,y).power(f,method='fast'); rng=np.random.default_rng(1); z=[LombScargle(t,rng.permutation(y)).power(f,method='fast').max() for _ in range(40)]
b=f[p.argmax()]; print('best cycle %.2f h, power %.3f; shuffled 95%% %.3f'%(24/b,p.max(),np.percentile(z,95)))
det=0
for i in range(40):
    yy=rng.permutation(y)+.012*np.sin(2*np.pi*(rng.uniform(.5,29)*t)+rng.uniform(0,6.3)); det+=LombScargle(t,yy).power(f,method='fast').max()>np.percentile(z,95)
print('planted sine of 0.012 mag found in %d of 40'%det)
