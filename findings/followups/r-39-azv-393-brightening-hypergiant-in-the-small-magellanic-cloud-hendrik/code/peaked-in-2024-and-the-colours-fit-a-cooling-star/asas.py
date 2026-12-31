"""R 39 in ASAS-SN, half-year medians, each camera against comparison stars seen by the same camera."""
import csv,glob,numpy as np
def get(f):
    o={}
    for r in csv.DictReader(l for l in open(f) if l[0]!='#'):
        try: m,e,t=float(r['mag']),float(r['mag_err']),float(r['bjd'])
        except ValueError: continue
        if r['quality']=='0' and 9<m<13.5 and e<.1: o.setdefault((r['band'],r['camera']),[]).append((t,m))
    return {k:np.array(v) for k,v in o.items()}
yr=lambda t:2000+(t-2451544.5)/365.25
def table(S,step=.5):   # {(band,camera):{bin:(median,n)}}
    o={}
    for k,v in S.items():
        b=np.floor(yr(v[:,0])/step)*step
        for x in np.unique(b):
            i=b==x
            if i.sum()>=8: o.setdefault(k,{})[x]=(np.median(v[i,1]),i.sum())
    return o
A=table(get('d/asas.csv')); C={f[4:-4]:table(get(f)) for f in sorted(glob.glob('d/c_*.csv'))}
def rel(X,others):   # X minus median of the comparison stars, all cameras joined through their overlap
    cam={}
    for k,t in X.items():
        base={s:np.median([v[0] for v in c[k].values()]) for s,c in others.items() if k in c and len(c[k])>1}
        for x,(m,n) in t.items():
            d=[others[s][k][x][0]-base[s] for s in base if x in others[s][k]]
            if len(d)>=3: cam.setdefault(k,{})[x]=(m-np.median(d),n)
    out={}
    for band in 'V','g':
        ks=[k for k in cam if k[0]==band]; bins=sorted({x for k in ks for x in cam[k]})
        if not bins: continue
        # camera offsets + bin values by least squares
        rows=[(ks.index(k),bins.index(x),v[0],v[1]) for k in ks for x,v in cam[k].items()]; M=np.zeros((len(rows)+1,len(ks)+len(bins))); y=np.zeros(len(rows)+1)
        for i,(a,b,v,n) in enumerate(rows): M[i,a]=1; M[i,len(ks)+b]=1; y[i]=v
        M[-1,:len(ks)]=1; p=np.linalg.lstsq(M,y,rcond=None)[0]; r=(y-M@p)[:-1]; out[band]=(np.array(bins)+.25,p[len(ks):],r.std(),len(ks))
    return out
if __name__=='__main__':
    print('comparison stars',len(C)); R=rel(A,C)
    for b,(x,m,s,n) in R.items(): print(b,'cameras %d, scatter between cameras %.3f'%(n,s)); print('  ',' '.join('%.2f:%.3f'%q for q in zip(x,m)))
    for s in C:
        q=rel(C[s],{k:v for k,v in C.items() if k!=s}); print('control',s,{b:'%.3f spread, last(2024) minus first %.3f'%(v[1].std(),v[1][np.argmin(abs(v[0]-2024.25))]-v[1][0]) for b,v in q.items()})
    g=R['g']; v=R['V']; x=np.intersect1d(g[0],v[0]); off=np.mean([g[1][list(g[0]).index(a)]-v[1][list(v[0]).index(a)] for a in x]) if len(x) else np.nan; print('overlap g-V %.3f in'%off,x)
    np.savetxt('p_g.csv',np.c_[g[0],g[1]],delimiter=',',header='x,y',comments='',fmt='%.4f'); np.savetxt('p_v.csv',np.c_[v[0],v[1]+off],delimiter=',',header='x,y',comments='',fmt='%.4f')
