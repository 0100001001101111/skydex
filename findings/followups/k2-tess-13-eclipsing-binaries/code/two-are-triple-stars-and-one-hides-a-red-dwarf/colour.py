"""Eclipse depth by colour, same window (30% of the width either side of the middle) in ASAS-SN green light and in the K2 and TESS folds of the entry"""
import pandas as pd,numpy as np
from ecl import dep,C,W
f=pd.read_csv('ent/folded.csv'); rng=np.random.default_rng(2)
for e in C:
    d=pd.read_csv('n_%s.csv'%e); d=d[d.b=='Ag']; P,T,w=float(C[e]['period_d']),float(C[e]['main_eclipse_bjd_tdb']),W[e]; o=[]
    for p in (0,float(C[e]['second_eclipse_phase'])):
        a=dep(d,T+p*P,P,w); c=np.array([dep(d,T+x*P,P,w)[0] for x in np.linspace(.1,.4,40)]); h=f[f.epic==int(e)]; y=abs((h.phase-p+.5)%1-.5)*P; g=h[y<w*.3].groupby('telescope').change_pct.mean()/-100
        o.append('%.3f +- %.3f | K2 %.3f TESS %.3f'%(a[0],np.nanstd(c),g.get('K2',np.nan),g.get('TESS',np.nan)))
    print(e,'main: green',o[0],'  second: green',o[1])
