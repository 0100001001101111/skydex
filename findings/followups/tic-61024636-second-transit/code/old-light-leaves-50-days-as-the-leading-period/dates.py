"""Best middle time t2 for 50.07 days from all light, and the dates of its next dips; which other open periods predict a dip then"""
import numpy as np,test as q,joint as j,datetime as dt
g=q.G; n=21; L=np.array([q.lnodds(j.PW,(x-q.T1)/n,x,q.D*.98)+q.lnodds(j.PG,(x-q.T1)/n,x,q.D) for x in g])+j.asl(j.V0,n); w=q.W*np.exp(L-L.max()); w/=w.sum(); m=(w*g).sum(); s=((w*(g-m)**2).sum())**.5; P=(m-q.T1)/n; print('t2 %.4f +- %.4f; period %.4f +- %.4f'%(m,s,P,s/n))
op=[1,2,3,4,5,6,7,9,12,13,15,18]
f=open('dates.csv','w'); f.write('btjd,utc,plus_minus_hours,other_periods_with_a_dip\n')
for k in range(47,58):
    x=q.T1+k*P; e=s*k/n*24; u=dt.datetime(2000,1,1,12)+dt.timedelta(days=x+2457000-2451545-69.2/86400); o=[round((m-q.T1)/z,2) for z in op if abs((x-q.T1)/((m-q.T1)/z)-round((x-q.T1)/((m-q.T1)/z)))*(m-q.T1)/z<.3]; l='%.3f,%s,%.1f,%s'%(x,u.strftime('%Y-%m-%d %H:%M'),e,' '.join(map(str,o))); print(l); f.write(l+'\n')
