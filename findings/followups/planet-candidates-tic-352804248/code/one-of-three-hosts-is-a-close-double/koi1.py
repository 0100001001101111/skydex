import pandas as pd,numpy as np,io,subprocess
L=[l for l in open('d/f8.tsv') if not l.startswith('#') and l.strip()]; h=L[0].rstrip('\n').split('\t'); a=pd.DataFrame([dict(zip(h,l.rstrip('\n').split('\t'))) for l in L[3:]]).map(lambda x:x.strip())
for c in a.columns:
    if c not in('m_KOI','corr','f_KIC2'): a[c]=pd.to_numeric(a[c],errors='coerce')
v=[c for c in a.columns if c.startswith('D')]; a['dm']=a[[c for c in ('DLP600','Dimag','D692nm','DF775W','DF555W','D880nm') if c in a]].bfill(axis=1).iloc[:,0]
k=pd.read_csv('d/koi.csv').drop_duplicates('kepid').set_index('kepid'); a=a.join(k,on='KIC1'); near=a.sort_values('Sep').groupby('KIC1').head(1); near=near[(near.Sep<1.3)&near.dm.notna()&near.ra.notna()]; print(len(near)); near.to_csv('koi_doubles.csv',index=False)
R=near[['KIC1','ra','dec']].values; from concurrent.futures import ThreadPoolExecutor
def q(i):
    c=' OR '.join("1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%.6f,%.6f,0.0008))"%(r[1],r[2]) for r in R[i::8]); f='d/kg_%d.csv'%i
    subprocess.run(['timeout','100','python3','-I','tap.py',f,"SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,ipd_gof_harmonic_amplitude,ipd_gof_harmonic_phase,ipd_frac_high_gof,ipd_frac_multi_peak,parallax FROM gaiadr4.gaia_source WHERE "+c],capture_output=True)
with ThreadPoolExecutor(4) as p: list(p.map(q,range(8)))
