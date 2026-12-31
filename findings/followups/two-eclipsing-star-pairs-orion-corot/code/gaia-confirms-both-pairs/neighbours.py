"""Gaia brightness of Star B's neighbours at the two eclipses (python3 neighbours.py)"""
import csv,glob,numpy as np
P,T0=7.058593,2460498.889
for f in sorted(glob.glob('d/ep_33191*')):
    R=[r for r in csv.DictReader(open(f)) if r['g_mag']]; t=np.array([float(r['g_obs_time']) for r in R])+2455197.5; m=np.array([float(r['g_mag']) for r in R]); e=1.0857/np.array([float(r['g_flux_over_error']) for r in R]); p=((t-T0)/P+.25)%1-.25; d=m-np.median(m)
    a=np.abs(p+.001)<.02; b=np.abs(p-.532)<.02; o=~a&~b
    print(f[8:-4],'G %.2f n %d scatter %.4f err %.4f'%(np.median(m),len(m),1.4826*np.median(np.abs(d[o])),np.median(e)),'| main:',' '.join('%.4f:%+.3f'%x for x in sorted(zip(p[a],d[a]))),'| second:',' '.join('%.4f:%+.3f'%x for x in sorted(zip(p[b],d[b]))),'| faintest:',' '.join('%.3f:%+.3f'%(p[i],d[i]) for i in np.argsort(-d)[:4]))
