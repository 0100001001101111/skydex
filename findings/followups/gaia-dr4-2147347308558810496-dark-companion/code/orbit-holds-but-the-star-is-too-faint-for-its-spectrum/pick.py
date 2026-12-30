"""Reference stars from sd.csv: same colour, not chosen by their metals, only by how bright they really are (parallax). -> refs.csv"""
import pandas as pd,numpy as np,requests,io
d=pd.read_csv('sd.csv',comment='#'); d=d[(d.flag_bad.astype(str)=='False')&(d.fe_h>-9)].drop_duplicates('gaia_dr3_source_id')
d['x']=d.g_mag+5*np.log10(d.plx/100)-2.5*d.ebv; d=d[(d.bp_mag-d.rp_mag-1.3*d.ebv).between(1.20,1.32)]; d['x']-=d.x.median(); O=[]
for n,a,b in(('normal',-.25,.25),('mid',.5,.8),('faint',.8,1.3)): O.append(d[d.x.between(a,b)&d.snr.between(25,300)].sample(40,random_state=1).assign(kind=n))
O=pd.concat(O); ids=','.join(map(str,O.gaia_dr3_source_id)); Q=f"select gaia_dr3_source_id,snr as vsnr,spec_file,fieldid,mjd,telescope from boss_net_boss_visit where gaia_dr3_source_id in ({ids})"
r=requests.get('https://skyserver.sdss.org/dr20/SkyServerWS/SearchTools/SqlSearch',params=dict(cmd=Q,format='csv'),timeout=90); v=pd.read_csv(io.StringIO(r.text),comment='#').sort_values('vsnr').drop_duplicates('gaia_dr3_source_id',keep='last')
O.merge(v,on='gaia_dr3_source_id').to_csv('refs.csv',index=False); print(len(v),v.spec_file.head(2).tolist(),v.vsnr.describe())
