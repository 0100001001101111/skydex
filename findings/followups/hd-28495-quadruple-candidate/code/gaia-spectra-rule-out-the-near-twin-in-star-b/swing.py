"""How fast does the light move, and which way round is the orbit? Planted single stars of known swing against the real spectra."""
from plant import *
def st(a):
    K,s=a; Y=None
    if K is not None:
        r=np.random.default_rng(9000+s); q=r.permutation(len(D)); Y=[1+interp(d[1]-K*S0[j])@T0+np.interp(d[1],D[q[j]][1],RES[q[j]])*SG[j]/SG[q[j]] for j,d in enumerate(D)]
    return fit([-2.5*S0],[1.],Y=Y)-fit([2.5*S0],[1.],Y=Y)
if __name__=='__main__':
    ks=(-1.5,-.74,-.37,0.,.37,.74,1.1,1.5,2.5)
    with Pool(9) as p: r=p.map(st,[(None,0)]+[(k,s) for k in ks for s in range(60)],chunksize=5)
    print('forward minus backward score, real %.1f'%r[0]); X=np.array(r[1:]).reshape(len(ks),60); o=open('swing.csv','w'); o.write('swing,score,sd\n')
    for k,x in zip(ks,X): print('planted %.2f km/s: %.1f +- %.1f, real is %.1f sd away'%(k,x.mean(),x.std(),(r[0]-x.mean())/x.std())); o.write('%g,%.2f,%.2f\n'%(k,x.mean(),x.std()))
    c=np.polyfit(X.mean(1),ks,1); print('real swing %.2f +- %.2f km/s'%(np.polyval(c,r[0]),abs(c[0])*X.std(1).mean()))
