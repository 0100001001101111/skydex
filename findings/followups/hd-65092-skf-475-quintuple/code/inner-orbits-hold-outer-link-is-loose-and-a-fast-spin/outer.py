"""Is C bound to A+B? Motions against the escape speed; pair B; members of the young group around."""
import numpy as np,pandas as pd
import joint74 as J
from joint74 import *
q,C_,f,b=fit(True,jv=.3,q0=np.array([966.27,401.57,.7537,np.radians(319.5),np.radians(126.77),np.radians(65.6),2.791])); w=1/np.hypot(s0,.3)**2; h=rvc(t,*q[:4]); K=K_of(q[6],q[5],q[0],q[2],b[2]); gC=(w*(v-K*h)).sum()/w.sum(); eC=w.sum()**-.5
r=pd.read_csv('gp/rvA.csv'); wA=1/np.hypot(r.radial_velocity_error,.3)**2; gA=(wA*r.radial_velocity).sum()/wA.sum(); print('speed C (orbit removed) %.2f+-%.2f; A %.2f+-%.2f, chi2 A %.1f of %d'%(gC,eC,gA,wA.sum()**-.5,(wA*(r.radial_velocity-gA)**2).sum(),len(r)))
rng=np.random.default_rng(1); n=200000; N=rng.normal
D=1000/N(6.018,.006,n); k=4.74047*D/1000
MA=N(1.77,.09,n); MB=N(1.05,.15,n); MC=N(1.39,.07,n); m2=N(.35,.02,n); G=887.1
# B: mean of its two components, two Gaia solutions
s1=np.array([[-4.041,3.627],[-8.119,10.830]]); s2=np.array([[-4.857,3.700],[-7.370,10.987]]); rel=[a[0]-a[1] for a in(s1,s2)]; print('B relative motion mas/yr',[np.hypot(*x).round(2) for x in rel],'mean of B',s1.mean(0).round(2),s2.mean(0).round(2))
B=np.array([(-4.041-8.119-4.857-7.370)/4,(3.627+10.830+3.700+10.987)/4]); A=np.array([-5.259,8.582]); Cc=np.array([-4.733,7.800])
Br=B+np.c_[N(0,.4,n),N(0,.3,n)]
def rep(nm,dv,sep,M):
    v_=np.hypot(*dv.T)*k; au=sep*D; ve=np.sqrt(2*G*M/au); print('%s: speed %.2f+-%.2f km/s, escape %.2f+-%.2f, ratio %.2f (%.2f-%.2f), separation %.0f au, share above escape %.3f, least mass %.2f'%(nm,v_.mean(),v_.std(),ve.mean(),ve.std(),np.median(v_/ve),*np.percentile(v_/ve,[16,84]),au.mean(),(v_>ve).mean(),np.median(v_**2*au/2/G)))
    return v_/ve
rep('B against A',Br-A,5.30,MA+MB)
bar=(A*MA[:,None]+Br*MB[:,None])/(MA+MB)[:,None]
rep('C against A alone',np.tile(Cc-A,(n,1)),54.76,MA+MB+MC+m2); x=rep('C against A+B',Cc-bar,54.76,MA+MB+MC+m2)
z=np.array(rel).mean(0); rep('pair B itself',z+np.c_[N(0,.5,n),N(0,.3,n)],.174,MB)
# random bound orbits: how often is the seen speed ratio this high?  thermal and uniform eccentricity
for nm,e in(('uniform',rng.uniform(0,.95,n)),('thermal',np.sqrt(rng.uniform(0,.9,n)))):
    M=rng.uniform(0,2*np.pi,n); E=M.copy()
    for _ in range(50): E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-.7,.7)
    R=1-e*np.cos(E); X=np.c_[np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)]; V=np.c_[-np.sin(E),np.sqrt(1-e*e)*np.cos(E)]/R[:,None]; ci=rng.uniform(-1,1,n); O=rng.uniform(0,2*np.pi,n)
    pr=lambda a:np.c_[a[:,0]*np.cos(O)-a[:,1]*np.sin(O),(a[:,0]*np.sin(O)+a[:,1]*np.cos(O))*ci]
    u=np.hypot(*pr(V).T)*np.sqrt(np.hypot(*pr(X).T)/2); print('random bound orbits, eccentricity',nm,': ratio >= %.2f in %.3f'%(np.median(x),(u>=np.median(x)).mean()))
print('depth: parallax C-A %.3f+-%.3f mas = %.2f pc'%(6.0308-6.0112,np.hypot(.0092,.0072),1000/6.0112-1000/6.0308))
g=pd.read_csv('group.csv'); d=np.hypot((g.ra-118.796)*np.cos(np.radians(g.dec)),g.dec+43.876); vt=np.hypot(g.pmra+5.26,g.pmdec-8.58)
for lim in(1.,2.):
    m=(vt<lim)&(abs(g.parallax-6.02)<.4)&(d>.05); den=m.sum()/(np.pi*25); print('stars within %.0f mas/yr and 0.4 mas in parallax, 5 deg: %d; expected within 54.8 arcsec %.5f; brighter than G 10: %d'%(lim,m.sum(),den*np.pi*(54.8/3600)**2,(m&(g.g<10)).sum()))
