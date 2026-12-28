"""HD 111406: every Gaia pass inside the deep and the shallow eclipse"""
from tri import *
d=loadt();x=np.load('x29.npy');p=etv(x[:7],d,2.9)[1];R=list(csv.DictReader(open('ep/6074860468564385664.csv')));f=np.array([[float(r[k] or 'nan') for k in('mjd','g_flux','bp_flux','rp_flux')] for r in R]);f=f[np.isfinite(f).all(1)]
F=np.genfromtxt('fold.csv',delimiter=',',names=True);t=f[:,0]-56999.5;y=2000+(t+2457000-2451545)/365.25-2017.5;ph=(((t-2300)*86400-ltt(x[:7],y,2.9)-p[0])/p[1])%1;m=np.interp(ph,F['phase'],F['ppm'],period=1)
r=(f[:,1:]/np.median(f[:,1:],0)-1)*100
T=np.round(t,2);print('rows',len(t),'separate passes (0.01 d)',len(np.unique(T)))
for lab,k in(('deep (TESS dip over 0.6%)',m<-6000),('shallow (over 0.25%)',(m>-6000)&(m<-2500)&(abs(ph-.5)<.1))):
    print(lab,k.sum(),'rows,',len(np.unique(T[k])),'separate passes,',len(np.unique(np.round(t[k]))),'separate days')
    for j in np.where(k)[0]:print('  BTJD %.4f phase %.3f G %+.2f%% BP %+.2f%% RP %+.2f%%'%(t[j],ph[j],*r[j]))
k=abs(m)<700;print('outside: scatter G %.2f BP %.2f RP %.2f %%; rows fainter than -1.2%% in G: %d of %d'%(*(1.48*np.median(abs(r[k]-np.median(r[k],0)),0)),(r[k,0]<-1.2).sum(),k.sum()))
