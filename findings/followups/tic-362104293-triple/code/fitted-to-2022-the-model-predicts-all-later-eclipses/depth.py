"""Do the eclipses really get deeper? Same circle on the raw images in every sector, three circle sizes, against the entry"""
from times import *
from cover import one
from settings import ap,S
from multiprocessing import Pool
if __name__=='__main__':
    G=[s for s in S if s not in(17,20,23,47)]; B={0:(82.,3.),1:(73.,2.5)}; O=pd.read_csv('own.csv')
    with Pool(8) as p: A={r:pd.concat(p.map(ap,[(s,r) for s in G])) for r in(1.8,2.6,3.3)}
    for r in A:
        R=[]
        for q in O.itertuples():
            c=T0+(q.halfcycle//2)*P+(q.halfcycle%2)*ph*P; g=A[r]; g=g[(g.sector==q.sector)&(np.abs(g.t-c)<.28)].sort_values('t'); R.append(fit(g,c,*B[q.secondary],grid=np.arange(-30,30.1,.5))[2])
        O['d%.1f'%r]=R
    O['era']=np.where(O.sector<30,'2019-20',np.where(O.sector<65,'2021-22','2024')); O['entry']=O.halfcycle.map(e.depth)
    t=O.groupby(['secondary','era'])[['d1.8','d2.6','d3.3','entry']].agg(['mean','std','count'])*100; print(t.xs('mean',axis=1,level=1).round(3)); print((t.xs('std',axis=1,level=1)).round(3)); print(O.groupby(['secondary','era']).size()); O.round(5).to_csv('depth.csv',index=False)
