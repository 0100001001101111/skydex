# summary table and plot points from plant.json, plant_faint.json
import json,csv,numpy as np
S={r['gaia_dr4']:r for r in csv.DictReader(open('src/systems.csv'))}; C={r['gaia_dr4']:r for r in csv.DictReader(open('src/companions.csv'))}
A=json.load(open('plant.json')); B={r['s']:r for r in json.load(open('plant_faint.json'))}
def weak(r,L,e,lo=0,sp=False): return min((max((q[1]-q[2])/q[3],0) if sp else np.hypot(max((q[1]-q[2])/q[3],0),max((q[5]-L)/e,0)),q[0]) for q in r['rows'] if q[0]>=lo and (not sp or q[0]<=10))
p,c=[],[]
for r in A:
    s=r['s']
    if r['rows']:
        L,e=float(S[s]['light']),float(S[s]['light_error']); x=r['seen']['2.5']; a=weak(r,L,e); b=weak(B[s],L,e); d=weak(r,L,e,sp=True)
        print('%-15s expected %.1f seen %.1f+-%.1f | inner speed 0-10, spectra alone %.1f | weakest %.1f at %d km/s | pair 35%% fainter %.1f at %d'%(S[s]['name'],100*r['share'],100*x[0],100*x[1],d[0],*a,*b)); p.append((100*r['share'],100*x[0],100*x[1]))
    else:
        x=r['seen']['2.1']; print('control %s expected %.1f seen %.1f+-%.1f ratio %.2f | Gaia light expected %.1f given %.1f simulated %.1f'%(s,100*r['share'],100*x[0],100*x[1],x[0]/r['share'],100*r['G'],100*float(C[s]['light']),100*r['pull'][1])); c.append((100*r['share'],100*x[0],100*x[1]))
for n,z in(('pl_dark',p),('pl_ctl',c)):
    with open(n+'.csv','w') as f: f.write('expected,seen,error\n'); [f.write('%.2f,%.2f,%.2f\n'%q) for q in sorted(z)]
open('pl_line.csv','w').write('expected,seen\n0,0\n18,18\n')
sc=json.load(open('scan.json')); print(type(sc),len(sc))
