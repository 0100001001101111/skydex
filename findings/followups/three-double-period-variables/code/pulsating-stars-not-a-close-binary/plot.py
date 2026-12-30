import csv,numpy as np,pandas as pd,re
rng=np.random.default_rng(1); d=pd.read_csv('known.csv'); w=lambda f,r:open(f,'w').write('g_minus_r,ratio\n'+''.join('%.3f,%.3f\n'%tuple(x) for x in r))
for k in ('DSCT','EW'): q=d[(d.type==k)&d.ratio.between(.5,2)]; w('p_%s.csv'%k,q.sample(150,random_state=1)[['g_minus_r','ratio']].values)
o=[]; 
for l in open('colour.txt'):
    m=re.match(r'(\d{4}) cycle 1.*ratio ([\d.]+)',l)
    if m: z=pd.read_csv('ztf_%s.csv'%m[1]); z=z[z.catflags==0]; o.append((z[z.filtercode=='zg'].mag.median()-z[z.filtercode=='zr'].mag.median(),float(m[2])))
w('p_main.csv',o); print(o)
