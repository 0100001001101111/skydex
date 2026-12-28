from spd import *
import spd
OR=spd.OR=np.load('orb.npy')
from multiprocessing import Pool
S=load();t=np.array([s[0] for s in S])
def bf(L,t,Q):
    M=np.array([grid(L,t,q) for q in Q]);z=np.argmin(abs(KG));L0=M[:,z].mean()
    # model A: K predicted by the positions (dark companion), either sign; model B: K free
    pr=[]
    for m,q in zip(M,Q):pr.append(np.logaddexp(np.interp(q[4],KG,m),np.interp(-q[4],KG,m))-np.log(2))
    tot=np.logaddexp.reduce(M,0)-np.log(len(Q));A=np.logaddexp.reduce(pr)-np.log(len(Q));return A-L0,KG[tot.argmax()],tot.max()-L0,tot-L0
def ctl(a):
    L,s=a;rng=np.random.default_rng(s);p=rng.permutation(len(t));return bf(L[p],t,spd.shapes(25,s))[:3]
if __name__=='__main__':
    print('visits used',len(S))
    with Pool(9) as p:
        for f in open('tp.txt').read().split():
            r=next(x for x in csv.DictReader(open('tl.csv')) if x['source_id']==f);T=tmpl(f'tp/{f}.csv');L,sc=like(S,T)
            a=bf(L,t,spd.shapes(120));z=np.array(p.map(ctl,[(L,s) for s in range(90)]))
            print(f"T {float(r['teff']):.0f} vb {float(r['vbroad']):.0f}: chi2/n {np.median(sc):.2f} | ln BF predicted K vs constant {a[0]:+.1f} (shuffled 50/95/max {np.percentile(z[:,0],[50,95,100]).round(1)}, as good {np.sum(z[:,0]>=a[0])}/90) | free K best {a[1]:+.0f} gain {a[2]:.1f} (shuffled 95/max {np.percentile(z[:,2],[95,100]).round(1)}, as good {np.sum(z[:,2]>=a[2])}/90)",flush=True)
