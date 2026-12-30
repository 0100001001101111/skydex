# how many orbits of the entry are on Wentao Li's list of orbits refuted by velocities, by companion mass and eccentricity
import csv,glob
bad={}
for f in('refuted','refuted_wider'):
    for r in csv.DictReader(open(f'li/{f}.csv')): bad[r.get('gaia_dr4_source_id') or r.get('source_id')]=f
ok={r['gaia_dr4_source_id'] for r in csv.DictReader(open('li/dark_companions.csv'))}
for name,f in(('strict','strict_list'),('looser','looser_orbits')):
    R=list(csv.DictReader(open(f'src/{f}.csv')))
    for a,b in((0,.8),(.85,2.5),(2.5,99)):
        for e0,e1 in((0,.5),(.5,1)):
            G=[r for r in R if a<=float(r['dark_mass'])<b and e0<=float(r['eccentricity'])<e1]; B=[r for r in G if r['source_id'] in bad]
            print(name,f'{a}-{b} Suns, eccentricity {e0}-{e1}: {len(G)} orbits, refuted {len(B)}, confirmed dark {sum(r["source_id"] in ok for r in G)}; third stars {sum(bool(r["third_star_id"]) for r in G)}, beside refuted {sum(bool(r["third_star_id"]) for r in B)}')
