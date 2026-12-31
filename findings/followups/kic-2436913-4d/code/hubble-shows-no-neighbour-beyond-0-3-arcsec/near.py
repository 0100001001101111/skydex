"""Is there a second star within 1.1 arcsec? python3 near.py tag target_id gmin gmax
In each Hubble image every Gaia star of like brightness is centred, and the light of the target is copied by a mixture of the OTHER stars (no negative shares).
What is left is searched for a point of light at every place (share of the target's light). The images are joined on the sky, after the highest value at each place is
dropped (cosmic rays hit one image only). All comparison stars go through the same steps, with fake neighbours planted. Writes d/near_<tag>.npz and near_<tag>.txt"""
import sys,glob,csv,numpy as np
from multiprocessing import Pool
from scipy.ndimage import map_coordinates,spline_filter
from scipy.optimize import nnls,minimize
from astropy.io import fits
from astropy.wcs import WCS
from datetime import date
TAG,ID,G0,G1=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
gf=lambda x:float(x) if x else 0.
GA=[(r['source_id'],gf(r['ra']),gf(r['dec']),gf(r['pmra']),gf(r['pmdec']),gf(r['phot_g_mean_mag'])) for r in csv.DictReader(open('d/gaia.csv' if TAG=='a' else 'd/gaia_%s.csv'%TAG))]
STEP=.04; ax=np.arange(-1.12,1.121,STEP); E,N=np.meshgrid(ax,ax); RHO=np.hypot(E,N); GR=1.0
def star_cut(sp,x,y,n): j,i=np.meshgrid(np.arange(-n,n+1),np.arange(-n,n+1)); return map_coordinates(sp,[y+i,x+j],order=3,prefilter=False,mode='nearest')
def image(f):
    h=fits.getheader(f,1); d=fits.getdata(f,1).astype(float); w=WCS(h); s=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; yr=float(h['DATEO'][:4])+(date.fromisoformat(h['DATEO']).timetuple().tm_yday)/365.25; n=int(np.ceil(1.45/s))
    bad=~np.isfinite(d); d[bad]=0; sp=spline_filter(d,order=3); r=np.hypot(*np.meshgrid(np.arange(-n,n+1)*s,np.arange(-n,n+1)*s)); S={}
    for g in GA:
        if not G0<g[5]<G1: continue
        a=g[1]+g[3]*(yr-2016)/3.6e6/np.cos(np.radians(g[2])); b=g[2]+g[4]*(yr-2016)/3.6e6; x,y=map(float,w.all_world2pix(a,b,0)); X,Y=int(round(x)),int(round(y))
        if X-n-6<0 or Y-n-6<0 or X+n+7>d.shape[1] or Y+n+7>d.shape[0]: continue
        q=d[Y-n-4:Y+n+5,X-n-4:X+n+5]
        if (q==0).mean()>.002: continue
        for _ in range(12):         # centre by the light within 0.2 arcsec
            c=star_cut(sp,x,y,n); bg=np.median(c[r>1.2]); m=np.exp(-.5*(r/.07)**2)*np.clip(c-bg,0,None); jj,ii=np.meshgrid(np.arange(-n,n+1),np.arange(-n,n+1)); x+=1.6*(m*jj).sum()/m.sum(); y+=1.6*(m*ii).sum()/m.sum()
        c=star_cut(sp,x,y,n)-bg; fl=c[r<.2].sum()
        a0,b0=map(float,w.all_pix2world(x,y,0)); S[g[0]]=dict(c=c/fl,fl=fl,x=x,y=y,ra=a0,de=b0,peak=c.max())
    # sky directions -> pixels: matrix for (east,north) arcsec
    x0,y0=d.shape[1]/2,d.shape[0]/2; a,b=map(float,w.all_pix2world(x0,y0,0)); xe,ye=w.all_world2pix(a+1/3600/np.cos(np.radians(b)),b,0); xn,yn=w.all_world2pix(a,b+1/3600,0); M=np.array([[xe-x0,xn-x0],[ye-y0,yn-y0]])
    ids=list(S); C=np.array([S[k]['c'] for k in ids]); return dict(f=f,filt=h['FILT'],date=h['DATEO'],s=s,n=n,r=r,ids=ids,C=C,fl=np.array([S[k]['fl'] for k in ids]),M=M,peak=[S[k]['peak'] for k in ids])
def template(I,i,skip):
    """clean mean star from the comparison stars, for planted and searched points"""
    k=[j for j in range(len(I['ids'])) if j not in skip and not I['nei'][j]]; return np.median(I['C'][k],0)
def amp(I,i,plant=None):
    """share of the star's light in a point at every sky place (E,N) near star number i"""
    n,s,r=I['n'],I['s'],I['r']; c=I['C'][i].copy(); T=template(I,i,(i,)); sT=spline_filter(T,order=3)
    def at(e,no): dx,dy=I['M']@np.array([e,no]); return map_coordinates(sT,np.broadcast_arrays(np.arange(-n,n+1)[:,None]-dy+n,np.arange(-n,n+1)[None]-dx+n),order=3,prefilter=False,mode='constant')
    if plant: 
        for e,no,q in plant: c=c+q*at(e,no)
    ref=[j for j in range(len(I['ids'])) if j!=i and not I['nei'][j]]; u=r<1.35; w=1/np.sqrt(np.clip(T,0,None)*.02**2*4+I['bgn']**2/I['fl'][i]**2+(.03*np.abs(T))**2)
    B=[]
    for j in ref:       # cosmic rays in a comparison star are replaced by the mean star
        z=I['C'][j].copy(); sig=I['bgn']/I['fl'][j]+.12*np.abs(T); g=np.abs(z-T)>6*sig; g&=r>.12; z[g]=T[g]; B.append(z)
    gy,gx=np.gradient(T); B+= [T,gx,-gx,gy,-gy,np.full_like(T,1e-3),np.full_like(T,-1e-3)]; B=np.array(B); W=w.copy()
    for _ in range(3):
        k,_e=nnls((B[:,u]*W[u]).T,c[u]*W[u]); res=c-np.tensordot(k,B,1); W=w/np.sqrt(1+(res*w/3)**2)       # single hot points pull less
    out=np.full(E.shape,np.nan)
    ww=w**2
    for a,b in zip(*np.nonzero((RHO<=1.1)&(RHO>=.07))):
        dx,dy=I['M']@np.array([E[a,b],N[a,b]]); X,Y=int(round(dx))+n,int(round(dy))+n; k=int(np.ceil(.12/s)); sl=(slice(max(0,Y-k),Y+k+1),slice(max(0,X-k),X+k+1)); yy=np.arange(2*n+1)[sl[0]][:,None]-dy; xx=np.arange(2*n+1)[sl[1]][None]-dx; t=map_coordinates(sT,np.broadcast_arrays(yy,xx),order=3,prefilter=False)
        out[a,b]=(ww[sl]*t*res[sl]).sum()/(ww[sl]*t*t).sum()
    return out
def prep(f):
    I=image(f); s,r=I['s'],I['r']; T=np.median(I['C'],0); I['bgn']=np.median([1.4826*np.median(np.abs((c*fl)[r>1.0]-np.median((c*fl)[r>1.0]))) for c,fl in zip(I['C'],I['fl'])])
    # comparison stars with their own neighbour above 2% of the light within 1.4 arcsec are not used as patterns
    from scipy.ndimage import uniform_filter
    I['nei']=[bool((uniform_filter((c-T),3)*9/T[r<.2].sum()*1.6)[(r>.18)&(r<1.35)].max()>.03) for c in I['C']]; return I
def one(a): I,i,p=a; return amp(I,i,p)
def join(maps,sig):
    A=np.array(maps); Z=np.sort(A,0)[:-1] if len(A)>2 else A; return Z.mean(0)
if __name__=='__main__' and sys.argv[0].endswith('near.py'):
    P=Pool(9); IM=P.map(prep,sorted(glob.glob('d/%s_*_drc.fits'%TAG),key=lambda f:fits.getheader(f,1)['DATEO']+f)); L=open('near.txt','w')
    def say(*x): print(*x,flush=True); print(*x,file=L)
    for I in IM: say(I['date'],I['filt'],'stars',len(I['ids']),'with a neighbour',sum(I['nei']),'| target there',ID in I['ids'],'share of its light per background error %.5f'%(I['bgn']/I['fl'][I['ids'].index(ID)]) if ID in I['ids'] else '')
    ids=[k for k in {k for I in IM for k in I['ids']} if sum(k in I['ids'] for I in IM)>=max(3,len(IM)-3)]; say(len(ids),'stars seen in most images')
    J=[(I,I['ids'].index(k),None) for k in ids for I in IM if k in I['ids']]; who=[k for k in ids for I in IM if k in I['ids']]; R=P.map(one,J,chunksize=2); G={k:np.array([r for r,q in zip(R,who) if q==k]) for k in ids}; im={k:[a for a,I in enumerate(IM) if k in I['ids']] for k in ids}
    np.savez('d/near_%s.npz'%TAG,E=E,N=N,ids=np.array(ids),**{'m'+k:G[k] for k in ids},**{'i'+k:np.array(im[k]) for k in ids})
