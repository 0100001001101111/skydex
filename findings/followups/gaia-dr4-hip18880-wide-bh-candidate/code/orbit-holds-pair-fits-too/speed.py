"""Speeds that each orbit predicts, and the two old CORAVEL speeds of HIP 18880 (mean -47.12 km/s, 314 days apart, scatter 2.42, so a difference of about 3.4 km/s)"""
from prof import *
def rvat(k,q,d,t):
    M1=S[k][1];s=solvew(q,d,M1);e=dict(d,tv=np.asarray(t,float)-2017.5);return model(q,e,M1)[1]+s[3]
def go(a):
    k,Pp=a;d,q,c=get(k);b=min((fitw(d,S[k][1],[np.r_[np.log(Pp),e,q[2:]]],P=Pp,nf=100) for e in(q[1],.6,.75)),key=lambda r:r[0]);q=b[1];o='%s P %d chi2 %+.1f speed at 2027.0 %.1f, 2028.0 %.1f, 2030.0 %.1f'%((k,Pp,b[0]-c)+tuple(rvat(k,q,d,[2027,2028,2030])))
    if k=='h18':
        t=np.arange(1985,1998,.02);v1,v2=rvat(k,q,d,t),rvat(k,q,d,t+314/365.25);x=((v1+v2)/2+47.12)**2/.6**2+(abs(v2-v1)-3.42)**2/.7**2;j=np.argmin(x);o+=' | old speeds: lowest speed in 1985-1998 %.1f, best dates from %.1f, mean %.1f, difference %.1f, chi2 %.1f'%(v1.min(),t[j],(v1[j]+v2[j])/2,v2[j]-v1[j],x[j])
    return o
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:print('\n'.join(p.map(go,[('h29',x) for x in(33,36,38,41,45,57,68)]+[('h18',x) for x in(33,34,36,38,41,45,57,68,85)],chunksize=1)))
