"""Masses again with the eclipse errors made as large as the planted tests show (x1.4), for the three sets of times; and the light share of the pair."""
from triple import *
x0=np.load('x.npy');Z=[]
for n,kw in(('wide aperture',{}),('narrow aperture',dict(src='a_cut_1.6')),('QLP without 14,15',dict(src='a_qlp_0',skip=(14,15)))):
    d=get(**kw);d['ja'],d['jv']=x0[9:];d['se']=d['se']*1.4;b=fit(d,[x0[:9]]);e=err(b);x=b[1];J=b[2];C=np.linalg.inv(J.T@J);r=x[7]/x[6];gr=np.array([-x[7]/x[6]**2,1/x[6]]);er=np.sqrt(gr@C[6:8,6:8]@gr);F=(1-x[8])*x[6]/(x[6]+x[7]);print('%-18s pair %.2f+-%.2f giant %.2f+-%.2f ratio giant/pair %.3f+-%.3f light share of the pair %.3f+-%.3f'%(n,x[6],e[6],x[7],e[7],r,er,F,e[8]*x[6]/(x[6]+x[7])));Z.append((x[6],e[6],x[7],e[7],r,er))
d=get();d['ja'],d['jv']=x0[9:];d['se']=d['se']*1.4;b=fit(d,[x0[:9]])
for M1 in(1.2,1.4,1.69,2.06,2.4):print('giant fixed at %.2f: chi2 %+.1f, pair %.2f'%(M1,*(lambda q:(q[0]-b[0],q[1][6]))(fit(d,[b[1]],fix={7:M1}))))
for M1,M2 in((2.06,2.55),(1.2,2.0)):print('giant %.2f and pair %.2f: chi2 %+.1f'%(M1,M2,fit(d,[b[1]],fix={7:M1,6:M2})[0]-b[0]))
# next checks: delay at future dates
P=etv(b[1][:7],d,b[1][7])[1]
for t in np.arange(4400,5700,100):print('BTJD %d delay %+.1f min'%(t,ltt(b[1][:7],2000+(t+2457000-2451545)/365.25-2017.5,b[1][7])[0]/60),end='; ')
