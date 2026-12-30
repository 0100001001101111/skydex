# raw TESS image cutouts (11 x 11 pixels) of the sectors used by the entry and later ones
import requests,zipfile,io
from concurrent.futures import ThreadPoolExecutor
S=[int(x['sector']) for x in requests.get('https://mast.stsci.edu/tesscut/api/v0.1/sector',params=dict(ra=317.23957,dec=48.006746),timeout=60).json()['results']]; print(S,flush=True)
def go(s):
    for _ in range(3):
        try:
            r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=317.23957,dec=48.006746,x=11,y=11,sector=s),timeout=100); z=zipfile.ZipFile(io.BytesIO(r.content)); [open('tess/'+f'{s}.fits','wb').write(z.read(n)) for n in z.namelist()[:1]]; return s,'ok'
        except Exception as x: e=repr(x)[:80]
    return s,e
with ThreadPoolExecutor(4) as p: print(list(p.map(go,S)))
