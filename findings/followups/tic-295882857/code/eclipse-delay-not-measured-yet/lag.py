"""TIC 295882857: do my pixels and QLP share a clock (lag of the star's own wiggles)? And season shifts for narrow dips, both versions restricted to the same half hours."""
from scan import *
A=data('cut',1.6);C2=data('cut',2.3);Q_=data('qlp',0)
def lag(a,b):
    v=[];G=np.arange(-40,40.1,2)
    for g in G:x=np.interp(b[1]+g/1440,a[1],a[2]);ok=np.min(abs(a[1][None]-b[1][:,None]),1)<.02;v.append(np.corrcoef(x[ok],b[2][ok])[0,1])
    v=np.array(v);j=v.argmax();return G[j],v[j]
for a,c,b in zip(A,C2,Q_):print('S%d lag QLP-pixels %.0f min (match %.2f); two apertures %.0f min (match %.2f)'%(a[0],*lag(a,b),*lag(a,c)))
def common(X,Y):
    o=[]
    for x,y in zip(X,Y):k=np.min(abs(y[1][None]-x[1][:,None]),1)<.012;o.append((x[0],x[1][k],x[2][k]))
    return o
def go(a):
    n,O,w=a;W=sparse(bend.white(O));c,dp,T,sh=grid(O,W,w);ok=B[c<c.min()+1];return n,w,B[c.argmin()],ok.min(),ok.max(),np.interp(0,B,c)-c.min(),[round(sh[x.argmin()]*1440) for x in T],dp
if __name__=='__main__':
    J=[(n,O,w) for n,O in(('pixels 1.6',A),('pixels 2.3',C2),('QLP',Q_),('pixels 1.6, shared times',common(A,Q_)),('QLP, shared times',common(Q_,A))) for w in(.06,.08,.1,.12)]
    with Pool(8) as p:
        for z in p.map(go,J,chunksize=1):print('%-26s width %.2f bend %+.0f (%+.0f..%+.0f) no bend costs %.1f season shifts %s depths %.0f/%.0f'%(*z[:7],*z[7]))
