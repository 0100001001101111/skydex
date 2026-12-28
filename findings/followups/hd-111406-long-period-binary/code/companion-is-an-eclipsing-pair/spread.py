"""How much the predicted eclipse time of 2027 May changes between fits that all agree with the data"""
from tri import *
y=lambda t:2000+(t+2457000-2451545)/365.25-2017.5
x0=np.load('x29.npy');o=[]
for M1,M2 in((2.9,None),(2.5,None),(3.5,None),(2.9,2.4),(2.9,3.0),(2.9,3.2),(3.3,2.6),(3.3,3.2)):
    d=loadt();z=np.load('x.npy');d['ja'],d['jv']=z[9],z[10];fix={7:M1};fix.update({6:M2} if M2 else {});c,x=fitt3(d,[x0],fix=fix);p=etv(x[:7],d,M1)[1];N=1702;t=p[0]+N*p[1];t+=ltt(x[:7],np.array([y(2300+t/86400)]),M1)[0];o.append(t/60);print(M1,x[6].round(2),'chi2 %.1f'%c,'cycle',N,'BTJD %.4f'%(2300+t/86400))
print('range %.1f min'%np.ptp(o))
