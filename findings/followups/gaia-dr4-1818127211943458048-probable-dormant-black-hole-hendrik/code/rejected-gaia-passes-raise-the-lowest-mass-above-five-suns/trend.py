"""ZTF drift of the star east-west 2018-2025 against similar stars, and what each orbit predicts."""
import numpy as np
from ztfpos import *
from predict import pred
P_=np.load('d/ztfP.npy')
for b in'gr':
    O=np.load(f'd/zres_{b}.npy');like=[i for i in np.unique(O[:,0]).astype(int) if i!=it and abs(P[i,4]-P[it,4])<1.2 and P[i,6]<1.2 and np.hypot(*pull[i])<15]
    for ax,l in((2,'east'),(3,'north')):
        def sl(i):
            k=O[:,0]==i
            if k.sum()<100: return None
            y,v=O[k,1]-2021.6,O[k,ax];g=np.ones(len(v),bool)
            for _ in range(4):
                p=np.polyfit(y[g],v[g],1);r=v-np.polyval(p,y);g=abs(r)<3*1.48*np.median(abs(r[g]))
            return p[0]
        S=[sl(i) for i in like];S=np.array([x for x in S if x is not None]);print(b,l,'drift of the star %.2f mas/yr; %d similar stars median %.2f scatter %.2f'%(sl(it),len(S),np.median(S),1.48*np.median(abs(S-np.median(S)))))
yr=np.arange(2018.5,2025.9,.25)
for t in('gaia','joint'):
    Q=np.load(f'd/post_{t}.npy');O=pred(Q[:2000],yr);n=len(yr)
    for l,B in(('east',O[:,:n]),('north',O[:,n:])):
        s=np.array([np.polyfit(yr,x,1)[0] for x in B]);print(t,'predicted drift',l,np.round(np.percentile(s,[2.5,16,50,84,97.5]),2))
        if l=='east':
            m=Q[:2000,-1];P0=Q[:2000,1]
            for lo,hi in((-9,-.6),(-.6,0),(0,.6),(.6,9)):
                k=(s>lo)&(s<hi);print('   drift',lo,hi,'share %.2f mass %.1f period %.0f'%(k.mean(),np.median(m[k]),np.median(P0[k])) if k.sum() else '')
