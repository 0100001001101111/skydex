"""Is the small sideways motion real? Same size of motion (in errors) among sources that cannot move: quasars, stars of Leo I and M33 of the same brightness."""
import csv,numpy as np
T=(-.5104,.1258,-.7697,.1352); t=np.hypot(T[0]/T[1],T[2]/T[3]); print('star: %.1f'%t)
for f,nm in (('qso.csv','quasars'),('leo.csv','Leo I')):
    v=np.array([[float(r[k] or 'nan') for k in ('pmra','pmra_error','pmdec','pmdec_error','ruwe','phot_g_mean_mag')] for r in csv.DictReader(open(f))]); v=v[np.isfinite(v).all(1)]
    if not len(v): print(nm,'none'); continue
    c=np.median(v[:,[0,2]],0); s=np.abs(np.hypot(v[:,0]-c[0],v[:,2]-c[1])) ; k=s<6; v=v[k]; z=np.hypot((v[:,0]-c[0])/v[:,1],(v[:,2]-c[1])/v[:,3]); fac=np.median(z)/1.1774; print('%s: %d, middle motion %.2f %.2f, typical error %.2f, real errors %.2f times larger, as large as the star (%.1f): %d, larger than 5: %d; size of motion 95%% below %.2f mas/yr, star 0.92, fraction above 0.92: %.3f'%(nm,len(v),*c,np.median(v[:,1]),fac,t,(z>=t).sum(),(z>5).sum(),np.percentile(np.hypot(v[:,0]-c[0],v[:,2]-c[1]),95),(np.hypot(v[:,0]-c[0],v[:,2]-c[1])>.92).mean()))
