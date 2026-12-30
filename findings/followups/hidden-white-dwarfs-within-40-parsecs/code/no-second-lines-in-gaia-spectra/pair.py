# is there a faint second set of lines that moves against the star? share of the light in Gaia's spectra (846-870 nm), for stars and controls
import csv,sys,json,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
from rvs import *
S={r['gaia_dr4']:r for r in csv.DictReader(open('src/systems.csv'))}; CM={r['gaia_dr4']:r for r in csv.DictReader(open('src/companions.csv'))}; N={}
for r in csv.DictReader(open('nss.csv')):
    if r['source_id'] not in N or (r['semi_amplitude_primary'] and not N[r['source_id']]['semi_amplitude_primary']) : N[r['source_id']]=r
TEM={'1.7':'4375233191015944192','1.85':'1022456173572112512','2.1':'778947814402602752','2.3':'3089711447388931584','2.5':'114207651462714880','2.7':'4330690742322011520','2.9':'3316364602541746048'}
def orb(t,P,Tp,e,w,K,g):
    M=2*np.pi*(t-Tp)/P; E=M.copy()
    for _ in range(40): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return g+K*(np.cos(nu+w)+e*np.cos(w))
def coadd(s,v=None):
    T,V=table(s),speeds(s); Y,Wt,vs=[],[],[]
    for k in T:
        if k in V and V[k][3] and len(T[k])>500: y,e=grid(T[k],V[k][1]); Y.append(y); Wt.append(np.where(np.isfinite(y)&(e>0),1/e**2,0)); vs.append(V[k][:3])
    return np.nan_to_num(np.array(Y)),np.nan_to_num(np.array(Wt)),np.array(vs)
def template(s): Y,W,_=coadd(s); return (Y*W).sum(0)/np.maximum(W.sum(0),1e-9)
def shift(T,dv): return np.interp(LG,LG+dv/C0,T)
def broad(T,v):  # lines smeared by an inner orbit with speed v (+-)
    if v<=0: return T
    return np.mean([shift(T,v*np.sin(a)) for a in np.linspace(0,2*np.pi,24,endpoint=False)],0)
def fit(Y,W,rel,T,cut=150):  # rel: speed of the companion against the star, one per visit
    B=np.array([shift(T,d) for d in rel]); B[:,:cut]=0; B[:,-cut:]=0; W=W.copy(); W[:,:cut]=0; W[:,-cut:]=0; w=W.sum(0); ok=w>0; q=lambda A:(A*W).sum(0)/np.maximum(w,1e-9)
    y=Y-q(Y); b=B-q(B); r=y; g=abs(r)*np.sqrt(W)<5; W2=W*g; d=(W2*b*b).sum(); a=(W2*b*y).sum()/d; return a,1/np.sqrt(d)
def ready(s): return all(os.path.exists(f'ep/{k}.{s}') for k in('EPOCH_SPECTRUM_RVS','EPOCH_PARAMETERS_RVS_SINGLE'))
if __name__=='__main__':
    s=sys.argv[1]; Y,W,v=coadd(s); print(Y.shape,'median S/N a visit',np.median(np.sqrt(np.median(W,1)))); n=N[s]; print({k:n[k][:9] for k in('solution_type','period','eccentricity','semi_amplitude_primary','center_of_mass_velocity','t_periastron')}); F=(Y*W).sum(0)/W.sum(0); r=(Y-F)*np.sqrt(W); print('residual scatter in units of error',np.std(r[W>0])); i=[np.argmin(abs(np.exp(LG)-l)) for l in(8542.09,8662.14)]; print('calcium line places',[8480+0,np.exp(LG[i[0]-20+F[i[0]-20:i[0]+20].argmin()]),np.exp(LG[i[1]-20+F[i[1]-20:i[1]+20].argmin()])])
