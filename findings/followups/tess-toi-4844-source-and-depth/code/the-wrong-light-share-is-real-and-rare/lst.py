"""Names of all two-minute light curve files of a sector in the public TESS bucket. usage: lst.py SECTOR"""
import sys,re,requests
from concurrent.futures import ThreadPoolExecutor as T
s=int(sys.argv[1]); U='https://stpubdata.s3.amazonaws.com/'
def go(pre):
    o=[];tok=None
    while 1:
        p={'list-type':'2','prefix':pre}; 
        if tok: p['continuation-token']=tok
        for _ in range(4):
            r=requests.get(U,params=p,timeout=60)
            if r.ok: break
        o+=re.findall(r'<Key>([^<]*s_lc\.fits)</Key>',r.text); m=re.search('<NextContinuationToken>([^<]*)<',r.text)
        if not m: return o
        tok=m.group(1)
def sub(pre): return re.findall('<CommonPrefixes><Prefix>([^<]*)<',requests.get(U,params={'list-type':'2','prefix':pre,'delimiter':'/'},timeout=60).text)
b='tess/public/tid/s%04d/'%s; L=[y for x in sub(b) for y in sub(x)]
with T(24) as p: K=sorted(sum(p.map(go,L),[]))
open('keys_%d.txt'%s,'w').write('\n'.join(K)+'\n'); print(s,len(L),len(K))
