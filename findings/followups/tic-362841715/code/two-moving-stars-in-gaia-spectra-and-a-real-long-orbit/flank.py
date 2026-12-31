"""Gaia brightness inside the eclipses against the TESS eclipse shape on a steady clock."""
import csv,numpy as np
from times import light,trap,EV,seg,one
SH={'A':(.155,2.1,.05),'B':(.125,1.8,.2)};D=np.loadtxt('times.csv',delimiter=',',skiprows=1);e=np.hypot(D[:,4],1.5/1440);A=np.c_[np.ones(9),D[:,2],D[:,1]]
q=np.linalg.lstsq(A/e[:,None],D[:,3]/e,rcond=None)[0];C=np.linalg.inv((A/e[:,None]).T@(A/e[:,None]))
R=[(float(r['g_obs_time'])-1802.5,float(r['g_flux']),float(r['g_flux_error'])) for r in csv.DictReader(open('d/EPOCH_PHOTOMETRY_5946634872788140416.csv')) if r['g_flux']];R=np.array(R);R[:,1:]/=np.median(R[:,1])
P=[]
for kd,o in(('A',0),('B',1)):
    d=(R[:,0]-q[0]-o*q[2]+q[1]/2)%q[1]-q[1]/2
    for j in np.where(abs(d)<.33)[0]:
        n=round((R[j,0]-q[0]-o*q[2]-d[j])/q[1]);v=np.array([1,n,o]);P.append((kd,n,R[j,0],d[j]*24,R[j,1],R[j,2],trap(d[j],*SH[kd]),(v@C@v)**.5*1440))
for p in P:print('%s %d BTJD %.3f  %.2f h from middle, light %.4f +- %.4f, shape %.3f; clock error %.1f min; full depth %.3f'%(*p,(1-p[4])/max(p[6],1e-3)))
print('outside eclipse scatter',1.48*np.median(abs(R[:,1]-1)),q)
