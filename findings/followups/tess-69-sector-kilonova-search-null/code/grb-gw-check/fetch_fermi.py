import re,os,sys,time,requests
from concurrent.futures import ThreadPoolExecutor
B="https://nasa-heasarc.s3.amazonaws.com/"; O="/tmp/dl/gbm/"
S=requests.Session(); S.mount("https://",requests.adapters.HTTPAdapter(pool_maxsize=24,max_retries=3))
def ls(p,d=""):
    out=[];tok=None
    while 1:
        q={"list-type":2,"prefix":p,"max-keys":1000}
        if d:q["delimiter"]=d
        if tok:q["continuation-token"]=tok
        t=S.get(B,params=q,timeout=60).text
        out+=re.findall(r"<Prefix>([^<]+)</Prefix></CommonPrefixes>",t) if d else re.findall(r"<Key>([^<]+)",t)
        m=re.search(r"<NextContinuationToken>([^<]+)",t)
        if not m:return out
        tok=m[1]
def one(p):
    bn=p.strip("/").split("/")[-1]; ks=ls(p+"current/glg_healpix")+ls(p+"current/glg_bcat")+ls(p+"current/glg_tcat"); r=[bn,0,0,0]
    for i,(k,d) in enumerate((("healpix","hp"),("bcat","bc"),("tcat","bc"))):
        kk=sorted(x for x in ks if "glg_"+k in x and x.endswith((".fit",".fits")))
        if kk:
            f=O+d+"/"+bn+"_"+k+".fit"
            if not os.path.exists(f):
                c=S.get(B+kk[-1],timeout=90); c.raise_for_status(); open(f+".t","wb").write(c.content); os.rename(f+".t",f)
            r[i+1]=1
    return r
ps=[]
for y in range(2017,2027): ps+=ls(f"fermi/data/gbm/bursts/{y}/","/")
ps=[p for p in ps if "/bn" in p and p.split("/bn")[1][:6]>="170801"]
def safe(p):
    try:return one(p)
    except Exception as e:return [p,"ERR",str(e)[:80],0]
with ThreadPoolExecutor(20) as ex: R=list(ex.map(safe,ps))
import csv; csv.writer(open(O+"index.csv","w")).writerows(R)
print(len(R),"hp",sum(r[1]==1 for r in R),"bcat",sum(r[2]==1 for r in R),"tcat",sum(r[3]==1 for r in R),"err",sum(r[1]=="ERR" for r in R))
