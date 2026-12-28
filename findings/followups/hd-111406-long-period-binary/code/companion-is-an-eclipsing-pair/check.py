"""HD 111406: (1) are the dips in Gaia's own brightness, (2) clocks that should fail, (3) error of the pair mass, (4) light of the pair, (5) coming eclipses"""
from tri import *
from triprof import one
from ecl import lc
def best(M1,flip=1,lin=False,start=None,M2=None):
    d=loadt();z=np.load('x.npy');d['ja'],d['jv']=z[9],z[10]
    if flip==-1:
        p=np.polyfit(d['E'],d['Te'],1,w=1/d['se']);m=np.polyval(p,d['E']);d['Te']=2*m-d['Te']
    fix={7:M1}
    if M2:fix[6]=M2
    b=None;rng=np.random.default_rng(3)
    for x in([start] if start is not None else [])+[z[:9]]+[[np.log(rng.uniform(6,16)),rng.uniform(.3,.8),rng.uniform(-6,6),rng.uniform(0,6.28),rng.uniform(0,6.28),rng.uniform(-.3,.3),3.,3.,.9] for _ in range(6 if start is None else 0)]:
        r=fitt3(d,[x],fix=fix,nf=80)
        if b is None or r[0]<b[0]:b=r
    return d,fitt3(d,[b[1]],fix=fix)
def job(a):
    if a[0]=='flip':
        d,(c,x)=best(2.9,-1);return 'clock turned upside down (control): '+show(d,c,x)
    if a[0]=='m':
        d,(c,x)=best(a[1],start=a[3],M2=a[2]);return a[1],a[2],c,x[8],np.exp(x[0])
if __name__=='__main__':
    from multiprocessing import Pool
    d,(c,x)=best(2.9);np.save('x29.npy',x);print('best:',show(d,c,x));p=etv(x[:7],d,2.9)[1]
    A=np.array([np.ones(10),d['E']]).T/d['se'][:,None];y=(d['Te']-2300)*86400/d['se'];q=np.linalg.lstsq(A,y,rcond=None)[0];print('steady clock (no outer orbit): eclipse chi2 %.0f for 10 times'%np.sum((y-A@q)**2))
    # Gaia photometry
    R=list(csv.DictReader(open('ep/6074860468564385664.csv')));f=np.array([[float(r[k] or 'nan') for k in('mjd','g_flux','g_flux_error','bp_flux','rp_flux')] for r in R]);f=f[np.isfinite(f).all(1)];t=f[:,0]-56999.5
    ty=2000+(t+2457000-2451545)/365.25-2017.5;te=(t-2300)*86400-ltt(x[:7],ty,2.9)-p[0];ph=(te/p[1])%1
    F=np.genfromtxt('fold.csv',delimiter=',',names=True);O=lc();T0=None
    # template phase zero: deepest point of the fold at the T0 of times.py = phase 0 centre of primary dip
    j=np.argmin(F['ppm']);ph0=F['phase'][j]
    # times.csv gives T0+E P+shift: phase 0 of the fold
    m=np.interp(ph,F['phase'],F['ppm'],period=1);print('deepest phase of fold %.3f'%ph0)
    for nm,k in(('G',1),('BP',3),('RP',4)):
        y=(f[:,k]/np.median(f[:,k])-1)*1e6;fit=lambda s:(lambda mm,w:(np.sum(w*(mm-np.average(mm,weights=w))*(y-np.average(y,weights=w)))/np.sum(w*(mm-np.average(mm,weights=w))**2),))(np.interp((ph+s)%1,F['phase'],F['ppm'],period=1),(abs(y)<30000)*1.)[0]
        z=np.array([fit(s) for s in np.linspace(.12,.88,77)]);i=m<-6000;print('Gaia %s: passes in the deep dip %d, median there %.0f ppm, elsewhere %.0f (scatter %.0f); size of the TESS curve in Gaia %.2f +- %.2f'%(nm,i.sum(),np.median(y[i]),np.median(y[~i]),1.48*np.median(abs(y[~i]-np.median(y[~i]))),fit(0),z.std()))
    Js=[('flip',)]+[('m',M1,m2,tuple(x)) for M1 in(2.5,2.9,3.3) for m2 in np.arange(2.,3.61,.2)]
    with Pool(8) as pp:Z=pp.map(job,Js,chunksize=1)
    print(Z[0]);w=open('points_tri.csv','w');w.write('M1,m2,chi2\n')
    for M1 in(2.5,2.9,3.3):
        z=[r for r in Z[1:] if r[0]==M1];print('giant %.1f, pair: chi2, light motion, P | '%M1+' | '.join('%.1f: %.1f, %.2f, %.1f'%(r[1],r[2]-c,r[3],r[4]) for r in z))
        if M1==2.9:w.write('\n'.join('%.1f,%.1f,%.2f'%(M1,r[1],r[2]-c) for r in z)+'\n')
    w.close()
    MM=[.7,.8,.88,1.,1.13,1.33,1.61,1.86,2.05,2.3];MG=[6.6,5.9,5.3,4.6,4.05,3.3,2.45,1.85,1.45,1.05];G=6.991-.05+5*np.log10((2.711+.058)/100)
    for a_,b_ in((1.35,1.32),(1.5,1.17),(1.6,1.07),(1.7,.97),(1.9,.77)):
        l=sum(10**(-.4*(np.interp(v,MM,MG)-G)) for v in(a_,b_));l=l/(1+0*l);print('pair %.2f + %.2f: light share %.3f, light motion expected %.2f'%(a_,b_,l,1-l*(2.9+2.67)/2.67))
    tq=np.array([2027.0,2027.25,2027.5,2028.0]);l=ltt(x[:7],tq-2017.5,2.9);tr=ltt(x[:7],np.linspace(2015,2026,400)-2017.5,2.9);print('eclipse clock range %.1f min; early/late in 2027.0,.25,.5,2028: '%(np.ptp(tr)/60),np.round(l/60,1));print('next closest approach',2017.5+x[2]+np.exp(x[0])*np.array([0,1,2]))
