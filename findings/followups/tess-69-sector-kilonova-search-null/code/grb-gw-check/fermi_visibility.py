import sys,csv,requests,io,re,numpy as np,json
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.time import Time
B="https://nasa-heasarc.s3.amazonaws.com/";S=requests.Session();S.mount("https://",requests.adapters.HTTPAdapter(pool_maxsize=16,max_retries=3))
DR={"J0312-1030","J1153+4327","J2103-3926"};ev=[(r["name"],float(r["peak_btjd"])+56999.5,10 if r["shape"]=="slower" else 5,float(r["ra_deg"]),float(r["dec_deg"])) for r in csv.DictReader(open(sys.argv[1])) if r["name"] not in DR]
def day(d):
    t=Time(d,format="mjd").datetime;p=f"fermi/data/gbm/daily/{t:%Y/%m/%d}/current/glg_poshist"
    k=re.findall(r"<Key>([^<]+)",S.get(B,params={"list-type":2,"prefix":p},timeout=60).text)
    if not k:return d,None
    h=fits.open(io.BytesIO(S.get(B+k[-1],timeout=90).content))[1].data[::20]
    return d,(51910+(h["SCLK_UTC"]-5)/86400,np.c_[h["POS_X"],h["POS_Y"],h["POS_Z"]],h["FLAGS"])
days=sorted({d for e in ev for d in range(int(e[1]-e[2]),int(e[1]+.5)+1)})
with ThreadPoolExecutor(12) as ex:P=dict(ex.map(day,days))
def gw(e):
    a,b=e[1]-e[2],e[1]+.5;R={}
    g=[Time(x,format="mjd").gps for x in(a,b)]
    run=[r for r in(("O3a",58574.6,58757.7),("O3b",58788.6,58935.7),("O4a",60088,60326),("O4b",60410,60703),("O4c",60703,60998)) if a<r[2] and b>r[1]]
    if not run:return "kein Messlauf"
    seg={}
    for D in("H1","L1","V1"):
        for rel in("_4KHZ_R1","_4KHZ_R2"):
            r=S.get(f"https://gwosc.org/timeline/segments/json/{run[0][0]}{rel}/{D}_DATA/{int(g[0])}/{int(g[1]-g[0])}/",timeout=60)
            if r.status_code==200:
                try:seg[D]=r.json()["segments"];break
                except Exception:pass
    if not seg:return run[0][0]+": keine Segmentdaten"
    t=np.arange(g[0],g[1],60);n=sum(np.any([(t>=s[0])&(t<s[1]) for s in v],0).astype(int) if v else 0*t.astype(int) for v in seg.values())
    return run[0][0],{D:round(sum(s[1]-s[0] for s in v)/(g[1]-g[0]),3) for D,v in seg.items()},"mind. 2:",round(float((n>=2).mean()),3)
with ThreadPoolExecutor(5) as ex:GWs=list(ex.map(gw,ev))
O={}
for e,w in zip(ev,GWs):
    vis=tot=0;miss=[]
    n=[np.cos(np.radians(e[4]))*np.cos(np.radians(e[3])),np.cos(np.radians(e[4]))*np.sin(np.radians(e[3])),np.sin(np.radians(e[4]))]
    for d in range(int(e[1]-e[2]),int(e[1]+.5)+1):
        if P[d] is None: miss.append(d);continue
        t,x,f=P[d];m=(t>=e[1]-e[2])&(t<=e[1]+.5);t,x,f=t[m],x[m],f[m];r=np.linalg.norm(x,axis=1)
        ang=np.degrees(np.arccos(-(x@n)/r));vis+=((ang>np.degrees(np.arcsin(6378e3/r)))&((f&2)==0)).sum()
    fr=vis*20/((e[2]+.5)*86400);O[e[0]]=dict(gbm=round(float(fr),3),gbm_missing_days=miss,gw=w);print(e[0],Time(e[1],format="mjd").iso[:16],O[e[0]])
json.dump(O,open("/tmp/work/vis.json","w"))
