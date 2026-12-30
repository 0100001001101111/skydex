"""How many predicted dips the good images of each sector cover (an image within 7 minutes of the middle)"""
import numpy as np
from own import load
from dip import *
prev=None
for s in(7,34,44,45,46,72,1751):
    t=np.sort(load(s)[0]); t0=T0-2457000; a,b=[int(np.ceil((v-t0)/P0)) for v in(t[0],t[-1])]; k=np.arange(a,b); c=t0+k*P0; n=sum(np.abs(t-x).min()<.005 for x in c); g=np.diff(t); i=np.where(g>.1)[0]
    print(s,'images',len(t),'from %.2f to %.2f'%(t[0],t[-1]),'orbits',a,'to',b-1,'dips covered',n,'of',len(k),'gaps over 2.4 h (start, hours):',[(round(float(t[j]),2),round(float(g[j]*24),1)) for j in i])
