"""Gaia DR4 spectra of TIC 467407928 (17 visits): does the line pattern change like two equal stars on a 64.78-day orbit, or one star on 32.39 days?
Common rest spectrum (smooth curve) for both stars; free: speed swing K, eccentricity terms off (circular), system speed."""
import csv,glob,numpy as np
S='5337225742754940288'; C0=299792.458; T0=1575.6707
info={r['transit_id']:(float(r['obs_time_rv'])-1802.5,float(r['rad_vel_bary_corr'] or 0)) for r in csv.DictReader(open(f'd/EPOCH_PARAMETERS_RVS_SINGLE_{S}.csv')) if r['obs_time_rv']}
V=[]
for f in sorted(glob.glob(f'd/sp_{S}/*.csv')):
    R=list(csv.DictReader(open(f))); tr=R[0]['transit_id']; a=np.array([(float(r['wavelength'])*10,float(r['flux']),float(r['flux_error'])) for r in R if r['flux'] and r['flux_error']]); a=a[np.isfinite(a).all(1)&(a[:,2]>0)]; V.append((info[tr][0],info[tr][1],a))
V.sort(key=lambda v:v[0])
if __name__=='__main__':
    for t,b,a in V: print('%.2f bary %.1f phase64 %.3f phase32 %.3f snr %.0f n %d'%(t,b,((t-T0)/64.78234)%1,((t-T0)/32.39117)%1,np.median(a[:,1]/a[:,2]),len(a)))
    # mean spectrum text
    g=np.arange(8465,8700,6.); m=[np.average(np.concatenate([a[np.abs(a[:,0]-x)<3,1] for _,_,a in V])) for x in g]; print([(int(x),round(float(y),2)) for x,y in zip(g,m)])
