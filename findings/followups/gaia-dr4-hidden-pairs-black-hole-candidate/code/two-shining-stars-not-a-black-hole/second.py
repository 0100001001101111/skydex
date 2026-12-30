# depth of an eclipse-shaped dip at every phase, all bands; the light outside eclipses is flattened with a running median per camera
import csv,io,json,warnings,numpy as np; warnings.simplefilter('ignore')
from bands import *
def data():
    D,_=load(); R=list(csv.DictReader(io.StringIO(''.join(l for l in open('lc/asas.csv') if l[0]!='#'))))
    for b in 'gV':
        q=[r for r in R if r['band']==b and r['flux'] and float(r['flux_err'])<(.6 if b=='g' else 9) and float(r['flux'])>0 and int(r['quality'])&512==0]; 
        if q: D['ASAS-SN '+b]=(np.array([float(r['bjd']) for r in q])-2457000,np.array([float(r['flux']) for r in q]),np.array([float(r['flux_err']) for r in q]),np.array([r['curve'] for r in q]))
    G=list(csv.DictReader(open('ep/EPOCH_PHOTOMETRY.2165325668017028992')))
    for n,c in(('Gaia BP','bp'),('Gaia G','g'),('Gaia RP','rp')):
        q=[r for r in csv.DictReader(open('src/gaia_tic358318526.csv')) if r.get(c+'_flux')]; D[n]=(np.array([float(r['g_obs_time'])-1802.5 for r in q]),np.array([float(r[c+'_flux']) for r in q]),np.array([float(r[c+'_flux_error']) for r in q]),np.zeros(len(q)))
    return D
TS=np.array([[float(r['hours'])/24,float(r['tess_pct'])] for r in csv.DictReader(open('src/tess_folded.csv'))]); base=np.median(TS[abs(TS[:,0])>.6,1]); sh=np.clip((base-TS[:,1]),0,None); sh[abs(TS[:,0])>.33]=0; sh/=sh.max(); shape=lambda x:np.interp(abs(x),TS[TS[:,0]>=0,0],((sh+sh[::-1])/2)[TS[:,0]>=0],right=0)
def norm(t,f,g,win,ex=(0,.5)):
    o=np.full(len(t),np.nan); ph=((t-T0)/P)%1; out=np.ones(len(t),bool)
    for x in ex: out&=abs((ph-x+.5)%1-.5)*P>.4
    for q in np.unique(g):
        i=np.where(g==q)[0]; w0=i[out[i]]; tt=t[w0]
        for j in i:
            w=w0[(abs(tt-t[j])<win)&(w0!=j)]
            if len(w)>=6: o[j]=f[j]/np.median(f[w])
    return o
def dip(t,r,s,x): # depth at phase x, with the light around it
    d=((t-T0)/P-x+.5)%1*P-.5*P; k=abs(d)<1.3; m=shape(d[k]); w=1/s[k]**2; A=np.c_[np.ones(k.sum()),-m]; C=np.linalg.inv(A.T@(A*w[:,None])); p=C@(A.T@(w*r[k])); return p[1]/p[0],np.sqrt(C[1,1])
if __name__=='__main__':
    D=data(); out={}
    for k,(t,f,e,g) in D.items():
        win=400 if 'Gaia' in k else 15; r=norm(t,f,g,win); ok=np.isfinite(r); t,r=t[ok],r[ok]; e=(e/f)[ok]; s=1.4826*np.median(abs(r-1)/e); sig=np.maximum(s,1)*e; sig=np.hypot(sig,0); good=abs(r-1)<np.where(abs(((t-T0)/P+.5)%1-.5)*P<.4,.6,5*sig+.02); t,r,sig=t[good],r[good],sig[good]
        d0=dip(t,r,sig,0); X=np.arange(.09,.915,.01); Z=np.array([dip(t,r,sig,x) if (abs(((t-T0)/P-x+.5)%1-.5)*P<.12).sum()>1 else (np.nan,1) for x in X]); d5=dip(t,r,sig,.5) if 'Gaia' not in k else (np.nan,np.nan); z=Z[:,0]/Z[:,1]; j=np.nanargmax(z); print('%-10s n %4d scatter %.4f | main eclipse %.4f +- %.4f | at phase .5: %.4f +- %.4f | other phases: strongest %.4f (%.1f sigma) at %.2f, scatter of z %.2f'%(k,len(t),np.std(r),*d0,*d5,Z[j,0],z[j],X[j],np.nanstd(z))); out[k]=[*d0,*d5]
    json.dump(out,open('second.json','w'))
