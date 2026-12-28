"""How steady is beta? Other distance corrections, flagged speeds left out, single points left out, halves of the data"""
from pairs import *
def bet(d,q,M1):
    B=np.arange(.76,1.13,.04);C=[];w=q
    for b in B:x=fit(d,M1,[w],beta=b,nf=40);w=x[1];C.append(x[0])
    h=np.linspace(.74,1.14,401);p=np.polyfit(B,C,4);y=np.polyval(p,h);j=y.argmin();s=h[y<y[j]+1];return h[j],s[0],s[-1],np.polyval(p,1)-y[j]
def one(a):
    k,w,i=a;d,q,c=rest(k);M1=S[k][1]
    if w=='bias':d['zp']=i
    if w=='speed':g=np.arange(len(d['v']))!=i
    if w=='valid':
        R=[r for r in csv.DictReader(open(f'rv_{S[k][0]}.csv')) if r['rv_validity_flag'].lower()=='true' and r['radial_velocity'] not in('','nan')];T=np.array([2010+float(r['obs_time_rv'])/365.25-2017.5 for r in R]);g=np.array([abs(T-t).min()<1e-6 for t in d['tv']])
    if w=='errors':d['sv']=d['sv']*i;g=np.ones(len(d['v']),bool)
    if w in('speed','valid','errors'):
        for x in('tv','v','sv'):d[x]=d[x][g]
    if w=='pass':
        n=len(d['y']);g=np.arange(n)!=i
        for x in list(d):
            if isinstance(d[x],np.ndarray) and len(d[x])==n:d[x]=d[x][g]
    return a+(len(d['v']),)+bet(d,q,M1)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[]
    for k in('3138','4798','3082'):
        d,q,c=rest(k);J+=[(k,'bias',b) for b in(0,.02,.03,.04,.05,.06,.07)]+[(k,'valid',0),(k,'errors',1.3)]+[(k,'speed',i) for i in range(len(d['v']))]+[(k,'pass',i) for i in range(len(d['y']))]
    with Pool(8) as p:X=p.map(one,J,chunksize=2)
    for k in('3138','4798','3082'):
        for x in X:
            if x[0]==k and x[1] in('bias','valid','errors'):print(k,x[1],x[2],'speeds',x[3],'beta %.3f (%.3f-%.3f) dark costs %.1f'%x[4:])
        for w in('speed','pass'):
            y=np.array([x[4:] for x in X if x[0]==k and x[1]==w]);print(k,'one',w,'left out: beta %.3f to %.3f, dark costs %.1f to %.1f'%(y[:,0].min(),y[:,0].max(),y[:,3].min(),y[:,3].max()))
