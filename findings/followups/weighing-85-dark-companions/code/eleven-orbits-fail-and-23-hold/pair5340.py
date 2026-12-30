# could two normal stars be the 13.1 day companion of 5340036987808434560? wobble seen/needed for one star and for two equal stars, against 0.93-1.15 seen
import csv,numpy as np
c={r['gaia_dr4']:r for r in csv.DictReader(open('src/c85.csv'))}['5340036987808434560']; M=np.array(sorted((float(r['mass']),float(r['abs_g'])) for r in csv.DictReader(open('src/main_sequence.csv')) if r['abs_g']))
G=float(c['abs_g']); P=13.1027; K=43.8; e=.15; A=lambda m:np.interp(m,M[:,0],M[:,1])
print('star absolute G',G,'colour mass',c['m1_from_colour'])
for m1 in(.34,.37,.40,.55):
    q=1.0361e-7*K**3*P*(1-e*e)**1.5; m=.5
    for _ in range(300): m=(q*(m1+m)**2)**(1/3)
    for n in(1,2):
        x=10**(-.4*(A(m/n)-G))*n; b=min(x,.98); f=b # share of all light
        print('star %.2f companion %.2f as %d star(s): light %.2f of the total, seen/needed %.2f'%(m1,m,n,f,1-f*(m1+m)/m))
