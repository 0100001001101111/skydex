"""First 60 kB of each light curve file: header values and the median aperture flux. usage: head.py SECTOR [STEP]"""
import sys,re,time,requests,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
s=int(sys.argv[1]); st=int(sys.argv[2]) if len(sys.argv)>2 else 1
K=open('keys_%d.txt'%s).read().split()[::st]; S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=40)); N=60000
def cards(b,i):
    d={}
    while 1:
        for j in range(0,2880,80):
            c=b[i+j:i+j+80].decode('ascii','replace')
            if c.startswith('END '): return d,i+2880
            if c[8:10]=='= ': d[c[:8].strip()]=c[10:].split('/')[0].strip().strip("'").strip()
        i+=2880
SZ=dict(L=1,X=1,B=1,I=2,J=4,K=8,E=4,D=8,A=1)
def g(k):
    for a in range(4):
        try:
            b=S.get('https://stpubdata.s3.amazonaws.com/'+k,headers={'Range':'bytes=0-%d'%(N-1)},timeout=40).content
            p,i=cards(b,0); h,i=cards(b,i); off=0; f={}
            for c in range(1,int(h['TFIELDS'])+1):
                t=h['TFORM%d'%c]; m=re.match(r'(\d*)([A-Z])',t); f[h['TTYPE%d'%c]]=(off,m[2]); off+=int(m[1] or 1)*SZ[m[2]]
            w=int(h['NAXIS1']); assert w==off; n=min((len(b)-i)//w,int(h['NAXIS2'])); d=np.frombuffer(b[i:i+n*w],np.uint8).reshape(n,w)
            col=lambda q,ty:d[:,f[q][0]:f[q][0]+np.dtype(ty).itemsize].copy().view(ty)[:,0]
            q=col('QUALITY','>i4'); y=col('SAP_FLUX','>f4').astype(float); z=col('PDCSAP_FLUX','>f4').astype(float); bk=col('SAP_BKG','>f4').astype(float); ok=(q==0)&np.isfinite(y)
            return [p['TICID'],p['CAMERA'],p['CCD'],p['RA_OBJ'],p['DEC_OBJ'],p['TESSMAG'],h.get('CROWDSAP',''),h.get('FLFRCSAP',''),h.get('NPIXSAP',''),ok.sum(),'%.3f'%np.median(y[ok]) if ok.any() else '','%.3f'%np.nanmedian(z[ok]) if ok.any() else '','%.3f'%np.nanmedian(bk[ok]) if ok.any() else '']
        except Exception as e: err=repr(e); time.sleep(.5)
    return [k,err]
t0=time.time()
with T(32) as p: R=list(p.map(g,K))
bad=[r for r in R if len(r)<5]; print(s,len(K),'failed',len(bad),bad[:2],'%.0f s'%(time.time()-t0))
open('head_%d.csv'%s,'w').write('tic,camera,ccd,ra,dec,tmag,crowdsap,flfrcsap,npix,n,sap,pdcsap,bkg\n'+''.join(','.join(map(str,r))+'\n' for r in R if len(r)>5))
