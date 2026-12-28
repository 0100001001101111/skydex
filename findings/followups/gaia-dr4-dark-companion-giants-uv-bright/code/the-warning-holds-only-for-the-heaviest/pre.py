"""Giants among the Gaia orbits: size ratio kappa (light-centre orbit / giant's own orbit) and reduced mass function."""
import csv,glob,numpy as np
o=[]
for fn in sorted(glob.glob('bin?.csv')):
    for r in csv.DictReader(open(fn)):
        try:
            f=lambda k:float(r[k])
            G,p=f('phot_g_mean_mag'),f('parallax');M=G+5*np.log10(p)-10
            if M>2.6 or f('parallax_error')/p>.08:continue
            P,e,K,i,a=f('period'),f('eccentricity'),f('semi_amplitude_primary'),np.radians(f('inclination')),f('semi_major_axis')
            s=abs(np.sin(i));a1=K*P/365.25*np.sqrt(1-e*e)/(2*np.pi*4.740470464)/s
            q=dict(M=M,kappa=a/(a1*(p+.03)),F=1.0361e-7*K**3*P*(1-e*e)**1.5/s**3)   # 0.03 mas: middle of the known parallax shifts
            eK=f('semi_amplitude_primary_error')/K;ei=np.radians(f('inclination_error'))/np.tan(i) if s>0 else 9
            q['ek']=q['kappa']*np.sqrt((f('semi_major_axis_error')/a)**2+eK**2+ei**2+(f('parallax_error')/p)**2);q['eF']=q['F']*3*np.hypot(eK,ei)
            r.update({k:round(v,4) for k,v in q.items()});o.append(r)
        except(ValueError,ZeroDivisionError):pass
print('giants',len(o));w=csv.DictWriter(open('g.csv','w'),o[0].keys());w.writeheader();w.writerows(o)
k,F,ek=[np.array([x[c] for x in o]) for c in('kappa','F','ek')];Pq=np.array([float(x['period']) for x in o])
print('entry-like class P 300-3000, F>=.75, kappa>=.9:',np.sum((Pq>300)&(F>=.75)&(k>=.9)),'; F>=.75',np.sum((Pq>300)&(F>=.75)));print('kappa pct',np.percentile(k,[5,25,50,75,95]).round(2),'ek median',np.median(ek),'F pct',np.percentile(F,[5,50,95,99]).round(3))
