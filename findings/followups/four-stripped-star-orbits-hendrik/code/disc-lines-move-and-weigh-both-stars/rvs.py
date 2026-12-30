# helper: Gaia single spectra on one grid (rest frame of the star or of the companion), speeds, orbit
import csv,io,zipfile,glob,numpy as np
N={'SS406':'4253473896214500096','LS1324':'5308928058635868928','TYC6558':'5698288559376329728','TYC9028':'5873978594694452864'}
C0=299792.458; LG=np.arange(np.log(8480.),np.log(8690.),5/C0)  # 5 km/s steps
def table(s):
    b=open('ep/EPOCH_SPECTRUM_RVS.'+N[s],'rb').read(); T=[]
    if b[:2]==b'PK': z=zipfile.ZipFile(io.BytesIO(b)); T=[z.read(n).decode() for n in z.namelist() if n.endswith('.csv')]
    else: T=[b.decode()]
    out={}
    for t in T:
        L=t.splitlines(); h=L[0].split(','); iw,iF,ie,it=[h.index(k) for k in('wavelength','flux','flux_error','transit_id')]
        for l in L[1:]:
            q=l.split(',')
            if q[iF] and q[ie]: out.setdefault(q[it],[]).append((float(q[iw])*10,float(q[iF]),float(q[ie])))
    return {k:np.array(sorted(v)) for k,v in out.items()}
def speeds(s):
    d={}
    for r in csv.DictReader(open('ep/EPOCH_PARAMETERS_RVS_SINGLE.'+N[s])):
        if r['radial_velocity']: d[r['transit_id']]=(float(r['obs_time_rv'])-1802.5,float(r['radial_velocity']),float(r['radial_velocity_error']),r['rv_validity_flag']=='true',float(r['rad_vel_bary_corr'] or 0))
    return d
def smooth(y,w=241):  # broad shape: running mean over ~1200 km/s
    k=np.ones(w); m=np.isfinite(y); return np.convolve(np.where(m,y,0),k,'same')/np.maximum(np.convolve(m.astype(float),k,'same'),1)
def grid(a,v):  # spectrum a seen with speed v -> rest grid, broad shape removed
    x=np.log(a[:,0])-v/C0; y=np.interp(LG,x,a[:,1],left=np.nan,right=np.nan); e=np.interp(LG,x,a[:,2],left=np.nan,right=np.nan); m=smooth(y); return y/m-1,e/m
