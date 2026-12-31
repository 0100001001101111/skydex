"""Does the pair as a whole speed up and slow down on the Gaia orbit? Extra common shift = Kout x shape(outer orbit), Kout free with sign; wrong phases and bootstrap."""
import numpy as np
from multiprocessing import Pool
import lines as L, masses as M
import nbody as N
t2=M.t;s0=M.s0;U=M.UU;g=L.g;n=np.arange(len(t2));KA=np.arange(36,64,4.);KB=np.arange(44,80,4.);GA=np.arange(24,57,2.);KO=np.arange(-24,25,2.)
X=np.array([u[2] for u in U]);MM=np.array([u[3] for u in U])
def ip(v):return np.clip((v-g[0])/4,0,len(g)-1)
def tab(so):  # gain for all Kout: per spectrum terms summed with weights w
    out=[]
    for ko in KO:
        for ga in GA:
            a=ip(ga+ko*so[:,None]+s0[:,None]*KA);b=ip(ga+ko*so[:,None]-s0[:,None]*KB);a0,b0=a.round().astype(int),b.round().astype(int);k=n[:,None]
            out.append((X[k,a0],MM[k,a0,a0],X[k,b0],MM[k,b0,b0],MM[n[:,None,None],a0[:,:,None],b0[:,None,:]]))
    return out
def best(o,w):
    Z=np.array([ (lambda xa,ma,xb,mb,c:np.max(((xa[:,None]*xa[:,None]*mb+xb*xb*ma[:,None]-2*c*xa[:,None]*xb)/np.maximum(ma[:,None]*mb-c*c,1e-9))))(*(np.tensordot(w,q,1) for q in p)) for p in o]).reshape(len(KO),len(GA)).max(1);j=Z.argmax();return KO[j],Z
def outsh(k):
    w,O,i=N.elements(k[None]);w=w[0];M_=2*np.pi*(t2-k[2])/k[0];E=M_+k[1]*np.sin(M_)
    for _ in range(80):E=E-(E-k[1]*np.sin(E)-M_)/(1-k[1]*np.cos(E))
    nu=2*np.arctan2((1+k[1])**.5*np.sin(E/2),(1-k[1])**.5*np.cos(E/2));K=2*np.pi*(k[7]/.5)*np.sin(i[0])/(k[0]/365.25)*4.74047/(1-k[1]**2)**.5;return np.cos(nu+w)+k[1]*np.cos(w),K
one=np.ones(len(t2))
def ph(f):
    k=KM.copy();k[2]+=f*k[0];return best(tab(outsh(k)[0]),one)[1]
def bo(s):return best(OT,np.bincount(np.random.default_rng(s).integers(0,len(t2),len(t2)),minlength=len(t2)).astype(float))[0]
kk,_=N.draws(400,3);j=np.argmin(((kk[:,:3]-np.median(kk[:,:3],0))**2/kk[:,:3].var(0)).sum(1));KM=kk[j];so,Kex=outsh(KM);OT=tab(so)
if __name__=='__main__':
    print('outer orbit P %.0f e %.2f, expected swing of the pair %.1f km/s (sign unknown)'%(KM[0],KM[1],Kex),'all draws',np.percentile([outsh(q)[1] for q in kk],[2.5,50,97.5]).round(1));b,Z=best(OT,one);z0=Z[KO==0][0];print('gain at Kout',dict(zip(KO.astype(int).tolist(),(Z-z0).round(1).tolist())))
    with Pool(9) as p:B=np.array(p.map(bo,range(200)));print('redrawn: Kout',np.percentile(B,[2.5,16,50,84,97.5]));F=np.arange(.1,1,.1);print('gain at wrong phases (largest over Kout)',[(round(f,1),round((z-z[KO==0][0]).max(),1),KO[z.argmax()]) for f,z in zip(F,p.map(ph,F))],'right phase %.1f at %d'%((Z-z0).max(),b))
