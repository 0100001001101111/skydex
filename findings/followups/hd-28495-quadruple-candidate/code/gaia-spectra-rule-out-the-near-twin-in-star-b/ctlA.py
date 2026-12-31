"""Positive control: the same code on star A, whose own orbit moves it by 9.3 km/s (Gaia speeds)."""
from specA import *
z=0*t; ks=np.arange(-14,14.1,1); c0=fit([z],[1.]); L=np.array([c0-fit([k*S0],[1.]) for k in ks]); i=L.argmax(); a,b,c=np.polyfit(ks[i-1:i+2],L[i-1:i+2],2)
print(len(D),'spectra of A; swing from Gaia speeds %.2f'%n.semi_amplitude_primary if 'semi_amplitude_primary' in n else len(D)); print('best swing %.2f km/s, gain %.0f; opposite direction %.0f'%(-b/2/a,L[i],L[ks==-ks[i]][0]))
