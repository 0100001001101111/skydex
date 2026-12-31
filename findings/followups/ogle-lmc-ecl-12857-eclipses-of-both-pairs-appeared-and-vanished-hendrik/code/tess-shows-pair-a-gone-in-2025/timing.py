"""Depth and clock of both pairs in every block of years, from the entry's light (OGLE, MACHO) and Gaia DR4.
Shapes come from the years with full eclipses (as in the entry). The star lies near the pole of the Earth's orbit, so moving times to the Sun changes them by about a minute at most."""
import sys,csv,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
N=sys.argv[1] if len(sys.argv)>1 else '12857'
S={'12857':dict(P=(2.082698,1.825426),ref=(1900,6000),ra=79.93,dec=-68.647,gid=4658320090516766336,w=.012),'20045':dict(P=(1.039677,5.659269),ref=(7000,11000),ra=83.9182,dec=-69.0254,gid=4657695018117070080,w=.012)}[N]
PA,PB=S['P']; G=(np.arange(100)+.5)/100
def load():
    R=[l.rstrip().split(',') for l in open(f'entry/{N}_lightcurve.csv')][1:]; b=np.array([r[0] for r in R]); t=np.array([float(r[1]) for r in R]); y=np.array([float(r[2]) for r in R]); return b,t,y
def gaia(band='g',gid=None):
    o=[]
    for r in csv.DictReader(open(f"d/EPOCH_PHOTOMETRY_{gid or S['gid']}.csv")):
        try: o.append((float(r[f'{band}_obs_time'])-1802.5+7000,float(r[f'{band}_flux']),float(r[f'{band}_flux_error'])))
        except ValueError: pass
    a=np.array(o).T; k=np.isfinite(a).all(0)&(a[1]>0); a=a[:,k]; y=-2.5*np.log10(a[1]); return a[0],y-np.median(y),1.0857*a[2]/a[1]
def prof(p,v,floor):
    o=np.zeros(100)
    for i,g in enumerate(G):
        n=np.abs((p-g+.5)%1-.5)<S['w']
        if n.sum()>2: o[i]=np.median(v[n])
    o=np.clip(o-np.percentile(o,25),0,None); return np.where(o<floor,0,o)
def shapes(t,y):
    ya=yb=np.zeros(len(t))
    for _ in range(12): a=prof(t/PA%1,y-yb,.008); ya=np.interp(t/PA%1,G,a,period=1); b=prof(t/PB%1,y-ya,.012); yb=np.interp(t/PB%1,G,b,period=1)
    return a,b
def f(sh,t,P,d): return np.interp((t-d)/P%1,G,sh,period=1)
def block(t,y,a,b,da=None,db=None):
    def chi(da,db):
        m=np.c_[np.ones(len(t)),f(a,t,PA,da),f(b,t,PB,db)]; w=np.ones(len(t))
        for _ in range(8): c=np.linalg.lstsq(m*w[:,None],y*w,rcond=None)[0]; r=y-m@c; s=max(1.4826*np.median(np.abs(r)),1e-4); w=1/np.sqrt(1+(r/2/s)**2)
        W=np.linalg.pinv((m*w[:,None]).T@(m*w[:,None])); return c,np.sqrt(np.diag(W))*s*1.2,s,r
    return chi(da or 0,db or 0)
def cost(t,y,a,b,da,db,s): 
    c,_,_,r=block(t,y,a,b,da,db); return (2*4*(np.sqrt(1+(r/2/s)**2)-1)).sum()
if __name__=='__main__':
    b0,t,y=load(); og=np.char.startswith(b0,'ogle'); ref=og&(t>S['ref'][0])&(t<S['ref'][1]); a,b=shapes(t[ref],y[ref]); print('shape depth A %.3f B %.3f mag'%(a.max(),b.max()),'non-flat share A %.2f B %.2f'%((a>0).mean(),(b>0).mean()))
    tg,yg,eg=gaia(); print('Gaia visits',len(tg),'years %.1f-%.1f'%(1995.8+tg.min()/365.25,1995.8+tg.max()/365.25),'error %.4f'%np.median(eg))
    for lo,hi in ((6900,7700),(7700,8400),(8400,9200)):
        k=(tg>=lo)&(tg<hi)
        if k.sum()<12: continue
        c,e,s,r=block(tg[k],yg[k],a,b); print('Gaia %.1f n %d A %.0f+-%.0f%% B %.0f+-%.0f%% scatter %.3f; in A %d in B %d'%(1995.8+np.median(tg[k])/365.25,k.sum(),100*c[1],100*e[1],100*c[2],100*e[2],s,(f(a,tg[k],PA,0)>.4*a.max()).sum(),(f(b,tg[k],PB,0)>.4*b.max()).sum()))
