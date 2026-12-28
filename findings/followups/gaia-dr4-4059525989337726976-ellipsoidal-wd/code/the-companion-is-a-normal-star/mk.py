"""entry.csv for con.py: K brightness and second temperature from the TESS input catalog, dust from Gaia"""
import csv
G={r['source_id']:r for r in csv.DictReader(l for k,l in enumerate(open('g4.csv')) if k==0 or not l.startswith('solution_id'))}
w=csv.writer(open('entry.csv','w'));w.writerow(['gaia_dr4_source_id','K_mag','teff_sed_K','ebv'])
for r in csv.DictReader(open('tic.csv')):w.writerow([r['source_id'],r['K'],r['teff'],float(G[r['source_id']]['ag'])/2.5])
