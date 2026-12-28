import csv,numpy as np
"""Zero point of bright Gaia DR4 stars from Magellanic Cloud members, picked by speed and motion, not by parallax. True parallax: LMC 0.0202, SMC 0.0160 mas."""
for n,tr,pm in(('lmc',.0202,(1.8,.35)),('smc',.0160,(.75,-1.25))):
    R=[r for r in csv.DictReader(open(n+'.csv')) if r['parallax'] and r['pmra']];a=np.array([[float(r[k] or 'nan') for k in('phot_g_mean_mag','bp_rp','parallax','parallax_error','tentative_parallax_bias','pmra','pmdec','ruwe')] for r in R])
    g=(np.hypot(a[:,5]-pm[0],a[:,6]-pm[1])<1.)&(a[:,3]<.05)&((a[:,7]<1.4)|~np.isfinite(a[:,7]));a=a[g];print(n,len(R),'->',len(a))
    for lo,hi,c0,c1 in((10.5,12,-1,9),(12,13,-1,9),(12,13,.9,9),(13,14,-1,9),(13,14,.9,9)):
        x=a[(a[:,0]>=lo)&(a[:,0]<hi)&(a[:,1]>c0)&(a[:,1]<c1)]
        if len(x)<5:continue
        z=tr-x[:,2];print(f"   G {lo}-{hi} colour>{c0}: {len(x)} stars, zero point {np.median(z):.3f} +- {1.253*1.4826*np.median(abs(z-np.median(z)))/np.sqrt(len(x)):.3f}; Gaia's own correction {-np.nanmedian(x[:,4]):.3f}")
