# Gaia DR4 numbers of the control giants
import json,csv,numpy as np
from hpx import cover,ranges
from tap import tap
S=json.load(open('ctl.json')); rng=np.random.default_rng(1); S=[S[i] for i in rng.permutation(len(S))[:300]]; Q=ranges(np.concatenate([cover(r[1],r[2],1.5) for r in S]))
tap("SELECT source_id,ra,dec,phot_g_mean_mag AS g,phot_bp_mean_mag AS bp,phot_rp_mean_mag AS rp,parallax,ruwe FROM gaiadr4.gaia_source WHERE phot_g_mean_mag<17 AND ("+" OR ".join(f"source_id BETWEEN {a} AND {b}" for a,b in Q)+")",'ctl_g.csv',limit=100)
G=list(csv.DictReader(open('ctl_g.csv'))); ra=np.array([float(g['ra']) for g in G]); de=np.array([float(g['dec']) for g in G]); O=[]
for r in S:
    d=np.hypot((ra-r[1])*np.cos(np.radians(r[2])),de-r[2])*3600; i=d.argmin()
    if d[i]<.7: O.append(dict(name=r[0],id=G[i]['source_id'],ra=G[i]['ra'],dec=G[i]['dec'],g=G[i]['g'],bp=G[i]['bp'],rp=G[i]['rp'],I=r[3],V=r[4],P=r[5],amp=r[6]))
w=csv.DictWriter(open('controls.csv','w'),O[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows(O); print(len(O),np.percentile([float(o['bp'] or 0) for o in O],[5,50,95]))
