"""1) total light G..W2 with and without a hidden pair of normal stars (Mamajek main-sequence table, Gaia distance); 2) weight of the companion from
speeds and tidal stretch together; 3) rhythm a hidden pair must show"""
import numpy as np
from scipy.optimize import least_squares,brentq
rows=[]; 
for l in open('eem.txt'):
    p=l.split()
    if len(p)>30 and p[0][0] in 'AFGKM' and p[0].endswith('V') and not l.startswith('#'):
        try: rows.append([float(p[i]) if '...' not in p[i] else np.nan for i in (30,1,13,11,12,21,22,19,20,23,24,6)])
        except ValueError: pass
R=np.array(rows); R=R[np.isfinite(R[:,[0,2,3,4,5,6,9,10]]).all(1)]; R=R[np.argsort(R[:,0])]; R=R[np.r_[True,np.diff(R[:,0])>0]]
m,Te,MG,br,grp,MJ,MK,JH,HK,KW1,W12,rad=R.T; MRP=MG-grp; MBP=MRP+br; MH=MK+HK; W1=MK-KW1; W2=W1-W12; Q=np.array([MG,MBP,MRP,MJ,MH,MK,W1,W2]).T
mag=lambda x:np.array([np.interp(x,m,q) for q in Q.T])
obs=np.array([13.184,13.508,12.675,12.067,11.775,11.737,11.673,11.723]); er=np.hypot([.003,.004,.004,.026,.024,.033,.022,.022],.025); DM=5*np.log10(1000/1.4868/10); kA=np.array([.86,1.08,.63,.29,.18,.12,.065,.05])  # A(band)/A_V for an F star
def fit(pair,AV=None):
    best=None
    for x0 in ([1.2,.3,0],[1.35,.6,0],[1.1,.1,-.3]):
        def f(p):
            a=p[1]; F=10**(-.4*(mag(p[0])+p[2])); 
            for k in pair: F=F+10**(-.4*mag(k))
            r=(obs-DM-a*kA+2.5*np.log10(F))/er; return np.r_[r,(p[2]/.4),0 if AV is None else (a-AV[0])/AV[1]]
        o=least_squares(f,x0,bounds=([.9,0,-1.2],[1.8,1.5,.6])); 
        if best is None or o.cost<best.cost: best=o
    return best
print('band residuals and fits (free: temperature through the mass on the main sequence, dust, size)')
B0=None
for nm,pr in (('one star',()),('+ 0.68 + 0.68',(.68,.68)),('+ 0.60 + 0.60',(.60,.60)),('+ 0.9 + 0.46',(.9,.46)),('+ single 1.2',(1.2,)),('+ single 1.36',(1.36,))):
    o=fit(pr); c=2*o.cost; B0=c if B0 is None else B0; F1=10**(-.4*(mag(o.x[0])+o.x[2])); F2=sum(10**(-.4*mag(k)) for k in pr) if pr else 0*F1; print('%-16s chi2 %.1f (diff %+.1f) star Teff %.0f A_V %.2f offset %+.2f | light share of companions G %.2f K %.2f | residual/err %s'%(nm,c,c-B0,np.interp(o.x[0],m,Te),o.x[1],o.x[2],(F2/(F1+F2))[0],(F2/(F1+F2))[5],o.fun[:8].round(1)))
    if nm=='one star': print('   radius of the star %.2f Suns'%(np.interp(o.x[0],m,rad)*10**(-.2*o.x[2])))
rng=np.random.default_rng(1); N=400000; M1=rng.normal(1.2,.12,N); R1=rng.normal(1.31,.06,N); fm=rng.normal(.375,.018,N); si=np.sqrt(1-rng.uniform(0,1,N)**2); P=3.47175
M1,R1,fm,si=[x[(M1>.8)&(fm>.2)&(si>.2)] for x in (M1,R1,fm,si)]
M2=np.ones(len(M1))
for _ in range(80): M2=(fm*(M1+M2)**2)**(1/3)/si
a=((M1+M2)*(P/365.25)**2)**(1/3)*215.03; A=1.18*M2/M1*(R1/a)**3*si**2*1e3; ecl=np.sqrt(1-si**2)*a<R1
for nm,w in (('speeds only, any tilt',np.ones(len(M1))),('speeds and stretch 1.36+-0.20',np.exp(-.5*((A-1.36)/.20)**2))):
    w=w*(M2<20); o=np.argsort(M2); c=np.cumsum(w[o])/w.sum(); print('%-30s companion %.2f (68%% %.2f-%.2f, 95%% %.2f-%.2f), share above 1.44: %.2f; centre crosses the star %.2f'%(nm,*[M2[o][np.searchsorted(c,x)] for x in (.5,.16,.84,.025,.975)],w[M2>1.44].sum()/w.sum(),w[ecl].sum()/w.sum()))
print('expected stretch signal, edge-on, 1.23 + 1.36: %.2f ppt'%(1.18*1.36/1.23*(1.31/(((2.59)*(P/365.25)**2)**(1/3)*215.03))**3*1e3))
sh=.08; 
for Pin in (.15,.25,.35,.5,.69):
    ai=(1.36*(Pin/365.25)**2)**(1/3)*215.03; r=.66; print('hidden pair 0.68+0.68, period %.2f d: rhythm %.1f ppt edge-on x sin^2 i; hidden below 0.3 ppt only if tilt < %.0f deg'%(Pin,sh*1.5*(r/ai)**3*1e3,np.degrees(np.arcsin(min(1,np.sqrt(.3/(sh*1.5*(r/ai)**3*1e3)))))))
w=np.exp(-.5*((A-1.36)/.20)**2)*(M2<20); inc=np.degrees(np.arcsin(si)); o=np.argsort(inc); c=np.cumsum(w[o])/w.sum(); print('tilt of the 3.47 d orbit from speeds and stretch: %.0f deg (68%% above %.0f, 95%% above %.0f)'%tuple(inc[o][np.searchsorted(c,x)] for x in (.5,.32,.05)))
