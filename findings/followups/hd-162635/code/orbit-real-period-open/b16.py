"""HD 162635: blind orbit from the Gaia positions, the same search on quiet neighbour stars, the older position, companion mass, and planted orbits"""
import glob
from wide import *
import orbit as Ob
from orbit import base,lsq
def curve(d):
    w=1/d['s'];c1=lsq(base(d),d['y'],w)[1];c2=lsq(base(d,2),d['y'],w)[1];b=Ob.fit(d,npeak=4);k=max(1,b['chi2']/(len(w)-12));return (c1-b['chi2'])/k,(c2-b['chi2'])/k,b
def nb(f):
    r=reduce_epochs(list(csv.DictReader(open(f))))
    if r is None:return None
    a=curve(r);return a[0],a[1],a[2]['a0'],a[2]['P']
def get(hg=True,zp=None):
    d=loadw('h16',hg);d['sv']=d['sv']*1e3
    if zp is not None:d['zp']=zp
    return d
def run(a):
    lab,M1,hg,zp,P=a;d=get(hg,zp);rng=np.random.default_rng(2);d['ja']=.025;b=None
    for _ in range(12):
        q=[np.log(P or rng.uniform(4,14)),rng.uniform(.1,.7),rng.uniform(-4,4),rng.uniform(0,6.28),rng.uniform(0,6.28),rng.uniform(-.6,.6),1.5];r=fitw(d,M1,[q],P=P,nf=60)
        if b is None or r[0]<b[0]:b=r
    c,q=fitw(d,M1,[b[1]],P=P);s=solvew(q,d,M1);return '%-26s chi2 %.1f (%d) P %.2f yr e %.3f tilt %.1f a %.3f mas parallax %.3f+%.3f companion %.2f'%(lab,c,len(d['y']),np.exp(q[0]),q[1],np.degrees(np.arccos(q[5])),(np.exp(q[0])**2*(M1+q[6]))**(1/3)*q[6]/(M1+q[6])*(s[2][4]+d['zp']),s[2][4],d['zp'],q[6]),c,q
def plant(a):
    f,m,q,M1=a;d=get();r=reduce_epochs(list(csv.DictReader(open(f))))
    if r is None:return None
    qt=np.array(q,float);qt[6]=m;s=solvew(q,d,M1);plx=s[2][4];n=dict(d,**r);B=base(r);W=1/r['s'];p,_=lsq(B,r['y'],W);o=model(qt,n,M1)[0];n['y']=r['y']-B@p+r['f']*plx+o*(plx+d['zp']);rng=np.random.default_rng(int(f[-9:-4]))
    z=sky(qt,d['tn'],M1,1.)*(plx+d['zp']);h,g=z[:,:25],z[:,25:];n['obs']=[(g.mean(1)-h.mean(1))/d['dT']+np.linalg.inv(d['L'][0])@rng.normal(size=2)]
    for j in np.r_[0,np.geomspace(.003,3,120)]:
        n['ja']=j
        if np.sum(solvew(qt,n,M1)[0]**2)<=len(r['y'])-6:break
    c,q1=min((fitw(n,M1,[np.r_[qt[0]+u,qt[1:]]]) for u in(-.2,0,.25)),key=lambda x:x[0]);return m,q1[6],np.exp(q1[0]),solvew(q1,n,M1)[2][4]
if __name__=='__main__':
    from multiprocessing import Pool
    d=get();a=curve(d);b=a[2];print('real: orbit better than a straight line by %.0f, better than a curved line by %.0f; period %.2f yr, e %.2f, size %.3f mas, tilt %.0f, parallax %.3f'%(a[0],a[1],b['P'],b['e'],b['a0'],b['inc'],b['plx']))
    with Pool(8) as p:
        X=np.array([x for x in p.map(nb,sorted(glob.glob('nb/h16_*.csv'))) if x]);print('neighbour stars %d: gain over a straight line median %.0f, max %.0f; over a curved line median %.0f, max %.0f; as good as real: %d'%(len(X),np.median(X[:,0]),X[:,0].max(),np.median(X[:,1]),X[:,1].max(),np.sum(X[:,0]>=a[0])))
        J=[('Gaia + Tycho-2, star 5.3',5.3,True,None,None),('Gaia only',5.3,False,None,None),('star 4.8',4.8,True,None,None),('star 5.8',5.8,True,None,None),('raw parallax',5.3,True,0.,None)]+[('period %.1f'%P,5.3,True,None,P) for P in(4.5,5.,5.5,6.,6.6,7.5,9.,11.,13.,16.)]
        R=p.map(run,J,chunksize=1)
        for r in R:print(r[0])
        q=R[0][2];Y=[y for y in p.map(plant,[(f,m,q,5.3) for f in sorted(glob.glob('nb/h16_*.csv')) for m in(.6,1.2)],chunksize=1) if y]
        for m in(.6,1.2):v=np.array([y[1:] for y in Y if y[0]==m]);print('planted %.1f in %d stars: found median %.2f, 16-84%% %.2f-%.2f; period %.1f-%.1f; parallax error median %.3f'%(m,len(v),np.median(v[:,0]),*np.percentile(v[:,0],[16,84]),*np.percentile(v[:,1],[16,84]),np.median(abs(v[:,2]-solvew(q,get(),5.3)[2][4]))))
