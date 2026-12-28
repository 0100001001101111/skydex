"""Ultraviolet excess of giant binaries against the reduced mass function F and the size ratio kappa."""
import csv,numpy as np
from scipy.stats import fisher_exact,spearmanr
R=[r for r in csv.DictReader(open('g_nuv.csv')) if r['nuv_artifact'] in('0','1','')]
g=lambda k:np.array([float(r[k]) for r in R])
ids=np.array([r['source_id'] for r in R]);G,c,M,N,e,b,F,k,ek,eF,P=[g(x) for x in('phot_g_mean_mag','bp_rp','M','nuv_mag','e_bv','b','F','kappa','ek','eF','period')]
FU=g('fuv_mag')
use=(e<.25)&(np.abs(b)>8)&(ek<.12)&(eF<.3*F+.05)
X=np.array([np.ones_like(c),c-1.25,(c-1.25)**2,(c-1.25)**3,e,M,M*M,e*(c-1.25)]).T
normal=use&(F<.10)&(np.abs(k-1)<.08)
kk=normal.copy()
for _ in range(40):
    p=np.linalg.lstsq(X[kk],(N-G)[kk],rcond=None)[0];r=(X@p)-(N-G);s=1.4826*np.median(np.abs(r[kk]-np.median(r[kk])));kk=normal&(np.abs(r)<3*s)
exc=r;exp_=X@p+G
ok=use&(exp_<20.3)&(c<1.6)&(c>1.0)
def main():
    print('matched',len(R),'usable',use.sum(),'reference',normal.sum(),'scatter %.2f'%s,'in the complete sample',ok.sum())
    print('excess > 1 mag, by F (rows) and kappa (columns)');E=[0,.05,.1,.2,.35,.5,.75,99];K=[0,.8,.9,.96,1.04,1.1,9]
    print('F \\ kappa  '+''.join(f'{a:>5}-{z:<8}' for a,z in zip(K,K[1:])))
    for a,z in zip(E,E[1:]):
        print(f'{a:>4}-{z:<5}'+''.join('%5d/%-5d%3.0f%%'%(np.sum(exc[q]>1),q.sum(),100*np.mean(exc[q]>1)) if q.any() else '      -       ' for q in[ok&(F>=a)&(F<z)&(k>=u)&(k<v) for u,v in zip(K,K[1:])]))
    A=ok&(F>=.75)&(k>=.9)&(P>300)
    for n,C in(('giant binaries, F<0.1, kappa>=0.9',ok&(F<.1)&(k>=.9)&(P>300)),('F 0.1-0.35, kappa>=0.9',ok&(F>=.1)&(F<.35)&(k>=.9)&(P>300))):
        for cut in(1,1.5,2):
            t=[[np.sum(exc[A]>cut),np.sum(exc[A]<=cut)],[np.sum(exc[C]>cut),np.sum(exc[C]<=cut)]];print(f'excess>{cut}: class {t[0][0]}/{A.sum()} vs {n} {t[1][0]}/{C.sum()} = {100*t[1][0]/C.sum():.1f}%  p={fisher_exact(t)[1]:.1g}')
    W=ok&(F>=.75)&(P>300);print('F>=.75: n',W.sum(),'Spearman excess-kappa',spearmanr(exc[W],k[W]))
    for i in np.where(A)[0][np.argsort(-exc[A])]:print(ids[i],'G %.1f c %.2f M %.1f F %.2f kappa %.2f+-%.2f excess %.2f FUV %.1f'%(G[i],c[i],M[i],F[i],k[i],ek[i],exc[i],FU[i]))
if __name__=='__main__':main()
