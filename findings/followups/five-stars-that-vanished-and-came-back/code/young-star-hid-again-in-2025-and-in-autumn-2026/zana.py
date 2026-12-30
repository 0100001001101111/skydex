"""Light of each star in percent of normal, image by image, against field stars; groups of images"""
import pandas as pd,numpy as np,sys
d=pd.read_csv('zphot.csv',dtype={'sid':str}); d['y']=2018+(d.mjd-58119)/365.25; mad=lambda a:1.4826*np.median(np.abs(a-np.median(a)))
NORM=dict(VulY=lambda y:((y>2017)&(y<2018.9))|((y>2020)&(y<2024.95)),VulG=lambda y:(y<2020.5)|(y>2023.2),Per=lambda y:(y<2021.5)|(y>2024.1),CMa=lambda y:(y<2018.9)|(y>2020.6),And=lambda y:(y<2020.2)|(y>2022.6)); O=[]
for n,q in d.groupby('star'):
    F=q.pivot_table(index='mjd',columns='sid',values='f'); E=q.pivot_table(index='mjd',columns='sid',values='e'); k=q.drop_duplicates('sid').set_index('sid'); cal=[s for s in F if k.kind[s]=='cal' and F[s].notna().mean()>.8]; me=k.index[k.kind=='star'][0]; nm=F[cal]/F[cal].median(); T=nm.median(axis=1); bad=nm.sub(T,axis=0).abs().median(axis=1)*1.48/T; ok=(T>.35)&(bad<.05); F=F[ok].div(T[ok],axis=0); E=E[ok].div(T[ok],axis=0); y=2018+(F.index.values-58119)/365.25; nor=NORM[n](y)
    def rel(s): w=1/E[s]**2; g=nor&F[s].notna().values; m=np.median(F[s][g]); return 100*F[s]/m,100*E[s]/m
    print(n,'images',len(F),'normal',nor.sum(),'calibrators',len(cal)); O.append(pd.DataFrame(dict(star=n,mjd=F.index,y=y,p=rel(me)[0].values,e=rel(me)[1].values,sid='me')))
    for s in F:
        if k.kind[s]=='ctl' and F[s].notna().mean()>.8 and np.median(F[s])/np.median(E[s])>4: O.append(pd.DataFrame(dict(star=n,mjd=F.index,y=y,p=rel(s)[0].values,e=rel(s)[1].values,sid=s)))
o=pd.concat(O).dropna(); o.to_csv('rel.csv',index=False,float_format='%.4f')
def st(q): 
    q=q[q.e<60]
    if len(q)<1: return np.nan,np.nan,0
    w=1/(q.e**2+5**2); m=(w*q.p).sum()/w.sum(); g=(q.p-m).abs()*w**.5<4; q,w=q[g],w[g]; m=(w*q.p).sum()/w.sum(); return m,w.sum()**-.5*max(1,((w*(q.p-m)**2).sum()/max(1,len(q)-1))**.5),len(q)
M=lambda t:2018+((pd.Timestamp(t)-pd.Timestamp('2018-01-01')).days)/365.25
DD=[('2019-02-01','2019-03-10'),('2019-04-01','2019-05-01'),('2019-05-01','2019-06-01'),('2019-06-01','2019-08-01'),('2024-09-01','2024-12-31'),('2025-02-20','2025-03-01'),('2025-03-20','2025-04-11'),('2025-05-01','2025-05-17'),('2025-05-20','2025-05-31'),('2025-06-01','2025-07-01'),('2025-07-01','2025-08-01'),('2025-08-01','2025-09-01'),('2025-09-01','2025-10-01'),('2025-10-01','2025-12-01')]
for n,a,b in(*[('VulY',M(u),M(v)) for u,v in DD],('VulG',2021.2,2022.4),('Per',2022.25,2023.35),('CMa',2019.4,2019.85),('And',2021.,2021.8)):
    q=o[(o.star==n)&(o.y>=a)&(o.y<b)]; m=st(q[q.sid=='me']); c=np.array([st(g)[0] for s,g in q[q.sid!='me'].groupby('sid')]); print('%s %.3f-%.3f: %.1f+-%.1f %% (%d images) | %d field stars: median %.1f, scatter %.1f, %.0f to %.0f'%(n,a,b,*m,len(c),np.nanmedian(c) if len(c) else np.nan,mad(c[np.isfinite(c)]) if len(c) else np.nan,np.nanmin(c) if len(c) else np.nan,np.nanmax(c) if len(c) else np.nan))
