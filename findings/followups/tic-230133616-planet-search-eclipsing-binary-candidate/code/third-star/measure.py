"""Downloads the TESS-SPOC light curves (40 MB) and Gaia DR4's epoch data of TIC 230133616, and writes the seven tables next to this file.
usage: uv run --with numpy==2.5.5 --with scipy==1.18.1 --with astropy==8.0.3 python measure.py [folder for the downloads]"""
import csv,io,os,sys,time,urllib.parse,urllib.request,zipfile,numpy as np
from astropy.io import fits; from astropy.time import Time; from scipy.ndimage import median_filter; from scipy.optimize import least_squares
H=os.path.dirname(os.path.abspath(__file__)); RAW=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,"raw"); os.makedirs(RAW,exist_ok=True); csv.field_size_limit(10**9)
SID="1649273145380855936"; P0,T0=23.752994,3465.0124; BIN=1/48
SEC=list(range(16,27))+[40]+list(range(47,55))+[56,57,59,60]+list(range(73,85))+[86]
def get(url,name,data=None):
    f=os.path.join(RAW,name)
    if not os.path.exists(f):
        for k in range(4):
            try: b=urllib.request.urlopen(url,data=data,timeout=120).read(); break
            except Exception as e:
                if k==3: raise
                time.sleep(5)
        open(f,"wb").write(b)
    return f
def lc(s):
    n=f"hlsp_tess-spoc_tess_phot_0000000230133616-s{s:04d}_tess_v1_lc.fits"; q="/".join(["0000","0002","3013","3616"])
    with fits.open(get(f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/tess-spoc/s{s:04d}/target/{q}/{n}",n)) as h: d=h[1].data; t=np.array(d["TIME"],float); y=np.array(d["PDCSAP_FLUX"],float); k=np.isfinite(t)&np.isfinite(y)&(np.array(d["QUALITY"])==0)
    return t[k],y[k]/np.median(y[k])
def write(name,head,rows):
    with open(os.path.join(H,name),"w",newline="") as f: w=csv.writer(f,lineterminator="\n"); w.writerow(head); w.writerows(rows)
L={s:lc(s) for s in SEC}
# 1. half-hour averages for the second dip
B={s:[] for s in SEC}
for s,(t,y) in L.items():
    r=y-median_filter(y,25,mode="nearest"); k=abs(r)<5*1.4826*np.median(abs(r-np.median(r))); t,y=t[k],y[k]; i=np.floor(t/BIN).astype(int); u,inv,c=np.unique(i,return_inverse=True,return_counts=True); g=c>=max(1,.4*BIN/np.median(np.diff(t))); tb=(np.bincount(inv,t)/c)[g]; yb=(np.bincount(inv,y)/c)[g]; yb=yb/np.median(yb); B[s]=[(s,f"{a:.6f}",f"{(b-1)*1e6:.2f}") for a,b in zip(tb,yb)]
for n,part in ((1,[s for s in SEC if s<54]),(2,[s for s in SEC if s>=54])): write(f"brightness_{n}.csv",["sector","btjd_tdb","ppm"],[r for s in part for r in B[s]])
# 2. every full dip timed on its own, with one common shape
HALF=14/24
def shape(x,T14,T12,u,ex): o=(np.arange(7)-3)/7*ex; z=abs(x[:,None]+o); h=T14/2; r=np.clip((h-z)/T12,0,1); r=r*r*(3-2*r); c=np.clip(1-(z/h)**2,0,1); return (r*(1-u+u*np.sqrt(c))).mean(1)
G=[]
for s,(t,y) in L.items():
    ex=np.median(np.diff(t))
    for n in np.unique(np.round((t-T0)/P0)):
        x=t-T0-n*P0; k=abs(x)<HALF
        if k.sum()<5: continue
        x,z=x[k],y[k]; edge=[(abs(x-v)<1.3/24).sum()*ex*24/2.6 for v in (-4.3/24,4.3/24)]; side=[(v*x>5/24).sum()*ex*24/9 for v in (-1,1)]
        if min(edge)>.7 and min(side)>.4: G.append(dict(sec=s,n=int(n),x=x,y=z,ex=ex,s=max(1e-6,1.4826*np.median(abs(np.diff(z)))/2**.5)))
def one(e,p,dt,y=None): y=e["y"] if y is None else y; m=shape(e["x"]-dt,*p,e["ex"]); A=np.column_stack([np.ones(len(m)),e["x"]/HALF,-m]); c,*_=np.linalg.lstsq(A,y,rcond=None); return y-A@c,c[2]
p=least_squares(lambda p:np.concatenate([one(e,p[:3],p[3]+p[4]*e["n"])[0]/e["s"] for e in G]),[9.3/24,.9/24,.3,0,0],loss="soft_l1",x_scale=[.01,.01,.1,.002,1e-4],diff_step=1e-3).x; g=np.linspace(-90,90,361)/1440; rng=np.random.default_rng(1)
def tim(e,y=None): c=np.array([np.sum((one(e,p[:3],d,y)[0]/e["s"])**2) for d in g]); j=min(max(int(c.argmin()),1),len(g)-2); a=np.polyfit(g[j-1:j+2]-g[j],c[j-1:j+2],2); return g[j]-a[1]/2/a[0]
rows=[]
for e in G: T=tim(e); r,d=one(e,p[:3],T); m=e["y"]-r; er=np.std([tim(e,m+np.roll(r,int(k))*rng.choice([-1,1])) for k in rng.integers(3,len(r)-3,40)]); rows.append((e["sec"],e["n"],f"{T0+e['n']*P0+T:.5f}",f"{er*1440:.2f}",f"{d*1e6:.0f}"))
write("dips.csv",["sector","orbit","btjd_tdb","error_min","depth_ppm"],rows)
# 3. the folded main dip in 10-minute averages (30-minute data left out, since they smear the edges)
X,Y,E=[],[],[]
for s,(t,y) in L.items():
    ex=np.median(np.diff(t))
    if ex>.015: continue
    for n in np.unique(np.round((t-3465.0115)/23.752981)):
        x=t-3465.0115-n*23.752981; k=abs(x)<15/24; o=k&(abs(x)>5.3/24)
        if min((o&(x<0)).sum(),(o&(x>0)).sum())*ex<.15: continue
        c=np.polyfit(x[o],y[o],1); X+=list(x[k]); Y+=list(y[k]/np.polyval(c,x[k])); E+=[1.4826*np.median(abs(y[o]-np.polyval(c,x[o])))]*int(k.sum())
X,Y,W=np.array(X),np.array(Y),1/np.array(E)**2; b=np.floor(X*144).astype(int); write("fold.csv",["hours","brightness","error"],[(f"{np.average(X[b==i],weights=W[b==i])*24:.4f}",f"{np.average(Y[b==i],weights=W[b==i]):.7f}",f"{W[b==i].sum()**-.5:.7f}") for i in np.unique(b)])
# 4. Gaia DR4: speeds and positions of each pass
def gaia(kind): f=get("https://gea.esac.esa.int/data-server/data",kind+".zip",urllib.parse.urlencode(dict(ID=SID,RELEASE="Gaia DR4",RETRIEVAL_TYPE=kind,DATA_STRUCTURE="DATAMODEL_GAIA",FORMAT="csv",VALID_DATA="false",USE_ZIP_ALWAYS="true")).encode()); z=zipfile.ZipFile(f); return list(csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]))))
R=[r for r in gaia("EPOCH_PARAMETERS_RVS_SINGLE") if r["rv_validity_flag"].lower()=="true"]; write("speeds.csv",["bjd_tdb","km_s","error_km_s"],[(f"{Time(float(r['obs_time_rv'])+2455197.5,format='jd',scale='tcb').tdb.jd:.5f}",r["radial_velocity"],r["radial_velocity_error"]) for r in R])
def arr(s): return [float("nan") if v.strip().lower() in ("nan","null","") else {"true":1.,"false":0.}.get(v.strip().lower()) if v.strip().lower() in ("true","false") else float(v) for v in s.strip("()[]{}").split(",")]
rows=[]
for i,r in enumerate(gaia("EPOCH_ASTROMETRY")):
    y,e,u,a,f,t=[arr(r[k]) for k in ("centroid_pos_al","centroid_pos_error_al","used_by_agis_al","scan_pos_angle","parallax_factor_al","obs_time_tcb")]; n=len(y); e,u,a,f,t=[v if len(v)==n else v*n for v in (e,u,a,f,t)]
    rows+=[(i,f"{2010+t[j]/86400e9/365.25:.6f}",f"{a[j]:.4f}",f"{f[j]:.6f}",f"{y[j]:.4f}",f"{e[j]:.4f}") for j in range(n) if y[j]==y[j] and u[j]>0 and e[j]==e[j]]
write("positions.csv",["pass","year","scan_angle_deg","parallax_factor","position_mas","error_mas"],rows)
# 5. Gaia's own measure of the image shape, for this star and all stars of similar brightness within 1.5 deg, in DR4 and DR3
Q="select g.source_id,g.phot_g_mean_mag as g_mag,g.ruwe as ruwe_dr4,g.ipd_gof_harmonic_amplitude as amplitude_dr4,g.ipd_gof_harmonic_phase as phase_dr4,d.ruwe as ruwe_dr3,d.ipd_gof_harmonic_amplitude as amplitude_dr3,d.ipd_gof_harmonic_phase as phase_dr3 from gaiadr4.gaia_source g left join gaiadr3.gaia_source d using (source_id) where 1=contains(point(g.ra,g.dec),circle(252.267302,69.606380,1.5)) and g.phot_g_mean_mag between 11.6 and 13.6"
R=list(csv.DictReader(open(get("https://gea.esac.esa.int/tap-server/tap/sync","image_shape.csv",urllib.parse.urlencode(dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY=Q)).encode())))); write("image_shape.csv",list(R[0]),[[r[k] if k=="source_id" or not r[k] else f"{float(r[k]):.4f}" for k in r] for r in sorted(R,key=lambda r:r["source_id"])]); print("done")
