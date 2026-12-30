"""Why do 1-minute and 30-minute times differ? Bin the 1-minute data onto the real 30-minute stamps and time those."""
from kt import *
import times as M
par=np.loadtxt('shape.txt'); S,L=M.S,M.L; R=pd.read_csv('times.csv'); a=R[R.cad=='s'].set_index('epoch'); b=R[R.cad=='l'].set_index('epoch')
o=[]
for n in a.index.intersection(b.index):
    tc=a.tc[n]; m=abs(L[0]-tc)<WIN; T=L[0][m]; F=L[1][m]; Er=L[2][m]; i=abs(S[0]-tc)<WIN+.03; s=S[0][i]; f=S[1][i]
    B=np.array([f[abs(s-t)<.01022].mean() if (abs(s-t)<.01022).sum()>=27 else np.nan for t in T]); k=np.isfinite(B)
    r=local(T[k],B[k],Er[k],tc,par,M.EX['l'])[0]; r2=local(T[k],F[k],Er[k],tc,par,M.EX['l'])[0]; 
    st=T[np.argmin(abs(T-tc))]; ph=((tc-st)/.020434)
    df=F[k]/np.median(F[k])-B[k]/np.median(B[k]); o.append((n,(tc-b.tc[n])*1440,-r.x[0]*1440,-r2.x[0]*1440,ph,1e6*df.std(),k.sum(),m.sum()))
o=pd.DataFrame(o,columns='epoch sc_minus_lc sc_minus_scbinned sc_minus_lc_samepoints strobe_phase rms_ppm n nall'.split()); print(o.round(2).to_string()); print(o.std().round(2))
