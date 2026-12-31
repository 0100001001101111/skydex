from per import *
o,g=scan('d/ztf.csv',245.29,39.77572); used=[]
for it in range(6):
    G=np.array([gain(o,1/x)[0] for x in FR]); P=1/FR[G.argmax()]; a=gain(o,P)[1]; print('step %d: P %.2f d gain %.0f'%(it+1,P,G.max()),{k:'%.3f+-%.3f'%(v[0],v[2]) for k,v in a.items()}); n=[]
    for f,t,y,e,Q in o: S=np.c_[np.sin(2*np.pi*t/P),np.cos(2*np.pi*t/P)]/e[:,None]; S=S-Q@(Q.T@S); q=np.linalg.qr(S)[0]; n.append((f,t,y-q@(q.T@y),e,np.c_[Q,q]))
    o=n
