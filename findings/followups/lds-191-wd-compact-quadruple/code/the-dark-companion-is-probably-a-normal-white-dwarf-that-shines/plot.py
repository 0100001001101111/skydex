import numpy as np
w=[(354,3),(475,4),(511,1),(622,0),(641,5),(763,6),(777,2),(905,7)]; o=np.load('obs.npy'); D=[.007,.009,-.013,-.114,.025,.007,-.012,-.026]
for n,a in (('obs',o),('two',D),('one',[0]*8)): open('p_%s.csv'%n,'w').write('x,y\n'+''.join('%d,%.3f\n'%(x,a[i]) for x,i in w))
