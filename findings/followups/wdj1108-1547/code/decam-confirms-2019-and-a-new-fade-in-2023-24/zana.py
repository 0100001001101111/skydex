"""ZTF: many images added up. Flux of the star in each image relative to the field stars, weighted mean per season and band; the same for field stars of similar brightness"""
import pandas as pd,numpy as np
S=3562532882197308288; d=pd.read_csv('phot.csv'); rob=lambda x:1.4826*np.nanmedian(abs(x-np.nanmedian(x)))
E=[('2018 Mar-Jul',2018.2,2018.6),('2018-19',2018.8,2019.6),('2019-20',2019.8,2020.6),('2020-21',2020.8,2021.6),('2021-22',2021.8,2022.6),('2022-23',2022.8,2023.6),('2023-24',2023.8,2024.6),('2024-25',2024.8,2025.6),('2025-26',2025.8,2026.6),('late 2026',2026.8,2027.1)]
R=[];M=[]
for b in('zg','zr','zi'):
    for ap in('f1.5','f2.0','f2.5'):
        x=d[d.band==b]; F=x.pivot_table(index='mjd',columns='sid',values=ap); K=x.pivot_table(index='mjd',columns='sid',values='sky'); g=x.groupby('sid').g.first(); c=x.groupby('sid').c.first()
        br=[s for s in F if s!=S and g[s]<17.8 and F[s].notna().mean()>.9]; n=F[br]/F[br].median(); T=n.median(axis=1); sc=(n.sub(T,axis=0)).abs().median(axis=1)*1.48/T
        ok=(T>.4)&(sc<.06); F=F[ok]; T=T[ok]; K=K[ok]; Q=F.div(T,axis=0); a={'f1.5':2,'f2.0':2.5,'f2.5':3}[ap]; V=(K.div(T,axis=0)*a*np.pi**.5)**2; y=2000+(F.index.values-51544.5)/365.25
        fs=[s for s in F if s!=S and 18.9<g[s]<20.1 and F[s].notna().mean()>.8]
        def lev(s,a_,b_):
            m=(y>=a_)&(y<b_)&Q[s].notna().values
            if m.sum()<4: return np.nan,np.nan,int(m.sum())
            q=Q[s].values[m]; w=1/V[s].values[m]; mu=np.average(q,weights=w)
            for _ in range(2): z=abs(q-mu)*w**.5; k=z<4; mu=np.average(q[k],weights=w[k])
            chi=max(1,(((q[k]-mu)**2*w[k]).sum()/max(1,k.sum()-1))); return mu,(chi/w[k].sum())**.5,int(k.sum())
        for n_,a_,b_ in E:
            f,e,m=lev(S,a_,b_); 
            if m>=4: f0,e0,_=lev(S,2020.8,2021.6); C=[]
            else: continue
            for s in fs:
                u,ue,um=lev(s,a_,b_); v,ve,vm=lev(s,2018.2,2026.6)
                if um>=4: C.append(-2.5*np.log10(u/v) if u>0 else np.nan)
            v,ve,_=lev(S,2018.2,2026.6); R.append((b,ap,n_,m,f,e,-2.5*np.log10(f/v),1.0857*e/f,len(C),rob(np.array(C)),np.nanmin(C),np.nanmax(C),1.0857*e/f))
r=pd.DataFrame(R,columns='band ap season images flux ferr rel err nctl ctl_sd ctl_min ctl_max err2'.split()).drop(columns='err2'); r.to_csv('zseason.csv',index=False); print(r[r.ap=='f2.0'].round(3).to_string()); print(r.pivot_table(index=['band','season'],columns='ap',values='rel',sort=False).round(3).to_string())
