"""Gaia DR4 single passes: straight-line path + parallax, then what is left against scan direction."""
import csv,sys,numpy as np
csv.field_size_limit(10**8)
def tup(s):
    if not s: return np.full(10,np.nan)
    v=[np.nan if x.strip() in('NaN','','null') else float(x) for x in s.strip('()').split(',')]; v=(v+[np.nan]*10)[:10]; return np.array(v)
def load(s,d='d'):
    o=[]
    for r in csv.DictReader(open(f'{d}/EPOCH_ASTROMETRY_{s}.csv')):
        y=tup(r['centroid_pos_al']);e=tup(r['centroid_pos_error_al']);u=np.array([x.strip()=='true' for x in r['used_by_agis_al'].strip('()').split(',')]+[False]*10)[:10]
        pa=tup(r['scan_pos_angle']);t=tup(r['obs_time_tcb'])
        k=np.isfinite(y)&np.isfinite(e)&(e<1)&(np.arange(10)>0)
        if k.sum()<4: continue
        w=1/e[k]**2; m=np.median(y[k]); g=np.abs(y[k]-m)<6*np.maximum(e[k],.1); 
        if g.sum()<4: continue
        yy,ww=y[k][g],w[g]; o.append(((np.nanmedian(t)/1e9/86400/365.25)-7.5,np.radians(np.nanmedian(pa)),float(r['parallax_factor_al']),(yy*ww).sum()/ww.sum(),max(ww.sum()**-.5,yy.std(ddof=1)/len(yy)**.5),u[k].sum(),k.sum(),float(r['zeta']),float(r['nu_eff_used_in_astrometry'])))
    return np.array(o)
def base(D): s,c,f,t=np.sin(D[:,1]),np.cos(D[:,1]),D[:,2],D[:,0]; return np.c_[s,c,f,s*t,c*t]
def fit(X,y,e,n0=.05):
    n=n0
    for _ in range(40):
        w=1/np.hypot(e,n); A=X*w[:,None]; p=np.linalg.lstsq(A,y*w,rcond=None)[0]; r=y-X@p; g=np.abs(r*w)<5; c=((r*w)[g]**2).sum()/max(g.sum()-X.shape[1],1); n=max(1e-3,n*c**.5)
    C=np.linalg.inv(A.T@A); return p,C,r,n
if __name__=='__main__':
    for s in sys.argv[1:]:
        D=load(s); X=base(D); p,C,r,n=fit(X,D[:,3],D[:,4]); print(s,'passes',len(D),'par %.3f+-%.3f'%(p[2],C[2,2]**.5),'pm %.2f %.2f'%tuple(p[3:5]),'left over %.3f mas, median error %.3f'%(n,np.median(D[:,4])))
        i=np.argsort(np.degrees(D[:,1])%180)
        if s=='2665201037380345472':
            for j in i: print('%6.1f z%+d t%+.2f r %+.3f'%(np.degrees(D[j,1])%360,np.sign(D[j,7]),D[j,0],r[j]))
