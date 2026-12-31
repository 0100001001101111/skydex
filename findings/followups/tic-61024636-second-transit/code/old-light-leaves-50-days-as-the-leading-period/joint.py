"""All light together: SuperWASP + ASAS-SN + Gaia, one common middle time t2 for all, and variants of every setting. -> joint.csv, variants.csv, visits_in_dips.csv"""
import numpy as np,pandas as pd,test as q,asas as a
import os
OUT=os.environ.get('OUT','.')+'/'
D0=q.D
E=pd.read_csv('entry/periods.csv').period_d.values; N=[int(round(1051.447/p)) for p in E]
out,sw,sn=q.wasp(); PW=q.prep(out,sw,sn); PG=q.gaia(); F,V=a.build(); V0=V[0]
def asl(V,n,D=D0,s0=1.07,clip=2.):
    t,y,s=V[:,0],V[:,1],V[:,2]*s0; r=[]
    for g in q.G:
        p=(g-q.T1)/n; h=(t-q.T1-np.round((t-q.T1)/p)*p)*24; m=q.trap(h,D,q.A,q.B); i=m>0; f=(y[i]*m[i]-.5*m[i]**2)/s[i]**2
        if clip: f=np.clip(f,-clip,clip)
        r.append(f.sum())
    return np.array(r)
def wl(n,D=D0*.98): return np.array([q.lnodds(PW,(g-q.T1)/n,g,D) for g in q.G])
def gl(n): return np.array([q.lnodds(PG,(g-q.T1)/n,g,D0) for g in q.G])
def mar(L,W=q.W): k=L.max(); return k+np.log((W*np.exp(L-k)).sum())
if __name__=='__main__':
    U=np.ones(len(q.G))/len(q.G); R=[]; X=[]; Z=[]
    for n in N:
        w,s,g=wl(n),asl(V0,n),gl(n); R.append((n,1051.457/n,mar(w),mar(s),mar(g),mar(w+s+g)))
        v=lambda m:mar(asl(V0[m],n))
        g_=V0[:,0]>2200    # after the switch from V to g
        rng=V0[:,2]
        X.append((n,1051.457/n,mar(s),v(~g_),v(g_),v(V0[:,3]>=3),v(rng<np.median(rng)),mar(asl(V0,n,clip=None)),mar(asl(V0,n,D=13.)),mar(s,U),mar(w),mar(wl(n,13.)),mar(w,U),(s+w+g).max()))
        k=q.W.argmax(); p=(q.G[k]-q.T1)/n; h=(V0[:,0]-q.T1-np.round((V0[:,0]-q.T1)/p)*p)*24
        for i in np.where(abs(h)<2.6)[0]: Z.append((n,round(p,3),V0[i,0],h[i],V0[i,1],V0[i,2],int(V0[i,3])))
    c='n,period_d,wasp,asassn,gaia,all'.split(','); R=pd.DataFrame(R,columns=c)
    R.to_csv(OUT+'joint.csv',index=False,float_format='%.3f'); print(R.round(2).to_string())
    X=pd.DataFrame(X,columns='n,P,asas,V_only,g_only,3_images,quiet_half,noclip,depth13,flat_t2,wasp,wasp13,wasp_flat,best_t2_all'.split(',')); X.to_csv(OUT+'variants.csv',index=False,float_format='%.2f'); print(X.round(1).to_string())
    Z=pd.DataFrame(Z,columns='n,period_d,btjd,hours_from_middle,mmag_fainter,noise,images'.split(',')); Z.to_csv(OUT+'visits_in_dips.csv',index=False,float_format='%.3f'); print(Z[Z.n.isin([29,2,4,12,13,17])].round(1).to_string())
