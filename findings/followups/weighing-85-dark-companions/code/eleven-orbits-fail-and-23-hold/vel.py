# are the velocity orbits real? Gaia's single velocities: listed orbit against the best orbit of shuffled velocities, and the number of visits that carry it
import csv,json,os,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
C={r['gaia_dr4']:r for r in csv.DictReader(open('src/c85.csv'))}; N={}
for r in csv.DictReader(open('nss.csv')):
    if r['solution_type'].endswith('SB1') or r['semi_amplitude_primary']: N[r['source_id']]=r
def load(s):
    R=[r for r in csv.DictReader(open('ep/EPOCH_PARAMETERS_RVS_SINGLE.'+s)) if r['radial_velocity'] and r['rv_validity_flag']=='true']; return [np.array([float(r[k]) for r in R]) for k in('obs_time_rv','radial_velocity','radial_velocity_error')]
def shape(t,P,Tp,e,w):  # t in BJD-2457000
    M=2*np.pi*(t-Tp)/P; E=M.copy()
    for _ in range(40): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(nu+w)+e*np.cos(w)
def pgram(t,v,w,f,nh=1):
    X=[]
    for a in range(0,len(f),4000):
        G=f[a:a+4000,None]*(t-t.mean())*2*np.pi; A=np.stack([np.ones_like(G)]+[h(k*G) for k in range(1,nh+1) for h in(np.sin,np.cos)],2)*w[None,:,None]; M=np.einsum('kni,knj->kij',A,A)+1e-9*np.eye(1+2*nh); B=np.einsum('kni,n->ki',A,v*w); X.append((B*np.linalg.solve(M,B[...,None])[...,0]).sum(1))
    return np.concatenate(X)-((v*w*w).sum()**2/(w*w).sum())
def run(s):
    try:
        t,v,e=load(s); t=t-1802.5; n=N[s]; g=lambda k:float(n[k] or 0); P,ec=g('period'),g('eccentricity'); m=shape(t,P,936.875+g('t_periastron'),ec,np.radians(g('arg_periastron'))); K,v0=g('semi_amplitude_primary'),g('center_of_mass_velocity'); r=v-v0-K*m; mad=lambda x:1.4826*np.median(abs(x-np.median(x))); jit=5.; w=1/np.hypot(e,jit); med=np.median(v); f=np.arange(.02,4,1/2900/5); rng=np.random.default_rng(1); T=((v-med)*w)
        # robust: clip nothing; statistic = share of the variance explained by a round orbit
        tot=((v-(v*w*w).sum()/(w*w).sum())**2*w*w).sum(); X=pgram(t,v,w,f); j=X.argmax(); at=X[abs(f-1/P)<1/2900*1.5].max(); nul=[]
        for _ in range(12): k=rng.permutation(len(t)); nul.append(pgram(t,v[k],w[k],f).max()/tot)
        return dict(s=s,n=len(t),P=P,e=ec,K=K,res=float(mad(r)),rms=float(r.std()),raw=float(mad(v)),big=int((abs(v-med)>max(15,4*np.median(e))).sum()),err=float(np.median(e)),out=int((abs(r)>5*np.hypot(e,5)).sum()),expl=float(X[j]/tot),Pb=float(1/f[j]),at=float(at/tot),null=[float(np.median(nul)),float(max(nul))])
    except Exception as x: return dict(s=s,err_=repr(x)[:90])
if __name__=='__main__':
    L=[s for s in C if os.path.exists('ep/EPOCH_PARAMETERS_RVS_SINGLE.'+s)]
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(run,L))
    json.dump(R,open('vel.json','w'))
    for r in sorted((r for r in R if 'err_' not in r),key=lambda r:-r['e']): print(r['s'],'weighed' if C[r['s']]['light'] else 'NOT','P %.3f e %.2f K %.0f | n %d err %.1f, spread %.1f, after orbit %.1f (rms %.0f, %d misfits) | visits far from the middle %d | best round %.4f d explains %.2f, at listed %.2f, shuffled %.2f max %.2f'%(r['P'],r['e'],r['K'],r['n'],r['err'],r['raw'],r['res'],r['rms'],r['out'],r['big'],r['Pb'],r['expl'],r['at'],*r['null']))
    print([r for r in R if 'err_' in r])
