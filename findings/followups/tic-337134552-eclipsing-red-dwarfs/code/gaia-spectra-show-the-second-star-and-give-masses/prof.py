"""How well do the eclipses fix the size ratio? And what do masses and sizes look like for other speeds of the second star?"""
from ecl import *
import re
q0,c0=fit(t,f)
def at(k):
    b=None
    for c_ in (.0,.05,.08,.11,.13):
        h=lambda z:(model([T42+z[0]*.0005,P0,z[1]*.01,k,abs(z[2])*.01,z[3]*.05],t)-f)/SIG
        r=least_squares(h,[-2,18.5,c_*100+.1,14.4],loss='soft_l1',diff_step=1e-3); 
        if b is None or r.cost<b.cost: b=r
    z=b.x; return k,2*b.cost,z[1]*.01,abs(z[2])*.01,z[3]*.05
if __name__=='__main__':
    with Pool(9) as p: L=p.map(at,[.4,.5,.55,.6,.65,.7,.75,.8,.85,.9,1.,1.1],chunksize=1)
    m=min(l[1] for l in L)
    o=[l.split() for l in open('eem.txt') if re.match(r'^M\d',l)]; h=[l for l in open('eem.txt') if l.startswith('#SpT')][0].split(); im,ir=h.index('Msun'),h.index('R_Rsun'); fl=lambda a: float(a) if re.match(r'^[\d.]+$',a) else np.nan
    A=np.array([[fl(l[im]),fl(l[ir]),fl(l[h.index('M_G')]),fl(l[h.index('Bp-Rp')])] for l in o if len(l)>30]); A=A[np.isfinite(A).all(1)]; A=A[A[:,0].argsort()]; rad=lambda M:np.interp(M,A[:,0],A[:,1]); print(A[(A[:,0]>.15)&(A[:,0]<.5)])
    for k,c,s,ci,J in L:
        x_=phys((0,s,k,ci,J),63.2,109); print('ratio %.2f chi2 +%.1f sum %.4f tilt %.1f surface %.3f share %.3f | R1 %.3f R2 %.3f logg2 %.2f'%(k,c-m,s,x_[4],J,x_[5],x_[2],x_[3],x_[6]))
    for K2 in (100,104,109,114,119,124): x_=phys(q0,63.2,K2); print('K2',K2,'M %.3f %.3f R %.3f %.3f | normal sizes %.3f %.3f, sum measured/normal %.2f'%(x_[0],x_[1],x_[2],x_[3],rad(x_[0]),rad(x_[1]),(x_[2]+x_[3])/(rad(x_[0])+rad(x_[1]))))
