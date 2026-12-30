"""Cycles, colours of the cycles, and sum frequencies. Amplitudes in mmag (ZTF) or in parts per thousand of the light in the TESS aperture"""
import numpy as np,pandas as pd,sys
from scipy.optimize import least_squares
F={'4607':(1440/45.81353281,1440/49.07678394),'8588':(1440/43.67732744,1440/48.49401149),'4567':(1440/45.70470762,1440/48.35458390)}
def design(t,fs): return np.column_stack([np.ones(len(t))]+[g(2*np.pi*f*t) for f in fs for g in (np.cos,np.sin)])
def lsq(t,y,e,fs):
    A=design(t,fs); w=1/e; q=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0]; return q,y-A@q
def amp(q,i): return np.hypot(q[1+2*i],q[2+2*i]),np.arctan2(-q[2+2*i],q[1+2*i])
def power(t,r,e,f):   # amplitude at each frequency of the residuals
    w=1/e**2; w/=w.sum(); o=np.empty(len(f)); 
    for i in range(0,len(f),500):
        p=np.exp(-2j*np.pi*np.outer(f[i:i+500],t)); o[i:i+500]=2*abs(p@(w*r))
    return o
def ztf(k):
    d=pd.read_csv('ztf_%s.csv'%k); d=d[(d.catflags==0)]; out={}
    for b,q in d.groupby('filtercode'):
        T=[];Y=[];E=[]
        for _,o in q.groupby('oid'):
            if len(o)<30: continue
            m=o.mag-o.mag.median(); s=1.4826*np.median(abs(m)); g=abs(m)<5*s; T.append(o.hjd[g]-2459000); Y.append(m[g]*1000); E.append(o.magerr[g]*1000)
        if T:
            t,y,e=map(np.concatenate,(T,Y,E))
            for _ in range(2):
                r=lsq(t,y,e,F[k])[1]; g=abs(r)<4*1.4826*np.median(abs(r)); t,y,e=t[g],y[g],e[g]
            out[b]=(t.astype(float),y,np.full(len(t),1.)*np.hypot(e,8))
    return out
def tess(k,secs=None):
    Z=np.load('tess.npz'); o={}
    for n in Z.files:
        if n.startswith(k) and n.endswith('_t'):
            s=int(n.split('_')[1]); t=Z[n]; c,l=Z[n[:-1]+'x']
            if (secs and s not in secs) or l<10: continue
            y=Z[n[:-1]+'f']/l*1000; o[s]=(t+2457000-2459000,y,np.full(len(t),y.std()),c)
    return o
def test(t,y,e,fs,c,df=1.5):
    """amplitude at c after removing fs, and the share of nearby frequencies that reach it"""
    r=lsq(t,y,e,fs)[1]; T=np.ptp(t); g=np.linspace(c-df,c+df,4000); g=g[abs(g-c)>3/T] if T<60 else g; a=power(t,r,e,np.array([c]))[0]; n=power(t,r,e,g); return a,a/np.sqrt(np.mean(n**2)),(n>=a).mean()
if __name__=='__main__':
    for k,(a,b) in F.items():
        print('\n=====',k,'cycles per day %.5f %.5f'%(a,b)); Z=ztf(k)
        for nm,(t,y,e) in Z.items():
            # refine both frequencies
            sol=least_squares(lambda p:lsq(t,y,e,[a+p[0]*1e-4,b+p[1]*1e-4])[1]/e,[0,0],diff_step=1e-3,x_scale=1).x if nm!='zi' else [0,0]
            f1,f2=a+sol[0]*1e-4,b+sol[1]*1e-4; q,r=lsq(t,y,e,[f1,f2]); s=r.std()*np.sqrt(2/len(t))
            A1,p1=amp(q,0); A2,p2=amp(q,1); q0=lsq(t,y,e,[a,b])[0]
            print('%s n %d span %.0f d: A1 %.1f A2 %.1f +- %.1f mmag; periods %.5f %.5f min; phases at common periods %.3f %.3f'%(nm,len(t),np.ptp(t),A1,A2,s,1440/f1,1440/f2,amp(q0,0)[1]/2/np.pi,amp(q0,1)[1]/2/np.pi))
            for lab,c in (('f1+f2',a+b),('f1-f2',a-b),('2f1',2*a),('2f2',2*b),('f1/2',a/2)):
                am,sn,fr=test(t,y,e,[a,b,1.0027379,2.0054758],c); print('      %-6s %.4f/d  %.1f mmag  %.1f x noise  share of nearby as high %.4f'%(lab,c,am,sn,fr))
        X=tess(k)
        for s,(t,y,e,c) in X.items():
            q,r=lsq(t,y,e,[a,b]); er=r.std()*np.sqrt(2/len(t)); sm=lambda f:np.sinc(f*c/1440)
            print('TESS %d (%.0f min): A1 %.2f A2 %.2f +- %.2f ppt (smearing undone)'%(s,c,amp(q,0)[0]/sm(a),amp(q,1)[0]/sm(b),er),end='; ')
            if c<11: print(' '.join('%s %.2f(%.1fx)'%(lab,*test(t,y,e,[a,b],f)[:2]) for lab,f in (('f1+f2',a+b),('2f1',2*a),('2f2',2*b),('f1/2',a/2)) if f<720/c))
            else: print()
