"""Eclipses of the 15 giants in ASAS-SN. Period and date come from the entry and are not adjusted.
Each camera gets its own zero point and slow drift; each night counts once per camera."""
import csv,numpy as np,pandas as pd
CAT=[r for r in csv.DictReader(open('ent/rg_catalog.csv'))]
def night(n):
    d=pd.read_csv('as/%s.csv'%n,comment='#',low_memory=False); d=d[(d.detected==1)&d.mag.between(6,15)&(d.mag_err<.1)]; d['n']=np.floor(d.bjd-.1*0); out=[]
    for (cam,f,b),q in d.groupby(['camera','field','band']):
        g=q.groupby('n').agg(t=('bjd','median'),m=('mag','median'),k=('mag','size')); g=g[g.k>=2]
        if len(g)<60: continue
        g['m']-=g.m.median(); out.append(g.assign(cam=cam+f+b,band=b))
    return pd.concat(out)
def clean(g,T0,P,T):
    """remove, camera by camera, a slow drift (120 days running median outside eclipse) and one common orbital wave (2 harmonics) per filter"""
    g=g.copy(); x=((g.t-T0)/P+.5)%1*P-P/2; o=(abs(x)>T*.65).values; g['r']=g.m
    for it in range(2):
        for c in g.cam.unique():
            i=np.where(g.cam==c)[0]; j=i[o[i]]; t=g.t.values; v=g.r.values; s=np.array([np.median(v[j][abs(t[j]-a)<60]) if (abs(t[j]-a)<60).sum()>7 else np.nan for a in t[i]]); r=g.r.values.copy(); r[i]=v[i]-s; g['r']=r
        g['ok']=np.isfinite(g.r)
        for b in g.band.unique():
            k=(g.band==b).values&g.ok.values; ph=2*np.pi*(g.t.values-T0)/P; X=np.c_[np.ones(len(g)),np.cos(ph),np.sin(ph),np.cos(2*ph),np.sin(2*ph)]
            w=k&o&(abs(g.r.values)<.3); 
            if w.sum()<20: continue
            r=g.r.values.copy(); r[k]-=X[k]@np.linalg.lstsq(X[w],g.r.values[w],rcond=None)[0]; g['r']=r
    return g[g.ok]
def dep(g,T0,P,T):
    x=((g.t-T0)/P+.5)%1*P-P/2; i=(abs(x)<max(T,.8)*.42).values; q=g[i]
    if len(q)<3: return np.nan,np.nan,0,0
    cyc=np.round((q.t-T0)/P); c=q.groupby(cyc).r.mean(); s=1.4826*np.median(abs(g.r-g.r.median())); n=q.groupby(cyc).size(); return float(np.average(c,weights=np.minimum(n,4))),s/np.sqrt(np.minimum(n,4).sum()),len(c),len(q)
if __name__=='__main__':
    res=[]
    for r in CAT:
        P,T0,T=float(r['period_d']),float(r['tess_mid_bjd']),float(r['tess_length_d']); a=night(r['no']); g=clean(a,T0,P,T); d,e,c,k=dep(g,T0,P,T)
        ph=np.arange(max(T/P,.8/P)*1.3,1-max(T/P,.8/P)*1.3,max(T,.8)/P*.5); ctl=np.array([dep(clean(a,T0+p*P,P,T) if P<0 else g,T0+p*P,P,T)[0] for p in ph]); ctl=ctl[np.isfinite(ctl)]; s=ctl.std()
        bb={b:dep(g[g.band==b],T0,P,T) for b in g.band.unique()}
        sec=dep(g,T0+P/2,P,T)
        print('%2s %-24s nights %5d scatter %.3f | depth %+.3f in %2d eclipses, other phases rms %.3f max %.3f (%d) -> %.1f sigma | %s | half an orbit later %+.3f'%(r['no'],r['name'],len(g),1.4826*np.median(abs(g.r)),d,c,s,ctl.max(),len(ctl),d/s,' '.join('%s %+.3f(%d)'%(b,v[0],v[2]) for b,v in bb.items()),sec[0]),flush=True)
        g.to_csv('n_%s.csv'%r['no'],index=False); res.append((r['no'],r['name'],P,T,float(r['tess_depth_mag']),float(r['plate_depth_mag']),r['plates_confirm'],d,s,ctl.max(),c,d/s))
    pd.DataFrame(res,columns='no name period length tess_depth plate_depth plates_confirm asassn_depth error highest_control eclipses sigma'.split()).to_csv('asassn.csv',index=False)
