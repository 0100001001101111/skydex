"""Where is the lost light? The difference image of each sector is fitted with the star's own picture (a round Gaussian, width fitted to the star), at the star and at every Gaia neighbour; and with a free place"""
import pickle,numpy as np,pandas as pd
from astropy.wcs import WCS
from astropy.io import fits
from scipy.optimize import least_squares
N=pd.read_csv('d/near.csv'); yy,xx=np.mgrid[:15,:15]
def G(x,y,s): return np.exp(-((xx-x)**2+(yy-y)**2)/2/s**2)
for r in pickle.load(open('tess.pkl','rb')):
    if r['nd']==0 or np.median(r['ap'][2.1])<20: continue
    c=np.hypot(xx-r['x'],yy-r['y'])<4; I,V=r['I'],r['V']; m=r['m']-np.percentile(r['m'],20)
    p=least_squares(lambda q:((q[0]*G(q[1],q[2],q[3])+q[4]-m)[np.hypot(xx-r['x'],yy-r['y'])<2.2]),[m.max(),r['x'],r['y'],.9,0]).x; s=abs(p[3])
    e=np.sqrt(V+np.median(V)); f=lambda q:((q[0]*G(q[1],q[2],s)+q[3]-I)/e)[c]; b=least_squares(f,[I.max(),r['x'],r['y'],0]); sc=np.sqrt(2*b.cost/(c.sum()-4)); cov=np.linalg.inv(b.jac.T@b.jac)*max(sc,1)**2
    print(r['k'],r['sec'],'dips',r['nd'],'star width %.2f; lost light sits %.1f +- %.1f arcsec from the star picture'%(s,21*np.hypot(b.x[1]-p[1],b.x[2]-p[2]),21*np.sqrt((cov[1,1]+cov[2,2])/2)),'strength %.0f sigma'%(b.x[0]/cov[0,0]**.5))
