# hidden pairs: too heavy for one normal star (3 sigma), but well below the limit for two; a random 2,500
import csv,numpy as np
from match import C,ok
z1=(C['A']-C['l1'])/C['eA']; z2=(C['A']-C['l2'])/C['eA']; g=np.where(ok&(z1>3)&(z2<-3))[0]; print('hidden pairs',len(g)); g=np.sort(np.random.default_rng(3).choice(g,min(2500,len(g)),replace=False))
if __name__=='__main__':
    w=csv.writer(open('hosts.csv','w')); w.writerow(['source_id','ra','dec','parallax','dark']); [w.writerow([C['s'][a],C['ra'][a],C['dec'][a],round(C['plx'][a],4),0]) for a in g]
