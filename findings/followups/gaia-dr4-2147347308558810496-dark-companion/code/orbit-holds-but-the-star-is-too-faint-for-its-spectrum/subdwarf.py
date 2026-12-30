"""Can the metal estimates be trusted for a real subdwarf? Same-colour stars in SDSS DR20 with a parallax good to 5% (sd.csv)."""
import pandas as pd,numpy as np
d=pd.read_csv('sd.csv',comment='#'); d=d[(d.flag_bad.astype(str)=='False')&(d.fe_h>-9)&(d.zgr_fe_h>-9)&(d.zgr_plx>0)].drop_duplicates('gaia_dr3_source_id')
d['M']=d.g_mag+5*np.log10(d.plx/100)-2.5*d.ebv; d['c']=d.bp_mag-d.rp_mag-1.3*d.ebv
b=d.c.between(1.20,1.32); d=d[b]; m0=d.M.median(); print('stars',len(d),'median brightness %.2f'%m0)
d['x']=d.M-m0; d['r']=d.zgr_plx/d.plx
for n,k in [('normal +-0.3',abs(d.x)<.3),('fainter 0.5-0.8',d.x.between(.5,.8)),('fainter 0.8-1.3',d.x.between(.8,1.3))]:
    for m,q in [('all',d.g_mag>0),('G 16.3-17.3',d.g_mag>16.3)]:
        g=d[k&q]
        if len(g)<3: print(n,m,len(g)); continue
        p=lambda v:'%.2f (%.2f to %.2f)'%tuple(np.percentile(v,[50,16,84]))
        print(f'{n:16s} {m:12s} n {len(g):5d} SDSS metals {p(g.fe_h)} Gaia-spectrum metals {p(g.zgr_fe_h)} guessed/true parallax {p(g.r)}  | SDSS>-0.47: {(g.fe_h>-.47).mean():.2f} Gaia>-0.26: {(g.zgr_fe_h>-.26).mean():.2f} ratio<0.75: {(g.r<.75).mean():.3f} both Gaia: {((g.zgr_fe_h>-.26)&(g.r<.75)).mean():.3f}')
lo=d[(d.zgr_fe_h.between(-.36,.04))]; print('stars with Gaia-spectrum metals like this one',len(lo),'share fainter by >0.8: %.4f'%(lo.x>.8).mean())
