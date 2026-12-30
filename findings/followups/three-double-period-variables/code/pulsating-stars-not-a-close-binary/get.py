"""ZTF light curves, Gaia values and neighbours, TESS cutouts for the three stars"""
import requests,os,io,sys,time
from concurrent.futures import ThreadPoolExecutor as T
S={'4607':(267.076812,34.326106),'8588':(176.040792,60.508611),'4567':(258.40691817,21.93654692)}
def z(k):
    o='ztf_%s.csv'%k
    for _ in range(3):
        if os.path.exists(o): return
        r=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params=dict(POS='CIRCLE %.6f %.6f 0.00056'%S[k],BAD_CATFLAGS_MASK=32768,FORMAT='csv'),timeout=50)
        if r.text.startswith('oid'): open(o,'w').write(r.text)
def tc(a):
    k,s=a; o='tc/%s_%s.zip'%(k,s)
    for _ in range(3):
        if os.path.exists(o): return
        try:
            b=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=%f&dec=%f&y=11&x=11&sector=%s'%(*S[k],s),timeout=100).content
            if b[:2]==b'PK': open(o,'wb').write(b)
        except Exception as e: print(a,e)
L=[]
for k,(r,d) in S.items():
    q=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=%f&dec=%f'%(r,d),timeout=60).json()['results']; q=[int(x['sector']) for x in q]; print(k,q); L+=[(k,s) for s in q]
if 'ztf' in sys.argv:
    [z(k) for k in S]; sys.exit()
with T(6) as p: list(p.map(tc,L))
