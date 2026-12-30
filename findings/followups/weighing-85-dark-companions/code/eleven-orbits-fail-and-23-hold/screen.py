# geometry of each orbit: times when the companion is in front and behind, length of an eclipse
import numpy as np
from vel import C,N
def orbit(s):
    n=N[s]; c=C[s]; f=lambda k:float(n[k] or 0); P,e,w=f('period'),f('eccentricity'),np.radians(f('arg_periastron')); Tp=936.875+f('t_periastron')
    def at(th): nu=th-w; E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2)); return Tp+(E-e*np.sin(E))*P/2/np.pi
    M=float(c['m1'] or c['m1_from_colour']); g=float(c['abs_g']); cr=float(c['bp_rp']); T=8900/(1+.62*cr); R=10**(-.2*(g-(.1 if cr>1.5 else 0)-4.67))*(5772/T)**2 if cr<1.5 else M**.95; R=min(max(R,.9*M**.9),4); K=f('semi_amplitude_primary'); q=1.0361e-7*K**3*P*(1-e*e)**1.5; m=.5
    for _ in range(300): m=(q*(M+m)**2)**(1/3)
    a=((M+m)*(P/365.25)**2)**(1/3)*215.03; return dict(P=P,eP=f('period_error'),e=e,Tfront=at(np.pi/2),Tbehind=at(3*np.pi/2),M=M,R=R,d=float(c['distance_pc']),K=K,m2=m,a=a,D=P/np.pi*np.arcsin(min(.95,R/a)))
