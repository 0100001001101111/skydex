"""Is the fibre brightness what the light curve predicts? Every comparison fibre is treated as if it were the star."""
import pandas as pd,numpy as np,json
F=json.load(open('fit.json')); E=pd.read_csv('exposures.csv')
d=pd.read_csv('flux.csv',dtype={'exposure':str}); d['plate']=d.file.str[:4]
def lcm(b,hjd,sh=0):
    x=2*np.pi*((hjd-F['T0'])*F['f']+sh); p=F['p'][b]; return p[1]*np.cos(x)+p[2]*np.sin(x)+p[3]*np.cos(2*x)+p[4]*np.sin(2*x)
S=[];A={}
for pl,me in(('3949','3949-55650-0316'),('2161','2161-53878-0003')):
    e=E[E.spectrum==me]; hj=e.hjd_minus_2450000.values+2450000
    for b in('g','r'):
        q=d[(d.plate==pl)&(d.band==b)]; p=q.pivot_table(index='file',columns='exposure',values='raw'); p=p.loc[:,p.loc[me].notna()]; p=p[(p>0).all(axis=1)]
        i=q.groupby('file')[['lambda_eff','xf','yf','cls']].first().reindex(p.index); er=q.assign(s=q.err/q.flux).groupby('file').s.max().reindex(p.index)
        k=((i.lambda_eff==i.lambda_eff[me])&(er<.02)&(i.index!='3949-55650-0814'))|(i.index==me); p=p[k]; i=i[k]
        m=-2.5*np.log10(p); m=m.sub(m.mean(axis=1),axis=0)
        def resid(t):   # remove the plate-wide trend with position, fitted without the target
            o=[f for f in m.index if f not in(t,me)]; w=m.loc[o]; X=np.column_stack([np.ones(len(o)),i.xf[o]/300,i.yf[o]/300]); g=np.ones(len(o),bool)
            for _ in range(4):
                c,*_=np.linalg.lstsq(X[g],w.values[g],rcond=None); r=w.values-X@c; s=1.48*np.median(abs(r[g]),axis=0); g=(abs(r)<4*s+1e-9).all(axis=1)
            return m.loc[t].values-np.array([1,i.xf[t]/300,i.yf[t]/300])@c
        R=pd.DataFrame({t:resid(t) for t in m.index}).T; A[pl,b]=(R,hj,me); o=R.drop(me)
        pr=lcm(b,hj); pr-=pr.mean(); print(pl,b,'fibres',len(o),'star',R.loc[me].round(3).values,'predicted',pr.round(3),'scatter',(1.48*(o-o.median()).abs().median()).round(3).values)
        if pl=='3949':
            n=lambda v:v[...,3:].mean(-1)-v[...,:3].mean(-1); a=n(o.values); st=n(R.loc[me].values); print(f'   night 2 minus night 1: star {st:+.3f}, predicted {n(pr):+.3f}; others: robust scatter {1.48*np.median(abs(a-np.median(a))):.3f}, full rms {a.std():.3f}, largest {abs(a).max():.3f}, as large {np.sum(abs(a)>=abs(st))} of {len(a)}')
            n=lambda v:v[...,2]-v[...,0]; a=n(o.values); st=n(R.loc[me].values); print(f'   within night 1, last minus first: star {st:+.3f}, predicted {n(pr):+.3f}; others: robust {1.48*np.median(abs(a-np.median(a))):.3f}, largest {abs(a).max():.3f}, as large and same sign {np.sum(a<=st)} of {len(a)}')
        else:
            n=lambda v:v[...,2]-v[...,0]; a=n(o.values); st=n(R.loc[me].values); print(f'   last minus first: star {st:+.3f}, predicted {n(pr):+.3f}; others: robust {1.48*np.median(abs(a-np.median(a))):.3f}, as large and same sign {np.sum(a<=st)} of {len(a)}')
# scale of the predicted light curve, and best phase shift, g and r averaged (they share the same light losses)
def stack(sh):
    y=[];M=[];C=[]
    for pl in('3949','2161'):
        rg,hj,me=A[pl,'g']; rr=A[pl,'r'][0]; c=rg.index.intersection(rr.index); z=(rg.loc[c]+rr.loc[c])/2; o=z.drop(me); cl=o.clip(-.25,.25); V=np.cov(cl.values.T); 
        pr=(lcm('g',hj,sh)+lcm('r',hj,sh))/2; y.append(z.loc[me].values); M.append(pr-pr.mean()); C.append((V,o))
    return y,M,C
def fit(y,M,V):
    P=[np.linalg.pinv(v,rcond=1e-6) for v in V]; n=sum(m@p@a for m,p,a in zip(M,P,y)); h=sum(m@p@m for m,p in zip(M,P)); return n/h,h**-.5,sum(a@p@a for p,a in zip(P,y)),n*n/h
y,M,C=stack(0); V=[c[0] for c in C]; a,e,c0,dc=fit(y,M,V); print(f'scale of the predicted curve: {a:.2f} ± {e:.2f}; chi2 constant {c0:.1f} -> {c0-dc:.1f}  (6 degrees of freedom)')
for j,pl in enumerate(('3949','2161')):
    q=fit([y[j]],[M[j]],[V[j]]); al=np.array([fit([o],[M[j]],[V[j]])[0] for o in C[j][1].values]); print(pl,f'alone {q[0]:.2f} ± {q[1]:.2f}; other fibres: median {np.median(al):+.2f}, 68% half-range {np.diff(np.percentile(al,[16,84]))[0]/2:.2f}, scale >= star {np.sum(al>=q[0])} of {len(al)}')
sh=np.arange(-.5,.5,.01); c=[]
for s in sh:
    yy,mm,_=stack(s); c.append(sum((a-m)@np.linalg.pinv(v,rcond=1e-6)@(a-m) for a,m,v in zip(yy,mm,V)))
c=np.array(c); ok=sh[c<c.min()+1]; print(f'phase shift of full-size curve: best {sh[c.argmin()]:+.2f}, 1-sigma {ok.min():+.2f}..{ok.max():+.2f}, 2-sigma {sh[c<c.min()+4].min():+.2f}..{sh[c<c.min()+4].max():+.2f}, chi2 {c.min():.1f}, at 0: {c[50]:.1f}, at 0.5: {c[0]:.1f}')
