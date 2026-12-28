"""HD 111406: fits for fixed masses of the giant, and without single data sets"""
from tri import *
def one(a):
    lab,fix,use,skip=a;d=loadt(skip=skip);z=np.load('x.npy');d['ja'],d['jv']=z[9],z[10];rng=np.random.default_rng(5);b=None
    S0=[z[:9]]+[[np.log(rng.uniform(6,16)),rng.uniform(.3,.8),rng.uniform(-6,6),rng.uniform(0,6.28),rng.uniform(0,6.28),rng.uniform(-.3,.3),rng.uniform(1,5),3.,rng.uniform(.5,1)] for _ in range(14)]
    for x in S0:
        r=fitt3(d,[x],fix=fix,use=use,nf=70)
        if b is None or r[0]<b[0]:b=r
    c,x=fitt3(d,[b[1]],fix=fix,use=use);return '%-34s '%lab+show(d,c,x)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('giant %.1f'%m,{7:m},(1,1,1),None) for m in(1.5,2.,2.5,2.9,3.5,4.5,6.,8.)]+[('giant %.1f no eclipses'%m,{7:m},(1,1,0),None) for m in(2.,2.9,4.)]+[('giant 2.9 no positions',{7:2.9,5:0.,8:1.},(0,1,1),None),('giant 2.9 no speeds',{7:2.9},(1,0,1),None),('giant 2.9 without sector 11',{7:2.9},(1,1,1),(11,)),('giant 2.9, 2019-2021 only',{7:2.9},(1,1,1),(99,100))]
    with Pool(8) as p:
        for o in p.imap(one,J,chunksize=1):print(o,flush=True)
