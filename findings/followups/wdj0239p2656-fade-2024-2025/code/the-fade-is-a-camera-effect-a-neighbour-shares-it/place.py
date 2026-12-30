import pandas as pd,numpy as np
from astropy.wcs import WCS
d=pd.read_csv('sci.csv'); o=[]
for r in d.itertuples():
    M=np.array([[r.cd11,r.cd12],[r.cd21,r.cd22]]); a,b=np.radians([39.813293-r.crval1,0]); x=np.cos(np.radians(26.935546))*np.sin(a); D=np.radians(26.935546); D0=np.radians(r.crval2); c=np.sin(D0)*np.sin(D)+np.cos(D0)*np.cos(D)*np.cos(a); xi=np.degrees(np.cos(D)*np.sin(a)/c); et=np.degrees((np.cos(D0)*np.sin(D)-np.sin(D0)*np.cos(D)*np.cos(a))/c); u=np.linalg.solve(M,[xi,et]); o.append((r.obsjd-2400000.5,r.field,r.filtercode,r.crpix1+u[0],r.crpix2+u[1],r.seeing))
o=pd.DataFrame(o,columns='mjd field band x y see'.split()); o.to_csv('place.csv',index=False); o['e']=pd.cut(o.mjd,[0,60480,60614,60660,60750,60870,61100]); print(o.groupby(['field','band','e'],observed=True)[['x','y','see']].agg(['median','std','size']).round(1).to_string())
