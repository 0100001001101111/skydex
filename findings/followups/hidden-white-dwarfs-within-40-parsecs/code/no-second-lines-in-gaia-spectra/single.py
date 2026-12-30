# one normal red dwarf of the measured mass: light expected in Gaia's spectra against the light seen (template 2.1)
import json
from plant import *
J={r['s']:r for r in json.load(open('plant.json'))}
for s in S:
    if ready(s) and S[s]['name']!='G 203-47':
        Y,W,v=coadd(s); mo,rel,m1,m2=orbit_rel(s,v); g,r=expect(s,m2,1); T=template(TEM['2.1']); a,e=fit(Y,W,rel,T); rng=np.random.default_rng(1); sd=max(e,np.std([fit(Y,W,rng.permutation(rel),T)[0] for _ in range(16)])); x=r/(1+r); print('%-15s one star: %.1f%% in G, %.1f%% in the spectra; seen %.1f+-%.1f%% (%.0f sigma short)'%(S[s]['name'],100*g,100*x,100*a,100*sd,(x-a)/sd))
