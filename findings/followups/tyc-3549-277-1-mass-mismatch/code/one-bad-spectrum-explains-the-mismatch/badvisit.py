"""What one bad visit does: (1) drop each visit in turn; (2) plant a dark-companion orbit (K 3.21) and move only visit 25 by the 20.6 km/s by which it differs from the visit 1.8 hours before."""
from swing2 import *
from both import fitb,tune
def one(a):
    S,h,Ks,C,kind,arg=a
    if kind=='drop':i=np.delete(np.arange(len(h)),arg);return par(Ks,scan(S,h,Ks,i,C))[0]
    seed,c,ns,jump=arg;r=np.random.default_rng(seed);S=dict(S);F=[]
    for i in range(len(h)):F.append((basis(S['x']-(3.21*h[i]+(jump if i==25 else 0))/CK,S['lo'],S['hi'],S['dk'])@c)*C[i]+r.normal(0,1,len(S['x']))*ns/S['W'][i])
    S['F']=np.array(F);return par(Ks,scan(S,h,Ks,None,C))[0]
if __name__=='__main__':
    n='tyc';Ks=np.arange(-6,18.1,1.5);d,q,Ksky=skyfit(n);t,v,ev,lam,F,E=load(n);x,F,E=prep(lam,F,E);h=shape(q,t);S=setup(x,F,E,n,120.);C=conts(S,4.*h);m,c,_=cost(S,4.*h,out=True,cont=C);ns=np.sqrt(m/(np.sum(E<100)-len(c)))
    print('visits 24 and 25: %.2f hours apart, Gaia speeds %.1f+-%.1f and %.1f+-%.1f'%((t[25]-t[24])*24,v[24],ev[24],v[25],ev[25]))
    J=[(S,h,Ks,C,'drop',i) for i in range(len(h))]+[(S,h,Ks,C,'pl',(s,c,ns,j)) for j in(0.,20.6) for s in range(40)]
    with Pool(8) as p:Z=np.array(p.map(one,J,chunksize=4))
    D=Z[:len(h)];o=np.argsort(D);print('drop one visit: lowest K %.2f without visit %d; all others %.2f to %.2f'%(D[o[0]],o[0],D[o[1]],D[o[-1]]));print('  ',D.round(2).tolist());a,b=Z[len(h):len(h)+40],Z[len(h)+40:];print('planted K 3.21: found %.2f scatter %.2f; with one bad visit %.2f scatter %.2f'%(a.mean(),a.std(),b.mean(),b.std()))
    # joint fit of raw passes and Gaia speeds, with and without visit 25
    for lab,k in(('all visits',np.ones(len(d['v']),bool)),('without the bad visit',abs(d['v']-23.63)>.1)):
        e=dict(d,tv=d['tv'][k],v=d['v'][k],sv=d['sv'][k]);B=np.arange(.4,1.81,.05);O=fitb(e,1.34,q,B);j=min(range(len(O)),key=lambda i:O[i][0]);tune(e,O[j][2],1.34,O[j][1]);O=fitb(e,1.34,O[j][2],B);cs=np.array([o_[0] for o_ in O]);ok=B[cs<cs.min()+1];print('Gaia speed table,',lab,k.sum(),': sky/speed orbit ratio %.2f (%.2f to %.2f), dark companion (1.00) costs %.1f'%(B[cs.argmin()],ok.min(),ok.max(),cs[abs(B-1).argmin()]-cs.min()))
