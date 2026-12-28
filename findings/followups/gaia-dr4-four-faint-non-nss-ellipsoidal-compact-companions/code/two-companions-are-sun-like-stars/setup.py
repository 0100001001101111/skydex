"""Makes nss.csv, entry.csv and g4 helper values for the shared fitting code: orbit from the speeds (orb.csv), sharpened with the Gaia double wave"""
import csv,numpy as np
from scipy.optimize import minimize_scalar
O={r['source_id']:r for r in csv.DictReader(open('orb.csv'))};w=csv.writer(open('nss.csv','w'));w.writerow('source_id,period,period_error,t_periastron,eccentricity,arg_periastron,semi_amplitude_primary,semi_amplitude_primary_error'.split(','))
for i,o in O.items():
    R=[r for r in csv.DictReader(open(f'ep/{i}.csv')) if r['mjd'] not in('','nan') and float(r['g_flux'] or 0)>0];t=np.array([float(r['mjd']) for r in R])-56999.5;y=-2.5*np.log10([float(r['g_flux']) for r in R]);y-=np.median(y);k=abs(y)<.3;t,y=t[k],y[k];P0,T0=float(o['P']),float(o['T0']);b=(9e9,)
    for P in P0*(1+np.linspace(-.006,.006,601)):
        x=4*np.pi*(t-900)/P;A=np.c_[np.ones(len(t)),np.cos(x),np.sin(x),np.cos(x/2),np.sin(x/2)];c=np.linalg.lstsq(A,y,rcond=None)[0];r=y-A@c;s=np.sum(np.minimum(r*r,(3*np.median(abs(r))*1.48)**2))
        if s<b[0]:b=(s,P,c)
    P,c=b[1:];ph=np.arctan2(c[2],c[1])/4/np.pi;T=[900+(ph+m/2)*P for m in(-3,-2,-1,0,1,2,3)];d=[((q-T0)/P+.5)%1-.5 for q in T];j=int(np.argmin(np.abs(d)));Tm=T[j]
    # con.py uses T0 = 936.875 + t_periastron + 0.75 P for e=0, periastron angle 0
    w.writerow([i,P,2e-4*P,Tm-936.875-.75*P,0,0,o['K'],o['eK']]);print(i,'P %.4f, faintest time near giant-in-front %.3f, speeds say %+.3f of an orbit apart (error %.3f); double wave %.0f mmag, visits %d'%(P,Tm,d[j],float(o['eK'])/float(o['K'])/2/np.pi,1e3*np.hypot(*c[1:3]),len(t)))
