"""Twin test (light shares 0.522/0.478) when spectra are left out, and the companion mass if it is dark."""
from share import *
from scipy.optimize import brentq
def sc(u): 
    k1,k2=sw(.478); return fit([VL*S0],[1.],use=u)-fit([k1*S0,-k2*S0],[.522,.478],use=u)
if __name__=='__main__':
    al=np.ones(len(D),bool); r=[]
    for j in range(len(D)): u=al.copy(); u[j]=False; r.append(sc(u))
    print('twin minus dark score, all %.1f; one spectrum left out: %.1f to %.1f'%(sc(al),min(r),max(r))); i=np.arange(len(D))
    for nm,u in (('even',i%2==0),('odd',i%2==1),('first half',i<17),('second half',i>=17)):
        G=[]
        for s in range(24):
            rr=np.random.default_rng(s); q=rr.permutation(len(D)); k1,k2=sw(.478); Y=[1+(.522*interp(d[1]-k1*S0[j])+.478*interp(d[1]+k2*S0[j]))@T0+np.interp(d[1],D[q[j]][1],RES[q[j]])*SG[j]/SG[q[j]] for j,d in enumerate(D)]
            G.append(fit([VL*S0],[1.],Y=Y,use=u)-fit([k1*S0,-k2*S0],[.522,.478],Y=Y,use=u))
        print(nm,'real %.1f, planted twins %.1f +- %.1f'%(sc(u),np.mean(G),np.std(G)))
    a=n.semi_major_axis/n.parallax; q=P/365.25
    for M1 in (.3,.4):
        for h in (0,.5): m=brentq(lambda x:x/(M1+x)**(2/3)-a/(1-h)/q**(2/3),1e-4,1); print('star %.1f suns, extra still light %.0f%%: dark companion %.1f Jupiters'%(M1,100*h,m*1047.6))
