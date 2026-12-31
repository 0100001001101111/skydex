"""Plot data: eclipse size by year from scale_*.txt and tess_*.txt, and the steady-tilt model measured the same way"""
import re,sys,numpy as np,geo as g,scale as sc
N=g.N; o=[]
for l in open(f'scale_{N}.txt'):
    m=re.match(r'([\d.]+)-([\d.]+) n \d+ size\s+(-?\d+)',l)
    if m: a,b=float(m[1]),float(m[2]); yr=1995.8+g.t/365.25; k=(yr>=a)&(yr<b); o.append((round(np.median(yr[k]),2),int(m[3])))
open(f'p_{N}_ground.csv','w').write('x,y\n'+''.join('%s,%s\n'%r for r in o))
T=[]
for l in open(f'tess_{N}.txt'):
    if 'planted' in l:
        if 'planted 0%' not in l: break
        continue
    m=re.match(r'\s+([\d.]+)-([\d.]+)\s+(\d+) sectors: size (-?\d+)',l)
    if m and m[2]!='2027.0' or m and m[1]!='2018.0': T.append((round((float(m[1])+min(float(m[2]),2026.1))/2,2),int(m[4])))
open(f'p_{N}_tess.csv','w').write('x,y\n'+''.join('%s,%s\n'%r for r in T))
q=np.load(f'd/geo_{N}_lin.npy')[0,1:].copy(); q[7:7+g.n0]=0; L=[]
for y in np.arange(1992.5,2026.1,.5):
    t0=(y-1995.8)*365.25; t=t0+np.arange(0,g.S['P'],.01); m=g.model(q,'lin',t,np.zeros(len(t),int)); A=sc.amp(t,m,np.full(len(t),.02),np.zeros(len(t),int),0)[0]; L.append((y,round(100*A,1)))
open(f'p_{N}_model.csv','w').write('x,y\n'+''.join('%s,%s\n'%r for r in L)); print(N,o,T,L[::4])
