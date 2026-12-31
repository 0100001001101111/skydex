"""Can the far pair B have made the inner orbit so narrow? Tilting of orbits by B against the turning of the ellipse by general relativity (formula of Liu, Munoz and Lai 2015)."""
import numpy as np
a,m,e,m3=3.147,1.41,.856,.88; G_c2=9.87e-9
eps=lambda ao,eo:3*G_c2*m*m*(ao*np.sqrt(1-eo**2))**3/(a**4*m3)
j=np.sqrt(1-e*e); lim=9/8*(1-j*j)/(1/j-1); print('relativity strength at 1,223 au, round outer orbit: %.2f; largest value that still allows e = %.3f: %.2f'%(eps(1223,0),e,lim))
for eo in (0,.3,.5,.7): print('outer eccentricity %.1f: strength %.2f'%(eo,eps(1223,eo)))
Po=(1223**3/(m+m3))**.5; Pi=(a**3/m)**.5; print('outer period about %.0f years, tilting time about %.0f million years'%(Po,(m+m3)/m3*Po**2/Pi*8/15/np.pi/1e6))
