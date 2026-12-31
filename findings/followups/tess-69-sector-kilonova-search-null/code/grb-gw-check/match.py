"""Usage: python3 match.py test | run <open_events.csv>. Rules: REGELN.md"""
import sys,csv,json,glob,os,re,numpy as np,healpy as hp
from concurrent.futures import ProcessPoolExecutor
from astropy.io import fits
from astropy.time import Time
D="/tmp/dl/"; DROP={"J0312-1030","J1153+4327","J2103-3926"}; PRE,POST=5.,.5
RUNS=[("O3a",58574,58757),("O3b",58788,58935),("O4a",60088,60326),("O4b",60410,60703),("O4c",60703,60998)]
def sep(r1,d1,r2,d2): return np.degrees(np.arccos(np.clip(hp.ang2vec(r1,d1,lonlat=True)@hp.ang2vec(r2,d2,lonlat=True),-1,1)))
def gbm(a):
    bn,ev=a; g=lambda d,k:D+f"gbm/{d}/{bn}_{k}.fit"
    if not os.path.exists(g("bc","tcat")): return None
    t=fits.getheader(g("bc","tcat"),0); T=51910+(t["TRIGTIME"]-5)/86400; t90=e90=np.nan
    if os.path.exists(g("bc","bcat")):
        h=fits.getheader(g("bc","bcat"),0); t90=h.get("T90",np.nan); e90=h.get("T90_ERR",0)
    r=dict(name=bn,mjd=T,t90=t90,short=bool(t90-e90<=2),src=t.get("LOC_SRC"))
    if os.path.exists(g("hp","healpix")):
        f=fits.open(g("hp","healpix")); p=np.asarray(f[1].data["PROBABILITY"],float).ravel(); p/=p.sum(); ns=hp.npix2nside(p.size)
        s=np.sort(p)[::-1]; c=np.cumsum(s); r["area"]=float((c<.9).sum()*hp.nside2pixarea(ns,True))
        k=[hp.ang2pix(ns,e["ra"],e["dec"],nest=f[1].header["ORDERING"].startswith("NEST"),lonlat=True) for e in ev]
        r["lvl"]=[float(p[p>p[i]].sum()) for i in k]; r["in"]=[x<=.9 for x in r["lvl"]]; r["err"]=max(f[0].header["ERR_RAD"],.1)
    else:
        e=t["ERR_RAD"]; r["err"]=.1 if e==0 else 1.42*np.hypot(e,3.7) if "GBM" in str(r["src"]) else 1.42*e
        d=[sep(t["RA_OBJ"],t["DEC_OBJ"],x["ra"],x["dec"]) for x in ev]; r["lvl"]=d; r["in"]=[bool(x<=r["err"]+35/3600) for x in d]; r["area"]=float(np.pi*r["err"]**2)
    r["local"]=bool(r["err"]<=1 and "GBM" not in str(r["src"])); return r
def gwmap(a,draw=False):
    m,ev=a; h=fits.open(m["file"]); T=h[1].data; r=dict(m); n=h[1].columns.names; r["mjd"]=Time(m["t0"],format="gps").utc.mjd
    if "UNIQ" in n:
        u=np.asarray(T["UNIQ"],np.int64); o=((np.log2(u/4))//2).astype(int); ns=2**o; ip=u-4*ns.astype(np.int64)**2; A=4*np.pi/(12*ns.astype(float)**2); dens=np.asarray(T["PROBDENSITY"],float); P=dens*A
        def idx(ra,de):
            for q in np.unique(ns):
                w=np.flatnonzero((ns==q)&(ip==hp.ang2pix(int(q),ra,de,nest=True,lonlat=True)))
                if len(w): return int(w[0])
    else:
        P=np.asarray(T[n[0]],float).ravel(); ns=hp.npix2nside(P.size); dens=P; A=np.full(P.size,4*np.pi/P.size); nest=h[1].header["ORDERING"].upper().startswith("NEST")
        idx=lambda ra,de:int(hp.ang2pix(ns,ra,de,nest=nest,lonlat=True))
    P=np.nan_to_num(P)/np.nansum(P); od=np.argsort(-dens); c=np.empty(P.size); cs=np.cumsum(P[od]); c[od]=cs-P[od]; r["area"]=float(A[od][cs-P[od]<.9].sum()*(180/np.pi)**2)
    if draw: return c[np.random.default_rng(int(m["t0"])).choice(P.size,20,p=P)].tolist()
    k=[idx(e["ra"],e["dec"]) for e in ev]; r["lvl"]=[float(c[i]) for i in k]; r["in"]=[x<=.9 for x in r["lvl"]]
    if "DISTMU" in n:
        mu,s=np.asarray(T["DISTMU"],float).ravel(),np.asarray(T["DISTSIGMA"],float).ravel(); r["dist"]=[[float(mu[i]),float(s[i])] for i in k]
    r["ns"]=m.get("BNS",0)+m.get("NSBH",0)>=.5; return r
def swift(ev):
    o=[]
    for n,t,t9,ra,de,er in csv.reader(open(D+"swift/swift.csv")):
        if not ra: o.append(dict(name=n,mjd=float(t),nopos=True)); continue
        d=[sep(float(ra),float(de),e["ra"],e["dec"]) for e in ev]
        o.append(dict(name="GRB"+n,mjd=float(t),t90=float(t9) if t9 else None,short=bool(t9 and float(t9)<=2),err=float(er),local=True,lvl=d,**{"in":[bool(x<=float(er)+35/3600) for x in d]}))
    return o
def win(e): return e["t"]-e.get("pre",PRE),e["t"]+POST
def rate(L,j,e,lo,hi):  # time-shifted windows
    a,b=win(e); t=np.array([x["mjd"] for x in L if x["in"][j]]); n=[]
    for k in range(-500,501):
        s=10*k
        if abs(s)<20 or a+s<lo or b+s>hi: continue
        n.append(((t>=a+s)&(t<=b+s)).sum())
    return float(np.mean(n)) if n else 0.
def load(ev):
    with ProcessPoolExecutor(4) as ex:
        bn=sorted({os.path.basename(f)[:11] for f in glob.glob(D+"gbm/bc/*tcat.fit")})
        G=[r for r in ex.map(gbm,[(b,ev) for b in bn],chunksize=30) if r]
        W=list(ex.map(gwmap,[(m,ev) for m in json.load(open(D+"gw/index.json")) if "file" in m],chunksize=8))
    return G,swift(ev),W
def report(ev,G,S,W,out=None):
    S=[s for s in S if "in" in s]; tot={}; J=[]
    kinds=[("GBM kurz",[g for g in G if g["short"] and not g["local"]],"main"),("GBM genau",[g for g in G if g["local"]],"main"),("GBM lang",[g for g in G if not g["short"] and not g["local"]],"side"),("Swift",S,"main"),("GW NS",[w for w in W if w["ns"]],"main"),("GW BBH/Burst",[w for w in W if not w["ns"]],"side")]
    for j,e in enumerate(ev):
        a,b=win(e); row=dict(name=e["name"],window=[a,b])
        for k,L,c in kinds:
            if "GW" in k:
                run=[r for r in RUNS if r[1]<=e["t"]<=r[2]]; lo,hi=(run[0][1],run[0][2]) if run else (0,0)
            else: lo,hi=57966,61390
            inw=[x for x in L if a<=x["mjd"]<=b]; hit=[x for x in inw if x["in"][j]]
            if k=="GW NS": hit=[x for x in hit if "dist" not in x or x["dist"][j][0]-2*x["dist"][j][1]<=150 or not np.isfinite(x["dist"][j][0])]
            mu=rate(L,j,e,lo,hi) if hi else 0.; tot.setdefault(k,[0,0,0,0.]); T=tot[k]; T[0]+=len(inw); T[1]+=len(hit); T[3]+=mu
            row[k]=dict(in_window=len(inw),expected=round(mu,4),hits=[dict(name=x.get("name",x.get("id")),dt=round(x["mjd"]-e["t"],3),level=round(x["lvl"][j],4),area=round(x.get("area",0),1),t90=x.get("t90")) for x in hit])
        J.append(row); print(e["name"],{k:(row[k]["in_window"],row[k]["expected"],row[k]["hits"]) for k,_,_ in kinds if row[k]["in_window"]})
    print("SUMME (im Fenster, Treffer, erwartet):",{k:(v[0],v[1],round(v[3],3)) for k,v in tot.items()})
    if out: json.dump(dict(events=J,total=tot),open(out,"w"),indent=1,default=float)
if __name__=="__main__":
    if sys.argv[1]=="test":
        ev=[dict(name="GRB170817A",ra=197.45,dec=-23.3815,t=57982.529+1),dict(name="GRB211211A",ra=212.2920,dec=27.8886,t=59559.549+1),dict(name="GRB230307A",ra=60.8584,dec=-75.3786,t=60010.656+1)]
        G,S,W=load(ev); report(ev,G,S,W)
        L=np.concatenate([gwmap((m,[]),True) for m in json.load(open(D+"gw/index.json"))[::4]]); print("GW-Karten Zufallsorte im 90%-Gebiet:",len(L),(L<=.9).mean().round(3))
    else:
        ev=[dict(name=r["name"],ra=float(r["ra_deg"]),dec=float(r["dec_deg"]),t=float(r["peak_btjd"])+56999.5,pre=10. if r["shape"]=="slower" else 5.) for r in csv.DictReader(open(sys.argv[2])) if r["name"] not in DROP]
        print(len(ev),"Ereignisse"); G,S,W=load(ev); print(len(G),"GBM",len(S),"Swift",len(W),"GW"); report(ev,G,S,W,sys.argv[3])
