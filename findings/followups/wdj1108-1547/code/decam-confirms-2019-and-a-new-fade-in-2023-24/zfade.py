"""ZTF, circle of 2 pixels: 2022-24 against the other seasons, for the star and each field star; shuffled seasons; shorter periods; DECam next to Gaia"""
import pandas as pd,numpy as np
S=3562532882197308288; d=pd.read_csv('phot.csv'); rng=np.random.default_rng(1); D={}
for b in('zg','zr'):
    x=d[d.band==b]; F=x.pivot_table(index='mjd',columns='sid',values='f2.0'); K=x.pivot_table(index='mjd',columns='sid',values='sky'); g=x.groupby('sid').g.first()
    br=[s for s in F if s!=S and g[s]<17.8 and F[s].notna().mean()>.9]; n=F[br]/F[br].median(); T=n.median(axis=1); sc=n.sub(T,axis=0).abs().median(axis=1)*1.48/T; ok=(T>.4)&(sc<.06)
    D[b]=(F[ok].div(T[ok],axis=0),(K[ok].div(T[ok],axis=0)*2.5*np.pi**.5)**2,2000+(F.index.values[ok]-51544.5)/365.25,[s for s in F if s!=S and 18.9<g[s]<20.1 and F[s].notna().mean()>.8]); print(b,'images',ok.sum(),'bright comparison stars',len(br),'last',D[b][2].max())
def lev(b,s,m):
    Q,V,y,_=D[b]; m=m&Q[s].notna().values
    if m.sum()<4: return np.nan,np.nan,0
    q,w=Q[s].values[m],1/V[s].values[m]; mu=np.average(q,weights=w); k=abs(q-mu)*w**.5<4; mu=np.average(q[k],weights=w[k]); chi=max(1,((q[k]-mu)**2*w[k]).sum()/max(1,k.sum()-1)); return mu,(chi/w[k].sum())**.5,int(k.sum())
def dm(b,s,A,B):
    a,c=lev(b,s,A),lev(b,s,B); return -2.5*np.log10(a[0]/c[0]),1.0857*np.hypot(a[1]/a[0],c[1]/c[0]),a[2],c[2]
for nm,fa,fb in(('2022-24 against 2018-22 and 2024-26',lambda y:(y>2022.7)&(y<2024.7),lambda y:~((y>2022.7)&(y<2024.7))),('2022-24 against 2018-22',lambda y:(y>2022.7)&(y<2024.7),lambda y:y<2022.7),('2024-26 against 2018-22',lambda y:y>2024.7,lambda y:y<2022.7)):
    print(nm); tot={}
    for b in D:
        y=D[b][2]; r=dm(b,S,fa(y),fb(y)); C={s:dm(b,s,fa(y),fb(y)) for s in D[b][3]}; v=np.array([c[0] for c in C.values()]); print('  ',b,'star %+.3f+-%.3f (%d against %d)'%r,'| %d field stars: %.3f typical, %+.3f to %+.3f'%(len(v),np.sqrt(np.mean(v**2)),v.min(),v.max()))
        for s,c in [(S,r)]+list(C.items()): tot.setdefault(s,[]).append((c[0],c[1]))
    z={s:(np.average([t[0] for t in v],weights=[1/t[1]**2 for t in v]),sum(1/t[1]**2 for t in v)**-.5) for s,v in tot.items() if len(v)==2}; o=np.array([v[0] for s,v in z.items() if s!=S]); os_=np.array([v[0]/v[1] for s,v in z.items() if s!=S]); print('   both %+.3f+-%.3f = %.1f sigma | field stars %+.3f to %+.3f, largest %.1f sigma'%(*z[S],z[S][0]/z[S][1],o.min(),o.max(),abs(os_).max()))
    if 'and' in nm:
        # shuffle nights
        c=0;M=2000
        for _ in range(M):
            t=[]
            for b in D:
                y=D[b][2]; A=rng.permutation(fa(y)); r=dm(b,S,A,~A); t.append(r)
            c+=np.average([q[0] for q in t],weights=[1/q[1]**2 for q in t])>=z[S][0]
        print('   shuffled images as faint: %d of %d'%(c,M))
print('shorter periods, both colours, against the mean of 2018-22'); E=[(2018.2,2018.6),(2018.8,2019.2),(2019.2,2019.6),(2019.8,2020.6),(2020.8,2021.2),(2021.2,2021.6),(2021.8,2022.6),(2022.8,2023.2),(2023.2,2023.6),(2023.8,2024.15),(2024.15,2024.6),(2024.8,2025.2),(2025.2,2025.6),(2025.8,2026.15),(2026.15,2026.6)]; P=[]
for a,c in E:
    t=[dm(b,S,(D[b][2]>=a)&(D[b][2]<c),D[b][2]<2022.7) for b in D]; t=[q for q in t if np.isfinite(q[0])]
    if not t: continue
    m=np.average([q[0] for q in t],weights=[1/q[1]**2 for q in t]); e=sum(1/q[1]**2 for q in t)**-.5; n=sum(q[2] for q in t); ym=np.mean(np.concatenate([D[b][2][(D[b][2]>=a)&(D[b][2]<c)] for b in D])); P.append((ym,m,e,n)); print('   %.1f-%.2f %+.3f+-%.3f (%d)'%(a,c,m,e,n))
q=pd.read_csv('src/epochs.csv'); G=q[q.survey=='Gaia']; g=G[G.yr>2018.2]; z=np.average(g.delta); print('Gaia mean 2018.2-2020.05: %+.3f (%d visits) above normal; used to put ZTF on the scale of the normal level'%(z,len(g)))
gg=[(r.yr,r.delta) for r in G.itertuples()]
# zero of ZTF: match to Gaia in 2018.2-2020.05
t=[(dm(b,S,(D[b][2]>2018.2)&(D[b][2]<2020.1),D[b][2]<2022.7)) for b in D]; off=z-np.average([x[0] for x in t],weights=[1/x[1]**2 for x in t]); eo=np.hypot(sum(1/x[1]**2 for x in t)**-.5,g.delta.std()/len(g)**.5); print('ZTF zero against normal level: %+.3f+-%.3f'%(off,eo))
f=lambda n,L: pd.DataFrame([(round(a-2000,2),round(100*b,1)) for a,b in L],columns=['year','off']).to_csv(n,index=False)
f('p_gaia.csv',gg); f('p_ztf.csv',[(a,b+off) for a,b,_,_ in P]); f('p_ps1.csv',[(r.yr,r.delta) for r in q[q.survey=='Pan-STARRS'].itertuples()])
k=pd.read_csv('decam.csv'); k=k[(k.band!='z')&(k.ctl_sd<.06)]; f('p_decam.csv',[(2000+(r.mjd-51544.5)/365.25,r.f1) for r in k.itertuples()]); print(len(k),'DECam exposures plotted')
