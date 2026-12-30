"""DECam: brightness of the star in every exposure against field stars, on the Pan-STARRS scale, with one colour slope per filter (median of all exposures).
Zero: g and r = the DECam exposures of May 2016 (Gaia: normal); i = 2014-03-11 minus 0.354 (the entry's change to 2015); z has no DECam exposure at normal light: raw values.
Control = field stars of similar brightness, each against its own median over all exposures of the filter."""
import pandas as pd,numpy as np
S=3562532882197308288; d=pd.read_csv('dphot.csv'); d['c']=(d.g-d.i).clip(-.5,3.2); AR={'f0':4.56,'f1':6.08,'f2':8.37}; rob=lambda x:1.4826*np.nanmedian(abs(x-np.nanmedian(x)))
def fit(q,b,ap,sl=None):
    q=q[(q[ap]>0)&(q.bad==0)].copy(); q['m']=-2.5*np.log10(q[ap]); q['e']=1.0857*np.hypot(q.sky*np.pi**.5*AR[ap],np.sqrt(q[ap]/4.))/q[ap]
    g=((q.sid!=S)&q.c.notna()&q[b].between(16,20.6)&(q.c<2.3)&(q.e<.08)).values; y=(q[b]-q.m).values; w=1/np.hypot(q.e.values,.02); x=q.c.values-.8
    if g.sum()<7: return None
    for _ in range(6):
        if sl is None: c=np.polyfit(x[g],y[g],1,w=w[g]); p=np.polyval(c,x)
        else: r0=y-sl*x; z=np.average(r0[g],weights=w[g]**2); c=(sl,z); p=sl*x+z
        r=y-p; n=g&(abs(r-np.nanmedian(r[g]))<max(3*rob(r[g]),.05))
        if n.sum()<7: break
        g=n
    q['cal']=q.m+c[1]+c[0]*(np.nan_to_num(x,nan=0)); q['nc']=g.sum(); q['rms']=rob(r[g]); q['slope']=c[0]; return q
def run(ap):
    G={k:q for k,q in d.groupby(['f','band'])}; sl={}
    for b in 'griz':
        v=[fit(q,b,ap) for (f,bb),q in G.items() if bb==b]; v=[t.slope.iloc[0] for t in v if t is not None and t.rms.iloc[0]<.05 and t.nc.iloc[0]>=12]; sl[b]=np.median(v)
    L=[fit(q,b,ap,sl[b]) for (f,b),q in G.items()]; o=pd.concat([x for x in L if x is not None]); o['ap']=ap; return o,sl
R=[]
for ap in AR:
    o,sl=run(ap); print(ap,'colour slopes',{k:round(v,3) for k,v in sl.items()}); s=o[o.sid==S].copy(); y=2000+(s.mjd-51544.5)/365.25; Z={}
    for b in 'gr': k=s[(s.band==b)&y.between(2016,2017)&(s.exp>=s[(s.band==b)&y.between(2016,2017)].exp.max()*.8)]; Z[b]=np.average(k.cal,weights=1/k.e**2)
    k=s[(s.band=='i')&(y<2015)]; Z['i']=k.cal.iloc[0]-.354; k=s[s.band=='z']; Z['z']=k.cal.median() if len(k) else np.nan
    s['d']=s.cal-s.band.map(Z); C=o[(o.sid!=S)].copy(); C['mm']=[getattr(r,r.band) for r in C.itertuples()]; C=C[C.mm.between(18.8,20.4)]; C['d']=C.cal-C.groupby(['sid','band']).cal.transform('median'); C['n']=C.groupby(['sid','band']).cal.transform('size'); C=C[C.n>=3]
    g=C.groupby('f').d; s['ctl_n']=s.f.map(g.size()); s['ctl_sd']=s.f.map(g.apply(rob)); s['ctl_med']=s.f.map(g.median()); R.append(s[['mjd','band','exp','see','d','e','rms','nc','ctl_n','ctl_sd','ctl_med','ap','f']])
r=pd.concat(R); p=r.pivot_table(index=['mjd','band'],columns='ap',values='d').reset_index(); q=r[r.ap=='f1'].merge(p,on=['mjd','band']).sort_values('mjd'); q['date']=(pd.Timestamp('1858-11-17')+pd.to_timedelta(q.mjd,unit='D')).dt.strftime('%Y-%m-%d'); q.drop(columns=['ap']).to_csv('decam.csv',index=False)
print(q[['date','band','exp','see','f0','f1','f2','e','rms','nc','ctl_n','ctl_sd','ctl_med']].round(3).to_string())
