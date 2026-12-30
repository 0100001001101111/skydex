# NEOWISE and AllWISE visits: yearly means of W1 and W2; ZTF light curves
import requests,io,csv,numpy as np
from cadc import P
from concurrent.futures import ThreadPoolExecutor
def irsa(cat,ra,de,cols):
    for _ in range(2):
        try: return requests.get('https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query',params=dict(catalog=cat,spatial='cone',radius=2.5,radunits='arcsec',objstr=f'{ra} {de}',outfmt=1,selcols=cols),timeout=50).text
        except Exception as e: x=repr(e)
    return x
def tab(s):
    L=[l for l in s.splitlines() if l and l[0]!='\\']; H=[l for l in L if l[0]=='|']
    if not H: return []
    b=[i for i,c in enumerate(H[0]) if c=='|']; h=[H[0][a+1:c].strip() for a,c in zip(b,b[1:])]; return [dict(zip(h,[l[a:c].strip() for a,c in zip(b,b[1:])])) for l in L if l[0]!='|']
def go(k):
    ra,de=P[k]; a=tab(irsa('neowiser_p1bs_psd',ra,de,'mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,qual_frame,qi_fact,saa_sep,moon_masked,cc_flags')); b=tab(irsa('allwise_p3as_mep',ra,de,'mjd,w1mpro_ep,w1sigmpro_ep,w2mpro_ep,w2sigmpro_ep'))
    try: z=list(csv.DictReader(io.StringIO(requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params=dict(POS=f'CIRCLE {ra} {de} 0.0005',BANDNAME='g,r',FORMAT='CSV',BAD_CATFLAGS_MASK=32768),timeout=60).text)))
    except Exception as e: z=[]
    return k,a,b,z
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p:
        for k,a,b,z in p.map(go,P):
            print(k,'NEOWISE',len(a),'AllWISE',len(b),'ZTF',len(z)); f=lambda x:float(x) if x not in('','null') else np.nan
            for w in('w1','w2'):
                M=[(f(r['mjd']),f(r[w+'mpro']),f(r[w+'sigmpro'])) for r in a if r['qual_frame']!='0' and f(r['saa_sep'])>0]+[(f(r['mjd']),f(r[w+'mpro_ep']),f(r[w+'sigmpro_ep'])) for r in b]; M=np.array([m for m in M if np.isfinite(m).all()])
                if not len(M): continue
                o=[]; g=np.round(M[:,0]/182.6)
                for q in np.unique(g):
                    s=M[g==q]; fl=10**(-.4*(s[:,1]-15)); e=fl*s[:,2]/1.086; W=1/e**2
                    if len(s)>4: m=(fl*W).sum()/W.sum(); o.append((2000+(s[:,0].mean()-51544)/365.25,15-2.5*np.log10(np.median(fl)),1.086*max(W.sum()**-.5,fl.std()/len(s)**.5)/m))
                o=np.array(o)
                if len(o): d=o[:,1]-np.average(o[:,1],weights=1/o[:,2]**2); print('  ',w,'chi2 %.0f for %d'%(((d/o[:,2])**2).sum(),len(o)-1),' '.join('%.1f:%.2f+-%.2f'%tuple(x) for x in o))
            for band in('zg','zr'):
                s=np.array([(float(r['mjd']),float(r['mag']),float(r['magerr'])) for r in z if r.get('filtercode')==band and r['catflags']=='0'])
                if len(s): y=np.floor((s[:,0]-58119)/365.25); print('  ',band,len(s),' '.join('%d:%.2f(%.2f)'%(2018+q,np.median(s[y==q,1]),s[y==q,1].std()) for q in np.unique(y)))
