"""lead star: harmonics of the light curve up to order 5 per colour, against what tides of different giants give"""
import sys;sys.argv=['con.py','0','dark']
import con as C,numpy as np
L=C.L;names=['c1','s1','c2','s2','c3','s3','c4','s4','c5','s5']
H=lambda ph:np.c_[[np.ones(len(ph))]+[g(2*np.pi*j*ph) for j in range(1,6) for g in(np.cos,np.sin)]].T
print('Lead, mmag       ',*['%6s'%n for n in names])
for j,b in enumerate(('BP','G','RP')):
    x,y=L.GA[j];ph=((x-L.REF)/L.P0+L.PHR)%1;w=np.ones(len(y));A=H(ph)
    for _ in range(8):p=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];r=y-A@p;s=1.48*np.median(abs(r));w=1/np.sqrt(1+(r/s/2)**2)
    cov=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))*s**2;print('data %s         '%b,*['%6.1f'%(1e3*v) for v in p[1:]],' err ~%.1f'%(1e3*np.sqrt(np.diag(cov))[1:].mean()),'rms %.4f'%s)
    if j==1:
        # split by time: stable?
        for lo,hi in((-200,500),(500,1100),(1100,2000)):
            k=(x>lo)&(x<hi);p2=np.linalg.lstsq(H(ph[k])*w[k,None],y[k]*w[k],rcond=None)[0];print('   G days %5d-%5d'%(lo,hi),k.sum(),*['%6.1f'%(1e3*v) for v in p2[1:]])
g=np.linspace(0,1,400,endpoint=False)
for q,inc,fill,r2,sb in((3,80,.7,.02,-9),(3,80,.8,.02,-9),(3,88,.8,.02,-9),(1,65,.78,.02,-9),(1,85,.75,.02,-9),(.4,55,.999,.02,-9),(4,88,.75,.06,0.),(4,88,.75,.06,1.),(4,88,.75,.06,-9),(4,84,.7,.12,-9)):
    F,l,rv=L.curve(g,q,np.radians(inc),fill,r2,[np.exp(sb)]*3);m=-2.5*np.log10(F[1]);p=np.linalg.lstsq(H(g),m,rcond=None)[0];a=C.phys([np.log(q),np.radians(inc),fill,r2]+[0]*5+[L.K],rv);print('q%3.1f i%2d f%.3f r2 %.2f sb%3.0f'%(q,inc,fill,r2,sb),*['%6.1f'%(1e3*v) for v in p[1:]],'M1 %.2f R1 %.1f'%(a[1],a[3]))
