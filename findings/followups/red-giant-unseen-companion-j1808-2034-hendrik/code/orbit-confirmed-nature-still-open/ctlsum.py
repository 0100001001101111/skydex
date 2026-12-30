# controls with well measured waves only: how unusual is our star?
import json,numpy as np
from waves import *
R=json.load(open('waves.json')); T=fit(gaia('ep/EPOCH_PHOTOMETRY.'+S),52.068); Z=fit(ztf('zt/target.csv'),52.068)
for k,e,a,v,lab,mx in(('r','er','a',ratio(T,'bp','rp'),'Gaia BP/RP',.12),('zr','zer','za',ratio(Z,'zg','zr'),'ZTF g/r',.12),('r','er','a',ratio(T,'bp','rp'),'Gaia BP/RP, best measured',.07),('zr','zer','za',ratio(Z,'zg','zr'),'ZTF g/r, best measured',.065)):
    G=[o for o in R if k in o and np.isfinite(o[k]) and o[e]<mx and o[a]>.05]; x=np.array([o[k] for o in G]); er=np.array([o[e] for o in G]); m=np.median(x); s=1.4826*np.median(abs(x-m)); print('%s: our star %.3f +- %.3f | %d controls, middle %.3f, scatter %.3f, their errors %.3f | as low as ours: %d'%(lab,*v,len(x),m,s,np.median(er),(x<=v[0]).sum()))
