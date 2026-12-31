"""Pan-STARRS single detections: star against Gaia DR4 straight paths, frame rebuilt per image from neighbours."""
import csv,numpy as np
from collections import defaultdict
I='1818127211943458048'
F=lambda v:float(v) if v not in('','null') else np.nan
R=[x for x in csv.DictReader(open('d/src4.csv'))]
T=[x for x in R if x['source_id']==I][0];ra0,de0=F(T['ra']),F(T['dec']);cd=np.cos(np.radians(de0))
G=[(x['source_id'],(F(x['ra'])-ra0)*cd*3.6e6,(F(x['dec'])-de0)*3.6e6,F(x['pmra']),F(x['pmdec']),F(x['phot_g_mean_mag']),F(x['bp_rp']),F(x['ruwe']),F(x['parallax'])) for x in R]
G=[g for g in G if np.isfinite(g[3])]
P=np.array([g[1:] for g in G]);ids=[g[0] for g in G];it=ids.index(I)
D=[x for x in csv.DictReader(open('d/ps1_detection.csv'))]
im=defaultdict(list)
for x in D:
    if F(x['psfQfPerfect'])<.95: continue
    im[(x['imageID'],x['filterID'],x['obsTime'])].append((F(x['ra']),F(x['dec']),F(x['psfFlux'])))
out=[]
for k,v in im.items():
    v=np.array(v);yr=2000+(float(k[2])-51544.5)/365.25;dt=yr-2017.5
    gx,gy=P[:,0]+P[:,2]*dt,P[:,1]+P[:,3]*dt
    x,y=(v[:,0]-ra0)*cd*3.6e6,(v[:,1]-de0)*3.6e6
    m=[]
    for i in range(len(G)):
        d=np.hypot(x-gx[i],y-gy[i]);j=d.argmin()
        if d[j]<400: m.append((i,x[j]-gx[i],y[j]-gy[i]))
    if len(m)<12: continue
    m=np.array(m);ii=m[:,0].astype(int)
    ref=(ii!=it)&(P[ii,4]<19)&(P[ii,4]>14.5)&(P[ii,6]<1.3)
    A=np.c_[np.ones(len(m)),gx[ii]/1e5,gy[ii]/1e5];rr=[]
    if ref.sum()<8: continue
    for q in(1,2):
        kk=ref.copy()
        for _ in range(4):
            p=np.linalg.lstsq(A[kk],m[kk,q],rcond=None)[0];r=m[:,q]-A@p;s=1.48*np.median(abs(r[kk]));kk=ref&(abs(r)<3.5*s)
        rr.append((r,s))
    for a in range(len(m)): out.append((ii[a],yr,int(k[1]),rr[0][0][a],rr[1][0][a],rr[0][1],rr[1][1]))
O=np.array(out);np.save('d/ps1res.npy',O);np.save('d/P.npy',P);open('d/ids.txt','w').write('\n'.join(ids))
def mean(i,sel=None):
    k=O[:,0]==i
    if sel is not None:k&=sel
    e,n=O[k,3],O[k,4]
    if k.sum()<8:return None
    s=lambda v:(np.median(v),1.25*1.48*np.median(abs(v-np.median(v)))/len(v)**.5)
    return k.sum(),*s(e),*s(n),O[k,1].mean()
print('images',len(im),'target',mean(it))
like=[i for i in range(len(P)) if i!=it and abs(P[i,4]-P[it,4])<1.3 and P[i,6]<1.3 and mean(i)]
M=np.array([mean(i) for i in like]);print('similar stars',len(like),'scatter E %.1f N %.1f'%tuple(1.48*np.median(abs(M[:,q]-np.median(M[:,q]))) for q in(1,3)),'max',abs(M[:,1]).max(),abs(M[:,3]).max())
for f in range(1,6): print('filter',f,mean(it,O[:,2]==f))
for a in range(2009,2015): print(a,mean(it,abs(O[:,1]-a-.5)<.5))
