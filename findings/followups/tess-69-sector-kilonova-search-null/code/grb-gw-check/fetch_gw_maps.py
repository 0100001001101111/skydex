import requests,json,os,re
from concurrent.futures import ThreadPoolExecutor
S=requests.Session();S.mount("https://",requests.adapters.HTTPAdapter(pool_maxsize=8,max_retries=3))
E=json.load(open("/tmp/dl/gw/superevents.json"));O="/tmp/dl/gw/maps/";os.makedirs(O,exist_ok=True)
def sig(e): return "SIGNIF_LOCKED" in e["labels"] or (e["superevent_id"]<"S2305" and "ADVOK" in e["labels"])
L=[e for e in E if sig(e) and "ADVNO" not in e["labels"]]
B="https://gracedb.ligo.org/api/superevents/"
def one(e):
    s=e["superevent_id"];r=dict(id=s,t0=e["t_0"],far=e["far"],group=(e["preferred_event_data"] or {}).get("group"),search=(e["preferred_event_data"] or {}).get("search"))
    v=S.get(B+s+"/voevents/",params={"format":"json"},timeout=60).json()["voevents"]
    v=[x for x in v if x["voevent_type"]!="RE"]
    for x in sorted(v,key=lambda x:x["N"]):
        t=S.get(B+s+"/files/"+x["filename"],timeout=60).text
        for n,val in re.findall(r'<Param[^>]*?name="([^"]+)"[^>]*?value="([^"]*)"',t)+[(q,p) for p,q in re.findall(r'<Param[^>]*?value="([^"]*)"[^>]*?name="([^"]+)"',t)]:
            if n in("BNS","NSBH","BBH","Terrestrial","HasNS","MassGap","Significant"): r[n]=float(val)
            if n=="skymap_fits": r["skymap_filename"]=val.split("/files/")[-1]
    f=r.get("skymap_filename")
    if f:
        g=f.split(",")[0]; mo=g if "multiorder" in g else g; 
        n=O+s+"_"+re.sub(r"[^\w.]","_",f)
        if not os.path.exists(n):
            c=S.get(B+s+"/files/"+f,timeout=90);c.raise_for_status();open(n,"wb").write(c.content)
        r["file"]=n
    return r
def safe(e):
    try:return one(e)
    except Exception as x:return dict(id=e["superevent_id"],err=str(x)[:120])
with ThreadPoolExecutor(8) as ex:R=list(ex.map(safe,L))
json.dump(R,open("/tmp/dl/gw/index.json","w"),indent=0)
print(len(E),len(L),"files",sum("file" in r for r in R),"err",[r for r in R if "err" in r][:3]); print("NS-bearing",sum(r.get("BNS",0)+r.get("NSBH",0)>=.5 for r in R),"burst",sum(r.get("group")=="Burst" for r in R)); print(R[0])
