"""Data and models: Gaia speeds, Gaia single-pass positions with the pull of the 17.4 mag neighbour (0.692 arcsec, position angle 243.9 deg, own motion from DR4)."""
import numpy as np,pandas as pd
from orbit import _arr
from scipy.optimize import least_squares
r=pd.read_csv('gp/rv.csv'); r=r[(r.rv_validity_flag.astype(str)=='True')&r.radial_velocity.notna()]; tv=r.obs_time_rv.values+2455197.5-2457900; v=r.radial_velocity.values; ev=r.raw_radial_velocity_error.values
if tv.mean()<-3000 or tv.mean()>3000: raise SystemExit('time')
a=pd.read_csv('gp/ast.csv'); o=[]
for q in a.itertuples():
    y,s,t,p=[_arr(getattr(q,k))[1:10] for k in('centroid_pos_al','centroid_pos_error_al','obs_time_tcb','scan_pos_angle')]; k=np.isfinite(y)&(s>0)
    if k.sum()<4: continue
    y,s,t,p=y[k],s[k],t[k],np.radians(p[k]); m=np.median(y); sd=max(1.4826*np.median(abs(y-m)),.05); g=abs(y-m)<5*sd; w=1/s[g]**2; mu=(w*y[g]).sum()/w.sum(); inf=max(1,np.sqrt((w*(y[g]-mu)**2).sum()/max(g.sum()-1,1)))
    o.append((t[g].mean()/86400e9+q.obs_time_bary_corr/86400e9+2455197.5-2457900,mu,inf/np.sqrt(w.sum()),np.arctan2(np.sin(p[g]).mean(),np.cos(p[g]).mean()),q.parallax_factor_al,str(q.blended)=='True'))
ta,ya,ea,ps,pf,bl=np.array(sorted(o)).T; bl=bl>.5; S,C=np.sin(ps),np.cos(ps)
tr=(ta+2457900-2457936.875)/365.25; dx=692.014*np.sin(np.radians(243.8844))+(-4.991649+.967668)*tr; dy=692.014*np.cos(np.radians(243.8844))+(-10.515143-.288851)*tr; eta=dx*S+dy*C   # along-scan distance of the neighbour in mas
def kep(t,P,e,Tp):
    M=2*np.pi*(t-Tp)/P; E=M+e*np.sin(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def rv(p,t=None): # P K g ec es Tp-phase
    t=tv if t is None else t; P,K,g,h,k,ph=p; e=min(np.hypot(h,k),.97); w=np.arctan2(k,h); E=kep(t,P,e,ph*P); f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return g+K*(np.cos(f+w)+e*np.cos(w))
def fm(P,K,e): return 1.0361e-7*K**3*P*(1-e*e)**1.5
