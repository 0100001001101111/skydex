"""HD 111406: clock of the pair (measured and expected) and coming eclipses"""
from tri import *
d=loadt();x=np.load('x29.npy');p=etv(x[:7],d,2.9)[1];P=p[1]/86400;T=2300+p[0]/86400
y=lambda t:2000+(t+2457000-2451545)/365.25-2017.5
o=(d['Te']-T-d['E']*P)*1440;tt=np.arange(1500,4900,40.);m=ltt(x[:7],y(tt),2.9)/60
w=open('points_obs.csv','w');w.write('year,min\n'+'\n'.join('%.3f,%.2f'%(2017.5+a,b) for a,b in zip(d['ty'],o))+'\n');w=open('points_mod.csv','w');w.write('year,min\n'+'\n'.join('%.3f,%.2f'%(2017.5+y(a),b) for a,b in zip(tt,m))+'\n')
print('pair: middle of the deep eclipse = %.4f + %.6f x N (BTJD) + clock shift'%(T,P));print('measured minus model (min)',np.round(o-ltt(x[:7],d['ty'],2.9)/60,2).tolist(),'errors',np.round(d['se']/60,2).tolist())
import datetime
rng=[]
for date in('2027-01-15','2027-03-01','2027-05-01','2027-07-01'):
    t0=(datetime.datetime.fromisoformat(date)-datetime.datetime(2000,1,1,12)).total_seconds()/86400+2451545-2457000;N=np.ceil((t0-T)/P);t=T+N*P;t=t+ltt(x[:7],np.array([y(t)]),2.9)[0]/86400;D=datetime.datetime(2000,1,1,12)+datetime.timedelta(days=float(t)+2457000-2451545);z=[]
    for l in open('triprof.txt'):pass
    print('deep eclipse after',date,': BTJD %.3f = %s UTC (solar-system centre time)'%(t,D.strftime('%Y-%m-%d %H:%M')))
