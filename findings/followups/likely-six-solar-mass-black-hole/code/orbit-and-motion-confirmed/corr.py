from spd import *
import spd
S=load();T=tmpl('tp/3095529307011407360.csv');ac=np.zeros(8);n=0
for t,w,f,e in S:
    m=np.interp(w,*T);x=(w-858)/11;A=np.c_[m,m*x]/e[:,None];r=f/e-A@np.linalg.lstsq(A,f/e,rcond=None)[0];r/=r.std()
    ac+=[np.mean(r[:len(r)-k]*r[k:]) for k in range(8)];n+=1
ac/=n;print('noise correlation between neighbouring pixels',ac.round(2),'-> independent share 1/%.2f'%(1+2*ac[1:5].sum()))
