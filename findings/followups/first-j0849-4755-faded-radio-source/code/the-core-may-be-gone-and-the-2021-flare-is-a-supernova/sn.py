"""Is AT 2021abje a normal supernova beside the galaxy centre? Template fits to its ZTF alerts at the galaxy's redshift; best date and brightness are free"""
import json,numpy as np,sncosmo,warnings; warnings.filterwarnings('ignore')
from astropy.table import Table
from astropy.cosmology import FlatLambdaCDM
z=.0924; D=FlatLambdaCDM(70,.3).distmod(z).value; d=[x for x in json.load(open('al_lc.json'))['detections']]
seen=set(); R=[]
for x in d:
    k=(round(x['mjd'],2),x['fid'])
    if k in seen: continue
    seen.add(k); f=10**(-.4*(x['magpsf']-25)); R.append((x['mjd'],{1:'ztfg',2:'ztfr'}[x['fid']],f,f*x['sigmapsf']/1.086,25.,'ab'))
T=Table(rows=R,names='time band flux fluxerr zp zpsys'.split()); print(len(T),'nights and bands')
ra=np.array([x['ra'] for x in d]); de=np.array([x['dec'] for x in d]); g=(132.4602208,47.93115); dx=(ra-g[0])*np.cos(np.radians(g[1]))*3600; dy=(de-g[1])*3600
print('offset from the radio source: %.2f east, %.2f north arcsec, errors %.2f %.2f; %.2f arcsec = %.1f kpc'%(np.median(dx),np.median(dy),dx.std()/len(dx)**.5,dy.std()/len(dy)**.5,np.hypot(np.median(dx),np.median(dy)),np.hypot(np.median(dx),np.median(dy))*1.72))
for src,t in (('salt2','Ia'),('nugent-sn1bc','Ib/c'),('nugent-sn2p','II-P'),('nugent-sn2l','II-L'),('nugent-sn2n','IIn'),('nugent-sn91bg','Ia 91bg')):
    m=sncosmo.Model(source=src,effects=[sncosmo.CCM89Dust()],effect_names=['mw'],effect_frames=['obs']); m.set(z=z,mwebv=.03)
    try:
        r,f=sncosmo.fit_lc(T,m,[p for p in m.param_names if p in('t0','x0','x1','c','amplitude')],bounds=dict(t0=(59480,59530),x1=(-4,4),c=(-.4,.8))) if src=='salt2' else sncosmo.fit_lc(T,m,['t0','amplitude'],bounds=dict(t0=(59450,59530)))
        print('%-8s chi2 %.1f / %d'%(t,r.chisq,r.ndof),{k:round(float(v),3) for k,v in zip(r.param_names,r.parameters) if k in('t0','x1','c')},{k:round(float(v),3) for k,v in r.errors.items() if k!='x0' and k!='amplitude'},'peak absolute B %.2f'%f.source_peakabsmag('bessellb','ab',cosmo=FlatLambdaCDM(70,.3)))
    except Exception as e: print(t,'failed',e)
print('\nbrightness the templates predict on nights when ZTF saw nothing (limit); positive = template too bright')
L=[(x['mjd'],{1:'ztfg',2:'ztfr'}[x['fid']],x['diffmaglim']) for x in json.load(open('al_lc.json'))['non_detections'] if x['diffmaglim']>19.5 and x['mjd']<59500]
for src,t in (('salt2','Ia'),('nugent-sn1bc','Ib/c'),('nugent-sn2p','II-P'),('nugent-sn2l','II-L')):
    m=sncosmo.Model(source=src,effects=[sncosmo.CCM89Dust()],effect_names=['mw'],effect_frames=['obs']); m.set(z=z,mwebv=.03)
    r,f=sncosmo.fit_lc(T,m,['t0','x0','x1','c'],bounds=dict(t0=(59480,59530),x1=(-4,4),c=(-.4,.8))) if src=='salt2' else sncosmo.fit_lc(T,m,['t0','amplitude'],bounds=dict(t0=(59450,59530)))
    print(t,' '.join('%s MJD %.1f: %+.2f'%(b,a,l-f.bandmag(b,'ab',a)) for a,b,l in L))
