"""Gaia DR4 single velocities: pulsation (Fourier) + published orbit shape; is the size of the swing the same?"""
import csv,numpy as np
from stars import S
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(60):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2))
def orb(t,s,dT=0):   # t in BJD-2400000
    nu=kep(2*np.pi*(t-s['T0']-dT)/s['P'],s['e']);w=np.radians(s['w']);return np.cos(nu+w)+s['e']*np.cos(w)
def data(s):
    r=[x for x in csv.DictReader(open(f"d/EPOCH_PARAMETERS_RVS_SINGLE_{s['id']}.csv")) if x['rv_validity_flag']=='true' and x['radial_velocity'] and x['outlier_status']=='0']
    return np.array([(float(x['obs_time_rv'])+55197.5+float(x['obs_time_bary_corr'])/1e9/86400*0,float(x['radial_velocity']),float(x['radial_velocity_error'])) for x in r])
def fit(t,v,e,s,nh,orbit=True,sw=1.,Pp=None):
    p=2*np.pi*(t-57500)/(Pp or s['Pp']);A=[np.ones(len(t))]+[f(k*p) for k in range(1,nh+1) for f in(np.sin,np.cos)]
    if orbit:A.append(orb(t,s))
    A=np.array(A).T;n=.3;
    for _ in range(30):
        w=1/np.hypot(e,n);q=np.linalg.lstsq(A*w[:,None],v*w,rcond=None)[0];r=v-A@q;c=((r*w)**2).sum()/max(len(t)-A.shape[1],1);n=max(.02,n*c**.5)
    C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));return q,C,r,n,len(t)-A.shape[1]
if __name__=='__main__':
    for k,s in S.items():
        D=data(s);t,v,e=D.T;print(k,len(D),'velocities',t.min(),t.max(),'spread %.1f'%v.std())
        for nh in(2,3,4,5):
            if len(D)-2*nh-2<4: continue
            # pulsation period re-tuned within 0.02 percent
            best=min(((fit(t,v,e,s,nh,Pp=s['Pp']*(1+x))[3],x) for x in np.linspace(-6e-4,6e-4,121)));P=s['Pp']*(1+best[1])
            q,C,r,n,df=fit(t,v,e,s,nh,Pp=P);q0,_,r0,n0,_=fit(t,v,e,s,nh,False,Pp=P)
            sh=[]
            for dT in np.arange(0,1,.05)*s["P"]:
                s2=dict(s,T0=s['T0']+dT);u=fit(t,v,e,s2,nh,Pp=P);sh.append(u[3] if u[0][-1]>0 else 99)
            sh=np.array(sh);print('  harmonics %d: K = %.2f +- %.2f km/s (published %.2f), left over %.2f km/s, %d free; without orbit %.2f; other orbit phases best %.2f; phases as good %d of 19; P %.5f'%(nh,q[-1],C[-1,-1]**.5,s['K'],n,df,n0,sh[2:-1].min(),(sh[1:]<=sh[0]).sum(),P))
