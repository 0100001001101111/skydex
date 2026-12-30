# third stars: same limits as the entry, own code; ratios against matched ordinary pairs, with errors from redrawing the dark stars and their partners
import csv,glob,sys,numpy as np
from scipy.stats import chi2
from match import C,dark,ordi,idk,io,j,d,E,S
from scipy.spatial import cKDTree
seen={}; 
for f in glob.glob('nb/*.csv'):
    for r in csv.DictReader(open(f)): seen[r['source_id']]=r
K=('ra','dec','parallax','parallax_error','pmra','pmra_error','pmdec','pmdec_error','g'); L=[(int(s),*[float(r[k]) for k in K],float(r['bp_rp'] or 'nan')) for s,r in seen.items()]; ns=np.array([x[0] for x in L]); N=np.array([x[1:] for x in L]); print('Gaia sources loaded',len(ns))
xyz=lambda ra,de:np.c_[np.cos(np.radians(de))*np.cos(np.radians(ra)),np.cos(np.radians(de))*np.sin(np.radians(ra)),np.sin(np.radians(de))]; T=cKDTree(xyz(N[:,0],N[:,1]))
def third(i,off=0.,tight=1.,smin=1.5,shift=None):  # list of (separation arcsec, au, index)
    p=C['plx'][i]; ra,de=C['ra'][i],C['dec'][i]+(0 if not off else off if C['dec'][i]<89 else -off); c=T.query_ball_point(xyz(ra,de)[0],np.radians((20*p+1)/3600)); out=[]
    if not c: return out
    c=np.array(c); c=c[ns[c]!=C['s'][i]]; n=N[c]; sep=3600*np.hypot((n[:,0]-ra+180)%360-180,0)*np.cos(np.radians(de)); sep=np.hypot(sep,3600*(n[:,1]-de)); au=sep*1000/p
    sg=np.sqrt(n[:,3]**2+C['eplx'][i]**2+.03**2); okp=abs(n[:,2]+.03-p)<np.where(sep<4,6,3)*tight*sg
    dx,dy=n[:,4]-C['pmra'][i],n[:,6]-C['pmdec'][i]; dm=np.hypot(dx,dy); ed=np.sqrt((dx**2*(n[:,5]**2+C['epmra'][i]**2)+dy**2*(n[:,7]**2+C['epmdec'][i]**2)))/np.maximum(dm,1e-9)
    ok=(sep>smin)&(au<20000)&okp&(dm<.44*p**1.5*np.maximum(sep,.1)**-.5+2*tight*ed); return sorted((float(a),float(b),int(k)) for a,b,k in zip(sep[ok],au[ok],c[ok]))
rng=np.random.default_rng(5)
def ratio(D,J,hd,ho,B=2000):  # hd: 1/0 for each dark star, ho: for ordinary, J: partner table
    m=ho[J].mean(1); n,x=hd[D].sum(),m[D].sum(); b=[]
    k=np.where(D)[0]
    for _ in range(B): q=rng.choice(k,len(k)); w=rng.integers(0,J.shape[1],J.shape[1]); b.append(hd[q].sum()/max(ho[J[q][:,w]].mean(1).sum(),1e-9))
    return int(n),float(x),float(n/x) if x else float('nan'),*np.percentile(b,[2.5,97.5])
if __name__=='__main__':
    if len(sys.argv)>1:  # test on ordinary stars only
        u=np.unique(j); t=[third(io[a]) for a in u]; print('ordinary pairs',len(u),'with a third star',np.mean([bool(x) for x in t])); sys.exit()
