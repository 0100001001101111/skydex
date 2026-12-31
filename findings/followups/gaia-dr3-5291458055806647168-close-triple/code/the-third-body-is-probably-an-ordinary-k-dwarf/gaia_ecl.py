"""Eclipse dates 2014-2020 from the three-body model of the entry (compiled as published), against single Gaia passes. Parameter errors are drawn 300 times."""
import ctypes as ct,json,numpy as np,pandas as pd
L=ct.CDLL('./tb.so'); D=ct.c_double; J=json.load(open('ent/three_body_fit.json')); K=['inner_period_d','inner_e_cos_w','inner_e_sin_w','inner_mean_longitude_rad','third_mass_over_pair_mass','outer_period_d','outer_e_cos_w','outer_e_sin_w','outer_mean_longitude_rad']; V=np.array([J['parameters'][k]['value'] for k in K]); E=np.array([J['parameters'][k]['error'] for k in K])
def times(v,t1=-600.,t2=4500.,m12=1.4,dt=.02):
    a,b=(D*2000)(),(D*2000)(); n,m=ct.c_int(),ct.c_int(); L.run(D(2450.),D(t1),D(t2),D(m12),D(v[4]),D(v[5]*0+v[0]),D(v[1]),D(v[2]),D(v[3]),D(v[5]),D(v[6]),D(v[7]),D(v[8]),D(dt),a,b,ct.byref(n),ct.byref(m)); return np.sort(a[:n.value]),np.sort(b[:m.value])
if __name__=='__main__':
    T=times(V); o=pd.read_csv('ent/eclipse_times.csv'); 
    r=[min(abs(T[0]-t).min(),abs(T[1]-t).min()) for t in o.time_btjd]; ra=[[t-x[np.argmin(abs(x-t))] for x in T] for t in o.time_btjd]; print('check: own run against the 143 times, rms %.4f d; which list is A:'%np.std(np.where(np.abs(ra)[:,0]<np.abs(ra)[:,1],np.array(ra)[:,0],np.array(ra)[:,1])),pd.Series(['01'[int(abs(x[1])<abs(x[0]))] for x in ra]).groupby(o.eclipse).value_counts().to_dict())
    d=pd.read_csv('gp/ph.csv'); d['m']=pd.to_numeric(d.g_mag,errors='coerce'); d=d[d.m.notna()]; d['off']=d.m-d.m.median(); d['e']=1.086/pd.to_numeric(d.g_flux_over_error); t=d.g_obs_time.values+2455197.5-2457000
    # start before Gaia: the first list index per list
    for i,x in enumerate(T): d['d%d'%i]=[u-x[np.argmin(abs(x-u))] for u in t]
    d['t']=t; k=(abs(d.d0)<.25)|(abs(d.d1)<.25); print(d[k][['t','off','e','d0','d1']].round(4).to_string())
    print('span of model',T[0][0],T[0][-1],'Gaia',t.min(),t.max()); d.to_csv('gaia_off.csv',index=False)
