# TOI-5633.01: the entry takes a third of the ExoFOP period. Depth of the transits by their number modulo 3; and every transit
from all import *
C={c['object_name']:c for c in A}
c=C['TOI-5633.01']; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; t,y,e,s=star(c['tic'],dur); w=1/e**2; u,D,W=events(t,y,w,P,t0,dur)
E0=[r for r in csv.DictReader(open('toi.csv')) if r['TOI']=='5633.01'][0]; n0=round((float(E0['Epoch (BJD)'])-t0)/P); print('ExoFOP epoch falls on entry transit',(float(E0['Epoch (BJD)'])-t0)/P)
for k in range(3): m=(u-n0)%3==k; print('transit number mod 3 =',k,'n',m.sum(),'depth %.0f +- %.0f'%((D*W)[m].sum()/W[m].sum(),W[m].sum()**-.5),[ '%d:%.0f+-%.0f'%(a,b,q**-.5) for a,b,q in zip(u[m],D[m],W[m])])
print(set(s.tolist()),E0['Comments'],E0['Depth (ppm)'])
