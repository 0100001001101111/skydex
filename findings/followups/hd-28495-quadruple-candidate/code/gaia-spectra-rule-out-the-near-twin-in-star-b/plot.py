import pandas as pd
d=pd.read_csv('share.csv'); d=d[(d.mass==.55)&(d.third==0)]
for n,c in (('real','real'),('shine','shine'),('dark','dark')): open('p_%s.csv'%n,'w').write('x,y\n'+''.join('%.1f,%.1f\n'%(100*a,b) for a,b in zip(d.share,d[c])))
