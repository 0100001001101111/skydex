"""How often does chance make ANY of the 17 periods look as good as the best one does? All light is moved in time together (the dips of the prediction then fall on other nights), and all 17 periods are tested again. Also: the true period planted; quiet SuperWASP control stars. -> chance.csv"""
import numpy as np,pandas as pd,test as q,joint as j
from multiprocessing import Pool
N=np.array(j.N); V=j.V0
def one(a):
    s,pl=a; PW=[(t+s,v,I,x+s,y+s) for t,v,I,x,y in j.PW]; W=V.copy(); W[:,0]+=s; PG=[(t+s,v,I,x+s,y+s) for t,v,I,x,y in j.PG]
    if pl:
        n,g=pl; p=(g-q.T1)/n; d=lambda t,D:q.trap((t-q.T1-np.round((t-q.T1)/p)*p)*24,D,q.A,q.B); PW=[(t,v+d(t,q.D*.98),I,x,y) for t,v,I,x,y in PW]; PG=[(t,v+d(t,q.D),I,x,y) for t,v,I,x,y in PG]; W[:,1]+=d(W[:,0],q.D)
    return [j.mar(np.array([q.lnodds(PW,(g-q.T1)/n,g,q.D*.98)+q.lnodds(PG,(g-q.T1)/n,g,q.D) for g in q.G])+j.asl(W,n)) for n in N]
def ctrl(k):
    z=np.load('bins.npz'); o,a,b=q.wasp(k,z); P=q.prep(o,a,b); return [j.mar(np.array([q.lnodds(P,(g-q.T1)/n,g,q.D*.98) for g in q.G])) for n in N]
if __name__=='__main__':
    r=np.random.default_rng(11); S=[s for s in r.uniform(-60,60,330) if abs(s)>.6][:320]; g=r.choice(q.G,60,p=q.W)
    z=np.load('bins.npz'); ns=[1.4826*np.nanmedian(abs(y-np.nanmedian(y))) for y in z['y']]; C=[k for k in range(1,61) if ns[k]<16]
    with Pool(9) as p: R=np.array([one((0,None))]); A=np.array(p.map(one,[(s,None) for s in S],chunksize=4)); B=np.array(p.map(one,[(s,(21,x)) for s,x in zip(S,g)],chunksize=4)); K=np.array(p.map(ctrl,C))
    b=R[0]; k=b.argmax(); srt=lambda x:np.sort(x,axis=-1); lead=srt(b)[-1]-srt(b)[-2]; LA=srt(A)[:,-1]-srt(A)[:,-2]
    print('best period n=%d ln odds %.2f, ahead of the next by %.2f'%(N[k],b[k],lead)); print('moved times (%d): any period this good %.3f; this good and this far ahead %.3f; n=21 alone this good %.3f'%(len(A),(A.max(1)>=b[k]).mean(),((A.max(1)>=b[k])&(LA>=lead)).mean(),(A[:,k]>=b[k]).mean()))
    i=list(N).index(21); print('50.07 d planted: ln odds 16/50/84%%: %s; as low as ours or lower %.2f; best of all %.2f'%(np.percentile(B[:,i],[16,50,84]).round(1),(B[:,i]<=b[i]).mean(),(B.argmax(1)==i).mean()))
    print('SuperWASP control stars',len(C)); pd.DataFrame(dict(n=N,ours=b,moved_median=np.median(A,0),moved_as_low=(A<=b).mean(0),moved_as_high=(A>=b).mean(0),wasp_controls_as_low=(K<=-2).mean(0),wasp_controls_n21_high=(K>=2.79).mean(0))).round(3).to_csv('chance.csv',index=False); print(open('chance.csv').read())
