"""Plot data: light of both eclipsing stars against the joint clock"""
from base import *; import json; from joint import load
O={'p_1.csv':[], 'p_2.csv':[], 'p_miss.csv':[]}
for k,o in (('9893','p_1.csv'),('5185','p_2.csv')):
    f=json.load(open(f'fit_{k}.json')); p,t0=f['p']/1440,f['t0']
    for n,t,F,s,e in load(k):
        d=dt(t,p,t0); O[o]+=[(d[i],F[i]) for i in np.where(np.abs(d)<40)[0]]
    for l in open('miss.txt'):
        pass
k=None
for l in open('miss.txt'):
    if l[:4] in ('9893','5185'): k=l[:4]
    if 'no measurement' in l and 'in eclipse' in l: O['p_miss.csv'].append((float(l.split('limit')[1].split()[1]),0.))
for o,v in O.items():
    with open(o,'w') as h: h.write('minutes,light\n'); [h.write('%.1f,%.2f\n'%x) for x in sorted(v)]
