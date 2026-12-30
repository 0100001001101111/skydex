"""Ultraviolet and optical catalogues within 18 arcmin of each giant (VizieR mirror; only -out.all returns rows there)"""
import urllib.request,io,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
P=dict(A=(349.282518,56.467514),B=(47.374561,53.750379),C=(254.328228,-43.507793),D=(165.24717,-61.602062))
CAT=dict(ig=('V/165/igapsdr1','rImag=<15.6','AB'),vp=('II/341/vphasp','rmag=<15.6','CD'),sm=('II/379/smssdr4','rPSF=<15.6','CD'))
KEEP=dict(ig='RAJ2000 DEJ2000 gmag e_gmag rImag rUmag imag Umag e_Umag saturated Hamag',vp='RAJ2000 DEJ2000 umag e_umag gmag e_gmag rmag r2mag imag cleanu cleang umagap',sm='RAICRS DEICRS uPSF e_uPSF vPSF e_vPSF gPSF rPSF iPSF zPSF')
import sys; R=int(sys.argv[2]) if len(sys.argv)>2 else 1080; ONLY=sys.argv[1].split(',') if len(sys.argv)>1 else None
def q(a):
    k,s=a; c,cut,_=CAT[k]; r,d=P[s]; u=f'https://vizier.idia.ac.za/viz-bin/asu-tsv?-source={c}&-c={r}{d:+}&-c.rs={R}&-out.max=20000&{cut}&-out.all'
    try: x=urllib.request.urlopen(u,timeout=600).read().decode()
    except Exception as e: return k,s,repr(e)[:80]
    L=[l for l in x.splitlines() if l and l[0]!='#']
    if len(L)<4: return k,s,'empty'
    d=pd.read_csv(io.StringIO('\n'.join([L[0]]+L[3:])),sep='\t',skipinitialspace=True,low_memory=False); d[[c for c in KEEP[k].split() if c in d]].to_csv(f'{k}_{s}.csv',index=False); return k,s,len(d)
if __name__=='__main__':
    with T(6) as p:
        for r in p.map(q,[(k,s) for k in CAT for s in CAT[k][2] if ONLY is None or k+s in ONLY]): print(*r,flush=True)
