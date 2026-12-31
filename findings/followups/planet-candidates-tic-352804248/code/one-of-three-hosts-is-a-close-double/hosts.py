"""TIC 423270845 with a hidden star dm magnitudes fainter at the same distance: size and dip length if the dip is on the bright or on the faint star."""
import re,numpy as np
X=[l.split() for l in open('eem.txt')]; h=next(x for x in X if x and x[0]=='#SpT'); a=[]
for x in X:
    if len(x)==len(h) and re.match(r'[FGKM]\d',x[0]):
        try: a.append([float(x[h.index(c)]) for c in ('M_G','R_Rsun','Msun','Bp-Rp')])
        except ValueError: pass
a=np.array(sorted(a)); P=2.59679; D=.01244
for plx in (1.43,1.65): print('parallax %.2f: M_G %.2f without dust, %.2f with 0.42 mag; colour 0.88 star in the table: M_G %.2f'%(plx,14.164+5*np.log10(plx/100),14.164+5*np.log10(plx/100)-.42,np.interp(.88,a[a[:,3].argsort(),3],a[a[:,3].argsort(),0])))
R1,M1=1.01,1.01; M0=np.interp(M1,a[::-1,2],a[::-1,0])
print('dm  faint share  on bright: k, size RJ, longest dip h | on faint: star R M, k, size RJ, longest dip h (circular, central)')
for dm in (0,.2,.7,1.2,1.8,2.5,3.5):
    q=10**(-.4*dm); f=q/(1+q); R2,M2=np.interp(M0+dm,a[:,0],a[:,1]),np.interp(M0+dm,a[:,0],a[:,2])
    def T(R,M,k): aR=4.2083*P**(2/3)*(M/R**3)**(1/3); return 24*P/np.pi*np.arcsin((1+k)/aR)
    k1,k2=np.sqrt(D/(1-f)),np.sqrt(D/f); print('%.1f %.2f | %.3f %.2f %.2f | %.2f %.2f %.3f %.2f %.2f'%(dm,f,k1,k1*R1*9.73,T(R1,M1,k1),R2,M2,k2,k2*R2*9.73,T(R2,M2,k2)))
