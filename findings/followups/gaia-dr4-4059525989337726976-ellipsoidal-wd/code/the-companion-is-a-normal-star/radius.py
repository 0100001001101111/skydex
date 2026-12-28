"""Radius of a giant from its 2MASS K brightness and Gaia distance. K light depends little on temperature and dust. BC_K: Bessell, Castelli & Plez 1998, giants."""
import numpy as np
def rk(K,plx,T,AG):
    """plx: corrected parallax in mas"""
    BC=np.interp(T,[3600,3800,4000,4250,4500,4750,5000,5250],[2.95,2.82,2.68,2.48,2.29,2.10,1.92,1.74]);Mb=K-.13*AG+5*np.log10(plx/100)+BC;return np.sqrt(10**(-.4*(Mb-4.74)))*(5772/T)**2
if __name__=='__main__':
    import csv
    E={r['gaia_dr4_source_id']:r for r in csv.DictReader(open('entry.csv'))}
    for r in csv.DictReader(l for k,l in enumerate(open('g4.csv')) if k==0 or not l.startswith('solution_id')):
        e=E[r['source_id']];w=float(r['parallax'])-float(r['tentative_parallax_bias']);T,A=float(r['teff']),float(r['ag']);T2,A2=float(e['teff_sed_K']),2.5*float(e['ebv'])
        print(r['source_id'],e['tic_id'],'corrected parallax %.3f (distance %.2f kpc; entry %s)'%(w,1/w,e['d_kpc']),'R: Gaia T %.0f %.1f; entry T %.0f %.1f; entry R %s'%(T,rk(float(e['K_mag']),w,T,A),T2,rk(float(e['K_mag']),w,T2,A2),e['r1_sed_rsun']))
