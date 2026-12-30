"""The older and the newer sectors searched alone, and the moments halfway"""
import search as S,numpy as np
print('moments halfway:', '%.0f+-%.0f ppm, %d moments'%(lambda q:((q.depth/q.e**2).sum()/(1/q.e**2).sum(),(1/q.e**2).sum()**-.5,len(q)))(S.k[(np.abs(((S.k.t-S.T0-S.P0/2)+S.P0/2)%S.P0-S.P0/2)<S.G/2)]))
for nm,g in(('sectors before 100',S.SC<100),('sectors from 100',S.SC>100)):
    W0=S.W.copy(); S.W[:]=0; S.W[S.i[g]]=W0[S.i[g]]; b=S.spec(S.snr,least=3 if 'before' in nm else 3); print(nm,' | '.join('%.4f d %.1f sigma (%d dips)'%(r[1],r[0],r[3]) for r in S.top(b))); S.W[:]=W0
