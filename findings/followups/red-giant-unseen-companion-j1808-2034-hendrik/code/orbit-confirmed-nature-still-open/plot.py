# ZTF g over the orbit, averaged in 20 steps, with the best dark and pair models
import sys,numpy as np
import weigh as W
from waves import ztf,off,rob
t,m,f=ztf('zt/target.csv')['zg']; w=2*np.pi*t/W.P; p,_,_,r=rob(np.c_[np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w),off((t,m,f))],m); z=m-off((t,m,f))@p[4:]
C=np.load('w_two_full.npy'); ph=((t-W.T0)/W.P+.5+C[C[:,6].argmax(),5])%1   # ZTF phase shift of the best fit
c=np.angle(p[2]+1j*p[3])/2/2/np.pi; k=np.floor(ph*20)
o=open('p_g.csv','w'); o.write('phase,mag\n')
for q in range(20): o.write('%.3f,%.4f\n'%((q+.5)/20,np.median(z[k==q])))
o.close()
for md in('dark','two'):
    C=np.load(f'w_{md}_full.npy'); b=C[C[:,6].argmax()]; W.mode=md; W.NC={'dark':0,'two':2}[md]; H,*_=W.bands(b[:6],('zg','zr','zr')); y=-2.5*np.log10(np.r_[H[0],H[0][-2::-1]]); g=np.linspace(0,1,61); v=np.interp(g,W.pg,y); v-=np.interp(np.linspace(0,1,400,endpoint=False),W.pg,y).mean(); open(f'p_{md}.csv','w').write('phase,mag\n'+''.join('%.4f,%.4f\n'%a for a in zip(g,v)))
