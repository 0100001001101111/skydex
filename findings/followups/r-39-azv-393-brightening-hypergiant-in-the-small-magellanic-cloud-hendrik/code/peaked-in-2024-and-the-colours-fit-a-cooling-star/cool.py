"""R 39: is the brightening a star that swells and cools at the same total light? Blue (ASAS-SN), Gaia BP/RP and NEOWISE together. Also: peak per camera, and which stars the GIRAFFE fields hold."""
import csv,numpy as np
from asas import A,C,rel,get
R=rel(A,C); g,v=R['g'],R['V']; off=np.mean([g[1][list(g[0]).index(a)]-v[1][list(v[0]).index(a)] for a in np.intersect1d(g[0],v[0])])
x=np.r_[v[0][v[0]<2017.7],g[0]]; y=np.r_[v[1][v[0]<2017.7]+off,g[1]]; b0=y[x<2016].mean(); print('blue light before (2014-2015), on the g scale %.3f; peak %.3f at %.2f (rise %.2f); latest %.3f at %.2f'%(b0,y.min(),x[y.argmin()],b0-y.min(),y[-1],x[-1]))
for k in A:
    if k[0]=='g':
        q=rel({k:A[k]},C).get('g'); 
        if q: print('  camera',k[1],' '.join('%.2f:%.3f'%z for z in zip(q[0],q[1]) if z[0]>2022.5))
N=np.genfromtxt('neowise.csv',delimiter=',',names=True); w0=[N[c][:4].mean() for c in ('w1_mag','w2_mag')]
G=list(csv.DictReader(open('d/EPOCH_PHOTOMETRY.csv'))); P={}
for b in ('bp','rp'): a=np.array([(2010+float(r[b+'_obs_time'])/365.25,float(r[b+'_flux'])) for r in G if r[b+'_flux'] and r[b+'_obs_time']]); a=a[np.isfinite(a).all(1)]; m=-2.5*np.log10(a[:,1]); P[b]=(a[:,0],m-np.median(m[a[:,0]<2016]))
h=lambda l,T:1/(np.expm1(14387.77/(l*T))); d=lambda l,T,T0,f=1:-2.5*np.log10(h(l,T)/h(l,T0)*(T0/T)**4*f)
L={'g':.475,'bp':.505,'rp':.77,'w1':3.35,'w2':4.6}; D=[]
for r in N[4:]:
    t=r['year']; o={'w1':r['w1_mag']-w0[0],'w2':r['w2_mag']-w0[1]}; j=np.abs(x-t)<.3; 
    if j.any(): o['g']=np.interp(t,x,y)-b0
    for b in ('bp','rp'):
        i=np.abs(P[b][0]-t)<.2
        if i.sum()>2: o[b]=np.median(P[b][1][i])
    D.append((t,o))
Tg=np.arange(6000,22001,50.); E={'g':.03,'bp':.02,'rp':.02,'w1':.04,'w2':.04}; res=[]
for T0 in np.arange(11000,22001,1000):
    c=0; tr=[]
    for t,o in D: q=sum(((o[b]-d(L[b],Tg,T0))/E[b])**2 for b in o); c+=q.min(); tr.append(Tg[q.argmin()])
    res.append((c,T0,tr)); print('start %d K: chi2 %.0f'%(T0,c))
n=sum(len(o) for _,o in D); c,T0,tr=min(res); print('best start %d K, chi2 %.0f for %d values'%(T0,c,n))
for (t,o),T in zip(D,tr): print('%.2f T %d K size x%.2f | '%(t,T,(T0/T)**2),' '.join('%s %.2f/%.2f'%(b,o[b],d(L[b],T,T0)) for b in o))
# alternatives: only more light output (no cooling); only extra gas light (flat spectrum F_nu ~ nu^-0.1 ... in Rayleigh-Jeans bright star)
c=0
for t,o in D: b=np.array(list(o)); w=np.array([1/E[k]**2 for k in b]); m=np.array([o[k] for k in b]); c+=(w*(m-(w*m).sum()/w.sum())**2).sum()
print('same change in every band: chi2 %.0f'%c)
c=0; fr=[]
for t,o in D:
    q=np.zeros(4000); f=np.linspace(0,5,4000)
    for b in o: s=h(L[b],T0)*L[b]**-3; q+=((o[b]+2.5*np.log10(1+f*(L[b]/3.35)**.1*h(3.35,T0)*3.35**-3/s))/E[b])**2
    c+=q.min(); fr.append(f[q.argmin()])
print('unchanged star plus gas light: chi2 %.0f; at %.1f gas = %.2f of the starlight at 3.4 micron'%(c,D[-1][0],fr[-1]))
np.savetxt('p_w1.csv',np.c_[N['year'],N['w1_mag']],delimiter=',',header='x,y',comments='',fmt='%.4f'); np.savetxt('p_blue.csv',np.c_[x,y],delimiter=',',header='x,y',comments='',fmt='%.4f')
r=[(float(z['s_ra']),float(z['s_dec'])) for z in csv.DictReader(open('d/gir.csv'))]; s=[np.hypot((a-16.48467)*np.cos(np.radians(72.33)),b+72.32911)*3600 for a,b in r]; print('GIRAFFE spectra near R 39: %d of %d different places, nearest %.0f arcsec'%(len(r),len(set(r)),min(s)))
S=lambda f,a:np.savetxt(f,a,delimiter=',',header='x,y',comments='',fmt='%.4f')
S('p_blue.csv',np.c_[x,b0-y]); S('p_w1.csv',np.c_[N['year'],w0[0]-N['w1_mag']]); tt=[t for t,_ in D]; S('p_mblue.csv',np.c_[tt,[-d(L['g'],T,T0) for T in tr]]); S('p_mw1.csv',np.c_[tt,[-d(L['w1'],T,T0) for T in tr]])
for nm,z in (('peak 2024.75',b0-y.min()),('2026.75',b0-y[-1])): print(nm,'temperature from blue light alone: %d K'%Tg[Tg<=T0][np.abs(-d(L['g'],Tg[(Tg<=T0)],T0)-z).argmin()])
for T in (13500,12400,11300): print('expected red (RP) rise at %d K: %.2f'%(T,-d(L['rp'],T,T0)))
