# the answer: ratios of third stars for the entry's stars and for new stars, with controls
import csv,numpy as np
from concurrent.futures import ProcessPoolExecutor
from count import *
m=C['m2'][idk]; u=np.unique(j); inE=np.isin(C['s'][idk],list(E)); J=np.searchsorted(u,j)
def f(a): return [(x[0],x[1],int(ns[x[2]])) for x in third(*a)]
if __name__=='__main__':
    with ProcessPoolExecutor(8) as p:
        td=list(p.map(f,[(i,) for i in idk],chunksize=50)); to=list(p.map(f,[(io[a],) for a in u],chunksize=200)); ts=list(p.map(f,[(i,.3) for i in idk],chunksize=50)); tt=list(p.map(f,[(i,0.,.67) for i in idk],chunksize=50)); to2=list(p.map(f,[(io[a],0.,.67) for a in u],chunksize=200))
    h=lambda t,a=0,b=2e4,s=1.5:np.array([any(a<=x[1]<b and x[0]>s for x in q) for q in t],float)
    P=lambda n,D,a,b:print('%-52s %5d dark stars: seen %3d expected %6.1f ratio %.2f (%.2f to %.2f)'%(n,D.sum(),*ratio(D,J,a,b)) if D.any() else n)
    hd,ho=h(td),h(to); lo=m<.8; hv=(m>=.85)&(m<2.5); cen=C['dM'][idk]; ecc=C['e'][idk]; z=C['z'][idk]; print('dark',len(idk),'ordinary',len(u),'share ordinary',ho.mean())
    for n,D in(('ENTRY',inE),('NEW',~inE),('ALL',inE|~inE)):
        for t,M in(('below 0.8',lo),('0.85-2.5',hv)):
            g=D&M; print(n,t); P(' all',g,hd,ho); P(' chance place',g,h(ts),ho); P(' under 1000 au',g,h(td,0,1e3),h(to,0,1e3)); P(' 1000-20000 au',g,h(td,1e3),h(to,1e3)); P(' beyond 4 arcsec',g,h(td,s=4),h(to,s=4)); P(' tighter limits',g,h(tt),h(to2)); P(' z above 5',g&(z>5),hd,ho); P(' z 3-5',g&(z<=5),hd,ho)
            P(' e below 0.5',g&(ecc<.5),hd,ho); P(' e above 0.5',g&(ecc>=.5),hd,ho)
    for a,b in((0,.45),(.45,.55),(.55,.65),(.65,.8),(.8,1),(1,1.4),(1.4,2.5)): P('mass %.2f-%.2f'%(a,b),(m>=a)&(m<b),hd,ho)
    w=csv.writer(open('systems.csv','w')); w.writerow('source_id,parallax,period,eccentricity,star_mass,companion_mass,sigma_above_two_star_limit,in_entry,third_star,third_sep_arcsec,third_sep_au,partners_with_third'.split(','))
    for a,i in enumerate(idk): t=td[a][0] if td[a] else ('','',''); w.writerow([C['s'][i],round(C['plx'][i],3),round(C['P'][i],3),round(C['e'][i],3),round(C['m1'][i],3),round(m[a],3),round(z[a],1),int(inE[a]),t[2],round(t[0],2) if td[a] else '',round(t[1]) if td[a] else '',int(ho[J[a]].sum())])
