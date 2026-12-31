"""Giant or dwarf? Molecular band ratios (Reid et al. 1995 windows) after taking out 1600 km/s; and the same for the M giant template."""
import numpy as np
w,f,iv=np.loadtxt('spectrum.csv',delimiter=',',skiprows=1).T; tw,tf=np.loadtxt('template.csv',delimiter=',',skiprows=1).T
B={'TiO5':((7042,7046),(7126,7135)),'CaH1':((6345,6355,6410,6420),(6380,6390)),'CaH2':((7042,7046),(6814,6846)),'CaH3':((7042,7046),(6960,6990))}
def idx(w,f,iv,z,n=0):
    x=w/(1+z)/1.000276; rng=np.random.default_rng(1); o={}
    def mean(a,b,F): i=(x>a)&(x<b); return F[i].mean()
    for k,(c,l) in B.items():
        q=[]
        for j in range(n+1):
            F=f+(rng.normal(0,1,len(f))/np.sqrt(np.maximum(iv,1e-9))*(iv>0) if j else 0); C=np.mean([mean(c[i],c[i+1],F) for i in range(0,len(c),2)]); q.append(mean(*l,F)/C)
        o[k]=(q[0],np.std(q[1:]) if n else 0)
    return o
for nm,a in (('star',idx(w,f,iv,1600/299792.458,300)),('template M4.5 III',idx(tw,tf,None,0))): print(nm,{k:'%.2f+-%.2f'%v for k,v in a.items()},'CaH2+CaH3 %.2f'%(a['CaH2'][0]+a['CaH3'][0]))
x=w/(1+1600/299792.458)/1.000276; i=(x>8170)&(x<8210); print('sodium 8183/8195 window',[(round(a),round(float(np.average(f[(x>a)&(x<a+6)],weights=iv[(x>a)&(x<a+6)]+1e-9)),2)) for a in range(8160,8216,6)]); j=(x>8000)&(x<8900); print('S/N %.1f'%np.median(f[j]*np.sqrt(iv[j])))
