import csv,numpy as np
P,T0=32.39117,1575.6707
for g,n in ((5337225742754940288,'target'),):
    for b in 'g','bp','rp':
        v=np.array([(float(r[f'{b}_obs_time'])-1802.5,float(r[f'{b}_flux']),float(r[f'{b}_flux_error'])) for r in csv.DictReader(open(f'd/EPOCH_PHOTOMETRY_{g}.csv')) if r[f'{b}_flux'] and r[f'{b}_obs_time']]); v=v[np.isfinite(v).all(1)]; F=v[:,1]/np.median(v[:,1])-1; h=((v[:,0]-T0+P/2)%P-P/2)*24; h2=((v[:,0]-T0-15.8+P/2)%P-P/2)*24; q=(np.abs(h)>5)&(np.abs(h2)>9); print(b,len(v),'scatter %.4f'%(1.4826*np.median(np.abs(F[q]-np.median(F[q])))),'main',[(round(float(a),2),round(float(100*x),2),round(float(t),2)) for a,x,t in zip(h,F,v[:,0]) if abs(a)<5],'second',[(round(float(a),2),round(float(100*x),2),round(float(t),2)) for a,x,t in zip(h2,F,v[:,0]) if abs(a)<9])
