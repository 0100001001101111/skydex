"""How much radio light should the galaxy's own star formation give? And what is left for a compact core after 1997?"""
import numpy as np
D=423*3.0857e22; A=4*np.pi*D**2  # luminosity distance 423 Mpc (z 0.0924, H0 70)
L=lambda mJy:mJy*1e-29*A
w3=31.674*10**(-.4*9.597)*1e3; w1=309.54*10**(-.4*13.252)*1e3; dust=w3-.158*w1; nuL=L(dust)*2.998e8/12.1e-6/3.828e26; sfr=10**(.889*np.log10(nuL)-7.76)
s14=sfr/ (4.6e-22*1.0)*1e0/A/1e-29   # Kennicutt & Evans 2012: SFR = 6.35e-29 L(1.4 GHz, erg/s/Hz) = 6.35e-22 W/Hz
s14=sfr/6.35e-22/A/1e-29
print('W3 %.2f mJy, of it dust %.2f; log L12 %.2f Lsun; SFR (Cluver 2017) %.1f Msun/yr; expected 1.4 GHz %.2f mJy (factor 2 either way)'%(w3,dust,np.log10(nuL),sfr,s14))
for a in (-.7,-.5): print('LoTSS total 1.96 mJy carried to 1.4 GHz with slope %.1f: %.2f mJy'%(a,1.96*(1400/144)**a))
print('H-alpha / H-beta %.2f +- %.2f (2.86 without dust)'%(90.46/14.67,90.46/14.67*np.hypot(2.94/90.46,2.24/14.67)))
v=np.array([.703,.137,.312]); e=np.array([.183,.163,.173]); m=lambda i:((v[i]/e[i]**2).sum()/(1/e[i]**2).sum(),(1/e[i]**2).sum()**-.5)
print('VLASS all three %.2f +- %.2f; 2021 and 2024 %.2f +- %.2f; 2019 minus later %.2f +- %.2f'%(*m([0,1,2]),*m([1,2]),v[0]-m([1,2])[0],np.hypot(e[0],m([1,2])[1])))
a,b=m([1,2]); print('core after 2021 below %.2f mJy at 3 GHz (3 sigma); a steady 5.54 mJy source: %.1f (slope -0.7) or 5.5 (flat) -> at least %.0f and %.0f times fainter'%(a+3*b,5.54*(3/1.4)**-.7,5.54*(3/1.4)**-.7/(a+3*b),5.54/(a+3*b)))
for s in (-.7,0,.5): print('1997 source at 144 MHz with slope %+.1f: %.1f mJy; LoTSS peak 1.08'%(s,5.54*(144/1400)**s))
print('slope a steady source would need: %+.2f'%(np.log(5.54/1.08)/np.log(1400/144)))
