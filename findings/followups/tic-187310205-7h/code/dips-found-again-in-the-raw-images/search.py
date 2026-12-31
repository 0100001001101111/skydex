"""Blind period search in our own light curves (each campaign, and both together), in upside-down light, with shuffled days; period and phase; odd/even; halves; shape."""
from choose import *
S={}
for c in(6,17):
    a=eval(open('best%d.txt'%c).read(),{'np':np})[0]; t,r,sd,v=series(*a); x=r[v]-np.mean(r[v]); S[c]=(t[v],x/np.std(x),1e6*np.std(x))
REF=2874.42; W=.7/24
def spec(t,x,f,n=48):
    """for each frequency: strength in n start bins (dip positive), start bins fixed to REF so campaigns can be added"""
    o=np.empty((len(f),n))
    for i,q in enumerate(f):
        p=(((t-REF)*q)%1*n).astype(int)%n; s=np.bincount(p,x,n); k=np.bincount(p,minlength=n).astype(float); m=max(1,int(round(W*q*n))); K=np.ones(m); s2=np.convolve(np.r_[s,s[:m-1]],K,'valid'); k2=np.convolve(np.r_[k,k[:m-1]],K,'valid'); o[i]=-s2/np.sqrt(np.maximum(k2*(1-k2/len(t)),1))
    return o
F1=np.arange(2.,7.06,.0012); FJ=np.arange(2.,7.06,.00004)
def one(a): c,i,sg,seed=a; t,x,_=S[c]; x=sg*x; x=shuf(t,x,seed) if seed else x; return spec(t,x,F1[i::9]).max(1)
def shuf(t,x,seed): r=np.random.default_rng(seed); d=((t-t[0])/1.5).astype(int); u=np.unique(d); o=np.concatenate([np.where(d==j)[0] for j in r.permutation(u)]); return x[o]
def joint(a): i,sg=a; f=FJ[i::45]; A=spec(*S[6][:2],f); B=spec(*S[17][:2],f); J=sg*(A+B)/2**.5; J=np.where(np.minimum(sg*A,sg*B)>0,J,0); return J.max(1)
def near(seed):
    """strongest in shuffled campaign 6 within 0.002/d of the campaign 17 frequency"""
    t,x,_=S[6]; return spec(t,shuf(t,x,seed),np.arange(1/P0-.002,1/P0+.002,.0004)).max()
if __name__=='__main__':
    with Pool(9) as p:
        for c in(6,17):
            for sg in(1,-1):
                z=np.empty(len(F1)); R=p.map(one,[(c,i,sg,0) for i in range(9)]); [z.__setitem__(slice(i,None,9),q) for i,q in enumerate(R)]; i=z.argmax(); n=abs(F1-1/P0)<.004; print('campaign',c,'real' if sg>0 else 'upside down','strongest %.2f at P %.4f d; at 0.2928 d %.2f, rank %d of %d'%(z[i],1/F1[i],z[n].max(),(z>z[n].max()).sum()+1,len(F1)))
        for sg in(1,-1):
            z=np.empty(len(FJ)); R=p.map(joint,[(i,sg) for i in range(45)]); [z.__setitem__(slice(i,None,45),q) for i,q in enumerate(R)]; o=[]; w=z.copy()
            for _ in range(5): i=w.argmax(); o.append((round(1/FJ[i],6),round(w[i],2))); w[abs(FJ-FJ[i])<.0004]=0
            print('both campaigns','real' if sg>0 else 'upside down',o)
        q=np.array(p.map(near,range(1,901))); t,x,_=S[6]; me=spec(t,x,np.arange(1/P0-.002,1/P0+.002,.0004)).max(); print('campaign 6 at the period of campaign 17: %.2f; 900 shuffled: middle %.2f, largest %.2f'%(me,np.median(q),q.max()))
    # fine: period and time from own data
    E=[(p_,T_) for p_ in P0+np.arange(-1.2e-4,1.21e-4,1e-6) for T_ in T0+np.arange(-.016,.0161,.002)]
    def st(p_,T_): return sum((dip(S[c][0],S[c][1],np.ones(len(S[c][0]),bool),p_,T_)[0]*S[c][2]/1e6)/(dip(S[c][0],S[c][1],np.ones(len(S[c][0]),bool),p_,T_)[1]*S[c][2]/1e6) for c in(6,17))/2**.5
    Z=np.array([st(*e) for e in E]); i=Z.argmax(); print('own best: P %.6f T-shift %.1f min strength %.2f; at the entry clock %.2f'%(E[i][0],(E[i][1]-T0)*1440,Z[i],st(P0,T0)))
    for nm,sel in(('even',lambda n:n%2==0),('odd',lambda n:n%2==1)):
        a=b=0
        for c in(6,17):
            t,x,s=S[c]; n=np.round((t-T0)/P0).astype(int); D,e=dip(t,x,sel(n)); a+=D*s/1e6/(e*s/1e6)**2; b+=1/(e*s/1e6)**2
        print(nm,'%.0f +- %.0f ppm'%(a/b,b**-.5))
    for c in(6,17):
        t,x,s=S[c]; h=np.median(t); print('campaign',c,'halves',['%.0f +- %.0f'%tuple(v*s/1e6 for v in dip(t,x,g)) for g in(t<h,t>=h)])
    # shape and half phase
    e=np.arange(-.146,.1465,.2928/24); num=np.zeros(24); den=np.zeros(24); I=np.zeros(24); Dn=np.zeros(24)
    for c in(6,17):
        t,x,s=S[c]; q=ph(t); b=np.clip(((q+P0/2)/P0*24).astype(int),0,23); y=x*s; w=1/s**2; num+=np.bincount(b,y*w,24); den+=np.bincount(b,minlength=24)*w
    print('folded (ppm):',(num/den).round(0),'error %.0f'%np.mean(den**-.5)); open('p_fold.csv','w').write('x,y\n'+''.join('%.2f,%.1f\n'%(((j+.5)/24-.5)*P0*24,num[j]/den[j]) for j in range(24)))
