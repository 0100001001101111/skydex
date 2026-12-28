"""How well is the period fixed, and how does the companion mass change with it?"""
from raw import *
z=lambda k:-float(G[S[k][0]]['tentative_parallax_bias'])
def at(a):
    k,p,ja=a;d=load(k);b=None
    for e in(.1,.3,.5,.65,.8):
        for f in np.arange(0,1,.125):
            r=least_squares(lambda x:lin((p/365.25,min(max(x[0],0),.95),x[1]),d,ja)[2],[e,f*p/365.25],bounds=([0,-60],[.95,60]),x_scale=[.05,.1],max_nfev=40)
            if b is None or 2*r.cost<b[0]:b=(2*r.cost,r.x)
    q=(p/365.25,*b[1]);_,x,_=lin(q,d,ja);a0,_=size(x);f=(a0/(x[4]+z(k)))**3/q[0]**2;return p,b[0],q[1],a0,x[4]+z(k),m2(f,S[k][1]),m2(f,.54)
if __name__=='__main__':
    PP=[950,1000,1050,1100,1125,1150,1175,1200,1225,1250,1300,1350,1400,1500,1600,1800,2100,2500,3200,4500]
    for k,ja in(('4274',0.),('3123',.045)):
        with Pool(8) as p:R=p.map(at,[(k,x,ja) for x in PP],chunksize=1)
        c=min(r[1] for r in R);print(k);[print('   P %d chi2 %+.1f e %.2f size %.2f parallax %.3f companion %.2f (star of 0.54: %.2f)'%(r[0],r[1]-c,*r[2:])) for r in R]
        open(f'pts_{k}.csv','w').write('P,chi2\n'+'\n'.join('%d,%.1f'%(r[0],r[1]-c) for r in R if r[1]-c<120)+'\n')
