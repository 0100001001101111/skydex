"""TESS image cutouts (11 x 11 pixels) of all sectors"""
import requests,os
from concurrent.futures import ThreadPoolExecutor as T
S=[14,15,16,17,18,19,20,21,22,23,24,25,26,41,47,48,49,51,52,53,54,55,56,57,58,59,60,73,75,76,77,78,79,80,81,83,84,85,86]
def g(s):
    o=f'tc/T_{s}.zip'
    for _ in range(3):
        if os.path.exists(o): return s
        try:
            b=requests.get(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=268.207743&dec=68.454981&y=11&x=11&sector={s}',timeout=100).content
            if b[:2]==b'PK': open(o,'wb').write(b)
        except Exception: pass
with T(8) as p: print([s for s,r in zip(S,p.map(g,S)) if r is None])
