"""Star A: dips in Gaia (star alone, three colours) and ZTF, and the waves in step with the orbit in CoRoT (python3 stara.py)"""
import csv,numpy as np
P,T0=1.4667286,2456770.6128;     # new clock of clock.py
rng=np.random.default_rng(6); L=open('stara.txt','w')
def say(*x): print(*x); print(*x,file=L)
def ph(t,T=T0,P=P): return ((t-T)/P+.25)%1-.25
def dip(p,c=0.,w=.034,g=.018): return -np.clip((w+g/2-np.abs(p-c))/g,0,1)
q=np.load('d/lc_A_C.npz'); t,y=q['t'],q['y']; p=ph(t); o=np.abs(p)<.12
def sse(c,w,g,z=None): A=np.c_[np.ones(o.sum()),p[o],dip(p[o],c,w,g)]; k,_,_,_=np.linalg.lstsq(A,y[o],rcond=None); r=((y[o]-A@k)**2).sum(); return r if z is None else k[2]
G=[(sse(c,w,g),c,w,g) for c in np.arange(-.02,.0201,.002) for w in np.arange(.016,.06,.003) for g in(.004,.008,.012,.018,.025,.035,.05) if g/2<w]; _,c0,w0,g0=min(G); say('CoRoT: dip %.2f%%, middle at phase %.4f, first to last contact %.2f h'%(100*sse(c0,w0,g0,1),c0,(2*w0+g0)*P*24))
R=[r for r in csv.DictReader(open('d/ep_3317763731089139584.csv')) if r['g_mag']]
def get(b): k=[r for r in R if r[b+'_flux']]; return np.array([float(r[('g' if b=='g' else b)+'_obs_time']) for r in k])+2455197.5,np.array([float(r[b+'_flux']) for r in k]),1/np.array([float(r[b+'_flux_over_error']) for r in k])
def gfit(t,f,e,T,cT,drop=True):
    p=ph(t,T); f=f/np.median(f); D=dip(p,cT,w0,g0); s=1.4826*np.median(np.abs(f-1)); w=1/np.hypot(e,s*.8); A=np.c_[np.ones(len(t)),D]; k=np.ones(len(t),bool)
    if drop: r=f-1; k=(r>-6*max(s,.004))&(r<6*max(s,.004))
    C=np.linalg.pinv(A[k]*w[k,None]); c=C@((f*w)[k]); e=np.sqrt((C@C.T).diagonal()); z=(f-A@c)*w; e*=max(1,z[k].std()); return c[1]/c[0],e[1],((D<-.5)&k).sum(),(~k).sum()
tab={}
for b in('g','bp','rp'):
    t1,f1,e1=get(b); best=max(((lambda r:(r[0]/r[1],c)+r)(gfit(t1,f1,e1,T0,c)) for c in([c0] if b!='g' else np.arange(-.012,.0121,.002))),key=lambda r:r[0]); r=gfit(t1,f1,e1,T0,c0); tab[b]=r; say('Gaia %s: dip %.2f +- %.2f%% (%d visits in the dip, %d wild points left out)'%(b.upper(),100*r[0],100*r[1],r[2],r[3]),'| middle free: %.1f sigma at phase %.3f'%best[:2] if b=='g' else '')
t1,f1,e1=get('g'); Z=[]
while len(Z)<4000:
    r=gfit(t1,f1,e1,T0+rng.uniform(.12,P-.12),c0)
    if r[2]>=3: Z.append(r[0]/r[1])
real=tab['g'][0]/tab['g'][1]; say('Gaia G: %.1f sigma; 4000 other start moments: highest %.1f, as high %d'%(real,max(Z),(np.array(Z)>=real).sum())); pg=ph(t1); f=f1/np.median(f1)-1; np.savetxt('p_gaia_a.csv',np.c_[pg,100*f][np.abs(f)<.03],delimiter=',',header='x,y',comments='',fmt='%.4f')
z=[r for r in csv.DictReader(open('d/ztfA.csv')) if r['catflags']=='0']
for b in('zg','zr','zi'):
    k=[r for r in z if r['filtercode']==b]
    if len(k)<40: continue
    oid={}; [oid.setdefault(r['oid'],[]).append(r) for r in k]; T=[];F=[];Er=[]
    for v in oid.values():
        if len(v)<20: continue
        m=np.array([float(r['mag']) for r in v]); T+=[float(r['hjd'])+.0008 for r in v]; F+=list(10**(-.4*(m-np.median(m)))); Er+=[float(r['magerr'])/1.0857 for r in v]
    r=gfit(np.array(T),np.array(F),np.array(Er),T0,c0); say('ZTF %s: dip %.2f +- %.2f%% (%d points, %d in the dip)'%(b,100*r[0],100*r[1],len(T),r[2]))
# odd and even
cy=np.floor((t-T0)/P+.5).astype(int); c1=[]
for m in np.unique(cy):
    k=(cy==m)&o
    if k.sum()<30 or (np.abs(p[k])<.02).sum()<5: continue
    A=np.c_[np.ones(k.sum()),p[k],dip(p[k],c0,w0,g0)]; c1.append((m%2,np.linalg.lstsq(A,y[k],rcond=None)[0][2]))
c1=np.array(c1); md=[(np.mean(c1[c1[:,0]==i,1]),np.std(c1[c1[:,0]==i,1])/np.sqrt((c1[:,0]==i).sum()),(c1[:,0]==i).sum()) for i in(0,1)]; say('CoRoT single dips: even %.2f +- %.2f%% (%d), odd %.2f +- %.2f%% (%d); difference %.1f sigma'%(*[v*100 if i<2 else v for i,v in enumerate(md[0])],*[v*100 if i<2 else v for i,v in enumerate(md[1])],abs(md[0][0]-md[1][0])/np.hypot(md[0][1],md[1][1])))
# waves in step with the orbit
def har(t,y,P):
    p=ph(t,P=P)-c0; k=np.abs(p)>w0+g0/2+.004; a=2*np.pi*p[k]; D=dip(p[k]-.5,0,w0,g0); A=np.c_[np.ones(k.sum()),np.sin(a),np.cos(a),np.sin(2*a),np.cos(2*a),D]; return np.linalg.lstsq(A,y[k],rcond=None)[0][1:]
h=har(t,y,P); N=np.array([har(t,y,P*x) for x in np.r_[np.linspace(.9,.985,60),np.linspace(1.015,1.1,60)]]); e=np.sqrt((N**2).mean(0))
for n,a,b in zip(('sin 1 (weight of the companion, light aimed forward)','cos 1 (warmed side)','sin 2','cos 2 (star stretched: negative)','second dip'),h,e): say('  %-54s %+.4f +- %.4f%%'%(n,100*a,100*b))
np.savez('d/A.npz',h=h,e=e); E=np.arange(-.25,.7501,.01); i=np.digitize(p,E); np.savetxt('p_corot_a.csv',np.array([[p[i==k].mean(),100*np.mean(y[i==k])] for k in range(1,len(E))]),delimiter=',',header='x,y',comments='',fmt='%.4f')
# companion: radius from the dip, mass from the stretch
def pc(x): return tuple(np.percentile(x,[50,16,84]))
n=200000; dep=rng.normal(tab['g'][0],tab['g'][1],n).clip(1e-3)
Rs=rng.normal(1.45,.15,n).clip(.8); Ms=rng.normal(1.45,.12,n).clip(1); k=np.sqrt(dep/1.12); a=4.2083*P**(2/3)*Ms**(1/3); say('companion: radius %.3f (%.3f to %.3f) Suns = %.1f Jupiters, for a star of 1.45 +- 0.15 Suns'%(*pc(k*Rs),np.median(k*Rs)*9.95)); el=-h[3]; q=rng.normal(el,e[3],n)*dep/sse(c0,w0,g0,1)/(1.3*(Rs/a)**3); say('mass ratio from the stretch (light of neighbours taken out) %.2f (%.2f to %.2f), mass %.2f (%.2f to %.2f) Suns'%(*pc(q),*pc(q*Ms))); say('longest dip on a round orbit for this star: %.1f h'%np.median(24*P/np.pi*np.arcsin((1+k)*Rs/a)))
