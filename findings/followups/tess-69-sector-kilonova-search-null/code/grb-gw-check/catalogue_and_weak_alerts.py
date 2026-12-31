import json,csv,sys,os,re,glob,numpy as np,requests
from concurrent.futures import ThreadPoolExecutor
from astropy.time import Time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import match as M
ev=[dict(name=r["name"],ra=float(r["ra_deg"]),dec=float(r["dec_deg"]),t=float(r["peak_btjd"])+56999.5,pre=10. if r["shape"]=="slower" else 5.) for r in csv.DictReader(open(sys.argv[1])) if r["name"] not in M.DROP]
W=json.load(open("/tmp/dl/gw/index.json"));al=np.array([w["t0"] for w in W])
j=json.load(open("/tmp/dl/gw/allevents.json"))["events"]
print("== Katalogereignisse ohne GraceDB-Alarm, im Fenster")
for k,v in j.items():
    m=Time(v["GPS"],format="gps").utc.mjd
    for e in ev:
        a,b=M.win(e)
        if a<=m<=b: print(e["name"],k,v["catalog.shortName"],round(m-e["t"],2),"m2",v["mass_2_source"],"p",v["p_astro"],"D",v["luminosity_distance"],"GraceDB" if abs(al-v["GPS"]).min()<2 else "NEU")
print("== schwache Alarme")
E=json.load(open("/tmp/dl/gw/superevents.json"));S=requests.Session();S.mount("https://",requests.adapters.HTTPAdapter(max_retries=3));sel=[]
ids={w["id"] for w in W}
for x in E:
    if x["superevent_id"] in ids or "ADVNO" in x["labels"]:continue
    m=Time(x["t_0"],format="gps").utc.mjd
    for i,e in enumerate(ev):
        a,b=M.win(e)
        if a<=m<=b: sel.append((i,x,m))
print("im Fenster:",len(sel))
B="https://gracedb.ligo.org/api/superevents/"
def one(q):
    i,x,m=q;s=x["superevent_id"];r=dict(id=s,t0=x["t_0"],i=i,mjd=m,far=x["far"])
    try:
        fs=S.get(B+s+"/files/",params={"format":"json"},timeout=60).json()
        pa=[f for f in fs if f.endswith("p_astro.json")]
        for f in pa:
            p=S.get(B+s+"/files/"+f,timeout=60).json();r["BNS"]=max(r.get("BNS",0),p.get("BNS",0)+p.get("NSBH",0));r["terr"]=p.get("Terrestrial")
        mm=[f for f in fs if f.endswith("multiorder.fits")]
        if mm and r.get("BNS",0)>=.1:
            fn=f"/tmp/dl/gw/maps/low_{s}.fits";open(fn,"wb").write(S.get(B+s+"/files/"+sorted(mm)[0],timeout=90).content);r["file"]=fn
            g=M.gwmap((dict(r,BNS=0),[ev[i]]));r["lvl"]=g["lvl"][0];r["area"]=g["area"];r["dist"]=g.get("dist")
    except Exception as z:r["err"]=repr(z)[:100]
    return r
with ThreadPoolExecutor(8) as ex:R=list(ex.map(one,sel))
print("err",sum("err" in r for r in R),"mit p(NS)>=.1:",sum(r.get("BNS",0)>=.1 for r in R))
for r in R:
    if "err" in r or r.get("BNS",0)>=.1: print(ev[r["i"]]["name"],{k:(round(v,3) if isinstance(v,float) and k!="far" else v) for k,v in r.items() if k not in("i","file","t0")})
json.dump(R,open("low.json","w"),default=str)
