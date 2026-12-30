import csv,numpy as np
from second import *
D=data()
for n,k in(('g','ZTF g'),('r','ZTF r')):
    t,f,e,g=D[k]; r=norm(t,f,g,15,(0,.52)); h=24*(((t-T0)/P+.5)%1-.5)*P; w=csv.writer(open(f'pl_{n}.csv','w')); w.writerow(['x','y'])
    for a in np.arange(-15,15,1.5):
        q=(h>=a)&(h<a+1.5)&np.isfinite(r)
        if q.sum()>4: w.writerow([a+.75,round(100*float(np.median(r[q])),2)])
w=csv.writer(open('pl_t.csv','w')); w.writerow(['x','y']); [w.writerow([r['hours'],round(float(r['light']),3)]) for r in csv.DictReader(open('p_main.csv'))]
w=csv.writer(open('pl_s.csv','w')); w.writerow(['x','y']); [w.writerow([r['hours'],round(float(r['light']),3)]) for r in csv.DictReader(open('p_second.csv'))]
