"""Kana's Heart. Public calibrated archive cutouts, no tracing, smoothing, or model-generated detail.
Install numpy scipy pillow requests astropy. Supply --source if an archive cache is available.
Outputs go into a new or existing working directory called kana-replay by default.
"""
import argparse, csv, hashlib, io, json, math, time
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from PIL import Image
import requests
CENTER=(341.847288,57.946906)
ROOT=Path(__file__).resolve().parent
def project(a,w,span,n):
    plane=WCS(naxis=2)
    plane.wcs.ctype=['RA---TAN','DEC--TAN']
    plane.wcs.crval=CENTER
    plane.wcs.crpix=[(n+1)/2]*2
    plane.wcs.cdelt=[-span/(3600*n),span/(3600*n)]
    j,i=np.mgrid[0:n,0:n]
    x,y=w.all_world2pix(*plane.all_pix2world(i,n-1-j,0),0)
    v=map_coordinates(a.astype('f'),[y,x],order=1,cval=np.nan)
    if not np.isfinite(v).all():raise ValueError('Incomplete image')
    return v
def mono(a,l,h):
    lo,hi=np.percentile(a,[l,h])
    return Image.fromarray(np.round(255*np.clip((a-lo)/(hi-lo),0,1)).astype('u1'))
def load(r,src,out):
    key=r['file']
    path=(src/key if src else out/key)
    if not path.exists():
        if src:raise FileNotFoundError(path)
        response=requests.get(r['url'],timeout=110)
        response.raise_for_status()
        path.write_bytes(response.content)
        time.sleep(1.2)
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=r['sha256']:
        print('Check archive file revision or dynamic header for',key)
    with fits.open(io.BytesIO(raw),memmap=False)as hdus:
        h=next(h for h in hdus if len(h.shape)==2 and h.shape[0]>450)
        a=h.data
        if 'ip_' in key:assert int(h.header['RUN'])==int(key.split('_')[1])
        else:assert h.header['FILTER'].upper() in ('R.MP9601','R.MP9602')
        w=WCS(h.header).celestial
        w.wcs.crpix+=np.array([r['dx'],r['dy']],float)
        return a,w
def measure(a,w):
    xc,yc=[int(round(float(x))) for x in w.all_world2pix(*CENTER,0)]
    y,x=np.mgrid[yc-62:yc+63,xc-62:xc+63]
    ra,dec=w.all_pix2world(x,y,0)
    west=-(ra-CENTER[0])*math.cos(math.radians(CENTER[1]))*3600
    north=(dec-CENTER[1])*3600
    # Fixed survey search angle. Use the same strip on every exposure, measured on native pixels.
    ang=math.radians(10.042568)
    across=west*math.cos(ang)+north*math.sin(ang)
    up=-west*math.sin(ang)+north*math.cos(ang)
    v=a[y,x].astype(float)
    def med(dx,dy,r):return np.nanmedian(v[np.hypot(across-dx,up-dy)<r])
    L,R,N=[med(x,1.71,.57)for x in [-1.66,1.66,0]]
    centers=np.arange(-5.,5.01,.5)
    row=[np.nanmedian(v[(abs(across-z)<.25)&(abs(up-1.95)<.55)])for z in centers]
    return [round(float(t),3) for t in [L,N,R,N-max(L,R)]],list(zip(centers,np.round(row,4)))
def write(dst,header,rows):
    with dst.open('w',newline='')as f:
        u=csv.writer(f);u.writerow(header);u.writerows(rows)
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path)
    p.add_argument('--out',type=Path,default=Path('kana-replay'))
    args=p.parse_args();dst=args.out;dst.mkdir(parents=True,exist_ok=True)
    stats=[]
    for i,r in enumerate(csv.DictReader((ROOT/'sources.csv').open())):
        a,w=load(r,args.source,dst)
        results,line=measure(a,w)
        stats.append([r['file'],r['date'],*results])
        if i==0:
            write(dst/'profile.csv',['west_arcsec','signal'],line)
            im=mono(project(a,w,20.0,512),.4,86.)
            im.save(dst/'cover.webp',lossless=True,method=6)
            im.save(dst/'cover.png')
            mono(project(a,w,90.,640),.6,92).save(dst/'field.png')
        print(r['file'],results)
    write(dst/'measurements.csv',['filename','date','east','notch','west','notch_minus_brighter_lobe'],stats)
if __name__=='__main__':main()
