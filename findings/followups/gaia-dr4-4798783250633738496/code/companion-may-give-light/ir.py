"""Extra infrared light. Each star's G-K against ordinary stars of the same colour and brightness; pairs planted in those same stars show what a hidden pair would do."""
import csv,sys,numpy as np
from eem import star,T
def grp(M):return np.interp(M,T[T[:,2].argsort()][:,2],T[T[:,2].argsort()][:,4])
R={}
for f in('col.csv','col2.csv'):
    for r in csv.DictReader(open(f)):
        if r['ph_qual'][:3]=='AAA' and r['ek'] and float(r['ek'])<.03:R[r['source_id']]=r
R=list(R.values());f=lambda k:np.array([float(r[k]) for r in R]);G,C,K=f('g'),f('bp_rp'),f('ks_m');MG=G+5*np.log10((f('parallax')+.03)/100)
GG={r['source_id']:r for r in csv.DictReader(open('g4.csv'))};KK={r['source_id']:float(r['K']) for r in csv.DictReader(open('tic.csv'))}
def line(c0,M0):
    q=np.where((abs(C-c0)<.04)&(abs(MG-M0)<.6))[0];x,y,z=C[q]-c0,(G-K)[q],MG[q]-M0;m=np.ones(len(q),bool);A=np.array([x*0+1,x,z]).T
    for _ in range(5):p=np.linalg.lstsq(A[m],y[m],rcond=None)[0];r=y-A@p;m=abs(r)<4*1.48*np.median(abs(r[m]))
    return q[m],p,1.48*np.median(abs(r[m])),r[m]
def add(i,ms,c0,M0,p):
    """excess of comparison stars i after adding normal stars of masses ms"""
    fg=fb=fr=fk=0.
    for m in ms:g,b,k=star(m);gr=np.interp(m,T[:,0],T[:,4]);rp=g-gr;fg+=10**(-.4*g);fr+=10**(-.4*rp);fb+=10**(-.4*(rp+b));fk+=10**(-.4*k)
    g=MG[i];rp=g-grp(C[i]);bp=rp+C[i];k=g-(G-K)[i];s=lambda a,F:-2.5*np.log10(10**(-.4*a)+F);g2,r2,b2,k2=s(g,fg),s(rp,fr),s(bp,fb),s(k,fk);c=b2-r2;return (g2-k2)-(p[0]+p[1]*(c-c0)+p[2]*(g2-M0))
if __name__=='__main__':
    print('comparison stars',len(R));out=[]
    for k,mass in(('3138',(1.31,1.34)),('3082',(1.35,1.5)),('3454',(1.28,1.5)),('4798',(1.27,1.53)),('1874',(1.35,1.52))):
        s=next(s for s in GG if s.startswith(k));r=GG[s];M0=float(r['phot_g_mean_mag'])+5*np.log10((float(r['parallax'])-float(r['tentative_parallax_bias']))/100);c0=float(r['bp_rp']);i,p,sg,res=line(c0,M0);x=float(r['phot_g_mean_mag'])-KK[s]-p[0]
        print(k,'G-K %.3f usual %.3f excess %+.3f scatter %.3f n %d; stars with less excess %.0f%%'%(p[0]+x,p[0],x,sg,len(i),100*np.mean(res<x)));out.append((k,x,sg))
        for m in(1.2,)+mass+(1.6,):e=add(i,(m/2,m/2),c0,M0,p);print('    two stars of %.2f: planted excess %.3f +- %.3f, as low as seen in %.1f%% of stars'%(m/2,np.median(e),1.48*np.median(abs(e-np.median(e))),100*np.mean(e<=x)))
        lim=[(m,np.mean(add(i,(m,),c0,M0,p)<=x)) for m in np.arange(.3,1.0,.02)];g=[m for m,v in lim if v<.02];print('    one normal star next to a dark one: ruled out (98%%) from %.2f suns'%(g[0]) if g else '    one normal star next to a dark one: no limit')
        out[-1]+=(float(np.median(add(i,(mass[1]/2,)*2,c0,M0,p))),)
    csv.writer(open('ir.csv','w')).writerows([('star','seen','scatter','pair')]+out)
