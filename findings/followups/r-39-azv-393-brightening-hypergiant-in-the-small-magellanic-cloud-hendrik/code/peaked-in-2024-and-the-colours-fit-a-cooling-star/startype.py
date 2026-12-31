"""Type of R 39 in Oct 2020 from line ratios, against supergiants of the same X-shooter programme. Clean windows for each line."""
import numpy as np
from lines import spec,vel,C
W={'HeI4471':((4467.5,4475.5),[(4458,4465),(4484.8,4494)]),'MgII4481':((4478.8,4483.8),[(4476.2,4478.2),(4484.8,4494)]),'SiII4128':((4126.6,4132.6),[(4123.6,4126),(4133.4,4138)]),'SiIII4553':((4550.6,4554.6),[(4546,4549),(4556,4563)]),'HeI4388':((4384.5,4391.5),[(4376,4383),(4394,4402)]),'HeI4144':((4140.5,4147),[(4134,4139),(4149,4152)])}
def ew(w,y,v,k):
    x=w/(1+v/C); (a,b),cs=W[k]; c=np.zeros(len(x),bool)
    for p,q in cs: c|=(x>p)&(x<q)
    m=.5*(a+b); P=np.polyfit(x[c]-m,y[c],1); r=(y[c]/np.polyval(P,x[c]-m)); 
    g=np.abs(r-np.median(r))<2.5*r.std(); P=np.polyfit(x[c][g]-m,y[c][g],1); i=(x>a)&(x<b); n=y[i]/np.polyval(P,x[i]-m); s=(y[c][g]/np.polyval(P,x[c][g]-m)).std(); d=np.median(np.diff(x[i])); return np.trapezoid(1-n,x[i]),max(s*np.sqrt((b-a)*d),.3*s*(b-a))
if __name__=='__main__':
    R=[l.split()[:2] for l in open('refs.txt')]; print('star type v',*W,'| MgII/HeI4471 SiII/SiIII'); 
    for n,t in R+[('R39','2020')]:
        w,y=spec('d/x_shootu.fits' if n=='R39' else f'd/ref_{n}.fits'); v=vel(w,y); e={k:ew(w,y,v,k) for k in W}; a,b=e['MgII4481'],e['HeI4471']; c,d=e['SiII4128'],e['SiIII4553']; f=lambda p,q:(p[0]/q[0],abs(p[0]/q[0])*np.hypot(p[1]/p[0],q[1]/q[0])); print('%-7s %-7s %4.0f '%(n,t,v),' '.join('%.3f+-%.3f'%e[k] for k in W),' %.2f+-%.2f  %.2f+-%.2f'%(*f(a,b),*f(c,d)))
