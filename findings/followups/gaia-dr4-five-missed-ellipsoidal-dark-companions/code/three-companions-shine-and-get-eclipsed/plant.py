"""plant.py <n> <share>: replace the Gaia+TESS brightness by the best tidal model with a companion of zero (or the fitted) light, keep times and real scatter, fit again."""
import sys;n,lab=sys.argv[1],sys.argv[2];sys.argv=['lcfit.py',n,'free','1']
import numpy as np,lcfit as L
x=np.load(f'best_{L.i[:4]}_free.npy');c,R,l,rv,F=L.chi(x,True)
if lab=='dark':y=x.copy();y[3]=.0101;y[4:7]=-6
else:y=x
M=L.model(y)[0];rng=np.random.default_rng(int(n));P=L.P0*(1+x[8])
for j,(t,m) in enumerate(L.GA):
    ph=((t-L.REF)/P+L.PHR-x[7])%1;r=(R[j][1]-R[j][2]);r=np.clip(r-np.median(r),-.06,.06);L.GA[j]=(t,-2.5*np.log10(np.interp(ph,L.pg,M[j]))+rng.permutation(r))
for k,(t,m) in enumerate(L.TS):
    ph=((t-L.REF)/P+L.PHR-x[7])%1;f=np.interp(ph,L.pg,M[2]);r=np.clip(R[3+k][1]-R[3+k][2],-.03,.03);L.TS[k]=(t,f/np.median(f)+np.roll(r,len(r)//3))
np_save=np.save;np.save=lambda *a:None
print('PLANTED',lab,'share',L.model(y)[1].round(3));L.main()
