"""Simpler models on the same times: straight clock, light time only, flat three-body orbits (forward and backward)"""
from nb import *
from fit import res,lo,hi
def kep(p):
    A,P3,h,k,M0=p; e=min(np.hypot(h,k),.95); w=np.arctan2(k,h); M=2*np.pi*ep*P/P3+M0; E=M+0
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return A*(np.sin(w)*(np.cos(E)-e)+np.cos(w)*np.sqrt(1-e*e)*np.sin(E))
if __name__=='__main__':
    print('straight clock chi2 %.1f'%(lin(0,oc,er)**2).sum()); rng=np.random.default_rng(2)
    r=min((least_squares(lambda p:lin(kep(p),oc,er),[5,270,*rng.uniform(-.4,.4,2),rng.uniform(0,6.3)],bounds=([0,240,-.7,-.7,-20],[60,300,.7,.7,20])) for _ in range(40)),key=lambda r:r.cost); print('light time only chi2 %.1f'%(2*r.cost),r.x.round(3),'mass function',(r.x[0]*60*2.998e8/1.496e11)**3/(r.x[1]/365.25)**2)
    for nm,Om in(('forward',.001),('backward',180.)):
        f=lambda q:res([*q,90.,Om],False); b=[least_squares(f,[m,270,*rng.uniform(-.4,.4,2),l],bounds=(lo[:5],hi[:5]),x_scale=[.03,2,.1,.1,.3],diff_step=1e-5,max_nfev=30) for l in(-2.5,-1.5,0,1.5,2.5) for m in(.1,.25)]; r=min(b,key=lambda r:r.cost); print('flat',nm,'chi2 %.1f'%(2*r.cost),r.x.round(3))
