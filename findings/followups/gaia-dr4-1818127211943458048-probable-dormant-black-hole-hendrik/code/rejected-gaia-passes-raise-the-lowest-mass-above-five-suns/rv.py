"""Speed of the star along the line of sight that each Gaia+Pan-STARRS orbit predicts (sign unknown)."""
import numpy as np
Q=np.load('d/post_all.npy');yr=np.arange(2027,2033.1,1.)
def inc(q):
    A,B,F,G=q[8],q[7],q[10],q[9];u=(A*A+B*B+F*F+G*G)/2;v=A*G-B*F;a2=u+np.sqrt(max(u*u-v*v,0));ci=v/a2;w=(np.arctan2(B-F,A+G)+np.arctan2(-B-F,A-G))/2;return np.sqrt(a2),np.degrees(np.arccos(np.clip(ci,-1,1))),w
K=[];I=[];V=[]
for q in Q:
    a,i,w=inc(q);P,e,m0=q[1],q[2],q[3];k=4.74047*2*np.pi*(a/q[6])*np.sin(np.radians(i))/P/(1-e*e)**.5
    M=2*np.pi*(yr-2017.5)/P+m0;E=M+0
    for _ in range(80):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))*.9
    nu=2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2));v=k*(np.cos(nu+w)+e*np.cos(w));K.append(k);I.append(i);V.append(v*(1 if v[0]-v[1]>0 else -1))
K,I,V=map(np.array,(K,I,V));p=lambda x:np.round(np.percentile(x,[2.5,16,50,84,97.5]),1)
print('half-range K',p(K));print('tilt',p(I),'|90-i|',p(abs(90-I)));print('change 2027-2028',p(abs(V[:,1]-V[:,0])),'2027-2029',p(abs(V[:,2]-V[:,0])),'2027-2032',p(abs(V[:,5]-V[:,0])))
t=Q[:,1]*(-Q[:,3]/2/np.pi)%Q[:,1]+2017.5
for lo in(2014,): t0=2017.5-Q[:,3]/2/np.pi*Q[:,1];t0=t0+np.round((2017.5-t0)/Q[:,1])*Q[:,1];print('closest approach',p(t0),'next',p(t0+Q[:,1]))
