"""Speed swing that the FO Car masses in the Gaia DR4 mass table imply, against Gaia's own velocities; plot data."""
import numpy as np
from stars import S
from rv import data,fit,orb
r=np.random.default_rng(1);N=200000;s=S['FO Car'];sp=lambda a,lo,hi:a+np.where((z:=r.normal(size=N))>0,z*(hi-a),z*(a-lo))
def K(m1,m2,i,P=s['P'],e=s['e']):a=((m1+m2)*(P/365.25)**2)**(1/3)*m2/(m1+m2);return 2*np.pi*a*np.sin(np.radians(i))/(P/365.25)*4.74047/(1-e*e)**.5
k=K(sp(5.11,4.93,5.29),sp(5.64,5.12,6.17),50.73+r.normal(size=N)*2.73);print('mass table gives K = %.1f (95%% %.1f-%.1f) km/s'%tuple(np.percentile(k,[50,2.5,97.5])))
print('check: 6.1 and 4.63 Suns, tilt 54 -> K %.2f'%K(6.1,4.63,54))
D=data(s);t,v,e=D.T;q,C,R,n,df=fit(t,v,e,s,4,Pp=10.35628);print('Gaia velocities K = %.2f +- %.2f; share of the mass-table draws within 3 errors %.4f'%(q[-1],C[-1,-1]**.5,(abs(k-q[-1])<3*C[-1,-1]**.5).mean()))
ph=((t-s['T0'])/s['P'])%1;i=np.argsort(ph);np.savetxt('p_gaia.csv',np.c_[ph,q[-1]*orb(t,s)+R][i],fmt='%.4f',delimiter=',',header='x,y',comments='')
g=np.arange(0,1.0001,.01);o=orb(s['T0']+g*s['P'],s)
for f,a in(('p_pub',s['K']),('p_table',np.median(k))):np.savetxt(f+'.csv',np.c_[g,a*o],fmt='%.4f',delimiter=',',header='x,y',comments='')
