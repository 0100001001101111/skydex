"""Gaia DR4 3082412751767070720: the single dips in TESS, next to eight other stars at the same times, and the brighter stars nearby"""
import glob,re,math,csv,numpy as np
from ecl import lc
A=sorted({re.search(r'-0*(\d+)_tess',f)[1] for f in glob.glob('t/*')})
for tic in A:
    if tic not in('25796454','123192192','25800080','25800046','25800035','25873213','25795725','25795767','123192220'):continue
    o=[]
    for s,t,y in lc(tic):
        for sec,tm in((7,1511.75),(61,2981.8),(88,3711.6)):
            if s==sec:q=abs(t-tm)<.12;o.append('S%d %d ppm (noise %d)'%(s,np.median(y[q]),1.48*np.median(abs(y))))
    print(tic,'target' if tic=='25796454' else 'neighbour',' | '.join(o))
for r in csv.DictReader(open('nb.csv')):
    d=3600*math.hypot((float(r['ra'])-118.99149)*math.cos(math.radians(.878)),float(r['dec'])+.877804);print('Gaia star %s G %.2f at %.0f arcsec'%(r['source_id'],float(r['phot_g_mean_mag']),d))
