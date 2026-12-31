"""Controls for the joint orbit: outliers, halves, planted speeds, speeds of the same star at wrong orbit times, bootstrap; masses, closest approach, dates."""
from joint74 import *
import joint74 as J
from multiprocessing import Pool
Q0,_,f0,b0=fit(True,sg=-1); na=len(tb); V0=v.copy()
def boot(s):
    r=np.random.default_rng(s); ka=np.sqrt(r.multinomial(na,np.ones(na)/na)); kv=np.sqrt(r.multinomial(len(t),np.ones(len(t))/len(t)))
    try: q,_,_,b=fit(True,ka=ka,kv=kv,q0=Q0)
    except Exception: return None
    M1=r.normal(1.2,.06); m=mass(q[6],b[2],q[0],M1); a=((M1+m)*(q[0]/365.25)**2)**(1/3); return [q[0],q[1],q[2],np.degrees(q[5]),q[6],m,a,a*(1-q[2]),K_of(q[6],q[5],q[0],q[2],b[2]),q[1]+q[0],q[1]+2*q[0]]
def wrong(s):
    r=np.random.default_rng(s); p=r.permutation(len(t)); J.v=V0[p]; J.s0=R.radial_velocity_error.values[p]; J.wv=None; q,Cc,f,b=fit(False,q0=np.r_[Q0,0.5]); return q[7],np.sqrt(Cc[7,7])
def only(kv): q,C_,f,b=fit(False,kv=kv,q0=np.r_[Q0,1.3]); return q[7],C_[7,7]**.5
if __name__=='__main__':
    z=abs(f0[na:]); print('largest speed misfits (sigma):',np.sort(z)[-4:].round(1)); k=(z<4).astype(float); q,Cc,f,b=fit(True,kv=k,q0=Q0); print('without %d outliers: i %.1f+-%.1f e %.4f a %.3f K %.2f'%((z>=4).sum(),np.degrees(q[5]),np.degrees(Cc[5,5]**.5),q[2],q[6],K_of(q[6],q[5],q[0],q[2],b[2])),'free K %.2f+-%.2f'%only(k))
    near=abs((t-Q0[1]+Q0[0]/2)%Q0[0]-Q0[0]/2)<150; print('speeds within 150 d of closest approach:',near.sum(),'free K without them %.2f+-%.2f'%only((~near).astype(float)))
    i=np.arange(len(t)); print('free K odd %.2f+-%.2f'%only((i%2).astype(float)),'even %.2f+-%.2f'%only((i%2==0).astype(float)))
    w=1/np.hypot(s0,.35); g=(w*w*v).sum()/(w*w).sum(); print('speeds: chi2 constant %.1f, with orbit %.1f'%((((v-g)*w)**2).sum(),(f0[na:]**2).sum()))
    with Pool(9) as p: B=np.array([x for x in p.map(boot,range(180),chunksize=4) if x]); W_=np.array(p.map(wrong,range(180),chunksize=4))
    print('speeds shuffled: free K %.2f +- %.2f, share with K>=1.31: %.3f'%(W_[:,0].mean(),W_[:,0].std(),(W_[:,0]>=1.31).mean()))
    from astropy.time import Time
    for n,x in zip('P tp e tilt size M2 a closest K next1 next2'.split(),B.T): print('%8s %.3f (%.3f to %.3f)'%(n,*np.percentile(x,[50,16,84])),Time(T0+np.median(x),format='jd').iso[:10] if n in('tp','next1','next2') else '')
    P,tp,e,w=Q0[:4]; x=np.arange(-200,200.); h=1.32*rvc(tp+x,P,tp,e,w); print('speed near closest approach: from %.2f (day %d) to %.2f (day %d) km/s'%(h.max(),x[h.argmax()],h.min(),x[h.argmin()]))
    open('p_fit.csv','w').write('x,y\n'+''.join('%.0f,%.3f\n'%(d_,1.32*rvc(np.array([tp+d_]),P,tp,e,w)[0]) for d_ in np.r_[np.arange(-860,-150,30),np.arange(-150,150,6),np.arange(150,861,30)]))
    ph=(t-tp+P/2)%P-P/2; gg=(w_:=1/np.hypot(s0,.35)**2); r_=v-1.32*rvc(t,P,tp,e,w); g=(w_*r_).sum()/w_.sum(); open('p_speed.csv','w').write('x,y\n'+''.join('%.0f,%.2f\n'%(a,b_-g) for a,b_ in sorted(zip(ph,v)) if abs(b_-g)<2.5))
