"""What the eclipse says about the two stars (P, length, edges, light left in eclipse, distance)"""
import numpy as np,csv,json
f=json.load(open('fit.json')); P=f['p']*60; G=6.674e-11; Ms=1.989e30; Rs=6.957e8; plx=3.342; DM=5*np.log10(1000/plx)-5; left=np.mean([.305,.262,.281]); G0=16.512
print('light left in eclipse %.3f; absolute G of the cool star %.2f, of the hot star %.2f'%(left,G0-2.5*np.log10(left)-DM,G0-2.5*np.log10(1-left)-DM))
for m1,m2 in ((.45,.2),(.6,.3),(.8,.35),(1.1,.4)):
    a=(G*(m1+m2)*Ms*P**2/4/np.pi**2)**(1/3); v=2*np.pi*a/P; q=m2/m1; rl=.49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3)))*a; rmin=a*np.sin(np.pi*f['w']*60/P); e2=(1.2+2*.3)*60
    print('masses %.2f + %.2f: distance %.2f Rsun, speed %.0f km/s, cool star at least %.3f Rsun, could grow to %.2f before losing gas, hot star at most %.4f Rsun (edge %.1f min)'%(m1,m2,a/Rs,v/1e3,rmin/Rs,rl/Rs,v*e2/2/Rs,e2/60))
print('neighbour: %.0f au apart on the sky, difference in motion %.2f km/s'%(2.354*1000/plx,4.74/plx*np.hypot(33.679-33.628,46.521-46.190)))
