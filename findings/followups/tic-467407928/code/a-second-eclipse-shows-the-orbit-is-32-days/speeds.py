"""TIC 467407928: can the bright star move on a 32.39-day orbit? Gaia's 17 visit speeds, eclipse clock held, any eccentricity."""
import csv,numpy as np
T0=1575.6707; v=np.array([[float(x) for x in r.values()] for r in csv.DictReader(open('velocities.csv'))]); t,y,e=v[:,0]-1802.5,v[:,1],v[:,2]
def kep(M,ec):
    E=M+ec*np.sin(M)
    for _ in range(60): E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2))
def shape(t,P,ec,w):   # star's speed / K; partner in front at T0: true anomaly + w = 90 deg
    f0=np.pi/2-w; E0=2*np.arctan2(np.sqrt(1-ec)*np.sin(f0/2),np.sqrt(1+ec)*np.cos(f0/2)); M0=E0-ec*np.sin(E0); M=(2*np.pi*(t-T0)/P+M0+np.pi)%(2*np.pi)-np.pi; f=kep(M,ec); return np.cos(f+w)+ec*np.cos(w)
def fit(S,y,s): 
    w=1/(e*e+s*s); A=np.c_[np.ones(len(y)),S]*np.sqrt(w)[:,None]; c=np.linalg.lstsq(A,y*np.sqrt(w),rcond=None)[0]; r=y*np.sqrt(w)-A@c; return c[1],np.linalg.inv(A.T@A)[1,1]**.5,r@r
if __name__=="__main__":
    s=0; m=np.average(y,weights=1/e**2); print('constant speed %.1f km/s, chi2 %.1f for %d visits'%(m,(((y-m)/e)**2).sum(),len(y)))
    while (((y-np.average(y,weights=1/(e*e+s*s)))**2/(e*e+s*s)).sum()>len(y)-1): s+=.1
    print('extra error for chi2 = visits - 1: %.1f km/s'%s)
    for P in (32.39117,64.78234): k,ek,c=fit(shape(t,P,0,0),y,s); print('P %.2f round orbit: K %.1f +- %.1f km/s, chi2 %.1f'%(P,k,ek,c))
    def fm(K,P,ec,M1,inc=1): # smallest partner mass
        f=1.0361e-7*(1-ec*ec)**1.5*K**3*P; m=np.geomspace(.01,50,4000); return np.interp(f,m**3/(m+M1)**2,m)
    print('largest K allowed (3 sigma) on the 32.39-day orbit and the partner mass for a star of 2.0 / 2.5 Suns')
    for ec in (0,.2,.4,.6):
        b=[(lambda q:(q[0]+3*q[1],q[0],q[1]))(fit(shape(t,32.39117,ec,w),y,s)) for w in np.arange(0,2*np.pi,np.pi/12)]; K=max(q[0] for q in b); print('  e %.1f: K below %.0f km/s -> partner below %.2f / %.2f Suns'%(ec,K,fm(K,32.39117,ec,2.0),fm(K,32.39117,ec,2.5)))
    # planted: a partner of 1.0 or 2.0 Suns on 32.39 days
    rng=np.random.default_rng(1)
    for m2 in (.5,1.,2.):
        K=212.9*m2/(2.2+m2)**(2/3)/32.39117**(1/3); g=[]
        for _ in range(2000): yy=rng.permutation((y-m)/e)*e+K*shape(t,32.39117,0,0); q=fit(shape(t,32.39117,0,0),yy,s); g.append(q[0]>3*q[1])
        print('planted partner of %.1f Suns: K %.0f km/s, found (3 sigma) in %.0f%%'%(m2,K,100*np.mean(g)))

