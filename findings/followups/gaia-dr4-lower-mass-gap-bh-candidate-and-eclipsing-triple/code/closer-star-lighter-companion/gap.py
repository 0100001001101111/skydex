"""Why 2.0 and not 2.9 suns? Period and mass of 5388401961667825408 for many data choices."""
import sys
from jf import *
def st(q):return [q,np.r_[q[0]+.25,q[1:]],np.r_[q[0]-.2,q[1:]],np.r_[q[0]+.5,q[1:]]]
R=list(csv.DictReader(open('rv_5388401961667825408.csv')))
def var(name):
    d=load('gap');M1=1.444
    rv=[(2010+float(r['obs_time_rv'])/365.25-2017.5,float(r['radial_velocity']),float(r['radial_velocity_error']),r['rv_validity_flag'],float(r['radial_velocity_mc_error'] or 'nan')) for r in R if r['radial_velocity'] not in('','nan')]
    a=np.array([(x[0],x[1],x[2]) for x in rv]);fl=np.array([x[3] for x in rv]);mc=np.array([x[4] for x in rv]);g=abs(a[:,1]-np.median(a[:,1]))<60
    if name=='valid only':g&=(fl=='True')
    if name=='mc errors':a[:,2]=np.where(np.isfinite(mc),mc,a[:,2])
    d['tv'],d['v'],d['sv']=a[g].T
    if name=='clip':
        c,q=fit(d,M1,grid('gap',np.random.default_rng(1)),nf=60);q=noise(d,q,M1);r1,r2,*_=solve(q,d,M1)
        for z in('t','y','s','psi','f'):d[z]=d[z][abs(r1)<3]
        for z in('tv','v','sv'):d[z]=d[z][abs(r2)<3]
    if name=='speeds off':d['sv']=d['sv']*1e3
    if name=='positions off':d['s']=d['s']*1e3
    if name=='free light':pass
    if name=='zp0':d['zp']=0.
    if name=='zp.03':d['zp']=.03
    c,q=fit(d,M1,grid('gap',np.random.default_rng(1)),nf=60)
    if name not in('no extra noise','speeds off','positions off'):q=noise(d,q,M1)
    c,q=fit(d,M1,st(q));o=f"{name:16s} passes {len(d['t'])} speeds {len(d['tv'])} noise {d['ja']:.3f} {d['jv']:.2f} chi2 {c:.1f} P {np.exp(q[0])*365.25:.0f} d e {q[1]:.3f} tilt {np.degrees(np.arccos(abs(q[5]))):.1f} K {solve(q,d,M1)[4]:.2f} plx {solve(q,d,M1)[2][4]:.3f} M2 {q[6]:.2f} |"
    q0=q
    for M in(1.38,1.6,1.8,2.2,2.5,2.9,3.4):
        x=fit(d,M1,st(q0),M2=M);o+=' %.2f:%+.1f(%.0fd)'%(M,x[0]-c,np.exp(x[1][0])*365.25)
    return o
if __name__=='__main__':
    from multiprocessing import Pool
    from collections import Counter
    print(Counter(r['rv_validity_flag'] for r in R),'errors',np.nanpercentile([float(r['radial_velocity_error'] or 'nan') for r in R],[5,50,95]))
    with Pool(9) as p:
        for o in p.imap(var,['base','no extra noise','mc errors','clip','speeds off','positions off','zp0','zp.03']):print(o,flush=True)
