"""Controls: which pair of stars could do the job of three; planted spectra; halves of the data."""
from run1 import *
from multiprocessing import Pool
p=np.load('fit_e.npz')['p']; v=vel(p,t)
def pair(keep):
    nb=len(keep); N=sp.block_diag([(H.T@H)*30.+sp.eye(NG)*.05]*nb).tocsc(); b=np.zeros(NG*nb); yy=0
    for j,d in enumerate(D):
        A=sp.hstack([interp(d[1]-v[q,j]) for q in keep]).tocsr(); y=d[2]-1; Q=QS[j]; w=1/SG[j]**2; y1=y-Q@(Q.T@y); N=N+w*(A.T@A); b+=w*(A.T@y1); yy+=w*(y1@y1)
    return yy-b@splu(N.tocsc()).solve(b)
r_,Tm=solve(p,1,full=True)
def plant(s):
    r=np.random.default_rng(s); q=r.permutation(len(D)); Y=[]
    for j,d in enumerate(D):
        m=(interp(d[1]-v[0,j])+p[12]*interp(d[1]-v[1,j])+p[13]*interp(d[1]-v[2,j]))@Tm; k=q[j]; Y.append(1+m+np.interp(d[1],D[k][1],r_[k]*SG[k]))
    return run(1,False,p+r.normal(0,1,14)*np.array([.3,.3,2,3,.01,.01,.3,.3,.00005,.01,.005,.005,.02,.02]),Y=Y)[0]
def half(a): i=np.arange(len(D)); u={'odd':i%2==1,'even':i%2==0,'first':i<30,'second':i>=30}[a]; return run(1,True,p,use=u)[0]
if __name__=='__main__':
    c=pair((0,1,2)); print('chi2 three stars %.0f; without A +%.0f, without B +%.0f, without C +%.0f'%(c,pair((1,2))-c,pair((0,2))-c,pair((0,1))-c))
    with Pool(9) as P: X=np.array(P.map(plant,range(27))); Y=P.map(half,['odd','even','first','second'])
    print('planted:'); 
    for i in (0,1,2,6,7,8): print('%5s true %.4f found %.4f +- %.4f'%(NM[i],p[i],X[:,i].mean(),X[:,i].std()))
    for n_,y in zip(['odd','even','first','second'],Y): print(n_,'KA %.2f KBC %.2f P %.1f KB %.2f KC %.2f Pin %.5f strengths %.2f %.2f'%tuple(y[[0,1,2,6,7,8,12,13]]))
