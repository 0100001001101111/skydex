import numpy as np,glob,re
from astropy.io import fits
def load(kind='TARS'):
    T,Y,S=[],[],[]
    for f in sorted(glob.glob(f'd/{kind}_*.fits')):
        s=int(f[-7:-5]); d=fits.getdata(f,1); t=np.array(d['TIME'],float); c=d.columns.names; y=np.array(d['FLUX'] if 'FLUX' in c else d['SAP_FLUX'],float)
        k=np.isfinite(t)&np.isfinite(y)
        if 'QUALITY' in c: k&=(np.array(d['QUALITY'])==0)
        if t[k].min()>2450000: t=t-2457000
        t,y=t[k],y[k]; y=y/np.median(y); dt=np.median(np.diff(t)); T.append(t);Y.append(y);S.append(np.full(len(t),s))
    return np.concatenate(T),np.concatenate(Y),np.concatenate(S)
def flat(t,y,s,mask=None,w=1.0):
    """running median over 2w days, dips masked"""
    z=np.full(len(t),np.nan); mask=np.zeros(len(t),bool) if mask is None else mask
    for u in np.unique(s):
        i=np.flatnonzero(s==u); g=i[~mask[i]]; tt,yy=t[g],y[g]; kn=np.arange(t[i][0],t[i][-1]+.25,.25); m=np.array([np.median(yy[np.abs(tt-k)<w]) if (np.abs(tt-k)<w).sum()>8 else np.nan for k in kn]); q=np.isfinite(m)
        if q.sum()>3: z[i]=np.interp(t[i],kn[q],m[q])
    return y/z
