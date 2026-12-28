"""The entry's own way of measuring the shifts (cross-correlation of 1 - flux, no mean removed), run on the same spectra, and on copies moved by known amounts."""
import numpy as np
from spec import load,prep,tmpl,move,CK,measure
t,v,ev,lam,F,E=load('tyc');lg=np.linspace(np.log(847.0),np.log(869.0),3000);dv=(lg[1]-lg[0])*CK
def run(F,E):
    M=[]
    for f,e in zip(F,E):
        g=np.isfinite(f)&np.isfinite(e)&(e<.2);M.append(1-np.interp(lg,np.log(lam[g]),f[g]))
    M=np.array(M)
    def cs(a,b,mx=60):
        L=np.arange(-mx,mx+1);c=np.array([np.sum(a*np.roll(b,l)) for l in L]);j=np.argmax(c);o=0
        if 0<j<len(L)-1:y0,y1,y2=c[j-1:j+2];o=.5*(y0-y2)/(y0-2*y1+y2)
        return L[j]+o
    T=M.mean(0)
    for _ in range(3):s=np.array([cs(T,m) for m in M]);T=np.array([np.roll(m,-int(round(a))) for m,a in zip(M,s)]).mean(0)
    return s*dv
k=np.arange(len(t))!=25;s=run(F,E);print('entry method: scatter %.2f without the odd visit; odd visit %.1f'%(s[k].std(),s[25]));print('  correlation with Gaia speeds %.2f, slope %.2f'%(np.corrcoef(s[k],v[k])[0,1],np.polyfit(v[k],s[k],1)[0]))
x,f,e=prep(lam,F,E);m,em,_=measure(x,f,e);print('our method: scatter %.2f; correlation with Gaia speeds %.2f, slope %.2f'%(m[k].std(),np.corrcoef(m[k],v[k])[0,1],np.polyfit(v[k],m[k],1)[0]))
Tm=tmpl(x,f,e,m);r=np.random.default_rng(1);tr=r.normal(0,6,len(t));xl=np.log(lam);full=np.array([np.interp(xl-a/CK,x,Tm)+r.normal(0,1,len(lam))*np.where(np.isfinite(q),np.minimum(q,.3),.1) for a,q in zip(tr,E)])
a=run(full,E);x2,f2,e2=prep(lam,full,E);b=measure(x2,f2,e2)[0]
for nme,z in(('entry',a),('ours',b)):print('planted speeds with scatter %.1f: %s method slope %.2f, leftover %.2f'%(tr.std(),nme,np.polyfit(tr,z,1)[0],np.std(z-np.polyval(np.polyfit(tr,z,1),tr))))
