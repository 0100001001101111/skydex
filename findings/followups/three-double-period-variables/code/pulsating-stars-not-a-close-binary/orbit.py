"""Can the star fit into an orbit of twice its main cycle? Size from Gaia DR4 distance and temperature; and speeds of the three stars"""
import csv,numpy as np
rng=np.random.default_rng(5); D={r['source_id']:r for r in csv.DictReader(open('dr4.csv'))}; AG={'4607':.06,'8588':.05,'4567':.15}; n=200000
T3={'4607':7600,'8588':8600,'4567':8900}
P={'4607':45.81353281,'8588':43.67732744,'4567':45.70470762}
for i,r in D.items():
    k=i[:4]; p,e=float(r['parallax']),float(r['parallax_error']); g=float(r['g']); mu=np.hypot(float(r['pmra']),float(r['pmdec']))
    hi=p+3*e; print('\n%s G %.2f BP-RP %.2f parallax %.3f +- %.3f mas; proper motion %.1f mas/yr'%(k,g,float(r['bp'])-float(r['rp']),p,e,mu))
    for nm,x in (('measured',p),('3 sigma nearer',hi)):
        if x<=0: print('  ',nm,': no distance'); continue
        M=g-AG[k]+5*np.log10(x)-10; out=[]
        for T in (T3[k]-800,T3[k],T3[k]+1500): out.append(10**(-.4*(M-4.67))**1 and np.sqrt(10**(-.4*(M-4.67)))*(5772/T)**2)
        print('   %s: distance %.1f kpc, M_G %.2f, radius %.2f (%.2f to %.2f) Sun, speed across the sky %.0f km/s'%(nm,1/x,M,out[1],out[2],out[0],4.74*mu/x))
        # mean density needed to fit a Roche lobe: P = 0.35 d * sqrt(1/density) for lobe filling star (Eggleton 1983)
        Pd=2*P[k]/1440
        for m in (.2,.5,1.5):
            rm=(m*(Pd/.35)**2)**(1/3); print('      largest radius for a %.1f Sun star in a %.1f min orbit: %.2f Sun'%(m,2*P[k],rm))
