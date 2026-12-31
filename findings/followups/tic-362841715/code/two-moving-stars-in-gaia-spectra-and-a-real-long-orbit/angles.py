"""Angle between the two orbits: share of simulated systems that agree with the seven complete eclipses; step-size check."""
import numpy as np
from multiprocessing import Pool
import nbody as N
from compare import SETS,chi,job
if __name__=='__main__':
    p=N.prep(40,5);a=N.simulate(*p);b=N.simulate(*p,dt=.05);print('half the step: eclipse times change by at most %.2f min'%(np.nanmax(abs(a-b))*1440))
    q=np.array(p[4]);from orbit import D as _
    with Pool(9) as pl:R=np.array(sum(pl.map(job,[(700+s,0,'any') for s in range(36)],chunksize=1),[]))
    c0=[chi(*SETS[k]) for k in SETS];m=abs(np.degrees(R[:,4]));m=np.minimum(m,180-m);print(len(R),'systems; steady clock',np.round(c0,1))
    q=lambda v:np.round(np.percentile(v,[2.5,50,97.5]),2);print('third star',q(R[:,6]))
    for lo,hi in((0,15),(15,30),(30,45),(45,60),(60,75),(75,90)):
        g=(m>=lo)&(m<hi);print('angle %d-%d from one plane: %d systems; seven complete: median chi2 %.1f, below 9.5 (95%% for 4) %.2f; nine: median %.1f; seven of the entry: median %.1f'%(lo,hi,g.sum(),np.median(R[g,1]),(R[g,1]<9.5).mean(),np.median(R[g,0]),np.median(R[g,2])))
