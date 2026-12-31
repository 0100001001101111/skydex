"""Mass of the companion with the tilt from the sky, and the wobble F expected if it is one or two normal stars (Mamajek table)."""
import numpy as np
from common import fm
rows=[]
for l in open('eem.txt'):
    p=l.split()
    if len(p)>30 and p[0][0] in 'OBAFGKM' and p[0].endswith('V') and not l.startswith('#'):
        try: rows.append([float(p[30]),float(p[13]),float(p[11])])
        except ValueError: pass
R=np.array(rows); R=R[np.isfinite(R).all(1)]; R=R[np.argsort(R[:,0])]; R=R[np.r_[True,np.diff(R[:,0])>0]]; MG=lambda x:np.interp(x,R[:,0],R[:,1]); AG=.27*3.1*.80; print('table masses',R[0,0],R[-1,0],'M_G at 1.6: %.2f, 3.2: %.2f'%(MG(1.6),MG(3.2)))
g=np.random.default_rng(1); q=lambda x:'%.2f (68%% %.2f-%.2f, 95%% %.2f-%.2f)'%tuple(np.percentile(x,[50,16,84,2.5,97.5]))
for nm in ('all','no111','clean'):
    s=np.load('j_%s.npy'%nm); n=len(s); si=np.sqrt(1-s[:,7]**2); f=fm(s[:,0],s[:,1],np.hypot(s[:,3],s[:,4]))/si**3; F=s[:,9]
    for lab,M1 in (('0.8-2.0',g.uniform(.8,2,n)),('0.8',np.full(n,.8)),('1.2',np.full(n,1.2)),('2.0',np.full(n,2.))):
        m=np.full(n,3.)
        for _ in range(100): m=(f*(M1+m)**2)**(1/3)
        tot=13.817+.04-5*np.log10(100/np.clip(s[:,10]+.035,.1,1))-AG; out=[]
        for k in (1,2):
            fl=np.minimum(1,k*10**(-.4*(MG(m/k)-tot))); Fe=1-fl*(M1+m)/m; out.append((np.median(fl),np.median(Fe),np.percentile(Fe,[16,84])))
        print('%-6s M1 %-7s companion %s, above 2.2: %.3f, above 3: %.2f | one star: light %.2f F %.2f | equal pair: light %.2f F %.2f (%.2f-%.2f) | total M_G %.2f'%(nm,lab,q(m),np.mean(m>2.2),np.mean(m>3),out[0][0],out[0][1],out[1][0],out[1][1],*out[1][2],np.median(tot)))
    print('   seen F',q(F),'at parallax +0.035:',q(F*s[:,10]/(s[:,10]+.035)))
