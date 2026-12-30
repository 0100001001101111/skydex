"""Data of every star with a published Gaia DR3 spectrum in the four bulk files (asked by range of catalogue number)"""
from concurrent.futures import ThreadPoolExecutor as T
from tap import tap
F=dict(A=(228350,228485),B=(50655,50902),C=(678085,678151),D=(606842,606864)); u=2**35*4**4
Q="select g.source_id,g.ra,g.dec,g.parallax,g.parallax_error,g.phot_g_mean_mag as gm,g.phot_bp_mean_mag as bp,g.phot_rp_mean_mag as rp,g.ruwe,g.teff_gspphot as t,g.logg_gspphot as lg,g.mh_gspphot as mh,g.ag_gspphot as ag,g.phot_bp_rp_excess_factor as ex,g.phot_variable_flag as v from gaiadr3.gaia_source g where g.has_xp_sampled='t' and g.source_id between %d and %d"
if __name__=='__main__':
    with T(4) as p: print(list(p.map(lambda k:tap(Q%(F[k][0]*u,(F[k][1]+1)*u-1),f'pool_{k}.csv',limit=100),F)))
