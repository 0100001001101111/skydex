"""How far the TESS date (never used in fit.py) lies from the date the ASAS-SN fit gives for the same cycle"""
import pandas as pd,numpy as np
F=pd.read_csv('fit.csv');C=pd.read_csv('ent/rg_catalog.csv')
n=np.round((C.tess_mid_bjd-F.mid)/F.period); d=C.tess_mid_bjd-F.mid-n*F.period; e=np.hypot(F.mid_err,n*F.period_err)
o=pd.DataFrame(dict(no=F.no,name=F.name,cycles=n.astype(int),tess_minus_asassn_d=d,err=e,length=F.length,one_side=C.no.isin([1,2,5]),n_ecl=F.n_ecl)); o.to_csv('oc.csv',index=False); print(o.round(3).to_string(index=False))
