"""Does the star look brighter when Gaia scans along the line to the faint source G 22.1 at 0.39 arcsec (position angle 132 deg)?"""
import pandas as pd,numpy as np
from gaia import me,med,yr,s
a=pd.read_csv('ast.csv').drop_duplicates('transit_id').set_index('transit_id'); g=s.set_index('transit_id')
f=lambda t: np.nan if not isinstance(t,str) else (lambda v: np.nanmean(v) if np.isfinite(v).any() else np.nan)(np.array([float(x) for x in t.strip('()').split(',') if x.strip()]))
g['pa']=a.scan_pos_angle.map(f).reindex(g.index); g['bl']=a.blended.reindex(g.index); g['mp']=a.multipeak.reindex(g.index)
r=g.groupby('v').agg(yr=('yr','mean'),pa=('pa','median'),bl=('bl','first'),mp=('mp','first')); r['dm']=me-med
if r.pa.abs().max()<7: r['pa']=np.degrees(r.pa)
r['al']=.39*np.cos(np.radians(r.pa-131.6)); r=r.reset_index(drop=True)
if __name__=='__main__':
    print(r.round(3).to_string())
