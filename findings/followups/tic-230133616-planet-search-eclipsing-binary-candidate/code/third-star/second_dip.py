"""The search for a second dip, with the pass mark set beforehand (chance over all phases below 1%), and fake dips. usage: python second_dip.py"""
import csv,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); P,T0=23.752994,3465.0124; STEP=1/48; N=int(round(P/STEP)); BOX,SIDE=9,18/24
D={}
for f in ("brightness_1.csv","brightness_2.csv"):
    for r in csv.DictReader(open(os.path.join(H,f))): D.setdefault(int(r["sector"]),[]).append((float(r["btjd_tdb"]),float(r["ppm"])))
def op(t):
    """matrix that gives, for every half hour, the depth of a 9 h box with a straight line under it. The main dip (+-6 h) is left out"""
    use=abs((t-T0+P/2)%P-P/2)>=.25; c=np.arange(t.min(),t.max(),STEP); G=np.zeros((len(c),len(t))); ok=np.zeros(len(c),bool); h=BOX/48
    for i,x in enumerate(c):
        k=np.where(use&(abs(t-x)<=h+SIDE))[0]; d=t[k]-x; q=abs(d)<=h
        if len(k)<BOX or q.sum()<BOX or min((d<-h).sum(),(d>h).sum())<SIDE/STEP/3: continue
        G[i,k]=np.linalg.pinv(np.column_stack([np.ones(len(k)),d,-1.*q]))[2]; ok[i]=True
    return c[ok],G[ok]
S=[(s,)+tuple(np.array(v).T) for s,v in sorted(D.items())]; OP=[op(t) for _,t,_ in S]; DEP=[G@y for (_,_,y),(_,G) in zip(S,OP)]
def fold(dep):
    """weighted sums on the phase grid, one line for each sector. The error is the scatter of all depths in that sector"""
    A,W=[],[]
    for (c,_),d in zip(OP,dep): s=1.4826*np.median(abs(d-np.median(d))); j=np.round(((c-T0)/P%1)*N).astype(int)%N; A.append(np.bincount(j,d/s**2,N)); W.append(np.bincount(j,minlength=N)/s**2)
    return np.array(A),np.array(W)
J=np.arange(N); FAR=np.minimum(J,N-J)>.6/P*N
def stat(A,W): a,w=A.sum(0),W.sum(0); ok=(w>.3*np.median(w[w>0]))&FAR; w=np.where(w>0,w,1); return np.where(ok,a/np.sqrt(w),np.nan),a/w,1/np.sqrt(w)
A,W=fold(DEP); s,d,e=stat(A,W); r=np.random.default_rng(1); I=np.arange(len(A))[:,None]; top=[]
for _ in range(5000): k=(J[None]+r.integers(0,N,len(A))[:,None])%N; top.append(np.nanmax(stat(A[I,k],W[I,k])[0]))
top=np.array(top); m=int(np.nanargmax(s)); lim=np.percentile(top,99); print(f"{len(S)} sectors. Strongest dip: phase {m/N:.4f}, depth {d[m]:.0f} +- {e[m]:.0f} ppm, strength {s[m]:.2f}"); print(f"chance of a dip as strong at any phase, from 5000 runs with shifted sectors: {np.mean(top>=s[m])*100:.1f}% (pass mark 1%, strength {lim:.2f})")
for n,k in (("2019-20",[x[0]<27 for x in S]),("2021-22",[40<=x[0]<=60 for x in S]),("2024",[x[0]>=73 for x in S])): _,b,c=stat(A[k],W[k]); print(f"   {n}: {b[m]:.0f} +- {c[m]:.0f} ppm")
r=np.random.default_rng(5); ph=[]
while len(ph)<200:
    p=r.uniform()
    if min(p,1-p)*P>1 and abs(p-.44)*P>1: ph.append(p)
F={}
for p in ph:
    B=[G@(-np.clip((4.5/24+STEP/2-abs(((t-T0)/P-p+.5)%1-.5)*P)/STEP,0,1)) for (_,t,_),(_,G) in zip(S,OP)]
    for f in (100,150,200,250,300,400): x=stat(*fold([a+f*b for a,b in zip(DEP,B)]))[0]; F.setdefault(f,[]).append(np.nanmax(np.where(abs((J/N-p+.5)%1-.5)*P<=.2,x,np.nan))>=lim)
print("fake dips that pass the mark, 200 for each depth: "+", ".join(f"{f} ppm {np.mean(v)*100:.0f}%" for f,v in F.items()))
