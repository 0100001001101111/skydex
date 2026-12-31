"""Pan-STARRS: offset of 31 steady Gaia stars with a neighbour like the target's, split along and across the neighbour's direction."""
import csv,glob,numpy as np
from collections import defaultdict
F=lambda v:float(v) if v not in('','null') else np.nan
R={}
for f in glob.glob('d/tile_*.csv'):
    for x in csv.DictReader(open(f)): R[x['source_id']]=x
ids=np.array(list(R));A=np.array([[F(R[i][k]) for k in('ra','dec','pmra','pmdec','phot_g_mean_mag','bp_rp','ruwe')] for i in ids])
A0=A
def star(file,ra0,de0,sid,A,ids):
    cd=np.cos(np.radians(de0));near=np.where((abs(A[:,1]-de0)<.035)&(abs(A[:,0]-ra0)*cd<.035)&(A[:,4]<19)&(A[:,4]>14.5)&(A[:,6]<1.3)&np.isfinite(A[:,2]))[0]
    P=A[near];X,Y=(P[:,0]-ra0)*cd*3.6e6,(P[:,1]-de0)*3.6e6;it=np.where(ids[near]==sid)[0][0]
    im=defaultdict(list)
    for x in csv.DictReader(open(file)):
        if F(x['psfQfPerfect'])>=.95: im[(x['imageID'],x['filterID'],x['obsTime'])].append((F(x['ra']),F(x['dec'])))
    o=[]
    for k,v in im.items():
        v=np.array(v);dt=(float(k[2])-51544.5)/365.25-17.5;gx,gy=X+P[:,2]*dt,Y+P[:,3]*dt
        x,y=(v[:,0]-ra0)*cd*3.6e6,(v[:,1]-de0)*3.6e6;d=np.hypot(x[:,None]-gx,y[:,None]-gy);j=d.argmin(0);g=d[j,np.arange(len(gx))]<400
        if not g[it] or g.sum()<12: continue
        q=[]
        M=np.c_[np.ones(g.sum()),gx[g]/1e5,gy[g]/1e5];w=np.where(g)[0]
        for r in(x[j]-gx,y[j]-gy):
            r=r[g];kk=w!=it
            for _ in range(4):
                p=np.linalg.lstsq(M[kk],r[kk],rcond=None)[0];e=r-M@p;s=1.48*np.median(abs(e[kk]));kk=(w!=it)&(abs(e)<3.5*s)
            q.append(e[w==it][0])
        o.append((*q,int(k[1]),dt+2017.5))
    return np.array(o)
if __name__=='__main__':
    T=[]
    for l in open('pairlist.txt'):
        s,ra,de,dx,dy,dm,g=l.split();dx,dy=float(dx),float(dy)
        try:o=star(f'd/pp_{s}.csv',float(ra),float(de),s,A,ids)
        except Exception as e:print(s,e);continue
        if len(o)<8: continue
        h=np.hypot(dx,dy);m=np.median(o[:,:2],0);full=h*1000*10**(-.4*float(dm))/(1+10**(-.4*float(dm)));T.append(((m[0]*dx+m[1]*dy)/h,(-m[0]*dy+m[1]*dx)/h,full,len(o),m[0],m[1]))
    T=np.array(T);print(len(T),'pairs');print('along neighbour',np.round(np.sort(T[:,0]),1));print('across',np.round(np.sort(T[:,1]),1))
    fr=T[:,0]/T[:,2];print('along: median %.1f scatter %.1f; full blend %.1f; share median %.2f scatter %.2f'%(np.median(T[:,0]),1.48*np.median(abs(T[:,0]-np.median(T[:,0]))),np.median(T[:,2]),np.median(fr),1.48*np.median(abs(fr-np.median(fr)))),'| across median %.1f scatter %.1f'%(np.median(T[:,1]),1.48*np.median(abs(T[:,1]-np.median(T[:,1])))))
    np.savetxt('pull.csv',T,fmt='%.3f',delimiter=',',header='along_mas,across_mas,full_blend_mas,images,east,north',comments='')
    u=np.array([-.81,-1.40])/np.hypot(.81,1.40)
    m=np.array([-15.7,-5.4]);a,c=m@u,-m[0]*u[1]+m[1]*u[0];print('target along %.1f across %.1f'%(a,c),'pairs with |across| as large:',(abs(T[:,1])>=abs(c)).sum(),'as large in length',(np.hypot(T[:,0],T[:,1])>=16.6).sum())
