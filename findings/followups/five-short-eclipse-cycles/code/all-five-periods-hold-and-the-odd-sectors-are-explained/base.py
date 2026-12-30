"""Shared: stars, the entry's clocks, Gaia readings (BTJD = BJD_TDB - 2457000)"""
import csv,numpy as np,warnings; warnings.filterwarnings('ignore')
CAT={r['source_id'][:4]:r for r in csv.DictReader(open('src/catalog.csv'))}
POS={k:(float(r['ra']),float(r['dec'])) for k,r in CAT.items()}; P={k:float(r['period_h'])*60 for k,r in CAT.items()}; T0={k:float(r['t0_btjd']) for k,r in CAT.items()}; WID={k:float(r['width_min']) for k,r in CAT.items()}; FIT={k:[int(x) for x in r['fit_sectors'].split(',')] for k,r in CAT.items()}
SEC={}
for l in open('sectors.txt'): a=l.split(); SEC.setdefault(a[0],[]).append(int(a[3]))
def dt(t,p,t0): p=p/1440; return ((t-t0+p/2)%p-p/2)*1440     # p in minutes, result in minutes
def gaia(k):
    R=[]
    for r in csv.DictReader(open(f'ep/g_{k}.csv')):
        try: R.append((float(r['g_obs_time'])-1802.5,float(r['g_flux']),float(r['g_flux_error']),float(r['bp_flux'] or 'nan'),float(r['rp_flux'] or 'nan')))
        except ValueError: pass
    a=np.array(R); a=a[np.argsort(a[:,0])]; m=np.nanmedian(a,0); a[:,1]/=m[1]; a[:,2]/=m[1]; a[:,3]/=m[3]; a[:,4]/=m[4]; return a
