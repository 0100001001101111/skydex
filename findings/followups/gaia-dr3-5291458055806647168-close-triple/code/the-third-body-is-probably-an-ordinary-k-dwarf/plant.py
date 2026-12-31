"""Wobbles of known size planted in passes with the star's own noise; do they come back? And how often would the dark-body size look as small as seen?"""
import numpy as np,both as B
q=np.load('both.npy'); v,inc=q[:9],q[9]; x,z=B.Q.path3(v); z=z*np.cos(np.radians(inc)); s,c=B.S.s,B.S.c; p,C,r=B.ga(v,inc,full=True); w=1/np.hypot(B.S.d['s'],.03); u=p[5:7]/np.hypot(*p[5:7]); g=np.random.default_rng(1); Y=np.c_[B.X0,x*s-z*c,x*c+z*s]; base=Y[:,:5]@p[:5]
for a in (0,.356,.40,.417,.439,.46):
    o=[]
    for i in range(3000): B.S.yy=base+a*(Y[:,5:]@u)+g.permutation(r)/w; o.append(np.hypot(*B.S.wls(Y,w)[0][5:7]))
    print('planted %.3f: found %.3f +- %.3f; as small as 0.356 or smaller in %.4f'%(a,np.mean(o),np.std(o),np.mean(np.array(o)<=.356)))
h=[ ]; B.S.yy=B.yy
for k in (B.S.b<np.median(B.S.b),B.S.b>=np.median(B.S.b)): A=Y[k]*w[k,None]; Ci=np.linalg.inv(A.T@A); t=Ci@(A.T@(B.yy[k]*w[k])); h.append('%.3f +- %.3f'%(np.hypot(*t[5:7]),Ci[5,5]**.5))
print('first and second half of the passes:',h)
