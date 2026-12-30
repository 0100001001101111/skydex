"""Drop of 2024 in every star; date of the drop; the two fades aligned by time since the drop; how often a control star would do the same"""
import pandas as pd,numpy as np
from asan import o,ids,S,H,C,hot
h=[i for i in H if o[i].notna().sum()>300]; hm=o[h].median(axis=1).where(o[h].notna().sum(axis=1)>=3)
rng=np.random.default_rng(1)
def lev(x):
    x=np.asarray(pd.Series(x).dropna())
    if len(x)<5: return np.nan,np.nan,len(x)
    b=[np.median(rng.choice(x,len(x))) for _ in range(400)]; return -2.5*np.log10(np.median(x)),1.0857*np.std(b)/np.median(x),len(x)
W=lambda a,b:(o.y>=a)&(o.y<b)
print('hot stars used',h); print('1. drop: 2024.6 to 2026.42 minus 2020.6 to 2024.31; brightening: 2020.6-2024.31 minus 2018.42-2019.42'); R=[]
for i in [S]+C+h:
    a,b,c=lev(o[i][W(2024.6,2026.42)]),lev(o[i][W(2020.6,2024.31)]),lev(o[i][W(2018.42,2019.42)]); R.append((i,a[0]-b[0],np.hypot(a[1],b[1]),b[0]-c[0],np.hypot(b[1],c[1])))
for r in R: print('  ','STAR' if r[0]==S else 'hot ' if r[0] in h else 'comp',r[0],'drop %+.3f+-%.3f  brightening %+.3f+-%.3f'%r[1:])
q=pd.DataFrame(R,columns='id drop de rise re'.split()); q.round(4).to_csv('drops.csv',index=False); print('   others: largest |drop| %.3f, largest |rise| %.3f; hot only %.3f %.3f'%(q['drop'][1:].abs().max(),q.rise[1:].abs().max(),q[q.id.isin(h)]['drop'].abs().max(),q[q.id.isin(h)].rise.abs().max()))
x=(o[S]/hm); print('   star against hot stars only: drop %+.3f+-%.3f'%((lambda a,b:(a[0]-b[0],np.hypot(a[1],b[1])))(lev(x[W(2024.6,2026.42)]),lev(x[W(2020.6,2024.31)]))),' brightening %+.3f+-%.3f'%((lambda a,b:(a[0]-b[0],np.hypot(a[1],b[1])))(lev(x[W(2020.6,2024.31)]),lev(x[W(2018.42,2019.42)]))))
print('2. date of the drop: single step, camera-nights 2023.6 to 2025.4, noise from the scatter')
k=o[W(2023.6,2025.4)][['y',S]].dropna().sort_values('y'); y,f=k.y.values,k[S].values
def step(y,f):
    T=np.arange(2023.9,2025.1,.01); X=[]
    for t in T: a,b=f[y<t],f[y>=t]; X.append(np.abs(a-np.median(a)).sum()+np.abs(b-np.median(b)).sum())
    return T[np.argmin(X)]
t0=step(y,f); bt=[step(y[j],f[j]) for j in (np.sort(rng.integers(0,len(y),len(y))) for _ in range(300))]; print('   best %.2f, 68%% %.2f to %.2f, 95%% %.2f to %.2f'%(t0,*np.percentile(bt,[16,84,2.5,97.5])))
for a,b in((2024.0,2024.15),(2024.15,2024.31),(2024.31,2024.5),(2024.5,2024.6),(2024.6,2024.75)): print('   %.2f-%.2f %+.3f+-%.3f (%d)'%(a,b,*lev(o[S][W(a,b)])))
T1=(2017.489,2017.594); T2=(2024.30,2024.60); t1,t2=np.mean(T1),np.mean(T2); print('3. first drop %s, second %s: lag %.2f (%.2f to %.2f)'%(T1,T2,t2-t1,T2[0]-T1[1],T2[1]-T1[0]))
g=pd.read_csv('gaia_visits.csv'); ov=[]
for r in g[g.y>2017.75].itertuples(): 
    v=lev(o[S][(o.y-r.y).abs()<.12]); 
    if v[2]>=10: ov.append(r.off-v[0])
z=np.median(ov); print('   Gaia minus ASAS-SN zero %.3f (%d visits, scatter %.3f)'%(z,len(ov),np.std(ov)))
E=[(-3.4,-2.4),(-2.4,-1.4),(-1.4,-.7),(-.7,0),(.1,.55),(.55,1.3),(1.3,1.8),(1.8,2.55)]; P=[]
for a,b in E:
    A=lev(o[S][W(t1+a,t1+b)]) if b>0 else (np.nan,np.nan,0); Ah=lev(x[W(t1+a,t1+b)]) if b>0 else (np.nan,np.nan,0); Gv=g[(g.y>t1+a)&(g.y<t1+b)].off-z; B=lev(o[S][W(t2+a,t2+b)]); Bh=lev(x[W(t2+a,t2+b)])
    P.append((a,b,Gv.median(),1.253*Gv.std()/max(1,len(Gv))**.5,len(Gv),*A,*B,Ah[0],Ah[1],Bh[0],Bh[1])); print('   years %+.2f to %+.2f | Gaia %+.3f+-%.3f (%d) | ASAS-SN first %+.3f+-%.3f (%d) | second %+.3f+-%.3f (%d) | against hot: %+.3f+-%.3f, %+.3f+-%.3f'%P[-1])
pd.DataFrame(P).round(4).to_csv('aligned.csv',index=False)
print('4. return since mid 2026: Jun-Dec 2026 minus Aug 2024 to May 2026')
for n,s in [('star',o[S]),('star/hot',x)]+[(str(i)[-7:],o[i]) for i in h]+[('c'+str(i)[-6:],o[i]) for i in C]: a,b=lev(s[W(2026.42,2027)]),lev(s[W(2024.6,2026.42)]); print('   %-9s %+.3f+-%.3f (%d)'%(n,a[0]-b[0],np.hypot(a[1],b[1]),a[2]))
m=o.assign(q=np.floor((o.y-2017.5)*5)); pp=[]
for w,s in m.groupby('q'):
    v=lev(s[S]); 
    if v[2]>=15: pp.append((round(s.y.median()-2000,2),round(100*v[0],2)))
for n,L in(('p_asassn.csv',pp),('p_gaia.csv',[(round(r.y-2000,2),round(100*(r.off-z),2)) for r in g.itertuples()])): pd.DataFrame(L,columns=['year','off']).to_csv(n,index=False)
