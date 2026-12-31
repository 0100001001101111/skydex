"""Once- and twice-per-orbit signals fitted at 40 wrong periods (at least 10% away from the orbit and its half and double)"""
import numpy as np,tess
from concurrent.futures import ProcessPoolExecutor as PE
Z=[x for x in np.linspace(1.9,6.2,60) if abs(x/tess.P-1)>.1]
def job(s): L=tess.lc(s); return np.array([tess.fit(L,Pp=x)[0] for x in Z])
if __name__=='__main__':
    with PE(9) as ex: W=np.array(list(ex.map(job,[7,8,34,35,61,88,109,110,111]))).mean(0)
    a,b=np.hypot(W[:,0],W[:,1]),np.hypot(W[:,2],W[:,3]); m=np.loadtxt('harm.txt')[:,0]; A,B=np.hypot(*m[:2]),np.hypot(*m[2:4])
    print('%d wrong periods: once %.2f median, %.2f max, %d of them reach the measured %.2f; twice %.2f median, %.2f max, %d reach %.2f'%(len(Z),np.median(a),a.max(),(a>=A).sum(),A,np.median(b),b.max(),(b>=B).sum(),B))
    print([(round(x,2),round(y,2)) for x,y in zip(Z,a) if y>.5])
