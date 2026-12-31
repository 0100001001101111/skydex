"""What a new observation would show in each case."""
import numpy as np
from light import L
F=.48; M3=.806; p,t=L(F),L(M3); T=2*p+t; print('K dwarf case: one pair star as share of all light: '+', '.join('%s %.3f'%(n,p[i]/T[i]) for i,n in ((1,'BP'),(0,'G'),(2,'RP'),(8,'TESS'),(3,'J'),(5,'K')))); print('eclipse in J / in BP: %.1f ; in dark case about 1'%((p[3]/T[3])/(p[1]/T[1])))
yr=365.25; e=.345
for n,mi,m3 in (('K',.48,.806),('dark',.72,1.21)):
    M=2*mi+m3; a=M**(1/3)*(144.98/yr)**(2/3); v=29.78*a/(144.98/yr)/np.sqrt(1-e*e); ai=(2*mi)**(1/3)*(4.534/yr)**(2/3); print(n,'outer speed swing (half): third %.1f km/s, pair %.1f km/s; each pair star +-%.0f km/s every 4.53 d'%(v*2*mi/M,v*m3/M,29.78*ai/(4.534/yr)/2))
