"""TESS image cutouts (11 x 11 pixels)"""
import requests,os
from concurrent.futures import ThreadPoolExecutor as T
def g(s):
    o=f'tc/{s}.zip'
    for _ in range(2):
        if os.path.exists(o) and os.path.getsize(o)>1e5: return s
        try:
            b=requests.get(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=284.648884&dec=41.014963&y=11&x=11&sector={s}',timeout=90).content
            if b[:2]==b'PK': open(o,'wb').write(b)
        except Exception as e: print(s,e)
if __name__=='__main__':
    with T(6) as p: print(list(p.map(g,(14,26,40,41,53,54,74,80,81))))
