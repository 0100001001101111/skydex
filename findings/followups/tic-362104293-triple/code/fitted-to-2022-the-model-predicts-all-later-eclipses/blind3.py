"""Final blind test: every eclipse the entry did not time, official 2-minute light curves, stray-light flags (4096) allowed; the same recipe on the 48 shared eclipses as a control"""
from blind2 import *
GG=L[(L.q&~4096)==0]
def row(s,n,D):
    m,y,g=get(s,n,D) if len(D[(D.sector==s)&(np.abs(D.t-T0-(n//2)*P-(n%2)*ph*P)<.28)]) else (np.array([]),)*3
    if len(m)<60: return None
    core=(np.abs(m-PR.best[n])<90).sum()/90; lo,hi=(m<-105).sum(),(m>105).sum()
    if core<.15 or max(lo,hi)<20: return None
    if core>.93 and min(lo,hi)>20:      # whole: free depth, like the shared ones
        H=np.c_[(g.cx-g.cx.median())/mad(g.cx),(g.cy-g.cy.median())/mad(g.cy)]; r=tfit(m,y,n,H=np.clip(H,-6,6)); return 'whole',core,r[0],.2,r[2],0.
    z=meas(m,y,n,dep(n,0)); have=np.unique(np.round((m-z)/2)); C=[]
    for q in W[(W.secondary==n%2)&(W.halfcycle!=n)].itertuples():
        a,b,_=get(q.sector,q.halfcycle); k=np.isin(np.round((a-q.seen)/2),have)
        if k.sum()>.8*len(have): C.append(meas(a[k]-q.seen,b[k]/np.median(b[k]),n,dep(q.halfcycle,0)))
    return 'cut',core,z-np.median(C),max(mad(np.array(C)),.2),np.nan,np.median(C)
if __name__=='__main__':
    used=set(e.index); R=[]
    for s in sorted(L.sector.unique()):
        for n in range(-2,140):
            if n in used: continue
            r=row(s,n,GG)
            if r is None: continue
            c=T0+(n//2)*P+(n%2)*ph*P; g=GG[(GG.sector==s)&(np.abs(GG.t-c)<.0625)]; R.append((n,s,r[0],100*r[1],100*(g.q==4096).mean(),r[2],r[3],PR.best[n],PR.lo[n],PR.hi[n],PR.linear[n],r[4],r[5]))
    R=pd.DataFrame(R,columns='halfcycle sector kind cover stray seen err best lo hi linear depth bias'.split()); R['model']=R.seen-R.best; R['clock']=R.seen-R.linear; R['btjd']=T0+(R.halfcycle//2)*P+(R.halfcycle%2)*ph*P+R.seen/1440; R.round(4).to_csv('blind3.csv',index=False); print(R.round(2).to_string(index=False))
    u=W[W.used.astype(bool)]; j=u.model-u.model.median(); print('shared eclipses in our times: minus model rms %.2f, 95%% within %.2f, largest %.2f'%((j**2).mean()**.5,np.percentile(np.abs(j),95),np.abs(j).max()))
    for k,g in (('all',R),('whole',R[R.kind=='whole']),('cut',R[R.kind=='cut'])):
        if len(g): print('%-6s n %d: model rms %.2f, weighted mean %+.2f, chi2 %.1f with extra 0.42 min: %.1f | straight clock rms %.2f'%(k,len(g),(g.model**2).mean()**.5,np.average(g.model,weights=1/(g.err**2+.18)),((g.model/g.err)**2).sum(),(g.model**2/(g.err**2+.18)).sum(),(g.clock**2).mean()**.5))
