"""A simple light-travel orbit, fitted from scratch: Gaia positions (67 visits) + Gaia speeds (29) , with and without the eclipse times. No limits on masses are put in; they come out."""
import numpy as np,pandas as pd,emcee,sys
from multiprocessing import Pool
T0,H=2474.73,2.76407272/2
g=pd.read_csv('src/gaia_transits.csv'); u,v=np.sin(np.radians(g.psi_deg.values)),np.cos(np.radians(g.psi_deg.values)); tg=g.btjd.values; yr=(tg-936.875)/365.25; DA=np.c_[u,v,u*yr,v*yr,g.pf.values]; ya=g.y.values; ea=g.err.values
rv=pd.read_csv('src/velocities.csv').drop_duplicates('obs_time_rv'); tv,yv,ev=rv.btjd.values,rv.radial_velocity.values,rv.radial_velocity_error.values
o=pd.read_csv('own_times.csv'); R=[]                                  # mean shift for each sector and kind of eclipse, 0.5 min floor
for (s,k),q in o.groupby(['sector','secondary']): R.append((q.n.mean(),k,q['shift'].mean(),np.hypot(max(q['shift'].std(ddof=1) if len(q)>1 else 1.,.3)/len(q)**.5,.5)))
R.append((1144,0,-19.5,4.)); ET=np.array(R); 
def kep(t,P,e,tp):
    M=2*np.pi*(t-tp)/P; E=M+e*np.sin(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),E
def lin(D,y,w):     # best linear part, marginalised
    N=(D.T*w)@D; c=np.linalg.solve(N,D.T@(w*y)); r=y-D@c; return c,(w*r*r).sum()+np.linalg.slogdet(N)[1]
def lnp(p,mode,full=False):
    P,h,k,tp,ci,Om,a,K,At,lj,lk=p; e=h*h+k*k; w=np.arctan2(h,k)
    if not(1500<P<12000 and e<.85 and abs(ci)<1 and 0<a<100 and 0<K<30 and -300<At<300 and -5<lj<0 and -4<lk<2 and abs(tp-660)<P/2 and -np.pi<Om<2*np.pi): return -np.inf
    x,y,_=kep(tg,P,e,tp); cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(Om),np.sin(Om); A=cw*cO-sw*sO*ci; B=cw*sO+sw*cO*ci; F=-sw*cO-cw*sO*ci; G=-sw*sO+cw*cO*ci; sky=a*(v*(A*x+F*y)+u*(B*x+G*y)); W=1/(ea**2+np.exp(2*lj)); _,q=lin(DA,ya-sky,W); L=-.5*(q-np.log(W).sum())
    x,y,E=kep(tv,P,e,tp); nu=np.arctan2(y,x); V=K*(np.cos(nu+w)+e*cw); W=1/(ev**2+np.exp(2*lk)); _,q=lin(np.ones((len(yv),1)),yv-V,W); L+=-.5*(q-np.log(W).sum())
    if mode:
        x,y,_=kep(T0+ET[:,0]*H,P,e,tp); d=-At*(x*sw+y*cw); c,q=lin(np.c_[np.ones(len(ET)),ET[:,0]/1000,ET[:,1]],ET[:,2]-d,1/ET[:,3]**2); L+=-.5*q
        if full: return c,ET[:,2]-d-np.c_[np.ones(len(ET)),ET[:,0]/1000,ET[:,1]]@c
    return L-np.log(P)-np.log(a)
def go(a):
    mode,node=a; rng=np.random.default_rng(7+mode); c=np.array([3688.,.549*np.sin(np.radians(20)),.549*np.cos(np.radians(20)),660,.63,np.radians(87.5),17.5,4.9,23.,np.log(.05),-1.]); s=np.array([150,.02,.02,15,.01,.02,.8,.3,3,.2,.3]); p0=c+s*rng.normal(size=(44,11))
    if node=='mirror': p0[:,1:3]*=-1; p0[:,5]+=np.pi; p0[:,7]=.3
    S=emcee.EnsembleSampler(44,11,lnp,args=(mode,)); S.run_mcmc(p0,9000); ch=S.get_chain(); tau=S.get_autocorr_time(tol=0); h=ch[3000:]; m=h.mean(0); W=h.var(0).mean(0); B=m.var(0); return mode,node,h[::15].reshape(-1,11),tau.max(),(np.array([h[:3000].mean((0,1)),h[3000:].mean((0,1))])[1]-h[:3000].mean((0,1)))/h.std((0,1)),S.get_log_prob()[3000:].max()
if __name__=='__main__':
    print('eclipse data (cycle, kind, shift, error):\n',ET.round(2))
    with Pool(3) as p: RES=p.map(go,[(0,'listed'),(1,'listed'),(1,'mirror')])
    rng=np.random.default_rng(3); q=lambda z,f='%.2f':(f+' (95%%: '+f+' to '+f+')')%tuple(np.percentile(z,[50,2.5,97.5]))
    for mode,node,c,tau,dr,best in RES:
        P,h,k,tp,ci,Om,a,K,At=c.T[:9]; e=h*h+k*k; si=np.sqrt(1-ci**2); print('\n%s, node %s: best lnL %.1f, longest memory %.0f steps of 6000 x 44, drift between halves at most %.2f sigma'%('with eclipses' if mode else 'Gaia only',node,best,tau,np.abs(dr).max())); print('  period',q(P,'%.0f'),'d, e',q(e),', tilt',q(np.degrees(np.arccos(ci)),'%.1f'),', a_photo',q(a,'%.1f'),'mas, K',q(K),'km/s')
        px=8.047; aK=K*P*86400*np.sqrt(1-e*e)/2/np.pi/1.495979e8/si; print('  orbit of star C: from the sky %s AU, from the speeds %s AU'%(q(a/px),q(aK)))
        t27=np.array([4406.79,4061.31,2400.,3230.]); 
        if mode:
            print('  light delay of the pair',q(At,'%.1f'),'min'); aA=At*60*299792.458/1.495979e8/si; l=rng.uniform(.03,.12,len(P)); aC=(a/px+l*aA)/(1-l); T=aA+aC; Mt=T**3/(P/365.25)**2; MC=Mt*aA/T; MP=Mt*aC/T; print('  mass of star C',q(MC),', mass of the pair',q(MP),'suns; share of samples with C below 1.0: %.3f'%np.mean(MC<1.)); j=(MC>.7)&(MC<1.0); print('  if C has 0.7 to 1.0 suns (%d samples): pair %s, delay %s, period %s'%(j.sum(),q(MP[j]) if j.sum()>9 else '-',q(At[j],'%.1f') if j.sum()>9 else '-',q(P[j],'%.0f') if j.sum()>9 else '-'))
            N=np.array([1398]); f=[]
            for z in c[::4]:
                L=lnp(z,1,True)[0]; x,y,_=kep(T0+N*H,z[0],z[1]**2+z[2]**2,z[3]); w=np.arctan2(z[1],z[2]); f.append((T0+N*H+(L[0]+L[1]*N/1000-z[8]*(x*np.sin(w)+y*np.cos(w)))/1440)[0])
            print('  eclipse of 1 January 2027: BTJD %.4f, 95%% %.4f to %.4f'%tuple(np.percentile(f,[50,2.5,97.5]))); b=c[np.argmax([lnp(z,1) for z in c[::3]])*3]; print('  left over (min):',lnp(b,1,True)[1].round(1)); 
        else:
            # what Gaia alone says about the bend of the timetable, for a normal 0.85-sun star C carrying 90% of the light
            f=[]
            for z in c[::6]:
                e_=z[1]**2+z[2]**2; w=np.arctan2(z[1],z[2]); s_=np.sqrt(1-z[4]**2); aph=z[6]/px; r=2.; 
                for _ in range(60): aC=aph+.1*r; r=(aC*0+ (( .85+m_)*(z[0]/365.25)**2)**(1/3)) if False else r; mp=.85*aC/(r-aC) if r>aC else 5; r=((.85+mp)*(z[0]/365.25)**2)**(1/3)*.5+r*.5
                aA=r-aC; Az=aA*s_*1.495979e8/299792.458/60; D=[]
                for n in(8,28,543,562,1147): x,y,_=kep(T0+n*H,z[0],e_,z[3]); D.append(-Az*(x*np.sin(w)+y*np.cos(w)))
                D=np.array(D); n=np.array([8,28,543,562]); pp=np.polyfit(n,D[:4],1); f.append((D[4]-np.polyval(pp,1147),Az,mp))
            f=np.array(f); f=f[np.isfinite(f).all(1)]; print('  predicted bend in January 2026 against the straight clock of the four older sectors: %s min; delay %s min; pair %s suns'%(q(f[:,0],'%.1f'),q(f[:,1],'%.1f'),q(f[:,2])))
    n=ET[:-2]; X=np.c_[np.ones(len(n)),n[:,0],n[:,1]]; w=1/n[:,3]; b=np.linalg.lstsq(X*w[:,None],n[:,2]*w,rcond=None)[0]; cv=np.linalg.inv((X*w[:,None]).T@(X*w[:,None])); z=np.array([1,1148,0]); print('\nseen bend: %+.1f +- %.1f min (own times, first four sectors as a straight line)'%(ET[-2,2]-z@b,np.hypot((z@cv@z)**.5,.7)))
