"""Small sums used in the report: speed at the equator for an 8.685 h spin, share of the light of B, height of B above ordinary red dwarfs, effect of a sixth star."""
import numpy as np
print('equator speed for 1.75 solar radii at 8.685 h: %.0f km/s; tilt for 39 km/s: %.0f deg'%(2*np.pi*1.75*695700/(8.685*3600),np.degrees(np.arcsin(39/(2*np.pi*1.75*695700/(8.685*3600))))))
f=10**(-.4*((14.35-1.0)-8.47)); print('one star of B gives %.1f%% of the TESS light of A; a wave of 322 ppm is %.1f%% of it'%(100*f/(1+2*f),.0322/(f/(1+2*f))))
MG=14.35-5*np.log10(1000/6.018)+5; print('M_G of each star of B %.2f; ordinary dwarfs at colour 2.08: 8.79, at 2.26: 9.35'%MG)
P=np.array([28.9]); v2=(6.28)**2; M=1.05; a=1/(2/28.9-v2/887.1/M); print('pair B, if seen face-on: size %.0f au, period %.0f yr'%(a,(a**3/M)**.5))
m=.45; r=.932*166.2; print('sixth star of %.2f Suns at %.0f au: moves C by about %.2f km/s'%(m,r,np.sqrt(887.1*(1.74+m)/r)*m/(1.74+m)))
