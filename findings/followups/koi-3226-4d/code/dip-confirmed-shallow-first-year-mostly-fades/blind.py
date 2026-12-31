"""Blind search with the sums of gp.py: python3 blind.py kic flux. Strongest dip and strongest brightening, then again without the signals found."""
import sys,numpy as np
KIC,FL=sys.argv[1:3]; Z=np.load('d/%s_%s.npz'%(KIC,FL)); q,tc,N,D,n=[Z[k] for k in('q','tc','N','D','n')]; NS={'005544450':2,'006198256':1}[KIC]
def scan(Ps,mask=()):
    ok=(n>=5)&(D[1]>0); 
    for p,t0 in mask: ok&=np.abs((tc-t0+p/2)%p-p/2)>.25
    ok&=np.arange(len(tc))%2==0; t,a,b=tc[ok],N[1][ok],D[1][ok]; o=[]
    for P in Ps:
        nb=int(P*24); i=((t/P)%1*nb).astype(int); A=np.bincount(i,a,nb); B=np.bincount(i,b,nb); z=np.where(B>.3*np.median(B),A/np.sqrt(np.maximum(B,1e-12)),0); o.append((z.max(),z.min(),z.argmax()/nb*P))
    return np.array(o)
PS=np.exp(np.arange(np.log(2),np.log(10),.0625/1400)); known=[]
for r in range(NS+1):
    O=scan(PS,known); i=O[:,0].argmax(); print('blind search 2 to 10 d (%d periods), %d signals masked: strongest dip %.1f sigma at %.4f d; strongest brightening %.1f'%(len(PS),len(known),O[i,0],PS[i],O[:,1].min()),flush=True)
    if r==0: np.savetxt('d/scan_%s_%s.csv'%(KIC,FL),np.c_[PS,O[:,0]],delimiter=',',header='x,y',comments='',fmt='%.5f')
    if r<NS: known.append((PS[i],O[i,2]))
