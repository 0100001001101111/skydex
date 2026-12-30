"""How often does Gaia read a quiet red dwarf 4% too faint? The dwarf against similar dwarfs; and how many Gaia readings fall inside a predicted dip."""
import zipfile,glob,csv,io,numpy as np
P,T0=4.277488,2460054.0906; ME='5005495662901486976'
S={}
for f in glob.glob('ep/*.zip'):
    z=zipfile.ZipFile(f)
    for n in z.namelist():
        r=list(csv.DictReader(io.StringIO(z.read(n).decode()))); S[r[0]['source_id']]=r
def g(r,k): return np.array([float(x[k]) if x[k] not in('','null','NaN') else np.nan for x in r])
def rd(r):
    t,f,e,n=g(r,'g_obs_time'),g(r,'g_flux'),g(r,'g_flux_error'),g(r,'g_n_obs'); rp,re=g(r,'rp_flux'),g(r,'rp_flux_error'); k=np.isfinite(t+f+e); t,f,e,n,rp,re=[a[k] for a in(t,f,e,n,rp,re)]
    m=np.nanmedian(f); mr=np.nanmedian(rp); return t+2455197.5,f/m-1,e/m,n,rp/mr-1,re/mr
t,f,e,n,rp,re=rd(S[ME]); o=np.argsort(t); t,f,e,n,rp,re=[a[o] for a in(t,f,e,n,rp,re)]
h=((t-T0+P/2)%P-P/2)*24; print('dwarf: readings',len(t),'spread %.2f%%'%(148.26*np.median(np.abs(f))))
print('nearest to a dip:'); 
for i in np.argsort(np.abs(h))[:6]: print('  %.4f  %+.2f h  G %+.1f +- %.1f %%  RP %+.1f +- %.1f %%  ccds %d'%(t[i],h[i],100*f[i],100*e[i],100*rp[i],100*re[i],n[i]))
i=f.argmin(); print('neighbours of the faint reading:',[('%.2f h'%((t[j]-t[i])*24),'%+.1f'%(100*f[j])) for j in range(max(0,i-3),min(len(t),i+4))])
tot=low=clean=0; per=[]; L=[]
for s,r in S.items():
    if s in(ME,'5005495727326322816'): continue
    a,b,c,m,_,_=rd(r); sp=1.4826*np.median(np.abs(b)); 
    if sp>.02 or len(a)<20: continue            # restless stars left out
    q=c<.008; tot+=q.sum(); x=q&(b<-.035); low+=x.sum(); per.append(x.sum()); L+=[(s,round(100*b[j],1),round(100*c[j],2),round(100*sp,2)) for j in np.where(x)[0]]
print('peers',len(per),'good readings',tot,'lower than -3.5%%: %d (1 in %.0f)'%(low,tot/max(low,1)),'stars with one',sum(p>0 for p in per)); print(L[:30])
b=np.clip(.62/2/12/P*2*.5*2,0,1); print('share of time inside a dip (0.4 h): %.4f, expected readings in dips %.2f'%(.4/24/P,len(t)*.4/24/P))
