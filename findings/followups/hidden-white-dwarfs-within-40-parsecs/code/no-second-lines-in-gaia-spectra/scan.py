# all stars: light of a second set of lines that moves as the companion must, for red dwarf templates and for pairs smeared by their own orbit; null = the companion's motion shuffled among visits, or with the wrong sign
from pair import *
MASS=lambda s:(float((S.get(s) or CM.get(s))['m1']),float((S.get(s) or CM.get(s))['m2']))
def run(s):
    try:
        Y,W,v=coadd(s); n=N[s]; m1,m2=MASS(s); f=lambda k:float(n[k] or 0); K=f('semi_amplitude_primary') or float((S.get(s) or {}).get('k1_km_s') or 0)
        w_=np.radians(f('arg_periastron')); P,e,Tp=f('period'),f('eccentricity'),936.875+f('t_periastron'); g=f('center_of_mass_velocity')
        # Orbit-on-the-sky solutions leave the side of the star open (w or w+180): the visit speeds decide; K and mean speed fitted
        A=np.c_[np.ones(len(v)),orb(v[:,0],P,Tp,e,w_,1.,0.)]; q=1/np.hypot(v[:,2],.3); p=np.linalg.lstsq(A*q[:,None],v[:,1]*q,rcond=None)[0]; model=A@p; rms=float(np.std(v[:,1]-model)); Kf=abs(p[1]); rel=-(model-p[0])*(1+m1/m2)
        out=dict(s=s,n=len(v),K=K,Kfit=float(Kf),rms=rms,m1=m1,m2=m2,span=float(np.ptp(rel)),res={}); rng=np.random.default_rng(4)
        for t,sid in TEM.items():
            if not ready(sid): continue
            T0=template(sid)
            for vi in(0,10,20,40):
                T=broad(T0,vi); a,ea=fit(Y,W,rel,T); nul=[fit(Y,W,rng.permutation(rel),T)[0] for _ in range(16)]; out['res'][f'{t}/{vi}']=[float(a),float(ea),float(np.mean(nul)),float(np.std(nul)),float(fit(Y,W,-rel*.5,T)[0])]
        return out
    except Exception as x: return dict(s=s,err=repr(x)[:120])
if __name__=='__main__':
    L=[s for s in list(S)+[c for c in CM if c not in S] if ready(s)]
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(run,L))
    json.dump(R,open('scan.json','w'))
    for r in R:
        if 'err' in r: print(r); continue
        nm=S[r['s']]['name'] if r['s'] in S else 'control'; c=(CM.get(r['s']) or S.get(r['s'])); print(f"{nm} {r['s']} n {r['n']} K {r['K']:.1f} fit {r['Kfit']:.1f} rms {r['rms']:.2f} m {r['m1']:.2f} {r['m2']:.2f} range {r['span']:.0f} | light in G {c['light']}+-{c['light_error']} |",' '.join(f"{k}: {100*x[0]:.2f}+-{100*max(x[1],x[3]):.2f}" for k,x in r['res'].items() if k in('1.7/0','2.1/0','2.5/0','2.5/20','2.5/40')))
