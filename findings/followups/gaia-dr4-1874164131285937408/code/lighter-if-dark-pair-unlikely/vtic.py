"""TIC numbers from VizieR (TIC 8.2)"""
import requests,csv
from concurrent.futures import ThreadPoolExecutor
G=[r for r in csv.DictReader(open('g4.csv')) if r['source_id'].isdigit()]
def f(r):
    for _ in range(2):
        try:
            x=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'IV/39/tic82','-c':f"{r['ra']} {float(r['dec']):+}",'-c.rs':'4','-out':'TIC,GAIA,Tmag,Kmag,Teff'},timeout=40).text
            L=[l.split('\t') for l in x.splitlines() if l and l[0]!='#'];L=[l for l in L if l[0].strip().isdigit() and l[2].strip()]
            L.sort(key=lambda l:float(l[2]));return [r['source_id']]+[a.strip() for a in L[0]]
        except Exception as e:q=repr(e)[:60]
    return [r['source_id'],q]
w=csv.writer(open('tic.csv','w'));w.writerow('source_id,tic,dr2,T,K,teff'.split(','))
with ThreadPoolExecutor(6) as t:
    for o in t.map(f,G):w.writerow(o);print(*o)
