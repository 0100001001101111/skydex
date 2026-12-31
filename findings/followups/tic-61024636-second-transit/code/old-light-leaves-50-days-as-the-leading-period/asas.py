"""ASAS-SN: every image corrected with the median of 24 comparison stars in the same images, each camera's level removed (median of its visits within 60 days, the night itself left out), pictures of one visit averaged (two at least), the 2020 dip itself left out; then the same test as for SuperWASP. Controls: comparison stars in place of the star, moved times, planted dips. -> asas.csv, visits.npz"""
import numpy as np,pandas as pd,glob,os,test as q
from multiprocessing import Pool
T='6712580025863902720'; CL=2.   # one visit can change ln odds by 2 at most, so that no single bad image decides
def read(f):
    d=pd.read_csv(f,comment='#'); d=d[(d.detected==1)&(d.mag_err<.05)]; d['mag']=pd.to_numeric(d.mag,errors='coerce'); d['key']=d.camera.astype(str)+'_'+d.image_num.astype(str)+d.band; return d.drop_duplicates('key').set_index('key')
def build():
    F=['as/%s.csv'%T]+sorted(f for f in glob.glob('as/*.csv') if T not in f); D=[read(f) for f in F]; idx=D[0].index; M=np.array([d.mag.reindex(idx).values for d in D]); t=D[0].bjd.values-2457000; cam=(D[0].camera+D[0].band).values
    for c in np.unique(cam): M[:,cam==c]-=np.nanmedian(M[:,cam==c],axis=1)[:,None]
    out=[]
    for s in range(len(F)):
        o=[k for k in range(1,len(F)) if k!=s]; r=1e3*(M[s]-np.nanmedian(M[o],axis=0)); sp=1.4826e3*np.nanmedian(abs(M[o]-np.nanmedian(M[o],axis=0)),axis=0); ok=np.isfinite(r)&(sp<40)
        df=pd.DataFrame(dict(t=t[ok],r=r[ok],c=cam[ok])).sort_values('t'); df=df.sort_values(['c','t']); df['v']=((df.t.diff().abs()>.02)|(df.c!=df.c.shift())).cumsum(); g=df.groupby('v').agg(t=('t','mean'),r=('r','median'),n=('r','size'),c=('c','first')).reset_index(drop=True).sort_values('t'); V=[]
        for c,h in g.groupby('c'):
            a,b,n=h.t.values,h.r.values,h.n.values
            for k in range(len(a)):
                i=(abs(a-a[k])<60)&(abs(a-a[k])>.4)
                if i.sum()>=8: V.append((a[k],b[k]-np.median(b[i]),1.4826*np.median(abs(b[i]-np.median(b[i]))),n[k]))
        V=np.array(V); V=V[(V[:,3]>=2)&(V[:,2]<30)&(abs(V[:,0]-q.T1)>.3)]; out.append(V)
    return F,out
def P_(V): return [(np.array([a]),np.array([b]),np.array([[1/(s*s*1.15)]]),a,a) for a,b,s,_ in V]
def full(V,n,shift=0,plant=None):
    """ln odds over t2, and the best depth at the most likely t2"""
    t,y,s=V[:,0]+shift,V[:,1].copy(),V[:,2]*1.07; L=[]; 
    if plant is not None: p=(plant-q.T1)/n; h=(t-q.T1-np.round((t-q.T1)/p)*p)*24; y=y+q.trap(h,q.D,q.A,q.B)
    for g in q.G:
        p=(g-q.T1)/n; h=(t-q.T1-np.round((t-q.T1)/p)*p)*24; m=q.trap(h,1,q.A,q.B); i=m>0; w=m[i]/s[i]**2; a=(w*y[i]).sum(); b=(w*m[i]).sum(); L.append((np.clip(q.D*w*y[i]-.5*q.D**2*w*m[i],-CL,CL).sum(),a,b,i.sum()))
    L=np.array(L); k=L[:,0].max(); j=q.W.argmax(); return k+np.log((q.W*np.exp(L[:,0]-k)).sum()),L[j,1]/max(L[j,2],1e-9),1/np.sqrt(max(L[j,2],1e-9)),int(L[j,3])
def job(a):
    n,V=a; S=[s for s in np.random.default_rng(5).uniform(-40,40,300) if abs(s)>.6]; g=np.random.default_rng(6).choice(q.G,150,p=q.W)
    return [full(V[0],n),[full(V[0],n,s)[0] for s in S],[full(V[0],n,s,x)[0] for s,x in zip(S,g)],[full(v,n)[0] for v in V[1:]]]
if __name__=='__main__':
    F,V=build(); print('visits',len(V[0]),'scatter %.1f mmag'%np.median(V[0][:,2]),'from',V[0][:,0].min().round(1),'to',V[0][:,0].max().round(1)); np.savez('visits.npz',v=V[0])
    E=pd.read_csv('entry/periods.csv').period_d.values; N=[int(round(1051.447/p)) for p in E]
    with Pool(9) as p: R=p.map(job,[(n,V) for n in N],chunksize=1)
    L=[]
    for n,(r,a,b,c) in zip(N,R): a,b,c=map(np.array,(a,b,c)); L.append((n,1051.457/n,r[3],r[1],r[2],r[0],np.median(a),(a>=r[0]).mean(),np.median(b),(b<=r[0]).mean(),(c>=r[0]).mean()))
    d=pd.DataFrame(L,columns='n,period_d,visits_in_dip,depth,err,ln_odds,typical_no_dip,no_dip_as_high,typical_true,true_as_low,controls_as_high'.split(',')); d.to_csv('asas.csv',index=False,float_format='%.3f'); print(d.round(2).to_string())
