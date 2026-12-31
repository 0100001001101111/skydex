"""Could the faint stars that Gaia lacks be the source? Compares with the entry's two measured places of the missing light. python3 place.py"""
import csv,numpy as np
S=[list(map(float,r)) for r in list(csv.reader(open('field_stars.csv')))[1:]]; G=[(float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag'])) for r in csv.DictReader(open('d/dr4.csv')) if r['phot_g_mean_mag']]
gx=np.array([((a-290.189179)*3600*np.cos(np.radians(37.790937)),(b-37.790937)*3600,m) for a,b,m in G]); print('Gaia DR4 within 16.6 arcsec:',len(G))
for e,n,v,i in sorted(S,key=lambda s:np.hypot(s[0],s[1])):
    r=np.hypot(e,n)
    if r<.1 or r>16 or min(v,i)>6.23: continue
    k=np.hypot(gx[:,0]-e,gx[:,1]-n); g='G %.2f'%gx[k.argmin(),2] if k.min()<.35 else 'not in Gaia DR4'
    d1=np.hypot((e+.58)/.23,(n-.14)/.29); d2=np.hypot((e+.32)/.18,(n-.10)/.18); q=10**(-.4*min(v,i)); print('%.2f arcsec (%.2f E %.2f N) F606W +%.2f F814W +%.2f, %s | from the missing light: %.1f and %.1f errors | must lose %.0f%% (F814W) to %.0f%% (F606W) of its light'%(r,e,n,v,i,g,d1,d2,100*.0032*(1)/10**(-.4*i),100*.0032/10**(-.4*v)))
print('the target itself: %.1f and %.1f errors'%(np.hypot(.58/.23,.14/.29),np.hypot(.32/.18,.10/.18)))
