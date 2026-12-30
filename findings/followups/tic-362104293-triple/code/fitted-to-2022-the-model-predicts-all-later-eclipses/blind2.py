"""Blind eclipses from the official 2-minute light curves. Exact pattern of missing images is copied onto whole eclipses as a control"""
from spoc import *
W=pd.read_csv('spoc.csv'); W=W[W.kind=='whole']; G=L[L.q==0]
def get(s,n,D=G): c=T0+(n//2)*P+(n%2)*ph*P; g=D[(D.sector==s)&(np.abs(D.t-c)<.28)].sort_values('t'); return (g.t.values-c)*1440,g.f.values/np.median(g.f),g
def dep(n,t): w=W[(W.secondary==n%2)&(W.halfcycle!=n)].copy(); w['d']=np.abs((w.halfcycle-n)); return w.sort_values('d').head(4).depth.mean()
def meas(m,y,n,d): return tfit(m,y,n,dep=d,deg=1,grid=np.arange(-40,40.01,.25))[0]
def base(m,y):      # brightness outside the eclipse = 1, so that the depth is absolute
    return y
if __name__=='__main__':
    R=[]
    for s,n in((18,7),(26,23),(52,71),(55,76),(56,78),(56,79),(59,84),(75,115)):
        for tag,D in(('good images',G),('with flagged',L)):
            m,y,g=get(s,n,D); 
            if tag=='with flagged': 
                fl=g.q[(g.q>0)&(np.abs(m-PR.best[n])<90)].value_counts(); print('   flags inside the eclipse',dict(fl)); 
                if len(fl)==0 or fl.sum()<3: continue
            d=dep(n,0); z=meas(m,y,n,d); du=abs(meas(m,y,n,d*1.015)-meas(m,y,n,d*.985))/2; C=[]
            have=np.unique(np.round((m-z)/2))
            for q in W[(W.secondary==n%2)&(W.halfcycle!=n)].itertuples():
                a,b,_=get(q.sector,q.halfcycle); r=np.round((a-q.seen)/2); k=np.isin(r,have); 
                if k.sum()<.8*len(have): continue
                C.append(meas(a[k]-q.seen,b[k]/np.median(b[k]),n,dep(q.halfcycle,0)))
            C=np.array(C); sp=mad(C); er=np.hypot(max(sp,.3),0); core=(np.abs(m-PR.best[n])<90).sum()/90; print('%d (S%d) %s: %.0f%% of the eclipse; %+.2f, model %+.2f, clock %+.2f | depth 1.5%% -> %.2f | control n %d median %+.2f spread %.2f'%(n,s,tag,100*core,z,PR.best[n],PR.linear[n],du,len(C),np.median(C),sp)); R.append((n,s,tag,core,z-np.median(C),er,PR.best[n],PR.lo[n],PR.hi[n],PR.linear[n]))
    pd.DataFrame(R,columns='halfcycle sector data cover seen err best lo hi linear'.split()).round(3).to_csv('blind2.csv',index=False)
