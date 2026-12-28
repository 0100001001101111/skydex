"""Quiet comparison stars: same brightness, within 2 degrees, no orbit in Gaia DR4."""
import csv,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
from tap import tap
from jf import S as S0
S={k:S0[k] for k in ('imp','kd','k2')}
def one(k):
    i=S[k][0];g=next(r for r in csv.DictReader(open('g4.csv')) if r['source_id']==i);G=float(g['phot_g_mean_mag'])
    q=f"SELECT TOP 40 source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,parallax,radial_velocity FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{g['ra']},{g['dec']},2)) AND phot_g_mean_mag BETWEEN {G-.5} AND {G+.5} AND bp_rp BETWEEN 0.9 AND 2.2 AND ruwe<1.15 ORDER BY random_index"
    import os
    if os.path.exists(f'nb_{k}.csv'):return k,'have'
    return k,tap(q,f'nb_{k}.csv')
with T(6) as t:print(list(t.map(one,S)))
J=[(k,r['source_id']) for k in S for r in csv.DictReader(open(f'nb_{k}.csv'))];print(len(J))
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+"
def get(a):
    import os
    f=f'nb/{a[0]}_{a[1]}.csv'
    if os.path.exists(f) and os.path.getsize(f)>9000:return 0
    return subprocess.run(['curl','-s','-m','60','-o',f'nb/{a[0]}_{a[1]}.csv',D+a[1]]).returncode
with T(9) as t:print(sum(x!=0 for x in t.map(get,J)),'failed')
