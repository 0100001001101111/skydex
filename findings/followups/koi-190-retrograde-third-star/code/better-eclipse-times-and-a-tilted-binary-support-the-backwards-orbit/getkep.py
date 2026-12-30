"""Kepler light curves (long and short cadence) of KIC 5771719"""
import requests,re,os
from concurrent.futures import ThreadPoolExecutor as T
B='https://archive.stsci.edu/missions/kepler/lightcurves/0057/005771719/'
L=sorted(set(re.findall(r'kplr005771719-\d+_[ls]lc\.fits',requests.get(B,timeout=40).text)))
def g(f):
    if not os.path.exists('kep/'+f): open('kep/'+f,'wb').write(requests.get(B+f,timeout=90).content)
with T(6) as p: list(p.map(g,L))
print(len(L),sum('llc' in f for f in L),'long',sum('slc' in f for f in L),'short')
