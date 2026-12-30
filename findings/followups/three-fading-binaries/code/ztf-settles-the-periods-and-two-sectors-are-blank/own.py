"""Eclipses in our own TESS light curves at the joint clock; other phases and other places as controls; dips at half and third of the cycle; odd against even"""
from base import *; import json; from joint import ecl
EXP={20:30,4:30,47:10,31:10,60:200/60,109:200/60}
for k,secs in (('9893',(20,47,60)),('5185',(4,31,109))):
    f=json.load(open(f'fit_{k}.json')); p,t0,w,ed=f['p']/1440,f['t0'],f['w'],f['edge']; print(k)
    for s in secs:
        z=np.load(f'own_{k}_s{s}.npz'); t,S=z['t'],z['S']; n=1.4826*np.median(np.abs(S),0); V=np.clip(S,-6*n,6*n)
        def st(sh,j=0,sel=None):
            x=ecl(dt(t,p,t0+sh*p),w,ed,EXP[s]); 
            if sel is not None: x=x*(np.round((t-t0)/p)%2==sel)
            return -(x*V[:,j]).sum()/(x*x).sum(),n[j]/(x*x).sum()**.5
        a,e=st(0); o=np.array([(lambda v:v[0]/v[1])(st(q)) for q in np.linspace(.06,.94,300)]); pl=np.array([(lambda v:v[0]/v[1])(st(0,j)) for j in range(1,S.shape[1])]); E,O=st(0,sel=0),st(0,sel=1); H=st(.5)
        print('  sector %d depth %.1f +- %.1f e/s, strength %.1f | other phases best %.1f scatter %.2f | other places best %.1f | half a cycle later %.1f +- %.1f | even %.1f odd %.1f +- %.1f'%(s,a,e,a/e,o.max(),o.std(),pl.max(),*H,E[0],O[0],O[1]))
z=np.load('own_5185_s4.npz'); f=json.load(open('fit_5185.json')); d=dt(z['t'],f['p']/1440,f['t0']); q=np.abs(d)<25
print('sector 4, images near mid-eclipse:',[(round(float(a),3),int(round(b)),round(float(c),1)) for a,b,c in zip(z['t'][q],d[q],z['S'][q,0])])
