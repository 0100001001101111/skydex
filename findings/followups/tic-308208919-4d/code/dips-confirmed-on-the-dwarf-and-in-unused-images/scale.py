"""Does the depth scale hold? The entry's own light formula (independent_check.py: Gaussian weights 0.8 px, star assumed to be a Gaussian of 0.75 px) and ours, applied to isolated stars of known brightness: 1.00 = right."""
import numpy as np,csv,glob,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
from maps_kern import kern
st=[r for r in csv.DictReader(open('field.csv'))]; SEC=[2,29,69,96,106,107]; w0={2:4.8,29:4.6,69:4.8,96:4.8,106:4.6,107:4.6}
# TESS magnitude minus Gaia RP for normal stars (Stassun et al. 2019: T-G; G-RP from the field's own stars)
def TmRP(c): return -.00522555*c**3+.0891337*c**2-.633923*c+.0324473+GRP[c]
GRP={float(r['bp_rp']):float(r['g'])-float(r['rp']) for r in st if r['bp_rp']}
def entry(M,x,y):
    Y,X=np.mgrid[:M.shape[0],:M.shape[1]]; r=np.hypot(X-x,Y-y); W=np.exp(-r**2/2/.8**2)*(r<2.3); p=np.exp(-r**2/2/.75**2); p/=p.sum(); return (M*W).sum()/(p*W).sum()
R={}
for s in SEC:
    h=fits.open(glob.glob(f'tc/s{s}/*.fits')[0]); w=WCS(h[2].header); M=np.load(f'cube_s{s}.npz')['M']; M=M-np.percentile(M,30); E=[];O=[]
    for r in st:
        rp=float(r['rp']); c=float(r['bp_rp'] or 1); T=rp+TmRP(c); x,y=w.all_world2pix(float(r['ra']),float(r['dec']),0)
        if rp>13.5 or not(3<x<27 and 3<y<27): continue
        if min(np.hypot((float(q['ra'])-float(r['ra']))*.825,float(q['dec'])-float(r['dec']))*3600/21 for q in st if q is not r and float(q['rp'])<rp+3)<4: continue
        f=10**(.4*(20.44-T)); ix,iy=int(round(float(x))),int(round(float(y))); E.append(entry(M,x,y)/f); O.append((M[iy-2:iy+3,ix-2:ix+3]*kern(x-ix,y-iy)).sum()/f)
    R[s]=(np.mean(E),np.mean(O)); print(s,'stars',len(E),"entry's formula %s mean %.2f"%(np.round(E,2),np.mean(E)),'| spot fit %s mean %.2f'%(np.round(O,2),np.mean(O)))
print("mean over sectors: entry's formula %.2f, spot fit %.2f"%tuple(np.mean(list(R.values()),0)))
