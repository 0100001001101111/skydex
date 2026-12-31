"""Light of the companions from the size of the orbit, and masses that fit tilt, speeds, distance and light together."""
import numpy as np
from stars import S
from pos import *
# M_V, V-G-ish and mass of normal dwarfs: Mamajek's table
R=[];H=None
for l in open('mamajek.txt'):
    f=l.split()
    if l.startswith('#SpT') and H is None:H=f
    elif H and len(f)>=len(H)-1 and f[0][0] in'BAFG' and f[0].endswith('V'):
        d=dict(zip(H,f))
        try:R.append((float(d['Msun']),float(d['M_G'])))
        except Exception:pass
R=np.array(sorted(set(R)));MG=lambda m:np.interp(m,R[:,0],R[:,1])
def m2(a1,P,m1):
    f=a1**3/(P/365.25)**2;x=np.ones_like(a1)
    for _ in range(200):x=(f*(m1+x)**2)**(1/3)
    return x
PL={'FO Car':(.229,.013),'IT Car':(.622,.037),'SY Nor':(.442,.026)}
GP={'FO Car':(.238,.0107),'IT Car':(.608,.0142),'SY Nor':(.439,.0167)}
FR={'FO Car':(.138,.053)}
if __name__=='__main__':
    print('dwarfs M_G at 1.5, 4, 4.6, 5 Suns',MG(np.array([1.5,4,4.6,5])).round(2))
    rng=np.random.default_rng(3);N=200000
    for k,s in S.items():
        D=prep(k);n=noise(D,s);C,A,I,O,c0,df=scan(D,s,n,O=np.arange(0,360,2.));p=np.exp(-(C-C.min())/2);pi=p.sum(1);ah=(A*p).sum(1)/pi
        # error of the size at a fixed tilt
        i=rng.choice(len(I),N,p=pi/pi.sum());tilt=I[i]+rng.uniform(-.5,.5,N);W=1/np.hypot(D[:,4],n);ea=1.6/np.sqrt((W**2).sum());ap_=ah[i]+rng.normal(size=N)*ea
        a1=(s['a']+rng.normal(size=N)*s['ea'])/np.sin(np.radians(tilt));M1=s['M1']*rng.uniform(.8,1.2,N);M2=m2(a1,s['P'],M1);B=M2/(M1+M2)
        MW=-5.888-3.272*(np.log10(s['Pp'])-1);MGc=MW+1.90*(.95+.25*(np.log10(s['Pp'])-1))   # Cepheid in G: Wesenheit plus 1.9 x intrinsic colour (~0.95 at 10 d)
        fl=10**(-.4*(MG(M2)-MGc));be=fl/(1+fl);q=lambda v,w=None:'%.2f (%.2f-%.2f)'%tuple(np.percentile(v,[50,2.5,97.5]) if w is None else np.percentile(rng.choice(v,40000,p=w/w.sum()),[50,2.5,97.5]))
        print(k,'noise %.3f size error %.3f; M2 from tilt and speeds, M1 +-20%%: %s'%(n,ea,q(M2)),'M_G Cepheid %.2f; light share of a dwarf %s'%(MGc,q(be)))
        for lab,(px,ep) in(('Gaia parallax',GP[k]),('period-luminosity',PL[k])):
            pp=px+rng.normal(size=N)*ep;meas=ap_/pp;sh=(1-meas/a1)*B;print('   %s: size seen %.2f+-%.2f au, size from speeds %.2f+-%.2f; light share in G %s; prob of %s'%(lab,meas.mean(),meas.std(),a1.mean(),a1.std(),q(sh),'share above 0.121 (Gaia flux ratio) %.4f'%(sh>.121).mean()))
        # joint: distance = weighted mean of both, dwarf light required (0.4 mag scatter)
        w=(1/GP[k][1]**2,1/PL[k][1]**2);px=(GP[k][0]*w[0]+PL[k][0]*w[1])/sum(w);ep=sum(w)**-.5
        be2=1/(1+10**(.4*(MG(M2)-MGc+rng.normal(size=N)*.4)));pred=a1*px*(1-be2/B);sg=np.hypot(ea,ep*pred/px);L=np.exp(-.5*((ah[i]-pred)/sg)**2);pred0=a1*px;L0=np.exp(-.5*((ah[i]-pred0)/np.hypot(ea,ep*pred0/px))**2)
        print('   joint, dwarf light: M2 %s tilt %s M1 %s; mean fit %.2f sigma'%(q(M2,L),q(tilt,L),q(M1,L),np.average(abs(ah[i]-pred)/sg,weights=L)),'| dark companion: M2 %s'%q(M2,L0),'| evidence dwarf/dark %.2f'%(L.mean()/L0.mean()))
