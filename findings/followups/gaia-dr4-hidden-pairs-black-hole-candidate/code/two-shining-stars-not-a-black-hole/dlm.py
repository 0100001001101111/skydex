# Castelli & Kurucz 2004 spectra (solar metals) and filter curves
import requests
from concurrent.futures import ThreadPoolExecutor
T=[3500,3750,4000,4250,4500,4750,5000,5500,6000,7000,8000,9000,10000,11000,12000,13000,14000,15000,16000,17000,18000,19000,20000,22000,24000,26000,28000,30000]
F={'UVW1':'XMM/OM.UVW1_filter','U':'INT/WFC.RGO_u','zg':'Palomar/ZTF.g','zr':'Palomar/ZTF.r','V':'Generic/Johnson.V','g':'PAN-STARRS/PS1.g','i':'INT/WFC.Gunn_i','BP':'GAIA/GAIA3.Gbp','G':'GAIA/GAIA3.G','RP':'GAIA/GAIA3.Grp','T':'TESS/TESS.Red','J':'2MASS/2MASS.J','H':'2MASS/2MASS.H','K':'2MASS/2MASS.Ks','W1':'WISE/WISE.W1','W2':'WISE/WISE.W2'}
def m(t):
    r=requests.get(f'https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ckp00/ckp00_{t}.fits',timeout=60); 
    if r.ok: open(f'ck/{t}.fits','wb').write(r.content)
    return t,r.status_code
def f(k):
    r=requests.get('http://svo2.cab.inta-csic.es/theory/fps/getdata.php',params=dict(format='ascii',id=F[k]),timeout=60); open(f'filt/{k}.txt','w').write(r.text); return k,r.status_code,len(r.text.splitlines())
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p: print(list(p.map(m,T))); print(list(p.map(f,F)))
