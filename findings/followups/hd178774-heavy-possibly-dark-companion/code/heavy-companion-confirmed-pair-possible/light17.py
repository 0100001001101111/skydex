"""HD 178774: companion mass for different star masses, parallax choices and light"""
from grif import *
def go(a):
    lab,M1,z,beta=a;d,q=prep('h17')
    if z is not None:d['zp']=z
    c,q=gfit(d,M1,[q],beta=beta,use=False);o=[]
    for n in(1.,9.):
        for s in(-1,1):
            f=lambda m:gfit(d,M1,[q],M2=m,beta=beta,use=False)[0]-c-n;m=q[6]
            while f(m)<0 and abs(m-q[6])<2:m+=s*.05
            o.append(brentq(f,min(m,m-s*.05),max(m,m-s*.05),xtol=.003))
    s=solve(q,d,M1,beta);return '%-26s chi2 %.1f P %.0f d e %.3f tilt %.1f K %.2f parallax %.3f+%.3f companion %.2f (%.2f-%.2f; 3 sigma %.2f-%.2f)'%(lab,c,np.exp(q[0])*365.25,q[1],np.degrees(np.arccos(q[5])),s[4],s[2][4],d['zp'],q[6],*o)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('star 4.3',4.3,None,1.),('star 4.3, raw parallax',4.3,0.,1.)]+[('star %.1f'%m,m,None,1.) for m in(3.,3.5,3.9,4.8,5.2)]+[('star 4.3, light motion %.2f'%b,4.3,None,b) for b in(.85,.9,.95,1.05,1.1)]
    with Pool(5) as p:
        for o in p.imap(go,J):print(o,flush=True)
