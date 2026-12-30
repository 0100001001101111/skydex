import pandas as pd,requests,os
from concurrent.futures import ThreadPoolExecutor as T
E=pd.read_csv('ebs.csv'); U='https://mast.stsci.edu/tesscut/api/v0.1/'
def sec(r): return r.name,[(int(x['sector']),x['camera'],x['ccd']) for x in requests.get(U+f'sector?ra={r.ra}&dec={r.dec}',timeout=60).json()['results']]
def g(a):
    n,ra,de,s=a; o=f'tc/{n}_{s}.zip'
    if os.path.exists(o): return 0
    b=requests.get(U+f'astrocut?ra={ra}&dec={de}&y=11&x=11&sector={s}',timeout=100).content
    if b[:2]==b'PK': open(o,'wb').write(b); return 1
    return -1
with T(6) as p:
    R=[r._replace(Index=0) for r in E.itertuples()]; S={r.name:sec(r)[1] for r in R}
    for k,v in S.items(): print(k,v)
    J=[(r.name,r.ra,r.dec,s) for r in R for s in ([x[0] for x in S[r.name] if x[0] in(43,44)][-1:]+[x[0] for x in S[r.name] if x[0] in(70,71)][-1:]+[1751]) if 1751 in [x[0] for x in S[r.name]]]; print(len(J),list(p.map(g,J)))
