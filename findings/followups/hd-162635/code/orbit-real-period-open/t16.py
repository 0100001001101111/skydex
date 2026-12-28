"""HD 162635: the 0.448-day signal in every TESS sector"""
from ecl import *
from astropy.timeseries import LombScargle
for k,t,y in lc('246220295'):
    pass
for f in sorted(glob.glob('t/*246220295*')):
    d=fits.open(f)[1].data;q=(d['QUALITY']==0)&(d['SAP_FLUX']>0);t,y=np.array(d['TIME'][q],float),np.array(d['SAP_FLUX'][q],float);y/=np.median(y);w=int(1.5/np.median(np.diff(t)))|1;y=(y/median_filter(y,w,mode='nearest')-1)*1e6;k=abs(y)<8000;t,y=t[k],y[k];fr=np.arange(.6,12,.002);o=[]
    for _ in range(4):
        l=LombScargle(t,y);p=l.power(fr);b=fr[p.argmax()];m=l.model(t,b);o.append('%.3f d (%.0f ppm)'%(1/b,np.ptp(m)/2));y=y-m
    print(re.search(r's(\d{4})',f)[1],'points',len(t),'strongest waves:',', '.join(o),'; left-over noise %.0f'%np.std(y))
