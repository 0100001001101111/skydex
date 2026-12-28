"""Could the companion be one normal star, or two equal ones? The light of a normal star of each mass fixes how much less the light of the pair moves; then the orbit is fitted again."""
from prof import *
MM=[.7,.8,.88,1.,1.13,1.33,1.61,1.86,2.05,2.3,2.75,3.4,3.9,4.7,5.4,6.5,8.,10.,12.];MG=[6.6,5.9,5.3,4.6,4.05,3.3,2.45,1.85,1.45,1.05,.45,-.25,-.65,-1.1,-1.5,-2.1,-2.8,-3.5,-4.]
AB={'h29':[.10],'h18':[-3.6,-3.76,-3.95]}   # absolute G of the system; HIP 18880 with dust of 1.1, 1.25, 1.45 mag in G
def go(a):
    k,M1,T,n,m=a;l=n*10**(-.4*(np.interp(m/n,MM,MG)-T))
    if l>.6:return a+(l,np.nan,np.nan,np.nan)
    b=1-l*(M1+m)/m
    if b<.2:return a+(l,b,np.nan,np.nan)
    r=ml((k,1,M1,m,b));return a+(l,b,r[5]-get(k)[2],r[6])
if __name__=='__main__':
    from multiprocessing import Pool
    G={'h29':((1.45,1.63,1.8),(1.1,1.2,1.3,1.4,1.5,1.6,1.8,2.,2.3,2.6,3.,3.4)),'h18':((4.5,5.43,6.),(4.5,5.,5.5,6.,6.5,7.,8.,9.,10.,11.))}
    J=[(k,M1,T,n,m) for k in S for M1 in G[k][0] for T in (AB[k] if M1 in(5.43,1.63) else AB[k][len(AB[k])//2:][:1]) for n in(1,2) for m in G[k][1] if m/n<=M1+.01]
    with Pool(5) as p:X=p.map(go,J,chunksize=1)
    for h in dict.fromkeys(x[:4] for x in X):
        print('%s star %.2f total G %.2f, %s:'%(h[0],h[1],h[2],'one star' if h[3]==1 else 'two equal stars'),' | '.join('%.1f: light %.3f motion %.2f chi2 %+.1f P %.0f'%(x[4:]) for x in X if x[:4]==h))
