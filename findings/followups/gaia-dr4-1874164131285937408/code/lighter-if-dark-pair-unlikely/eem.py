"""Normal main-sequence stars: mass, absolute G, BP-RP, absolute K (Pecaut & Mamajek table)"""
import numpy as np
L=[l.split() for l in open('eem.txt')];H=next(l for l in L if l and l[0]=='#SpT');I={n:H.index(n) for n in('M_G','Bp-Rp','M_Ks','Msun','G-Rp')}
def num(x):
    try:return float(x.rstrip(':'))
    except ValueError:return np.nan
T=np.array([[num(l[I[c]]) for c in('Msun','M_G','Bp-Rp','M_Ks','G-Rp')] for l in L if len(l)==len(H) and l[0][0] in 'AFGKM' and l[0][-1]=='V']);T=T[np.isfinite(T).all(1)&(T[:,0]>.2)&(T[:,0]<2)];T=T[T[:,0].argsort()];u=np.unique(T[:,0]);T=np.array([T[T[:,0]==m].mean(0) for m in u])
def star(m):return tuple(np.interp(m,T[:,0],T[:,j]) for j in(1,2,3))
if __name__=='__main__':
    for m in(.5,.6,.65,.7,.75,.8,.9,1.,1.2,1.35):print(m,np.round(star(m),2))
