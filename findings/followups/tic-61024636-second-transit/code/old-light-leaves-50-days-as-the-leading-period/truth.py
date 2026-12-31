"""If a period were true, how often would its joint score be as low as the one we see? 100 planted cases per period, at moved times. -> truth.csv"""
import numpy as np,pandas as pd,test as q,joint as j,time
from multiprocessing import Pool
def one(a):
    n,s,g0=a; p=(g0-q.T1)/n; d=lambda t,D:q.trap((t-q.T1-np.round((t-q.T1)/p)*p)*24,D,q.A,q.B); W=j.V0.copy(); W[:,0]+=s; W[:,1]+=d(W[:,0],q.D)
    PW=[(t+s,v+d(t+s,q.D*.98),I,x+s,y+s) for t,v,I,x,y in j.PW]; PG=[(t+s,v+d(t+s,q.D),I,x+s,y+s) for t,v,I,x,y in j.PG]
    return j.mar(np.array([q.lnodds(PW,(g-q.T1)/n,g,q.D*.98)+q.lnodds(PG,(g-q.T1)/n,g,q.D) for g in q.G])+j.asl(W,n))
if __name__=='__main__':
    o=pd.read_csv('joint.csv').set_index('n')['all']; NS=[29,21,20,18,17,15,13,10,9,7,5]; r=np.random.default_rng(21); T=[(n,s*r.choice([-1,1]),g) for n in NS for s,g in zip(r.uniform(.6,60,100),r.choice(q.G,100,p=q.W))]
    with Pool(10) as p: X=np.array(p.map(one,T,chunksize=5)).reshape(len(NS),100)
    d=pd.DataFrame([(n,1051.457/n,o[n],np.median(x),(x<=o[n]).sum()) for n,x in zip(NS,X)],columns='n,period_d,ours,median_if_true,as_low_of_100'.split(',')); d.to_csv('truth.csv',index=False,float_format='%.3f'); print(d.round(2).to_string())
