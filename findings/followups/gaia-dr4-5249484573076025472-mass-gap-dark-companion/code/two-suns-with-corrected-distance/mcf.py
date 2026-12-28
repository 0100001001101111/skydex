"""Zero point of Gaia DR4 stars at G 17-17.7 from the Large Magellanic Cloud (picked by motion). True parallax 0.0202 mas."""
import csv,numpy as np
a=np.array([[float(r[k] or 'nan') for k in('phot_g_mean_mag','bp_rp','parallax','parallax_error','tentative_parallax_bias')] for r in csv.DictReader(open('lmcf.csv')) if r['parallax']])
for c0,c1 in((.8,1.6),(.9,1.2),(1.2,1.6)):
    x=a[(a[:,1]>c0)&(a[:,1]<c1)];z=.0202-x[:,2];w=abs(z-np.median(z))<.5;z=z[w];print(f"colour {c0}-{c1}: {len(z)} stars, zero point {np.median(z):.3f} +- {1.253*1.4826*np.median(abs(z-np.median(z)))/np.sqrt(len(z)):.3f}; Gaia's own correction {-np.nanmedian(x[w,4]):.3f}; median error {np.median(x[w,3]):.3f}")
