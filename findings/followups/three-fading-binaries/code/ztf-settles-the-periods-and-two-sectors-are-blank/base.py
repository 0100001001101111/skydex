"""Shared helpers: times in BJD_TDB-2457000 (BTJD)"""
import csv,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u
PAL=EarthLocation.from_geodetic(-116.8630,33.3560,1712)
POS={'9893':(112.0802469,56.9201268),'5185':(42.1734161,-4.5180816),'1854':(318.2144071,32.6326259)}
def btjd(jd_utc,k,exp=30.):
    t=Time(np.atleast_1d(jd_utc)+exp/2/86400,format='jd',scale='utc',location=PAL); c=SkyCoord(*POS[k],unit='deg'); return (t.tdb+t.light_travel_time(c)).jd-2457000
def gaia(k): 
    r=[x for x in csv.DictReader(open('src/gaia.csv')) if x['source_id'].startswith(k)]; return np.array([[float(x['btjd']),float(x['dG']),float(x['err'])] for x in r])
def ztf(k,allflags=False):
    r=[x for x in csv.DictReader(open(f'ep/z_{k}.csv')) if allflags or int(x['catflags'])==0]; med={}
    for f in set((x['oid']) for x in r): med[f]=np.median([float(x['mag']) for x in r if x['oid']==f])
    t=btjd(np.array([float(x['mjd']) for x in r])+2400000.5,k); return t,np.array([float(x['mag'])-med[x['oid']] for x in r]),np.array([float(x['magerr']) for x in r]),np.array([x['filtercode'] for x in r]),np.array([int(x['catflags']) for x in r])
def tess(k,s): return np.loadtxt(f'src/{k}_s{s}.csv',delimiter=',',skiprows=1).T
def dt(t,p,t0): return ((t-t0+p/2)%p-p/2)*1440
