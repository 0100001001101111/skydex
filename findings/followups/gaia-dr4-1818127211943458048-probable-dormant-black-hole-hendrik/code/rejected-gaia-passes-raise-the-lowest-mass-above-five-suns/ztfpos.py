"""ZTF single-exposure positions against Gaia DR4 straight paths; frame rebuilt in each exposure (affine + colour). usage: ztfpos.py g r i"""
import csv,sys,numpy as np
from collections import defaultdict
I='1818127211943458048';F=lambda v:float(v) if v not in('','null') else np.nan
R=[x for x in csv.DictReader(open('d/src4.csv')) if x['pmra'] and x['bp_rp']]
T=[x for x in R if x['source_id']==I][0];ra0,de0=F(T['ra']),F(T['dec']);cd=np.cos(np.radians(de0))
P=np.array([((F(x['ra'])-ra0)*cd*3.6e6,(F(x['dec'])-de0)*3.6e6,F(x['pmra']),F(x['pmdec']),F(x['phot_g_mean_mag']),F(x['bp_rp']),F(x['ruwe'])) for x in R]);ids=[x['source_id'] for x in R];it=ids.index(I)
# how crowded is each star: strongest possible pull of neighbours within 3.5 arcsec (separation x flux ratio)
pull=np.zeros((len(P),2))
for i in range(len(P)):
    d=np.hypot(P[:,0]-P[i,0],P[:,1]-P[i,1]);j=np.where((d>0)&(d<3500))[0];fr=10**(-.4*(P[j,4]-P[i,4]));pull[i]=((P[j,0]-P[i,0])*fr).sum(),((P[j,1]-P[i,1])*fr).sum()
np.save('d/ztfP.npy',np.c_[P,pull]);open('d/zids.txt','w').write('\n'.join(ids))
def run(b):
    ex=defaultdict(list)
    for x in csv.DictReader(open(f'd/zf_{b}.csv')):
        if int(x['catflags'])&32768 or F(x['mag'])>19.5: continue
        ex[(x['expid'],x['field'],x['ccdid'],x['qid'],x['mjd'],x['airmass'])].append((F(x['ra']),F(x['dec'])))
    out=[]
    for k,v in ex.items():
        v=np.array(v);yr=2000+(float(k[4])-51544.5)/365.25;dt=yr-2017.5
        gx,gy=P[:,0]+P[:,2]*dt,P[:,1]+P[:,3]*dt;x,y=(v[:,0]-ra0)*cd*3.6e6,(v[:,1]-de0)*3.6e6
        d=np.hypot(x[:,None]-gx,y[:,None]-gy);j=d.argmin(1);o=d[np.arange(len(x)),j]<500;ii=j[o];dx,dy=x[o]-gx[ii],y[o]-gy[ii]
        ref=(ii!=it)&(P[ii,4]<18)&(P[ii,4]>13.5)&(P[ii,6]<1.3)&(P[ii,5]<1.8)&(np.hypot(*pull[ii].T)<15)
        if ref.sum()<15: continue
        A=np.c_[np.ones(len(ii)),gx[ii]/1e5,gy[ii]/1e5,P[ii,5]-.9];q=[]
        for m in(dx,dy):
            kk=ref.copy()
            for _ in range(4):
                p=np.linalg.lstsq(A[kk],m[kk],rcond=None)[0];r=m-A@p;s=1.48*np.median(abs(r[kk]));kk=ref&(abs(r)<3.5*s)
            q.append((r,s))
        if max(q[0][1],q[1][1])>90: continue
        out+=[(ii[a],yr,q[0][0][a],q[1][0][a],float(k[5])) for a in range(len(ii))]
    return np.array(out)
def yearly(O,i,ax):
    k=O[:,0]==i;y,v=O[k,1],O[k,ax];r=[]
    for a in range(2018,2026):
        g=(y>=a)&(y<a+1)
        if g.sum()>=8:
            w=v[g];md=np.median(w);r.append((y[g].mean(),md,1.25*1.48*np.median(abs(w-md))/g.sum()**.5,g.sum()))
    return np.array(r)
if __name__=='__main__':
    for b in sys.argv[1:]:
        O=run(b);np.save(f'd/zres_{b}.npy',O);print('band',b,'exposures',len(np.unique(O[:,1])))
        like=[i for i in np.unique(O[:,0]).astype(int) if i!=it and abs(P[i,4]-P[it,4])<1.2 and P[i,6]<1.2 and np.hypot(*pull[i])<15]
        for ax,l in((2,'east'),(3,'north')):
            Y=yearly(O,it,ax);print(l,'target',' '.join('%.1f:%+.1f+-%.1f'%(a-2000,m,s) for a,m,s,n in Y))
            S=[]
            for i in like:
                Z=yearly(O,i,ax)
                if len(Z)==len(Y): S.append(Z[:,1]-Z[:,1].mean())
            S=np.array(S);print('   ',len(S),'similar stars, yearly scatter after own mean',np.round(1.48*np.median(abs(S),0),1),'largest swing (max-min)',np.round(np.sort(S.max(1)-S.min(1))[-3:],1),'target swing %.1f'%(np.ptp(Y[:,1])))
