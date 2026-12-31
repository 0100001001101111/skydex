"""Which star is eclipsed? Model A: the star that dominates the light also moves on the 9-day clock; the other star only shares the outer orbit. Model B: the dominant star only moves on the outer orbit; the other one carries the 9-day motion."""
from two import *
from scipy.optimize import minimize
def run(a):
    m,x0,use=a
    def G(p):
        Ko,f,KB,K=p
        if not(0<=f<=.5 and abs(Ko)<60 and 0<=KB<60 and abs(K)<200): return 1e6
        vA=Ko*OU-(K*SI if m=='A' else 0); vB=-KB*OU-(K*SI if m=='B' else 0); return fit(vA,vB,f,use)/SC
    o=minimize(G,x0,method='Nelder-Mead',options=dict(maxiter=260,xatol=.2,fatol=.1,initial_simplex=np.array([x0]+[np.array(x0)+d for d in np.diag([6,.08,8,15 if m=='B' else 5])]))); return m,o.fun,o.x
def starts(): return [('A',(8,.05,10,13),None),('A',(14,.2,15,14),None),('A',(20,.35,20,18),None),('B',(16,.2,16,80),None),('B',(12,.2,16,40),None),('B',(20,.35,20,60),None),('B',(16,.4,16,120),None),('B',(25,.45,25,60),None),('B',(8,.3,8,30),None)]
if __name__=='__main__':
    b0=base/SC
    with PE(9) as ex:
        for m,c,x in ex.map(run,starts()): print('model %s gain %.1f: outer %.1f, share of second star %.2f, its outer %.1f, 9-day %.1f'%(m,b0-c,*x),flush=True)
        # stability: odd and even spectra, high quality ones
        n=len(D); print('halves (one star, Ko 8): 9-day speed gain for K9 = 12'); 
        for nm,u in (('odd',np.arange(n)%2==1),('even',np.arange(n)%2==0),('first half',np.arange(n)<n//2),('second half',np.arange(n)>=n//2)): print('  ',nm,'%.1f'%((fit(8*OU,use=u)-fit(8*OU-12*SI,use=u))/SC))
    rs=np.random.default_rng(2); z=[]; b8=fit(8*OU)
    for i in range(300):
        per=rs.uniform(6,14); ph=rs.uniform(0,2*np.pi); z.append(max((b8-fit(8*OU-K*np.sin(2*np.pi*t/per+ph)))/SC for K in (8,14)))
    print('300 random periods and phases: 95%% %.1f, max %.1f; true clock %.1f'%(np.percentile(z,95),max(z),max((b8-fit(8*OU-K*SI))/SC for K in (8,14))))
    print('true period, other phases (steps of 0.1):',[round((b8-fit(8*OU-14*np.sin(2*np.pi*((t-T0)/P-q))))/SC) for q in np.arange(0,1,.1)])
    print('period scan near the eclipse period, phase free:',[(round(float(q),3),round(max((b8-fit(8*OU-14*np.sin(2*np.pi*((t-1500)/q-u))))/SC for u in np.arange(0,1,.125)))) for q in (4.4947,8.5,8.9,8.95,8.98,8.9893,9.0,9.03,9.1,9.5,17.9787)])
