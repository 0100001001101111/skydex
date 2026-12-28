"""If a little light moves with the companion, the companion must be heavier. Mass for each value of light motion / star motion, with the fit quality."""
from plantm import *
def go(a):
    k,b=a;d,M1,q=real(k);c,q1=fit(d,M1,st(q),beta=b);return k,b,c,q1[6],solve(q1,d,M1,b)[4] if 'beta' in solve.__code__.co_varnames else np.nan
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(k,b) for k in('kd','k2') for b in(1.03,1.,.97,.94,.91,.88,.85)]
    with Pool(8) as p:X=p.map(go,J,chunksize=1)
    for k in('kd','k2'):
        x=[r for r in X if r[0]==k];m=min(r[2] for r in x);print(k,'light motion/star motion: companion (chi2 above best; K1)',', '.join('%.2f: %.3f (+%.1f; %.1f)'%(r[1],r[3],r[2]-m,r[4]) for r in x))
