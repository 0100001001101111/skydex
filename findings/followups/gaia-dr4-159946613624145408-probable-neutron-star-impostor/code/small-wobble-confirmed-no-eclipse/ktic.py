"""TIC number and 2MASS brightness of each star -> tic.csv"""
import requests,json,csv
from concurrent.futures import ThreadPoolExecutor
G=[r for r in csv.DictReader(l for k,l in enumerate(open('g4.csv')) if k==0 or not l.startswith('solution_id'))]
def f(r):
    x=requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(dict(service='Mast.Catalogs.Tic.Cone',params=dict(ra=float(r['ra']),dec=float(r['dec']),radius=.0012),format='json'))},timeout=90).json()['data'];x=[y for y in x if y['Kmag']];x.sort(key=lambda y:y['Tmag']);y=x[0];return r['source_id'],y['ID'],y['Kmag'],y['Teff'],y['ra'],y['dec'],y['GAIA']
w=csv.writer(open('tic.csv','w'));w.writerow('source_id,tic,K,teff,ra,dec,dr2'.split(','))
with ThreadPoolExecutor(5) as t:
    for o in t.map(f,G):w.writerow(o);print(*o)
