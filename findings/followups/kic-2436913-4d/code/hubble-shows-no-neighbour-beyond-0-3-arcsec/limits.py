"""Search, and the faintest neighbour that could hide (python3 limits.py tag target_id gmin gmax full half). full, half: magnitudes at which an eclipsed star can just make the dip"""
import sys; from near import *
FULL,HALF=float(sys.argv[5]),float(sys.argv[6])
Z=np.load('d/near_%s.npz'%TAG); ids=[k for k in Z['ids']]; RB=[.08,.12,.16,.2,.25,.3,.35,.4,.5,.6,.7,.8,.95,1.1]
def ring(A): return np.array([np.nanmedian(np.abs(A[(RHO>=a-.02)&(RHO<b+.02)])) for a,b in zip(RB[:-1],RB[1:])])
J={k:join(Z['m'+k],0) for k in ids}
def noise(leave): M=np.array([ring(J[k]) for k in ids if k!=leave]); s=1.4826*np.median(M,0)*1.15; return np.interp(RHO,(np.array(RB[:-1])+RB[1:])/2,s)
def score(k,A=None,rmin=0): z=(J[k] if A is None else A)/noise(k); z=np.where(RHO>=rmin,z,np.nan); i=np.unravel_index(np.nanargmax(z),z.shape); return z[i],E[i],N[i],(J[k] if A is None else A)[i],z
if __name__=='__main__':
    IM=None; P=Pool(9); IM=P.map(prep,sorted(glob.glob('d/%s_*_drc.fits'%TAG),key=lambda f:fits.getheader(f,1)['DATEO']+f)); L=open('limits.txt','w')
    def say(*x): print(*x,flush=True); print(*x,file=L)
    g={q[0]:q[5] for q in GA}; say('strongest point beside every star (share of its light, magnitudes fainter):'); SC={}
    for k in sorted(ids,key=lambda k:-score(k)[0]): z=score(k); SC[k]=z[0]; say('%s %s G %.2f: %.1f sigma at %.2f E %.2f N (%.2f arcsec), %.4f = %.1f mag'%('TARGET' if k==ID else '      ',k,g[k],z[0],z[1],z[2],np.hypot(z[1],z[2]),z[3],-2.5*np.log10(max(z[3],1e-9))))
    def inner(k): z=score(k)[4]; return np.nanmax(np.where(RHO<=.6,z,np.nan))
    v=np.array(sorted(inner(k) for k in ids if k!=ID)); say('strongest point within 0.6 arcsec: target %.1f sigma; other stars, sorted: '%inner(ID)+' '.join('%.1f'%x for x in v)); thr=float(sys.argv[7]); say('limit used: %.1f sigma'%thr)
    # fakes beside the target, 12 directions
    rng=np.random.default_rng(1); jobs=[];key=[]; MG=[3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8]; RR=[.08,.1,.12,.15,.2,.25,.3,.4,.5,.7,.9]
    for r in RR:
        for th in range(12):
            t=np.radians(th*30+rng.uniform(0,30)); e,n=r*np.sin(t),r*np.cos(t)
            for a,I in enumerate(IM): 
                if ID in I['ids']: jobs.append((I,I['ids'].index(ID),[(e,n,1e-2)])); key.append((r,th,a,e,n))
    M=P.map(one,jobs,chunksize=4); base=Z['m'+ID]; order=list(Z['i'+ID]); nz=noise(ID)
    # the answer to a fake is nearly linear: scale the change from a 1% fake; checked below with whole reruns
    D={}
    for m,(r,th,a,e,n) in zip(M,key): D.setdefault((r,th,e,n),[None]*len(order))[order.index(a)]=(m-base[order.index(a)])/1e-2
    say('\nfakes beside the target, share found of 12 directions (point within 0.06 arcsec above the limit)\n arcsec '+' '.join('%5.1f'%m for m in MG)+'   | 90% limit')
    lim=[]
    for r in RR:
        row=[]
        for mg in MG:
            q=10**(-.4*mg); c=0
            for (r2,th,e,n),d in D.items():
                if r2!=r: continue
                A=join(base+q*np.array(d),0); z=A/nz; near=np.hypot(E-e,N-n)<=.06; c+=np.nanmax(np.where(near,z,np.nan))>thr
            row.append(c/12)
        ok=[m for m,x in zip(MG,row) if x>=.9]; l=0
        for m,x in zip(MG,row):
            if x>=.9: l=m
            else: break
        lim.append(l); say('  %.2f  '%r+' '.join('%5.2f'%x for x in row)+'   | %.1f'%l)
    np.savetxt('p_limit.csv',np.c_[RR,lim],delimiter=',',header='x,y',comments='',fmt='%.3f')
    for nm,m in(('fully eclipsed',FULL),('half eclipsed',HALF)): ok=[r for r,l in zip(RR,lim) if l>=m]; say('%s star (at most %.2f mag fainter): excluded at '%(nm,m),ok)
    # whole reruns with fakes at the critical depth
    t=0;n=0; jobs=[];key=[]
    for j in range(24):
        r=rng.uniform(.2,.9); a=rng.uniform(0,2*np.pi); q=10**(-.4*5.5); 
        for i,I in enumerate(IM):
            if ID in I['ids']: jobs.append((I,I['ids'].index(ID),[(r*np.sin(a),r*np.cos(a),q)])); key.append((j,r,a))
    M=P.map(one,jobs,chunksize=4)
    for j in range(24):
        k=[i for i,x in enumerate(key) if x[0]==j]; A=join([M[i] for i in k],0); _,r,a=key[k[0]]; near=np.hypot(E-r*np.sin(a),N-r*np.cos(a))<=.06; z=np.nanmax(np.where(near,A/nz,np.nan)); f=np.nanmax(np.where(near,A,np.nan))/10**(-.4*5.5); t+=z>thr
    say('whole reruns, fakes 5.5 mag fainter at 0.2 to 0.9 arcsec: %d of 24 found; last one measured at %.2f of its true light'%(t,f))
