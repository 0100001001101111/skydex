import sys,numpy as np
from orbit import kep
PM=(-4.454465,-7.421128)
def pred(Q,yr):
    o=[]
    for q in Q:
        t=np.asarray(yr)-2017.5;X,Y=kep(t,q[1],q[2],q[3]);b=q[7:16]
        o.append(np.r_[b[0]+(b[3]-PM[0])*t+b[5]*X+b[7]*Y,b[1]+(b[4]-PM[1])*t+b[6]*X+b[8]*Y])
    return np.array(o)
if __name__=='__main__':
    yr=[2000.3,2010.65,2011.6,2012.5,2013.5,2018.6,2019.6,2020.6,2021.6,2022.6,2023.6,2024.6,2025.5]
    for tag in sys.argv[1:]:
        O=pred(np.load(f'd/post_{tag}.npy')[:1500],yr);n=len(yr)
        for l,B in(('east',O[:,:n]),('north',O[:,n:])):
            print(tag,l,' '.join('%.1f:%+.0f(%+.0f,%+.0f)'%(y-2000,*np.percentile(B[:,i],[50,2.5,97.5])) for i,y in enumerate(yr)))
