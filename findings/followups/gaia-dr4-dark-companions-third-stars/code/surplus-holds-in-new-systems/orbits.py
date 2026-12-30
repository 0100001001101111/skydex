# all Gaia DR4 orbits on the sky (with a size) closer than 500 pc, in slices of source_id
import os,sys,time
from concurrent.futures import ThreadPoolExecutor
from tap import tap
Q="SELECT o.source_id,o.solution_type,o.significance,o.flags,o.ra,o.dec,o.parallax,o.parallax_error,o.pmra,o.pmra_error,o.pmdec,o.pmdec_error,o.period,o.period_error,o.eccentricity,o.eccentricity_error,o.inclination,o.semi_major_axis AS a0,o.semi_major_axis_error AS ea0,s.phot_g_mean_mag AS g,s.bp_rp,s.b FROM gaiadr4.nss_two_body_orbit AS o JOIN gaiadr4.gaia_source AS s ON s.source_id=o.source_id WHERE o.source_id BETWEEN %d AND %d AND o.semi_major_axis IS NOT NULL AND o.parallax>2"
W=10**17
def go(i):
    f=f'orb/s{i:02d}.csv'
    for _ in range(5):
        if os.path.exists(f) and open(f).readline().startswith('source_id'): return 0
        try: tap(Q%(i*W,(i+1)*W-1),f,limit=240)
        except Exception as x: print(i,repr(x)[:80],flush=True)
        time.sleep(3)
    print('failed',i,flush=True); return 1
with ThreadPoolExecutor(3) as p: print('failed',sum(p.map(go,range(70))),flush=True)
