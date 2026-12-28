"""Puts the speed orbit of 159946613624145408 (imp.py) in the format of the shared light-curve code (nss_lc.csv, entry.csv). Phase 0 = giant in front."""
import csv,numpy as np
z=np.load('imp.npz');P=float(z['P'])*365.25;i='159946613624145408'
T=((float(z['ph'])-np.pi/2)/2/np.pi*float(z['P'])+7.5)*365.25-1802.5   # BTJD, giant in front
w=csv.writer(open('nss_lc.csv','w'));w.writerow('source_id,period,period_error,t_periastron,eccentricity,arg_periastron,semi_amplitude_primary,semi_amplitude_primary_error'.split(','))
P2=12.3690;T2=T+round((900-T)/P)*P   # period from the light curve (dip.py)
w.writerow([i,P2,2e-4*P2,T2-936.875-.75*P2,0,0,float(z['K']),float(z['eK'])])
g=next(r for r in csv.DictReader(open('g4.csv')) if r['source_id']==i);w=csv.writer(open('entry.csv','w'));w.writerow(['gaia_dr4_source_id','K_mag','teff_sed_K','ebv']);w.writerow([i,8.983,g['teff'],float(g['ag'])/2.5])
print('P %.4f d, giant in front at BTJD %.3f'%(P,T))
V=[(float(r['vbroad']),float(r['radial_velocity'])) for r in csv.DictReader(open(f'rv_{i}.csv')) if r.get('vbroad') and r['vbroad']!='nan'];v=np.array(V)[:,0];print('line width per visit: median %.0f, 16-84%% %.0f-%.0f km/s, %d visits'%(np.median(v),*np.percentile(v,[16,84]),len(v)))
