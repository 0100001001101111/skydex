"""Distances from the period-luminosity relation: slope and level from Gaia Cepheids in the LMC (18.477 mag), metal term from the literature."""
import csv,numpy as np
from stars import S
F=float
L=np.array([(F(r['pf']),F(r['int_average_g'])-1.90*(F(r['int_average_bp'])-F(r['int_average_rp']))) for r in csv.DictReader(open('d/lmc.csv')) if r['int_average_bp'] and r['int_average_rp']])
x,y=np.log10(L[:,0])-1,L[:,1]-18.477;g=abs(y+6)<3
for _ in range(8):p=np.polyfit(x[g],y[g],1);r=y-np.polyval(p,x);s=1.48*np.median(abs(r[g]));g=abs(r)<3*s
print('LMC stars %d: W = %.3f %+.3f (log P - 1), scatter %.3f mag'%(g.sum(),p[1],p[0],s))
C={r['source_id']:r for r in csv.DictReader(open('d/cep3.csv'))}
out={}
for k,s_ in S.items():
    c=C[s_['id']];W=F(c['int_average_g'])-1.90*(F(c['int_average_bp'])-F(c['int_average_rp']));o=[]
    for fe in(0,.4):  # Milky Way minus LMC metallicity 0.4 dex times -0.25+-0.2 mag/dex
        M=p[1]+p[0]*(np.log10(s_['Pp'])-1)-.25*fe;o.append(10/10**((W-M)/5+1)*100)
    out[k]=o;print(k,'W %.3f parallax without metal term %.3f, with %.3f +- %.3f mas; Gaia with correction %.3f'%(W,*o,o[1]*.46*np.hypot(.1,.08),s_['px']))
