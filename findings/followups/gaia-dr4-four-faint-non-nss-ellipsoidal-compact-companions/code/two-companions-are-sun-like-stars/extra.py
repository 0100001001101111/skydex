"""Adds ZTF (g like BP, r like G) and TESS (like RP, 3-hour bins, per sector) to the Gaia data of a star"""
import csv,glob,os,numpy as np
TT={'4059904358752983296':'89348569','4067241124914043008':'128650927','4172758850638309504':'383915570','4062725701241034624':'1604343126'}
def add(L,BM,tess=True,ztf=True):
    f=f'z/{L.i[:4]}.csv'
    if ztf and os.path.exists(f):
        R=list(csv.DictReader(open(f)))
        for b,k in(('zg',0),('zr',1)):
            t=np.array([float(r['hjd'])-2457000 for r in R if r['filtercode']==b]);m=np.array([float(r['mag']) for r in R if r['filtercode']==b])
            if len(t)>50:
                m-=np.median(m);q=abs(m)<.3;t,m=t[q],m[q];u=np.unique(np.floor(t*4));g=[np.floor(t*4)==x for x in u];L.GA.append((np.array([t[a].mean() for a in g]),np.array([np.median(m[a]) for a in g])));BM.append(k)
    if tess:
        from astropy.io import fits
        for f in sorted(glob.glob(f't/*qlp*{int(TT[L.i]):016d}*fits')):
            d=fits.open(f)[1].data;q=(d['QUALITY']==0)&(d['SAP_FLUX']>0);x,y=d['TIME'][q],-2.5*np.log10(d['SAP_FLUX'][q]);b=np.floor(x*8);u=[a for a in np.unique(b) if (b==a).sum()>10];L.GA.append((np.array([x[b==a].mean() for a in u]),np.array([np.median(y[b==a]) for a in u])));BM.append(2)
