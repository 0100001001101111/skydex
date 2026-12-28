"""Companion mass against period, 3 sigma limits, and the tests with other star masses and with light"""
from wide import *
def get(k,h=1):
    z=np.load(f'q_{k}_{h}.npy');d=loadw(k,bool(h));d['ja'],d['jv']=z[7],z[8];return d,z[:7],z[9]
def pr(a):
    k,h,Pp=a;d,q,c=get(k,h);b=None
    for e in(q[1],.6,.45,.8):
        r=fitw(d,S[k][1],[np.r_[np.log(Pp),e,q[2:]]],P=Pp,nf=100)
        if b is None or r[0]<b[0]:b=r
    return k,h,Pp,b[0],b[1][6],b[1][1]
def ml(a):   # chi2 for a fixed companion mass
    k,h,M1,m,beta=a;d,q,c=get(k,h);b=min((fitw(d,M1,[np.r_[q[0]+u,q[1:6],m]],M2=m,beta=beta,nf=100) for u in(-.2,0,.25)),key=lambda r:r[0]);return k,h,M1,m,beta,b[0],np.exp(b[1][0])
def bt(a):
    k,M1,beta=a;d,q,c=get(k);r=min((fitw(d,M1,[np.r_[q[0]+u,q[1:]]],beta=beta,nf=100) for u in(-.1,0,.2)),key=lambda r:r[0]);return k,M1,beta,r[0]-c,r[1][6],np.exp(r[1][0])
if __name__=='__main__':
    import sys
    from multiprocessing import Pool
    w=sys.argv[1]
    with Pool(5) as p:
        if w=='P':
            X=p.map(pr,[(k,h,x) for k in S for h in(1,0) for x in(25,28,30,32,34,36,38,41,45,50,57,68,85,120,200)],chunksize=1)
            for k in S:
                for h in(1,0):
                    x=[r for r in X if r[0]==k and r[1]==h];m=min(r[3] for r in x);print(k,'with Hipparcos' if h else 'Gaia only','P: chi2, companion, e |',' | '.join('%d: %.1f, %.2f, %.2f'%(r[2],r[3]-m,r[4],r[5]) for r in x))
                    if h:open(f'points_{k}.csv','w').write('P,m,chi2\n'+'\n'.join('%d,%.2f,%.1f'%(r[2],r[4],r[3]-m) for r in x)+'\n')
        else:
            G={'h29':((1.4,1.61,1.8),(.8,.9,1.,1.1,1.2,1.3,1.4,1.6,1.8,2.1,2.5)),'h18':((4.5,5.43,6.),(3.,3.5,4.,4.5,5.,5.5,6.5,7.5,9.))}
            X=p.map(ml,[(k,1,a,m,1.) for k in S for a in G[k][0] for m in G[k][1]],chunksize=1)
            for k in S:
                for a in G[k][0]:x=[r for r in X if r[0]==k and r[2]==a];c=get(k)[2];print(k,'star %.2f companion: chi2 (P) '%a,', '.join('%.2f: %+.1f (%.0f)'%(r[3],r[5]-c,r[6]) for r in x))
            X=p.map(bt,[(k,S[k][1],b) for k in S for b in(.6,.7,.75,.8,.85,.9,.95,1.,1.05)],chunksize=1)
            for k in S:print(k,'light motion: chi2, companion, P |',' | '.join('%.2f: %+.1f, %.2f, %.0f'%r[2:] for r in X if r[0]==k))
