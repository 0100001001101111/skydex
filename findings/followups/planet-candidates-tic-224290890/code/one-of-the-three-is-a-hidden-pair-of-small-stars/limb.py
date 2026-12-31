"""How much can the depth of a planet's transit change with colour? Limb-darkened star of about 4,200 K, planet and path of the entry (radius ratio 0.19, impact 0.77) and grazing ones; average over the inner part of the dip as in our measurement"""
import numpy as np
U={'g':(.92,-.08),'r':(.70,.08),'TESS':(.40,.22)}   # quadratic law, typical for a K6 dwarf (Claret tables, rounded)
x=np.linspace(-1,1,1201); X,Y=np.meshgrid(x,x); R=np.hypot(X,Y); on=R<1; mu=np.sqrt(np.clip(1-R**2,0,1))
for k,b in ((.19,.0),(.19,.77),(.21,.85),(.25,.95),(.35,1.1)):
    o=[]
    for n,(u,v) in U.items():
        I=np.where(on,1-u*(1-mu)-v*(1-mu)**2,0); d=[]
        for z in np.linspace(0,.5,6):       # places along the chord, near the middle
            d.append(I[np.hypot(X-z*np.sqrt(max((1+k)**2-b*b,0)),Y-b)<k].sum()/I.sum())
        o.append(1085.7*np.mean(d))
    print('radius ratio %.2f impact %.2f: depth g %.1f r %.1f TESS %.1f mmag; g/TESS %.2f r/TESS %.2f'%(k,b,*o,o[0]/o[2],o[1]/o[2]))
