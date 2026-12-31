"""Which hidden star explains dips of 38 (TESS), 15 (red) and 9 (green) mmag? A K6 dwarf plus a red dwarf that loses part of its light. Colours from the Mamajek table (V for green, Rc for red, Ic for TESS: rough)"""
import numpy as np
S=open('eem.txt').read().split('\n'); H=[l for l in S if l.startswith('#SpT')][0].split(); T={}
for l in S:
    p=l.split()
    if p and p[0][0] in 'KM' and p[0].endswith('V') and len(p)>=len(H)-2 and p[0] not in T:
        d=dict(zip(H,p)); 
        try: v=float(d['Mv']); T[p[0]]=(v,v-float(d['V-Rc']),v-float(d['V-Ic']),float(d['R_Rsun']))
        except (ValueError,KeyError): pass
obs=np.array([9.2,14.8,38.2]); er=np.array([6.6,4.6,1.3+2])      # 2 mmag added for the light of neighbours in TESS
k=np.array(T['K6V'][:3])
for n in ('K7V','M0V','M1V','M2V','M3V','M3.5V','M4V','M4.5V','M5V'):
    if n not in T: continue
    f=10**(-.4*(np.array(T[n][:3])-k)); f=f/(1+f); x=np.linspace(0,1,1001); m=-2.5*np.log10(1-np.outer(x,f))*1e3; c=(((m-obs)/er)**2).sum(1); i=c.argmin(); print('%-6s share of TESS light %.3f; best: loses %.0f%% of its light, dips g %.0f r %.0f TESS %.0f mmag, chi2 %.1f'%(n,f[2],100*x[i],*m[i],c[i]))
c=((obs-38.2*np.array([.92,.96,1]))/er)**2; a=np.linspace(5,45,400); print('one dark object before the bright star: chi2 %.1f'%min((((obs-q*np.array([.92,.96,1]))/er)**2).sum() for q in a))
