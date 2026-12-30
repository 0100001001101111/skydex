"""Width of every star (share of light in a small circle) before, during and after: is the blur only at this star?"""
import pandas as pd,numpy as np
S=126967724421337600; d=pd.read_csv('phot.csv'); d=d[d.sid.notna()&(d.field==605)]; d['sid']=d.sid.astype('int64'); d['c']=-2.5*np.log10((d['f1.5']/d['f4.0']).clip(lower=.05)); n=pd.read_csv('near.csv').set_index('source_id')
d['e']=pd.cut(d.mjd,[60480,60614,60660,60750,60870,61100],labels=['before','Nov-Dec','Jan-Mar','gap','after'])
print((d.pivot_table(index=['band','sid'],columns='e',values='c',aggfunc='median',observed=True)).round(3).to_string())
print(d.pivot_table(index='band',columns='e',values='see',aggfunc='median',observed=True))
for s in d.sid.unique(): r=n.loc[s]; print(s,'g %.2f colour %.2f sep %.0f  dx %.0f dy %.0f arcsec'%(r.g,r.bp_rp,r.sep,(r.ra-39.813293)*3600*.8915,(r.dec-26.935546)*3600))
