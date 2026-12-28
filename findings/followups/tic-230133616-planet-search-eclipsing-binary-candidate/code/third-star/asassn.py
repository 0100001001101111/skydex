"""The main and the second dip in ASAS-SN photometry. Downloads the light curve from Sky Patrol V3. usage: python asassn.py"""
import csv,io,urllib.request,numpy as np
URL="https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR4%201649273145380855936/lc?format=csv"; P,T0=23.752994,3465.0124
R=[r for r in csv.DictReader(io.StringIO("\n".join(l for l in urllib.request.urlopen(URL,timeout=90).read().decode().splitlines() if l[:1]!="#"))) if r["detected"]=="1" and r["flux"] and float(r["flux_err"] or 0)>0]
t=np.array([float(r["bjd"]) for r in R])-2457000; f=np.array([float(r["flux"]) for r in R]); e=np.array([float(r["flux_err"]) for r in R]); c=np.array([r["camera"]+r["band"]+r["field"] for r in R]); y=np.full(len(t),np.nan)
near=lambda t,p,h:abs((t-T0-p*P+P/2)%P-P/2)<h/24
for u in np.unique(c):                                                  # each camera and field against its own median within 30 d, main dips left out
    i=np.where(c==u)[0]
    if len(i)<30: continue
    out=~near(t[i],0,5)
    for a in i:
        w=i[(abs(t[i]-t[a])<30)&out]; w=w[w!=a]
        if len(w)>=10: y[a]=f[a]/np.median(f[w])-1
k=np.isfinite(y); t,y,s=t[k],y[k],(e/abs(f))[k]; g=1.4826*np.median(abs(y-np.median(y))); k=abs(y)<4*g; t,y,s=t[k],y[k],s[k]; w=1/(s**2+max(0,g**2-np.median(s)**2)); print(f"{len(t)} points between BTJD {t.min():.0f} and {t.max():.0f}, scatter {g*100:.2f}%")
def depth(p,h): a=near(t,p,h); b=near(t,p,h+30)&~near(t,p,h+1); return np.average(y[b],weights=w[b])-np.average(y[a],weights=w[a]),a.sum(),len(set(np.round((t[a]-T0)/P-p)))
for n,p,h in (("main dip",0,4.3),("second dip",.4412,4.5)): d,m,ev=depth(p,h); q=np.array([depth(x,h)[0] for x in np.linspace(.03,.97,400)]); print(f"{n}: {d*100:.2f} +- {q.std()*100:.2f}% deep, {m} points in {ev} dips; {(q>=d).sum()} of 400 other phases are as deep")
