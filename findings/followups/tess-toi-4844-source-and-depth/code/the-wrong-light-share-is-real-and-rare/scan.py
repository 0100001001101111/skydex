"""Does the header's light share agree with the light really in the aperture?
Target light expected from its catalogue brightness, divided by the measured aperture light, against CROWDSAP."""
import pandas as pd,numpy as np,sys
def load(s):
    d=pd.read_csv('head_%d.csv'%s).dropna(subset=['tmag','crowdsap','flfrcsap','sap']); d=d[(d.sap>0)&(d.flfrcsap>.05)&(d.n>100)]
    d['exp']=10**(-.4*(d.tmag-10))*d.flfrcsap; k=(d.crowdsap>.95)&(d.tmag.between(7.5,12)); z=np.median((d.sap*d.crowdsap/d.exp)[k]); d['z']=z
    d['share']=d.exp*z/d.sap              # share of the aperture light that the catalogue brightness explains
    d['ratio']=d.share/d.crowdsap; d['sector']=s; return d
if __name__=='__main__':
    for s in [int(x) for x in sys.argv[1:]]:
        d=load(s); d=d[d.tmag<14]; print('\nSector %d: %d stars brighter than 14, zero point %.0f e/s at mag 10; log10 ratio: median %.3f, robust scatter %.3f'%(s,len(d),d.z.iloc[0],np.median(np.log10(d.ratio)),1.4826*np.median(abs(np.log10(d.ratio)-np.median(np.log10(d.ratio))))))
        h=d.crowdsap>.9; print('  header share above 0.9: %d stars; true share below 0.8 / 0.6 / 0.4 of it: %d / %d / %d'%(h.sum(),*[(h&(d.ratio<x)).sum() for x in(.8,.6,.4)]))
        print('  by camera/CCD, stars with ratio<0.6 of all:',{f'{a}/{b}':'%d/%d'%((q.ratio<.6).sum(),len(q)) for (a,b),q in d.groupby(['camera','ccd'])})
        print('  header value distribution: share of stars above .98: %.3f, above .99: %.3f, min %.3f median %.3f'%((d.crowdsap>.98).mean(),(d.crowdsap>.99).mean(),d.crowdsap.min(),d.crowdsap.median()))
