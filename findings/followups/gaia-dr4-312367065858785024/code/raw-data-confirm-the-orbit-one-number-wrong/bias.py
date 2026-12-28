"""Companion mass from Gaia's published orbit, with the distance correction of the Gaia table and with the one in the entry of 312367065858785024"""
from raw import *
M={r['source_id']:r for r in csv.DictReader(open('mass.csv'))}
for r in csv.DictReader(open('orb.csv')):
    s=r['source_id'];z=float(G[s]['tentative_parallax_bias']);a,w,P,m1=float(r['semi_major_axis']),float(r['parallax']),float(r['period'])/365.25,float(M[s]['m1'])
    for nm,b in(('no correction',0.),('Gaia table %.4f'%z,z))+((('entry -0.0258',-.0258),) if s[0]=='3' else ()):f=(a/(w-b))**3/P**2;print(s,nm,'mass function %.3f companion %.3f'%(f,m2(f,m1)),'| Gaia mass table %.3f'%float(M[s]['m2']))
