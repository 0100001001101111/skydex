"""ZTF: flux of the star per season from the sum of all science images (circle of 2 pixels), on the Pan-STARRS scale through field stars; field stars and empty sky places as control"""
import pandas as pd,numpy as np
S=5134239605407145216; d=pd.read_csv('phot.csv'); rob=lambda x:1.4826*np.nanmedian(abs(x-np.nanmedian(x)))
E=[(2018.4,2019.2),(2019.4,2020.2),(2020.4,2021.2),(2021.4,2022.2),(2022.4,2022.8),(2022.8,2023.2),(2023.4,2023.75),(2023.75,2024.2),(2024.4,2025.2),(2025.4,2026.2),(2026.4,2027)]; R=[]
for b in('zg','zr','zi'):
    x=d[d.band==b]; F=x.pivot_table(index='mjd',columns='sid',values='f2.0'); K=x.pivot_table(index='mjd',columns='sid',values='sky'); g=x.groupby('sid').g.first()
    br=[s for s in F if s!=S and g[s]<18.6 and F[s].notna().mean()>.85]; n=F[br]/F[br].median(); T=n.median(axis=1); sc=n.sub(T,axis=0).abs().median(axis=1)*1.48/T; ok=(T>.4)&(sc<.08); Q=F[ok].div(T[ok],axis=0); V=(K[ok].div(T[ok],axis=0)*2.5*np.pi**.5)**2; y=2000+(Q.index.values-51544.5)/365.25
    def lev(s,a,c):
        m=(y>=a)&(y<c)&Q[s].notna().values
        if m.sum()<4: return np.nan,np.nan,0
        q,w=Q[s].values[m],1/V[s].values[m]; mu=np.average(q,weights=w); k=abs(q-mu)*w**.5<4; mu=np.average(q[k],weights=w[k]); chi=max(1,((q[k]-mu)**2*w[k]).sum()/max(1,k.sum()-1)); return mu,(chi/w[k].sum())**.5,int(k.sum())
    n0=lev(S,2024.7,2026.7); fs=[s for s in F if s!=S and 18.9<g[s]<20.9 and F[s].notna().mean()>.7]; ref={s:lev(s,2024.7,2026.7)[0] for s in fs}; print(b,'images',ok.sum(),'bright',len(br),'faint field stars',len(fs),'normal flux %.1f+-%.1f'%n0[:2])
    for a,c in E:
        f,e,m=lev(S,a,c)
        if not m: continue
        h=np.array([(lev(s,a,c)[0]-ref[s])/n0[0] for s in fs]); R.append((b,a,c,m,f/n0[0],np.hypot(e,0)/n0[0],rob(h),np.nanmedian(h))); print('   %.1f-%.1f n %d share %.3f+-%.3f | field stars shift by %.3f (middle %+.3f) of the same flux'%(a,c,m,f/n0[0],e/n0[0],rob(h),np.nanmedian(h)))
pd.DataFrame(R,columns='band start end images share err field_scatter field_mid'.split()).round(4).to_csv('zseason.csv',index=False)
