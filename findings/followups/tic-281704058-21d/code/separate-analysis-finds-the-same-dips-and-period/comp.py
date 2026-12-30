"""Comparison stars: TESS Input Catalog stars within 0.7 degrees, as bright as the target, without a bright neighbour"""
import json,urllib.parse,urllib.request,numpy as np,pandas as pd
RA,DEC=10.721773,-56.898727
q=dict(service='Mast.Catalogs.Tic.Cone',format='json',pagesize=20000,page=1,params=dict(ra=RA,dec=DEC,radius=.7))
d=pd.DataFrame(json.loads(urllib.request.urlopen('https://mast.stsci.edu/api/v0/invoke',urllib.parse.urlencode({'request':json.dumps(q)}).encode(),timeout=100).read())['data'])
d=d[d.objType=='STAR']; d['x']=(d.ra-RA)*np.cos(np.radians(DEC)); 
c=d[(d.Tmag.between(8.9,10.6))&(d.ID.astype(str)!='281704058')].copy()
def blend(r): s=np.hypot((d.ra-r.ra)*np.cos(np.radians(r.dec)),d.dec-r.dec)*3600; m=(s>1)&(s<63); return (10**(-.4*(d.Tmag[m]-r.Tmag))).sum()
c['blend']=[blend(r) for r in c.itertuples()]; c['dT']=(c.Tmag-9.785).abs()
c=c.sort_values('dT'); print(c[['ID','ra','dec','Tmag','Teff','rad','pmRA','pmDEC','blend','dstArcSec']].round(4).to_string())
c[['ID','ra','dec','Tmag','Teff','rad','pmRA','pmDEC','blend','dstArcSec']].to_csv('comp_all.csv',index=False)
