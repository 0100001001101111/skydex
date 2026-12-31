"""Gaia visits on the clock with the 328-day swing, and what the light and masses allow."""
import csv,re,numpy as np
from who import P,T14,T12,trap
p=np.loadtxt('params.txt'); P2,ec,w,tau,lm,c0,c1,c2=p; m3=np.exp(lm); mp=1.0
def kep(M,ec):
    E=M+ec*np.sin(M)
    for _ in range(40): E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2))
def delay(t):
    l=2*np.pi*(t-tau)/P2; l=(l+np.pi)%(2*np.pi)-np.pi; v=kep(l,ec); M=m3+mp; a=(M*(P2/365.25)**2)**(1/3)*m3/M*8.3168
    return -a*(1-ec**2)*np.sin(v+w)/(1+ec*np.cos(v))+3/(2*np.pi)*m3/M*(P*P/P2*1440)*(1-ec**2)**-1.5*(v-l+ec*np.sin(v))
def x(t):  # hours from the nearest eclipse
    e=np.round((t*1440-c0-delay(t))/c1); return (t*1440-delay(t)-c0-c1*e-c2*(e%2))/60
print('period of one eclipse to the next %.6f d'%(c1/1440))
for nm,g in (('TIC star',1636535307469148544),('neighbour',1636535307469149056)):
    for b in ('g','bp','rp'):
        v=np.array([(float(r[f'{b}_obs_time'])-1802.5,float(r[f'{b}_flux'])) for r in csv.DictReader(open(f'd/EPOCH_PHOTOMETRY_{g}.csv')) if r[f'{b}_flux'] and r[f'{b}_obs_time']]); v=v[np.isfinite(v).all(1)]; F=v[:,1]/np.median(v[:,1])-1; h=x(v[:,0]); S=trap(h,T14,T12); sd=1.4826*np.median(np.abs(F-np.median(F)))
        def dep(S): m=S.mean(); a=((S-m)**2).sum(); return (-(S-m)@(F-F.mean())/a if a>0 else np.nan),a
        d,a=dep(S); rng=np.random.default_rng(1); Z=[]
        for q in rng.uniform(5,109,3000): H=(h+q+P*6)%(P*12)-P*6; u=dep(trap(H,T14,T12)); Z.append(u[0]*u[1]**.5)
        Z=np.array(Z);Z=Z[np.isfinite(Z)]; print(nm,b,'depth %.2f +- %.2f%%, wrong moments as strong %d of %d'%(100*d,100*sd/a**.5,(Z>=d*a**.5).sum(),len(Z)),[(round(float(i),2),round(float(j),2),round(100*float(k),2)) for i,j,k in zip(v[:,0],h,F) if abs(j)<2.4])
X=[l.split() for l in open('eem.txt')]; hd=next(q for q in X if q and q[0]=='#SpT'); a=[]
for q in X:
    if len(q)==len(hd) and re.match(r'[FGKM]\d',q[0]):
        try: a.append([float(q[hd.index(c)]) for c in ('Msun','R_Rsun','M_G')])
        except ValueError: pass
a=np.array(sorted(a)); MG=13.85+5*np.log10(2.144/100); print('neighbour M_G %.2f'%MG)
for m in (.4,.5,.6,.7): R,g=np.interp(m,a[:,0],a[:,1]),np.interp(m,a[:,0],a[:,2]); A=4.2083*P**(2/3)*(2*m)**(1/3); print('pair of two %.1f-Sun stars: longest eclipse %.1f h (measured %.1f), share of the light %.1f%%, deepest possible dip %.1f%%'%(m,24*P/np.pi*2*R/A,T14,100*10**(-.4*(g-.753-MG)),50*10**(-.4*(g-.753-MG))))
for m3 in (.5,.7,1.): A=((1+m3)*(P2/365.25)**2)**(1/3); print('third star %.1f: distance %.2f AU = %.2f mas; if it is the bright star it moves %.2f mas'%(m3,A,A*2.144,A*2.144/(1+m3)))
