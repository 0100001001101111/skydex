"""Light curves of both stars as (time JD-2450000, magnitude minus own median, error), by source"""
import csv,numpy as np
S={'01166':dict(P=3.2485053,T0=10001.5025,p2=.525,gid=4655422804281690368,G=16.51),'26996':dict(P=3.8479193,T0=10002.2889,p2=.45,gid=4655534920110599296,G=17.99)}
def ogle(n,v='4',b='I'):
    a=np.loadtxt(f'd/o{v}_{b}_{n}.dat').T; t=a[0]; t=t-2450000 if t[0]>2e6 else t; return t,a[1],a[2]
def macho(seq=974,band='r'):
    j=9 if band=='r' else 24; o={'W':[],'E':[]}
    for l in open('d/macho_26996.txt'):
        q=l.split(';')
        if int(q[3])!=seq: continue
        m,e=float(q[j]),float(q[j+1])
        if m>-90 and 0<=e<.15: o[q[6]].append((float(q[4])-49999.5,m,max(e,.01)))
    R=[]
    for k in o:
        if len(o[k])>20: a=np.array(o[k]).T; a[1]-=np.median(a[1]); R.append(a)
    a=np.concatenate(R,1); return a[:,np.argsort(a[0])]
def gaia(n,b='g'):
    o=[]
    for r in csv.DictReader(open(f"d/EP_{S[n]['gid']}.csv")):
        try: o.append((float(r[f'{b}_obs_time'])-1802.5+7000,float(r[f'{b}_flux']),float(r[f'{b}_flux_error'])))
        except ValueError: pass
    a=np.array(o).T; a=a[:,np.isfinite(a).all(0)&(a[1]>0)]; return a[0],-2.5*np.log10(a[1]),1.0857*a[2]/a[1]
def ph(n,t): s=S[n]; return ((t-s['T0'])/s['P'])%1
