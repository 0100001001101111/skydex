"""Single passes of comparison stars: same brightness and colour, within 1.2 degrees. Clean ones and the ones Gaia also flags."""
import pandas as pd,subprocess,os,time
from concurrent.futures import ThreadPoolExecutor
a=pd.read_csv('d/nb_423270845.csv'); me=2665201037380345472; o=a[a.source_id!=me].copy(); c=a[a.source_id==me].bp_rp.iloc[0]
q=o[(o.ipd_frac_high_gof<=2)&(o.ruwe<1.2)].copy(); q['k']=(q.bp_rp-c).abs(); q=q.sort_values('k').head(40); b=o[(o.ipd_frac_high_gof>=8)].head(12)
pd.concat([q.assign(kind='clean'),b.assign(kind='flagged')]).to_csv('ctl.csv',index=False)
def g(j):
    s,t=j; f='d/%s_%s.csv'%(t,s)
    if os.path.exists(f) and os.path.getsize(f)>3000: return
    for _ in range(3):
        subprocess.run(['curl','-s','-m','200','-G','https://gea.esac.esa.int/data-server/data','--data-urlencode','RETRIEVAL_TYPE='+t,'--data-urlencode','ID=Gaia DR4 %d'%s,'--data-urlencode','RELEASE=Gaia DR4','--data-urlencode','DATA_STRUCTURE=DATAMODEL_STANDARD','--data-urlencode','FORMAT=csv','-o',f])
        if os.path.exists(f) and os.path.getsize(f)>3000: return
        time.sleep(1)
with ThreadPoolExecutor(10) as p: list(p.map(g,[(s,t) for s in pd.read_csv('ctl.csv').source_id for t in('EPOCH_ASTROMETRY',)]))
