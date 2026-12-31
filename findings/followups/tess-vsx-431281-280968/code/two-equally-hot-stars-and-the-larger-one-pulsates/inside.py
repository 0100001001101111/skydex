"""Size of the wave inside each eclipse, relative to outside, after removing the fitted eclipse of either case."""
from four import *
from numpy.linalg import lstsq
def ins(x,U1,U2,pul):
    r,keep,m=res4(x/X,U1,U2,pul,full=True); out={}
    T,P=x[:2]; c=(t-T+P/2)%P-P/2; cs=(t-T-5.5999+P/2)%P-P/2
    for nm,g in (('first eclipse, flat part',abs(c)*24<2.4),('first eclipse, edges',(abs(c)*24>3)&(abs(c)*24<7.5)),('second eclipse, flat part',abs(cs)*24<2.4),('second eclipse, edges',(abs(cs)*24>3)&(abs(cs)*24<6))):
        a=b=0
        b1,b2=parts(t,x,U1,U2,ex); vis=1-(b1 if pul==1 else b2)
        for q in EV:
            k=g&(ev==q)
            if k.sum()<8: continue
            kk=keep[se[k][0]]; w=kk[1]*C_[k]+kk[2]*S_[k]; y_=r[k]*e[k]+w*vis[k]; B=np.vander(t[k]-t[k].mean(),2); Q=np.linalg.qr(B)[0]; w=w-Q@(Q.T@w); y_=y_-Q@(Q.T@y_); a+=(w@y_)/np.mean(e[k]**2); b+=(w@w)/np.mean(e[k]**2)
        out[nm]=(a/b,b**-.5,vis[g].mean())
    return out
for nm,q0,pul in(('larger hidden first, wave from larger',.48,1),('larger hidden first, wave from smaller',.48,2),('smaller hidden first, wave from smaller',2.2,1)):
    a,c,x=min((job((q0,.015,(.2,.3),w,pul,True)) for w in((.2,.3),(.4,.25))),key=lambda z_:z_[1]); print(nm,'chi2 %.1f'%c); x1,x2=parts(TG,x,a[2],a[3],np.array([.0005])); print('   Gaia pass: predicted %.3f mag, seen 0.193'%(-2.5*np.log10(1-(1-x[7])*x1[0]-x[7]*x2[0])))
    for k,v in ins(x,a[2],a[3],pul).items(): print('   %-26s wave %.2f +- %.2f of its outside size (expected %.2f)'%(k,*v))
a,c,x=job((.48,.015,(.2,.3),(.2,.3),1,True)); r,keep,m=res4(x/X,a[2],a[3],1,full=True); P=x[1]
A=lambda M:(M*(P/365.25)**2)**(1/3)*215.03
r1=x[4]/(1+x[5]); print('final: T %.4f P %.5f e %.4f w %.1f sum %.4f ratio %.3f tilt %.1f L2 %.3f; r1 %.4f r2 %.4f surface ratio %.2f'%(x[0],P,np.hypot(*x[2:4]),np.degrees(np.arctan2(x[3],x[2]))%360,x[4],x[5],np.degrees(np.arccos(abs(x[6]))),x[7],r1,x[4]-r1,x[7]/(1-x[7])/x[5]**2))
print('radii for total mass 3.2, 4.0, 4.8:',[(round(A(M)*r1,2),round(A(M)*(x[4]-r1),2)) for M in(3.2,4.,4.8)],'size of orbit',[round(A(M)/215.03,3) for M in(3.2,4.,4.8)]); print('light scale per sector',{int(s):round(float(k[0])) for s,k in keep.items()},'wave size (share of the light)',{int(s):round(float(np.hypot(*k[1:])/k[0]),4) for s,k in keep.items()})
sc=np.array([keep[s][0] for s in se]); lo=r*e/sc+m
for nm,off in(('p_first.csv',0.),('p_second.csv',5.5999)):
    c=((t-x[0]-off+P/2)%P-P/2)*24; g=abs(c)<11; b=np.round(c[g]*2)/2; open(nm,'w').write('x,y\n'+''.join('%.1f,%.2f\n'%(q,100+100*np.median(lo[g][b==q])) for q in np.unique(b)))
