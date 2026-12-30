"""DECam: flux of the star in every exposure as a share of its normal flux (2014 to July 2016) in the same filter; Pan-STARRS scale, one colour slope per filter; field stars of similar brightness as control"""
import pandas as pd,numpy as np
S=5134239605407145216; d=pd.read_csv('dphot.csv'); d['c']=(d.g-d.i).clip(-.5,3.2); AR={'f0':3.8/1.0,'f1':5.32,'f2':7.6}; rob=lambda x:1.4826*np.nanmedian(abs(x-np.nanmedian(x))); REF={'g':'g','r':'r','i':'i','z':'z','Y':'z','VR':'r'}
def fit(q,b,ap,sl=None):
    q=q[(q.bad==0)|(q.sid==S)].copy(); q['fe']=np.hypot(q.sky*np.pi**.5*AR[ap],np.sqrt(q[ap].clip(lower=0)/4.)); p=q[ap].clip(lower=1); m=-2.5*np.log10(p); e=1.0857*q.fe/p; rf=q[REF[b]]
    g=((q.sid!=S)&q.c.notna()&rf.between(16,21)&(q.c<2.8)&(e<.08)).values; y=(rf-m).values; w=1/np.hypot(e.values,.02); x=np.nan_to_num(q.c.values-.8)
    if g.sum()<7: return None
    for _ in range(6):
        if sl is None: k=np.polyfit(x[g],y[g],1,w=w[g])
        else: k=(sl,np.average((y-sl*x)[g],weights=w[g]**2))
        r=y-k[0]*x-k[1]; n=g&(abs(r-np.nanmedian(r[g]))<max(3*rob(r[g]),.05))
        if n.sum()<7: break
        g=n
    q['zp']=k[1]; q['F']=q[ap]*10**(-.4*(k[1]+k[0]*x)); q['Fe']=q.fe*10**(-.4*(k[1]+k[0]*x)); q['nc']=g.sum(); q['rms']=rob(r[g]); q['slope']=k[0]; return q
R=[]
for ap in AR:
    G={k:q for k,q in d.groupby(['f','band'])}; sl={}
    for b in REF:
        v=[fit(q,b,ap) for (f,bb),q in G.items() if bb==b]; v=[t.slope.iloc[0] for t in v if t is not None and t.rms.iloc[0]<.06]; sl[b]=np.median(v) if v else 0
    o=pd.concat([t for t in (fit(q,b,ap,sl[b]) for (f,b),q in G.items()) if t is not None])
    # second pass: every field star's own mean over all exposures is its reference; one zero point per exposure
    for _ in range(3):
        o['M']=o.groupby(['sid','band']).F.transform('median'); o['nn']=o.groupby(['sid','band']).F.transform('size')
        def zp(q):
            u=q[(q.sid!=S)&(q.bad==0)&(q.nn>=min(4,q.nn.max()))&(q.F>20*q.Fe)]; t=u.F/u.M; k=abs(t-t.median())<max(3*rob(t),.05); w=1/((u.Fe/u.M)**2+.01**2); return pd.Series({'zz':np.average(t[k],weights=w[k]),'nc':k.sum(),'rms':rob(t[k])})
        Z=o.groupby('f')[['sid','bad','nn','F','Fe','M']].apply(zp); o['F']/=o.f.map(Z.zz); o['Fe']/=o.f.map(Z.zz); o['nc']=o.f.map(Z.nc); o['rms']=o.f.map(Z.rms)
    o.assign(ap=ap).to_csv(f'all_{ap}.csv',index=False); y=2000+(o.mjd-51544.5)/365.25; s=o[o.sid==S].copy(); ys=y[o.sid==S]
    for b in REF:
        k=(s.band==b)&(ys<2016.6)&(s.bad==0)
        n=np.average(s[k].F,weights=1/s[k].Fe**2) if k.sum() else np.nan; s.loc[s.band==b,'n']=n
    s['share']=s.F/s.n; s['e']=np.hypot(s.Fe/s.n,s['rms']/np.sqrt(s.nc)*s.share)
    C=o[(o.sid!=S)&(o.bad==0)&o.G.between(19.3,21.2)].copy(); C['sh']=C.F/C.groupby(['sid','band']).F.transform('median'); C=C[C.groupby(['sid','band']).F.transform('size')>=4]; g=C.groupby('f').sh; s['cn']=s.f.map(g.size()); s['cs']=s.f.map(g.apply(rob)); s['cm']=s.f.map(g.median()); s['ap']=ap; R.append(s)
pd.concat(R).to_csv('star.csv',index=False)
r=pd.concat(R); p=r.pivot_table(index='f',columns='ap',values='share'); q=r[r.ap=='f1'].drop(columns=['f0','f1','f2']).merge(p,left_on='f',right_index=True).sort_values('mjd'); q['date']=(pd.Timestamp('1858-11-17')+pd.to_timedelta(q.mjd,unit='D')).dt.strftime('%Y-%m-%d %H:%M'); q['year']=2000+(q.mjd-51544.5)/365.25
q[['f','date','year','mjd','band','exp','see','f0','f1','f2','e','bad','rms','nc','cn','cs','cm']].to_csv('decam.csv',index=False); print('colour slopes',{k:round(float(v),3) for k,v in sl.items()}); print(q[['date','band','exp','see','f0','f1','f2','e','bad','rms','nc','cn','cs','cm']].round(3).to_string())
