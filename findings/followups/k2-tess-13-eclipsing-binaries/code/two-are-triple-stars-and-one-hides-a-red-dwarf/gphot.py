"""Eclipse depth in Gaia BP, G and RP: passes within 30% of the eclipse width of mid-eclipse against all passes outside"""
import pandas as pd,numpy as np
C=pd.read_csv('ent/catalog.csv'); W=pd.read_csv('ent/targets.csv').set_index('epic').width_guess_h/24
for r in C.itertuples():
    d=pd.read_csv('gp/%s_phot.csv'%r.epic)
    for nm,p in (('main',0),('second',r.second_eclipse_phase)):
        s=[]; 
        for b in ('bp','g','rp'):
            t=pd.to_numeric(d[b+'_obs_time'],errors='coerce') if b!='g' else d.g_obs_time.map(lambda x:np.mean([float(q) for q in str(x).strip('()[]').split(',') if q.strip() not in('nan','NaN','null','')]) if str(x)!='nan' else np.nan)
            m=pd.to_numeric(d[b+'_mag'],errors='coerce') if b!='g' else d.g_mag.map(lambda x:np.nanmedian([float(q) for q in str(x).strip('()[]').split(',') if q.strip() not in('null','')]) if str(x)!='nan' else np.nan)
            x=((t+2455197.5-r.main_eclipse_bjd_tdb)/r.period_d-p+.5)%1*r.period_d-r.period_d/2; o=m[abs(x)>W[r.epic]*1.2]; q=m[abs(x)<W[r.epic]*.3]; q=q[q.notna()]
            s.append('%s %s (scatter %.4f)'%(b,' '.join('%+.3f'%(a-o.median()) for a in q),1.4826*np.nanmedian(abs(o-o.median()))))
        print(r.epic,nm,'|',' | '.join(s))
