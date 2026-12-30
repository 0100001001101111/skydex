"""Eclipse shift in ASAS-SN, season by season, against the clock T = 2474.73 + n x 1.38203636 d. Primary and secondary eclipses together, same shape as in TESS (Gaussian, sigma 20.9 min)"""
import numpy as np,pandas as pd,sys
T0,H=2474.73,2.76407272/2; mad=lambda a:1.4826*np.median(np.abs(a-np.median(a)))
C=pd.read_csv('curves.csv')
def load(f='as/T.csv',show=False):
    d=pd.read_csv(f,comment='#'); d=d[(d.detected==1)&(d.mag_err<.05)].copy(); d['t']=d.bjd-2457000; out=[]
    for (cam,b),g in d.groupby(['camera','band']):
        if len(g)<40: continue
        g=g.sort_values('t').copy(); r=g.mag.values.copy(); t=g.t.values
        for _ in range(2):
            w=np.array([np.median(r[np.abs(t-x)<12]) if (np.abs(t-x)<12).sum()>7 else np.nan for x in t]); r=r-w
        g['f']=-r; g['s']=mad(r[np.isfinite(r)]); g['cam']=cam; out.append(g[np.isfinite(r)&(np.abs(r)<4*g.s)])
        if show: print(cam,b,len(g),'scatter %.4f'%g.s.iloc[0],'median error %.4f'%g.mag_err.median(),'%.0f-%.0f'%(t.min(),t.max()))
    return pd.concat(out)
def ph(t,P=2*H): x=(t-T0)/(P/2); n=np.round(x); return n,(x-n)*P/2*1440
def fit(d,grid=np.arange(-90,90.1,1),depth=None,P=2*H,off=0):
    n,m=ph(d.t.values,P); m=m-off; w=1/d.s.values**2; y=d.f.values; R=[]
    for z in grid:
        g=-np.exp(-.5*((m-z)/21.5)**2); A=np.c_[np.ones(len(y)),g]
        if depth is None: N=A.T@(A*w[:,None]); p=np.linalg.solve(N,A.T@(w*y)); chi=(w*(y-A@p)**2).sum(); R.append((chi,p[1],np.linalg.inv(N)[1,1]**.5))
        else: q=y-depth*g; R.append(((w*(q-np.average(q,weights=w))**2).sum(),depth,0))
    R=np.array(R); i=R[:,0].argmin(); c=R[:,0]-R[i,0]; ok=grid[c<1]; return grid[i],ok.min(),ok.max(),R[i,1],R[i,2],c,R[:,1]
if __name__=='__main__':
    d=load(show=True); print(len(d),'points used'); w=1/d.s**2
    S=[-2600,-2200,-1830,-1470,-1100,-740,-375,-10,355,720,1085,1450,1815,2180,2545,2910,3275,3640,4005,4370,4735]; O=[]
    for a,b in zip(S,S[1:]):
        g=d[(d.t>a)&(d.t<=b)]; n,m=ph(g.t.values)
        if len(g)<30 or (np.abs(m)<30).sum()<6: print('%d-%d: %d points, %d in eclipse'%(a,b,len(g),(np.abs(m)<30).sum())); continue
        z,l,h,dp,de,c,D=fit(g); zf,lf,hf,*_=fit(g,depth=.018); tm=g.t.mean(); pr={k:np.interp(tm,C.btjd,C[k]) for k in('linear','linear4','mode0','mode1')}
        print('%s %4.0f-%4.0f n %4d in eclipse %3d: shift %+4.0f (%+.0f %+.0f) depth %.4f+-%.4f | fixed depth %+4.0f (%+.0f %+.0f) | '%('/'.join(sorted(g.band.unique())),g.t.min(),g.t.max(),len(g),(np.abs(m)<30).sum(),z,l,h,dp,de,zf,lf,hf)+' '.join('%s %+.0f'%q for q in pr.items())); O.append((tm,len(g),z,l,h,dp,de,zf,lf,hf,*pr.values()))
    pd.DataFrame(O,columns='btjd n shift lo hi depth ddepth shift_fd lo_fd hi_fd linear linear4 mode0 mode1'.split()).round(4).to_csv('asas_seasons.csv',index=False)
    # one number for each model: move every point by the predicted shift, then measure depth and leftover shift
    n,m=ph(d.t.values)
    for k in('linear','linear4','mode0','mode1'):
        s=np.interp(d.t,C.btjd,C[k]); q=m-s; A=np.c_[np.ones(len(q)),-np.exp(-.5*(q/21.5)**2)]; N=A.T@(A*w.values[:,None]); p=np.linalg.solve(N,A.T@(w*d.f)); chi=(w*(d.f-A@p)**2).sum(); e=np.linalg.inv(N)[1,1]**.5; print('%-8s depth %.4f +- %.4f (%.1f sigma), chi2 %.1f'%(k,p[1],e,p[1]/e,chi))
