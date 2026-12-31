"""26996: MACHO red and blue apart, and neighbours at the same clock; light share of the variable neighbour"""
import numpy as np,lc,geo as g,scale as sc
yr=lambda t:1995.8+t/365.25
for a,b in ((1992.6,1997.6),(1997.6,2001)):
    for q,nm in ((974,'26996'),(1438,'neighbour 1438'),(2241,'neighbour 2241'),(1092,'neighbour 1092')):
        for bd in 'rb':
            try: t,y,e=lc.macho(q,bd)
            except Exception: print(nm,bd,'no data'); continue
            k=(yr(t)>=a)&(yr(t)<b); t,y=t[k],y[k]
            if len(t)<20: print(nm,bd,'too few'); continue
            er=np.full(len(t),1.4826*np.median(np.abs(y-np.median(y)))); s=np.zeros(len(t),int); A=sc.amp(t,y,er,s,0); W=[sc.amp(t,y,er,s,d*3.848)[0] for d in np.random.default_rng(1).uniform(.13,.35,40)]; print('%.1f-%.1f'%(a,b),nm,bd,len(t),'size %.0f+-%.0f%% wrong clock %.0f+-%.0f%% scatter %.3f'%(100*A[0],100*A[1],100*np.mean(W),100*np.std(W),er[0]))
f=10**(-.4*(20.296-17.989)); print('neighbour share of joint light %.3f, dip if it went dark %.3f mag'%(f/(1+f),-2.5*np.log10(1/(1+f))))
for n,r,P in (('01166',1.70,3.2485),('26996',.88,3.848)):
    for q in (.25,.5): print(n,'outer orbit at most about %.0f d (third star %.0f%% of all mass)'%((.75*360/(2*r)*365.25*P*q)**.5,100*q))
