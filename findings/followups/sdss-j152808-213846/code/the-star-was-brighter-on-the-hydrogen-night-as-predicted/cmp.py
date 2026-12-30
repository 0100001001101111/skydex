"""Star against the other stars on the same plate"""
import pandas as pd,numpy as np
d=pd.read_csv('ew.csv'); d['night']=d.time_mjd.astype(int); d['plate']=d.file.str[:4]
for k in('3949-55650-0316','2161-53878-0003'):
    q=d[d.file==k]; print(k); print(q.assign(s=q.ew.map('{:.1f}'.format)+'±'+q.err.map('{:.1f}'.format)).pivot_table(index='time_mjd',columns='line',values='s',aggfunc='first').to_string())
R=[]
for (f,l),g in d[d.plate=='3949'].groupby(['file','line']):
    v=[]
    for n in(55649,55650):
        a=g[g.night==n]; 
        if len(a)<2: break
        W=1/a.err**2; m=(W*a.ew).sum()/W.sum(); v+=[m,W.sum()**-.5]
    if len(v)==4: R.append((f,l,*v,(v[2]-v[0]),(v[2]-v[0])/np.hypot(v[1],v[3])))
R=pd.DataFrame(R,columns='file line n1 e1 n2 e2 change sig'.split()); R.round(3).to_csv('nights.csv',index=False)
for l,g in R.groupby('line'):
    s=g[g.file=='3949-55650-0316']; o=g[g.file!='3949-55650-0316']
    sc=1.48*np.median(abs(o.sig-o.sig.median()))
    if len(s): r=s.iloc[0]; print(f'{l:7s} night1 {r.n1:6.1f}±{r.e1:.1f} night2 {r.n2:6.1f}±{r.e2:.1f} change {r.change:6.1f} = {r.sig:6.1f} sigma | {len(o)} others: robust scatter {sc:.1f} sigma, largest {abs(o.sig).max():.1f} ({o.loc[abs(o.sig).idxmax()].file}), largest change {abs(o.change).max():.1f} A')
