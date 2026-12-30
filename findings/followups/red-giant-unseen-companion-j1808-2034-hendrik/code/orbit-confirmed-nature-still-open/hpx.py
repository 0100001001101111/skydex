# nested HEALPix pixel (level 12, the one inside a Gaia source_id) of a position, and the source_id ranges that cover a small circle
import numpy as np
NS=4096
def spread(x):
    x=x.astype(np.int64); r=np.zeros_like(x)
    for i in range(12): r|=((x>>i)&1)<<(2*i)
    return r
def pix(ra,dec):
    ra=np.atleast_1d(np.asarray(ra,float))%360; z=np.sin(np.radians(np.atleast_1d(np.asarray(dec,float)))); tt=ra/90; za=abs(z); ntt=np.minimum(tt.astype(int),3); tp=tt-ntt
    t1=NS*(.5+tt); t2=NS*z*.75; jp=np.floor(t1-t2).astype(np.int64); jm=np.floor(t1+t2).astype(np.int64); ifp=jp//NS; ifm=jm//NS
    fe=np.where(ifp==ifm,ifp%4+4,np.where(ifp<ifm,ifp%4,ifm%4+8)); xe=jm%NS; ye=NS-jp%NS-1
    tm=NS*np.sqrt(3*(1-za)); a=np.minimum((tp*tm).astype(np.int64),NS-1); b=np.minimum(((1-tp)*tm).astype(np.int64),NS-1); n=z>=0
    fp=np.where(n,ntt,ntt+8); xp=np.where(n,NS-b-1,a); yp=np.where(n,NS-a-1,b); eq=za<=2/3
    f=np.where(eq,fe,fp); x=np.where(eq,xe,xp); y=np.where(eq,ye,yp); return f*NS*NS+spread(x)+(spread(y)<<1)
def cover(ra,dec,r):  # r in arcsec; points every ~12 arcsec inside the circle
    n=int(np.ceil(r/12)); g=np.arange(-n,n+1)*(r/n); X,Y=np.meshgrid(g,g); th=np.linspace(0,2*np.pi,48,endpoint=False); k=X**2+Y**2<=r*r; X=np.r_[X[k],r*np.cos(th)]; Y=np.r_[Y[k],r*np.sin(th)]
    return np.unique(pix(ra+X/3600/np.cos(np.radians(dec)),dec+Y/3600))
def ranges(p):
    p=np.unique(p); c=np.flatnonzero(np.diff(p)>1); a=p[np.r_[0,c+1]]; b=p[np.r_[c,len(p)-1]]; return [(int(x)<<35,(int(y)+1<<35)-1) for x,y in zip(a,b)]
