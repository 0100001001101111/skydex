"""Gaia brightness of the five giants folded on the speed orbit. Phase 0: giant in front (companion hidden). Phase 0.5: companion in front."""
import csv,sys,numpy as np
from orbit import kepler
N={r['source_id']:{k:float(r[k] or 'nan') for k in('period','period_error','t_periastron','eccentricity','arg_periastron','semi_amplitude_primary')} for r in csv.DictReader(open('nss.csv'))}
SH={'164926263130116736':'1649','5920216043594219904':'5920','5199054342693839872':'5199','5833310404020514432':'5833','6721476350561446784':'6721'}
def tconj(o,ang=270):
    nu=np.radians(ang-o['arg_periastron']);e=o['eccentricity'];E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2))
    return 936.875+o['t_periastron']+(E-e*np.sin(E))/2/np.pi*o['period']
def load(i):
    R=list(csv.DictReader(open(f'ep/{i}.csv')));f=lambda k:np.array([float(r[k]) if r[k] not in('','None','nan') else np.nan for r in R]);t=f('mjd')-56999.5
    m=lambda k:-2.5*np.log10(np.where(f(k)>0,f(k),np.nan));e=lambda k:1.086*f(k+'_error')/f(k)
    k=np.isfinite(t);return t[k],{b:((m(b+'_flux')-np.nanmedian(m(b+'_flux')))[k],e(b+'_flux')[k]) for b in('g','bp','rp')}
def har(ph,y,n=3):
    k=np.isfinite(y);A=np.c_[[np.ones(k.sum())]+[g(2*np.pi*j*ph[k]) for j in range(1,n+1) for g in(np.cos,np.sin)]].T;p=np.linalg.lstsq(A,y[k],rcond=None)[0];return p,np.std(y[k]-A@p)
if __name__=='__main__':
    for i in SH:
        o=N[i];t,B=load(i);T0=tconj(o);ph=((t-T0)/o['period'])%1;print('\n',i,'P %.3f'%o['period'],'passes',len(t),'span',t.min().round(),t.max().round(),'phase error at ends %.3f'%(1.0*o['period_error']*1000/o['period']**2))
        for b in B:
            p,s=har(ph,B[b][0]);print('  %s range %.3f cos1 %+.3f sin1 %+.3f cos2 %+.3f sin2 %+.3f cos3 %+.3f sin3 %+.3f rms %.3f'%(b,np.nanpercentile(B[b][0],98)-np.nanpercentile(B[b][0],2),*p[1:],s))
        print('  phase bin: G, BP-RP')
        for k in range(20):
            q=(ph>=k/20)&(ph<(k+1)/20)
            if q.any():print('   %.3f n%-3d G %+.3f (%.3f)  BP-RP %+.3f'%((k+.5)/20,q.sum(),np.nanmedian(B['g'][0][q]),np.nanstd(B['g'][0][q]),np.nanmedian((B['bp'][0]-B['rp'][0])[q])))
