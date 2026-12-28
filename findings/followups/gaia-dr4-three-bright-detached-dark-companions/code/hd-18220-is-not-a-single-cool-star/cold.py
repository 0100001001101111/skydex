"""Ultraviolet brightness of HD 18220 against giants of the same colour."""
import csv,glob,sys,numpy as np
from scipy.spatial import cKDTree
u=lambda a,d:np.array([np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]).T
f=lambda x:float(x) if x else np.nan
R=[r for r in csv.DictReader(open('gi_nuv.csv')) if r['nuv_artifact'] in('0','') and r['source_id']!='5065286383666887680' and float(r['e_bv'])<.06]
T=[r for r in csv.DictReader(open('targets_nuv.csv')) if r['source_id']=='5065286383666887680'][0]
H=np.array([[float(x) for x in l.split('\t')[1:2]+l.split('\t')[-2:]] for g in glob.glob('hon_*.tsv') for l in open(g)])
tr=cKDTree(u(H[:,1],H[:,2]))
def arr(R):
    g=lambda k:np.array([f(r[k]) for r in R]);G=g('phot_g_mean_mag')
    return dict(id=np.array([r['source_id'] for r in R]),G=G,c=g('bp_rp'),M=G+5*np.log10(g('parallax'))-10,mh=g('mh_gspssc') if 0 else g('mh_gspspec'),T=g('teff_gspspec'),lg=g('logg_gspspec'),ebv=g('e_bv'),N=g('nuv_mag'),F=g('fuv_mag'),ra=g('ra'),de=g('dec'))
A=arr(R);S=arr([T]);d,i=tr.query(u(A['ra'],A['de']));A['osc']=d<np.radians(5/3600);A['nm']=np.where(A['osc'],H[i,0],np.nan)
def robust(X,y):
    k=np.ones(len(y),bool)
    for _ in range(40):
        p=np.linalg.lstsq(X[k],y[k],rcond=None)[0];r=y-X@p;s=1.4826*np.median(np.abs(r[k]-np.median(r[k])));k=np.abs(r)<3*s
    return p,r,s
c0=1.343
def go(name,k,cols):
    X=lambda q:np.array([np.ones_like(q['c'])]+[g(q) for g in cols]).T
    B={n:v[k] for n,v in A.items()};p,r,s=robust(X(B),B['N']-B['G']);v=(S['N']-S['G']-X(S)@p)[0]
    print(f"{name}: n {k.sum()} normal {(X(S)@p)[0]:.2f} target {(S['N']-S['G'])[0]:.2f} excess {-v:.2f} scatter {s:.3f} as bright {np.sum(r<=v)}");return B,r,p,s
base=[lambda q:q['c']-c0,lambda q:(q['c']-c0)**2,lambda q:q['ebv']-.015,lambda q:q['M']+.17]
al=np.abs(A['M']+.17)<1.0
if __name__=='__main__':
    print('n',len(R),'target',{k:v for k,v in S.items()})
    go('no metallicity',al,base);k=al&np.isfinite(A['mh'])
    for m0 in(-.3,0.,.2):S['mh']=np.array([m0]);go(f'with metallicity, target {m0:+.1f}',k,base+[lambda q:q['mh']]);go(f'   pulsating only',k&A['osc'],base+[lambda q:q['mh']])
    q=al&(A['F']>0);print('controls with far ultraviolet',q.sum(),'of',al.sum(),'F-G percentiles',np.percentile((A['F']-A['G'])[q],[5,25,50,75,95]).round(2),'target',(S['F']-S['G']).round(2),'faintest-reach F',np.percentile(A['F'][q],90))
