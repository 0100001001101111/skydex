# NEOWISE yearly W1 and W2 of steady neighbours of J1512, same recipe as for the source
import requests,numpy as np
from wise import irsa,tab
from cadc import P
from concurrent.futures import ThreadPoolExecutor
ra,de=P['J1512']; f=lambda x:float(x) if x not in('','null') else np.nan
q=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query',params=dict(catalog='allwise_p3as_psd',spatial='cone',radius=900,radunits='arcsec',objstr=f'{ra} {de}',outfmt=1,selcols='ra,dec,w1mpro,w2mpro,cc_flags,ext_flg,nb'),timeout=60).text
S=[r for r in tab(q) if 11.9<f(r['w2mpro'])<12.8 and r['cc_flags'][:2]=='00' and r['ext_flg']=='0' and r['nb']=='1'][:10]
C=[(ra,de)]+[(f(r['ra']),f(r['dec'])) for r in S]; g=lambda c:tab(irsa('neowiser_p1bs_psd',*c,'mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,qual_frame,saa_sep'))
with ThreadPoolExecutor(6) as p: T=list(p.map(g,C))
for w in('w1','w2'):
    X=[]
    for t in T:
        M=np.array([(f(r['mjd']),f(r[w+'mpro'])) for r in t if r['qual_frame']!='0' and f(r['saa_sep'])>0]); M=M[np.isfinite(M).all(1)]; y=np.floor(2000+(M[:,0]-51544)/365.25); X.append([np.median(M[y==a,1]) if (y==a).sum()>4 else np.nan for a in range(2014,2025)])
    X=np.array(X); X-=np.nanmean(X,1)[:,None]; m=np.nanmedian(X[1:],0); print(w,'years 2014-2024; source minus its mean, corrected'); print('  J1512 ',' '.join('%+.2f'%v for v in X[0]-m)); print('  neighbours',len(X)-1,'scatter',' '.join('%.3f'%v for v in np.nanstd(X[1:]-m,axis=0)),'largest range %.2f'%max(np.nanmax(x-m)-np.nanmin(x-m) for x in X[1:]))
