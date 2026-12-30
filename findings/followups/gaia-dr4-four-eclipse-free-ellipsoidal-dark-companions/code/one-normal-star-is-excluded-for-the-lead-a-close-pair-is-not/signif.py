"""Blue excess of each target with the noise of its own spectrum carried through the whole method, and the same for ordinary giants in tidal orbits"""
import glob
from pair import *
rng=np.random.default_rng(3); O=[]
def one(m,F,E):
    R=m(F); V=m(F+rng.normal(size=(1000,68))*E); return {n:(R[n][0],m.sc[n],V[n].std()) for n in('420-460','460-500')}
for k in 'ABCD':
    p,f,e=load(k); i=np.where(p.source_id==ID[k])[0][0]; m=Meter(p,f,e,p.iloc[i]); a=one(m,f[i:i+1],e[i:i+1]); nb=np.median(e[i][W>500]/f[i][W>500]); typ=np.median(e[m.idx][:,W>500]/f[m.idx][:,W>500])
    print(k,'noise per bin %.3f, typical giant %.3f;'%(nb,typ),'; '.join('%s nm %+.3f +- %.3f (scatter %.3f, own %.3f) = %.1f sigma'%(n,v,np.hypot(s,o),s,o,v/np.hypot(s,o)) for n,(v,s,o) in a.items())); O.append((k,ID[k],nb,*[x for v in a.values() for x in v]))
    if k=='A': KA=(p,f,e)
l=pd.read_csv('ell.csv').set_index('source_id'); print('\nordinary giants with a speed orbit of 15 to 150 days, mass function below 0.15, visible change of light'); q=[]
for g in sorted(glob.glob('ellx/*.csv')):
    x=pd.read_csv(g); s=int(x.source_id[0]); F=x.flux.values[:340].reshape(68,5).mean(1)[None]; E=np.sqrt((x.flux_error.values[:340].reshape(68,5)**2).mean(1))[None]; r=l.loc[s].copy(); r['source_id']=s
    p,f,e=KA; f2=np.vstack([f,F]); p2=pd.concat([p,pd.DataFrame([r])[[c for c in p.columns if c in r.index]]],ignore_index=True); m=Meter(p2,f2,e,p2.iloc[-1]); a=one(m,F,E); nb=np.median(E[0][W>500]/F[0][W>500])
    q.append([a[n][0]/np.hypot(*a[n][1:]) for n in a]); print('  %d G %.1f P %.1f amp %.3f noise %.3f; '%(s,r.gm,r.period,np.sqrt(r.ng)/r.fe,nb)+'; '.join('%s %+.3f +- %.3f'%(n,v,np.hypot(ss,o)) for n,(v,ss,o) in a.items())); O.append(('control',s,nb,*[x for v in a.values() for x in v]))
q=np.array(q); print('controls',len(q),'median sigma',np.median(q,0).round(2),'bluer than 2 sigma',(q<-2).sum(0),'redder than 2 sigma',(q>2).sum(0))
pd.DataFrame(O,columns='kind source_id noise d420 sc420 own420 d460 sc460 own460'.split()).round(4).to_csv('signif.csv',index=False)
