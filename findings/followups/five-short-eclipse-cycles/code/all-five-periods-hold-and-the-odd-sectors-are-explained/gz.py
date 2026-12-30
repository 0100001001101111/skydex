"""Gaia DR4 epoch photometry of the five stars and their neighbours; ZTF light curve and exposure list of the northern star"""
import requests
from concurrent.futures import ThreadPoolExecutor
G=[l.split()[0] for l in open('stars.txt')]
def g(s):
    for _ in range(3):
        try:
            x=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID='Gaia DR4 '+s),timeout=90)
            if x.ok and len(x.content)>300: open(f'ep/g_{s[:4]}.csv','wb').write(x.content); return s,len(x.content)
        except Exception: pass
    return s,'failed'
def z(_):
    x=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params=dict(POS='CIRCLE 290.516493 42.259043 0.0006',FORMAT='csv'),timeout=100); open('ep/z_2101.csv','wb').write(x.content)
    y=requests.get('https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS=290.516493,42.259043&ct=csv&COLUMNS=obsjd,filtercode,field,ccdid,qid,maglimit,seeing,infobits,exptime,filefracday',timeout=100); open('ep/m_2101.csv','wb').write(y.content); return 'ztf',x.text.count('\n'),y.text.count('\n')
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p: a=[p.submit(g,s) for s in G]+[p.submit(z,0)]; [print(b.result()) for b in a]
