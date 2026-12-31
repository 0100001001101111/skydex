"""Gaia: visit means of the star and its neighbours. Each neighbour is set to 0 with its own 2016-2020 median; the star's visit is compared with the same visit of the neighbours."""
import pandas as pd,numpy as np,glob,sys
S='1829649475346614400'
def rd(f):
    d=pd.read_csv(f); d=d[np.isfinite(d.g_mag)&(d.g_flux_over_error>15)].copy(); d['yr']=2016+(d.g_obs_time+2455197.5-2457388.5)/365.25; return d
s=rd(f'ep/{S}.bin').sort_values('g_obs_time'); s['v']=(s.g_obs_time.diff()>1).cumsum(); ed=s.groupby('v').g_obs_time.agg(['min','max'])
def vis(d,c='g_mag'):
    o=[]
    for a,b in ed.values:
        x=d[(d.g_obs_time>a-.3)&(d.g_obs_time<b+.3)][c].dropna(); o.append(x.median() if len(x) else np.nan)
    o=np.array(o); yr=s.groupby('v').yr.mean().values; return o-np.nanmedian(o[yr>2015.6])
yr=s.groupby('v').yr.mean().values; n=s.groupby('v').size().values
N={f[3:-4]:vis(rd(f)) for f in glob.glob('ep/*.bin') if S not in f}
A=np.array([v for v in N.values() if np.isfinite(v).sum()>25]); me=vis(s); med=np.nanmedian(A,0); sd=1.4826*np.nanmedian(abs(A-med),0)
if __name__=='__main__':
    print(len(A),'neighbours; columns: year, passes, star, neighbours median, spread, neighbours used, neighbours as bright')
    for i in range(len(yr)):
        c=A[:,i]; print('%.3f %2d %+.3f %+.3f %.3f %3d %3d'%(yr[i],n[i],me[i],med[i],sd[i],np.isfinite(c).sum(),(c-med[i]<=me[i]-med[i]).sum()))
    # visits 2014.9-2015.3 together
    k=(yr>2014.9)&(yr<2015.35); x=np.nanmean(A[:,k]-med[k],1); y=np.mean(me[k]-med[k]); print('mean of %d visits 2014.91-2015.29: star %+.3f; neighbours spread %.3f, brightest %s; as bright %d of %d'%(k.sum(),y,1.4826*np.nanmedian(abs(x)),np.sort(x)[:4].round(3),(x<=y).sum(),np.isfinite(x).sum()))
    pd.DataFrame(dict(x=yr,y=-(me-med)*100)).round(3).to_csv('p_gaia.csv',index=False)
