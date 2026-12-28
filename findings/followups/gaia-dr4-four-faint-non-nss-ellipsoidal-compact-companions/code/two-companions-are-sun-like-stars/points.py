"""Points of the plot: 4067241124914043008, Gaia G and ZTF r, with the best star model and the best compact model (offset and extra waves fitted to the shown data)"""
import sys;sys.argv=['con.py','1','ms','--wave','--more']
import con as C,numpy as np
L=C.L;W=lambda ph:np.c_[[np.ones(len(ph))]+[g(2*np.pi*k*ph) for k in(1,3) for g in(np.cos,np.sin)]].T;gr=np.linspace(-.25,.75,101)
def mod(tr):
    C.mode=tr;p=np.load(f'par_1_{tr}.npy').copy()
    if tr=='compact':p[3]=.0101;p[4:7]=-5.9
    else:
        M2=C.mms(p);a=p[9]*(1+1/np.exp(p[0]))*L.P0/50.5788/np.sin(p[1]);p[3]=np.interp(M2,C.MSM,C.MSR)/a;T2=np.interp(M2,C.MSM,C.MST);p[4:7]=[np.log((np.exp(1.43878e7/z/C.T)-1)/(np.exp(1.43878e7/z/T2)-1)) for z in(510.,620.,775.)]
    F=L.model(p[:9])[0][1];X=[];Y=[]
    for j in(1,4):
        x,y=L.GA[j];ph=((x-L.REF)/L.P0/(1+p[8])+L.PHR-p[7])%1;X.append(ph);Y.append(y-np.median(y))
    ph,y=np.concatenate(X),np.concatenate(Y);r=y+2.5*np.log10(np.interp(ph,L.pg,F));A=W(ph);u=np.ones(len(r))
    for _ in range(9):c=np.linalg.lstsq(A*u[:,None],r*u,rcond=None)[0];d=r-A@c;u=1/np.sqrt(1+(d/.03)**2)
    s=lambda q:(q+.25)%1-.25;sv=lambda n,q,v:np.savetxt(n,np.c_[q,v][np.argsort(q)],fmt='%.4f',delimiter=',',header='phase,dmag',comments='');sv(f'points_{tr}.csv',gr,-2.5*np.log10(np.interp(gr%1,L.pg,F))+W(gr)@c)
    if tr=='ms':sv('points_gaia.csv',s(X[0]),Y[0]);sv('points_ztf.csv',s(X[1]),Y[1])
mod('ms');mod('compact')
from datetime import datetime,timedelta
P=15.6211;T=895.723;k=int((4460-T)/P)+1;print('TIC 89348569, companion hidden (UTC):',*[str(datetime(2014,12,8,12)+timedelta(days=T+(k+j)*P))[:16] for j in range(6)])
