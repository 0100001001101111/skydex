"""Shared: star, the entry's clock, Gaia readings (BTJD = BJD_TDB - 2457000)"""
import csv,numpy as np,warnings; warnings.filterwarnings('ignore')
POS={'4871':(68.22691157841295,-32.887094504111616)}; P={'4871':46.62377156621717*60}; T0={'4871':4240.449905651647}; WID={'4871':37.7}; SEC={'4871':[4,5,31,32,98,106,107,108]}; PG=1440/0.48787664290308286
def dt(t,p,t0): p=p/1440; return ((t-t0+p/2)%p-p/2)*1440
def gaia(k):
    R=[]
    for r in csv.DictReader(open(f'ep/g_{k}.csv')):
        try: R.append((float(r['g_obs_time'])-1802.5,float(r['g_flux']),float(r['g_flux_error']),float(r['bp_flux'] or 'nan'),float(r['rp_flux'] or 'nan')))
        except ValueError: pass
    a=np.array(R); a=a[np.argsort(a[:,0])]; m=np.nanmedian(a,0); a[:,1]/=m[1]; a[:,2]/=m[1]; a[:,3]/=m[3]; a[:,4]/=m[4]; return a
