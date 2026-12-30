"""Plot data: light share in G (percent) against NUV excess: measured, and expected for a hidden pair of two equal dwarfs"""
import pairs as p,numpy as np
a=[];b=[]
for s in p.C.index:
    H=np.load(f'chain_{s}.npy'); m=np.median(H[:,12]); q=p.pair(s,[m/2,m/2]); a.append((100*np.median(H[:,13]),p.C.nuv_excess_mag[s])); b.append((100*q[0],q[1]))
for f,x in(('p_meas.csv',a),('p_pair.csv',b)): np.savetxt(f,x,fmt='%.3f',delimiter=',',header='share,nuv',comments='')
