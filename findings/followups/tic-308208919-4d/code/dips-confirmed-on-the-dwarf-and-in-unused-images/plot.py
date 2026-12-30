"""Plot data: folded light of the dwarf in 8-minute steps (sectors 29 to 107) and the same at half an orbit later."""
import numpy as np
from dip import *
for name,off in (('p_dip.csv',0),('p_half.csv',P/2)):
    with open(name,'w') as o:
        o.write('minutes,percent,error\n')
        for lo in np.arange(-88,88,8.):
            a=b=0
            for s in SEC[1:]:
                q=Z[s]; h=((q['t']-T0-off+P/2)%P-P/2)*1440; u=(h>=lo)&(h<lo+8); n=N[s][int(q['iy']),int(q['ix'])]/RESP[s]; y=q['S'][u,int(q['iy']),int(q['ix'])]/RESP[s]; a+=(np.clip(y,-5*n,5*n)/n**2).sum(); b+=u.sum()/n**2
            o.write('%.0f,%.2f,%.2f\n'%(lo+4,100+100*a/b/FL,100*b**-.5/FL))
