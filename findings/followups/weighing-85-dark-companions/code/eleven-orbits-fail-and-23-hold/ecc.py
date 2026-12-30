# fair test for eccentric orbits: full eccentric orbits fitted to the real and to shuffled velocities, same freedom; and the listed orbit itself with only swing and offset free
import json,csv,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
from vel import C,N,load,shape
JIT=5.; EG=(0.,.3,.6)
def kep(t,v,w,f):  # best share of the scatter explained over periods, shapes and phases
    y=v*w; o=w/np.sqrt((w*w).sum()); y0=y-o*(o@y); tot=y0@y0; best=(0,0,0)
    M=2*np.pi*np.outer(f,t)
    for e in EG:
        for p0 in(np.arange(0,1,1/6) if e else (0.,)):
            m=(M-2*np.pi*p0)%(2*np.pi); E=m+e*np.sin(m)
            for _ in range(6): E=E-(E-e*np.sin(E)-m)/(1-e*np.cos(E))
            nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); c,s=np.cos(nu)*w,np.sin(nu)*w; c-=np.outer(c@o,o); s-=np.outer(s@o,o); cc,ss,cs=(c*c).sum(1),(s*s).sum(1),(c*s).sum(1); a,b=c@y0,s@y0; D=cc*ss-cs**2; g=np.where(D>1e-6*cc*ss,(ss*a*a+cc*b*b-2*cs*a*b)/np.maximum(D,1e-12),0)/tot; i=g.argmax()
            if g[i]>best[0]: best=(float(g[i]),float(1/f[i]),e)
    return best
def run(s):
    t,v,e=load(s); t=t-1802.5; w=1/np.hypot(e,JIT); n=N[s]; g=lambda k:float(n[k] or 0); m=shape(t,g('period'),936.875+g('t_periastron'),g('eccentricity'),np.radians(g('arg_periastron'))); A=np.c_[np.ones(len(t)),m]*w[:,None]; c=np.linalg.lstsq(A,v*w,rcond=None)[0]; mean=(v*w*w).sum()/(w*w).sum(); tot=(((v-mean)*w)**2).sum(); ex=1-((v*w-A@c)**2).sum()/tot; rng=np.random.default_rng(2); f=np.arange(1/60,1.2,1/2900/2)
    b=kep(t,v,w,f); nul=[]
    for _ in range(6): k=rng.permutation(len(t)); nul.append(kep(t,v[k],w[k],f)[0])
    return dict(s=s,e=g('eccentricity'),P=g('period'),K=g('semi_amplitude_primary'),n=len(t),listed=float(ex),Kfit=float(c[1]),best=b,nul=[float(np.median(nul)),float(max(nul))],conf=float(n['conf_spectro_period'] or 0),nall=0)
if __name__=='__main__':
    L=[s for s in C if s in N and os.path.exists('ep/EPOCH_PARAMETERS_RVS_SINGLE.'+s) and (float(N[s]['eccentricity'])>.1)]
    with ProcessPoolExecutor(9) as ex: R=sorted(ex.map(run,L),key=lambda r:-r['e'])
    json.dump(R,open('ecc.json','w'))
    for r in R: print(r['s'],'P %.3f e %.2f n %d | listed orbit explains %.2f of the scatter with swing %.0f km/s (listed %.0f) | best free orbit %.2f at %.4f d (e %.1f), shuffled median %.2f max %.2f | Gaia period confidence %.6f'%(r['P'],r['e'],r['n'],r['listed'],r['Kfit'],r['K'],*r['best'],*r['nul'],r['conf']))
