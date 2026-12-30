"""CatWISE neighbours within 4 arcmin; columns ra dec w1 w2 sep"""
import requests,io,pandas as pd,numpy as np
q="select ra,dec,w1mpro,w2mpro,pmra,pmdec from catwise_2020 where contains(point('ICRS',ra,dec),circle('ICRS',70.076173,-7.749252,0.045))=1"
d=pd.read_csv(io.StringIO(requests.get('https://irsa.ipac.caltech.edu/TAP/sync',params=dict(QUERY=q,FORMAT='csv'),timeout=80).text)); d['sep']=np.hypot((d.ra-70.076173)*np.cos(np.radians(7.749)),d.dec+7.749252)*3600; d=d.sort_values('sep'); d.to_csv('catwise.csv',index=False); print(d.head(12).round(5).to_string()); print(len(d))
