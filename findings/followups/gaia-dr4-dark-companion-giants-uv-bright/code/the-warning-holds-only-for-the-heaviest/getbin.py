"""All bright Gaia DR4 giants with a combined position + speed orbit, in parts by sky position."""
import sys
from tap import tap
from multiprocessing.pool import ThreadPool
N=8;T=6917529027641081856
def go(k):
    a,b=T*k//N,T*(k+1)//N
    return tap(f"select n.source_id,g.ra,g.dec,g.b,n.parallax,n.parallax_error,g.phot_g_mean_mag,g.bp_rp,n.pmra,n.pmdec,n.period,n.eccentricity,n.inclination,n.inclination_error,n.semi_major_axis,n.semi_major_axis_error,n.semi_amplitude_primary,n.semi_amplitude_primary_error,n.significance,n.gof from gaiadr4.nss_two_body_orbit n join gaiadr4.gaia_source g on g.source_id=n.source_id where n.source_id between {a} and {b} and g.source_id between {a} and {b} and n.solution_type='AstroSpectroSB1' and n.period between 100 and 3000 and n.parallax>0.2 and g.phot_g_mean_mag<12 and g.bp_rp between 0.95 and 2",f'bin{k}.csv',100)
print(ThreadPool(4).map(go,[int(x) for x in sys.argv[1:]]or range(N)))
