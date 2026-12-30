"""One time per TESS transit for each planet. usage: times.py SAP_FLUX|PDCSAP_FLUX"""
import sys,csv,glob,numpy as np
from astropy.io import fits
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor as PE
from model import table,loss
COL=sys.argv[1]
PL={r['hostname']:r for r in csv.DictReader(open('planets.csv')) if r['pl_name'].endswith(' b')}
START={'WASP-121':(2457705.37012,1.27492483),'WASP-68':(2456064.86356,5.084298),'WASP-72':(2457660.74102,2.21674248),'HAT-P-16':(2456598.79115,2.77596784),'HAT-P-25':(2457405.06986,3.65281532),'HAT-P-29':(2456983.2655,5.7233724),'HAT-P-35':(2457449.39682,3.6466594),'HAT-P-38':(2457450.11204,4.6403276),'TrES-1':(2456168.3959,3.03006977)}
def run(n):
    r=PL[n]; T0,P=START[n]; T0-=2457000; D=float(r['pl_trandur'])/24; H=min(D/2+2/24.,.47*P); C=[]
    for f in sorted(glob.glob('lc/%s_*.fits'%n)):
        h=fits.open(f); d=h[1].data; s=h[0].header['SECTOR']; ex=(1800 if 'TESS-SPOC' in f else 120)/86400.
        ok=(d['QUALITY']==0)&np.isfinite(d[COL])&np.isfinite(d['TIME']); t=d['TIME'][ok].astype(float); y=d[COL][ok].astype(float); y/=np.median(y)
        for E in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
            c=T0+E*P; m=abs(t-c)<H; inn=abs(t[m]-c)<D/2+.005
            if m.sum()*ex>.8*2*H and inn.sum()*ex>.85*(D+.01):
                C.append([s,E,t[m],y[m],ex])
    if not C: return n,[],None
    sh=np.array([float(r['pl_ratror']),float(r['pl_ratdor']),float(r['pl_imppar']),.3]); dt=0.; dP=0.; tm=np.array([c[1] for c in C]); Em=int(round(tm.mean()))
    T1=T0+Em*P
    def resid(c,tc,sh,tab,full=False):
        s,E,t,y,ex=c; m=1-loss(t-tc,P,sh[0],sh[1],sh[2],sh[3],.2,ex,tab); x=(t-tc)/H
        A=np.column_stack([m,m*x]) if full!=2 else np.column_stack([m,m*x,m*x*x]); q=np.linalg.lstsq(A,y,rcond=None)[0]; return y-A@q
    sg=[1.]*len(C)
    def F(p):
        sh=p[:4]; tab=table(sh[0],sh[3],.2)
        return np.concatenate([resid(c,T1+p[4]/100+(c[1]-Em)*(P+p[5]/1e5),sh,tab)/g for c,g in zip(C,sg)]+[[(p[3]-.3)/.15]])
    p=np.r_[sh,0,0]; b=([.01,1.5,0,0,-9,-900],[.3,30,1,.8,9,900]); b=(np.array(b[0]),np.array(b[1])); p[2]=max(p[2],.05)
    for it in range(3):
        if it:
            tab=table(p[0],p[3],.2); 
            for i,c in enumerate(C):
                e=resid(c,T1+p[4]/100+(c[1]-Em)*(P+p[5]/1e5),p[:4],tab); g=1.4826*np.median(abs(e-np.median(e))); k=abs(e)<4*g; C[i]=[c[0],c[1],c[2][k],c[3][k],c[4]]; sg[i]=g
        else: sg=[np.std(np.diff(c[3]))/2**.5 for c in C]
        p=least_squares(F,p,bounds=b,x_scale=[.01,1,.2,.2,.1,1],diff_step=1e-4 if it else None).x
    tab=table(p[0],p[3],.2); out=[]
    for c,g in zip(C,sg):
        tc=T1+p[4]/100+(c[1]-Em)*(P+p[5]/1e5)
        gr=np.arange(-15,15.01,.5)/1440; ch=np.array([np.sum((resid(c,tc+a,p[:4],tab)/g)**2) for a in gr]); 
        j=int(np.clip(ch.argmin(),4,len(gr)-5)); q=np.polyfit(gr[j-4:j+5],ch[j-4:j+5],2); o=-q[1]/2/q[0]
        # same with a curved baseline
        c2=np.array([np.sum((resid(c,tc+a,p[:4],tab,2)/g)**2) for a in gr]); j=int(np.clip(c2.argmin(),4,len(gr)-5)); q2=np.polyfit(gr[j-4:j+5],c2[j-4:j+5],2)
        out.append((n,c[0],c[1],tc+o+2457000,max(q[0],1e-9)**-.5,tc-q2[1]/2/q2[0]+2457000,c[4]*86400))
    return n,out,p
with PE(9) as ex: R=list(ex.map(run,list(START)))
w=open('times_%s.csv'%COL.split('_')[0],'w'); w.write('planet,sector,epoch,bjd_tdb,err_d,bjd_tdb_curved_baseline,exposure_s\n')
for n,o,p in R:
    print(n,len(o),'shape k a b u1',None if p is None else np.round(p[:4],4))
    for q in o: w.write('%s,%d,%d,%.6f,%.6f,%.6f,%d\n'%q)
