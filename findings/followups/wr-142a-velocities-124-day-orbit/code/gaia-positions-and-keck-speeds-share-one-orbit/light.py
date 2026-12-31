"""Brightness on the 124.4-day clock: ZTF and Gaia."""
import csv,numpy as np
from collections import defaultdict
S=defaultdict(list)
for x in csv.DictReader(open('d/ztf.csv')):
    if int(x['catflags'])==0: S['ZTF '+x['filtercode']].append((float(x['mjd']),float(x['mag']),float(x['magerr']),x['oid']))
for x in csv.DictReader(open('d/EPOCH_PHOTOMETRY_2068434332539101056.csv')):
    if x['g_mag']:S['Gaia G'].append((float(x['g_obs_time'])+55197,float(x['g_mag']),.003,'g'))
for k,v in S.items():
    o=np.array([a[3] for a in v]);t=np.array([a[0] for a in v]);m=np.array([a[1] for a in v]);
    for u in set(o):m[o==u]-=np.median(m[o==u])
    b=np.floor(t);u=np.unique(b);T=np.array([t[b==a].mean() for a in u]);M=np.array([np.median(m[b==a]) for a in u]);s=1.48*np.median(abs(M));g=abs(M)<5*s;T,M=T[g],M[g]
    if len(T)<40:print(k,len(T),'nights, too few');continue
    def gain(P):
        x=(T-T.mean())/1000;f=2*np.pi*(T-57912)/P;A0=np.c_[np.ones(len(T)),x,x*x,x**3];A=np.c_[A0,np.cos(f),np.sin(f)];r=lambda a:((M-a@np.linalg.lstsq(a,M,rcond=None)[0])**2).sum();q=np.linalg.lstsq(A,M,rcond=None)[0];return len(T)*np.log(r(A0)/r(A)),np.hypot(*q[4:])
    F=1/np.arange(1/300,1/10,1/3000/5);G=np.array([gain(P)[0] for P in F]);g0=max(gain(P) for P in(124.,124.42,124.9));print(k,len(T),'nights, scatter %.3f mag; 124.4 d: gain %.1f swing %.4f mag; best %.1f at %.1f d; share of periods better %.2f; at 62.2 d %.1f'%(s,*g0,G.max(),F[G.argmax()],(G>g0[0]).mean(),gain(62.21)[0]))
