"""Light in excess of an ordinary white dwarf"""
import pandas as pd,numpy as np
g=pd.read_csv('wdg.csv',dtype={'source_id':str}); w=pd.read_csv('wdw.csv',dtype={'source_id':str}); v=pd.read_csv('wdv.csv',dtype={'source_id':str})
W=g.merge(w[(w.cc_flags=='0000')&(w.ext_flag==0)],on='source_id'); V=g.merge(v,on='source_id'); m=lambda a:1.48*np.median(abs(a-np.median(a)))
W=W[W.angular_distance<1]
def col(a,e,cut): 
    a=a[(e>0)&(e<cut)]; return np.median(a),m(a),len(a)
C={'Y':col(V.g-V.y,(V.y>0)*.01,1),'J':col(V.g-V.j,V.ej*(V.j>0),.05),'K':col(V.g-V.k,V.ek*(V.k>0),.12),'W1':col((W.g-W.w1mpro)[W.g<16.5],W.w1mpro_error[W.g<16.5],.05),'W2':col((W.g-W.w2mpro)[W.g<16],W.w2mpro_error[W.g<16],.08)}
G=18.399; Z={'Y':2057,'J':1553,'K':675,'W1':309.5,'W2':171.8,'W3':31.67}; O={'Y':(17.985,.050),'J':(18.092,.102),'K':(17.503,.231),'W1':(16.110,.03),'W2':(14.812,.03),'W3':(11.986,.267)}
f=lambda b,x:Z[b]*1e3*10**(-.4*x); print('reference colours G-X',{k:tuple(np.round(x,3)) for k,x in C.items()}); R={}
for b in O:
    F,e=f(b,O[b][0]),f(b,O[b][0])*O[b][1]*.921; ph=f(b,G-C[b][0]) if b in C else f('W2',G-C['W2'][0])*(4.6/11.6)**2; ep=ph*.03; R[b]=(F-ph,np.hypot(e,ep)); mag=lambda x:-2.5*np.log10(x/1e3/Z[b]) if x>0 else np.inf
    print(f'{b:3s} seen {F:.4f} ± {e:.4f} mJy, star {ph:.4f}, rest {F-ph:+.4f} ± {R[b][1]:.4f} = {(F-ph)/R[b][1]:+.1f} sigma; rest in mag {mag(F-ph):.2f}, 95% brightest {mag(F-ph+1.64*R[b][1]):.2f}')
def bb(l,T): return (1/l)**3/(np.exp(14387.8/(l*T))-1)
L={'K':2.149,'W1':3.353,'W2':4.603,'W3':11.56}; 
for bs in(('K','W1','W2'),('K','W1','W2','W3')):
    best=[]
    for T in range(300,2000,10): x=np.array([bb(L[b],T) for b in bs]); y=np.array([R[b][0] for b in bs]); e=np.array([np.hypot(R[b][1],.05*y_) for b,y_ in zip(bs,y)]); a=(x*y/e**2).sum()/(x*x/e**2).sum(); best.append((((y-a*x)**2/e**2).sum(),T,a*bb(2.149,T)))
    c=min(best); ok=[t for q,t,_ in best if q<c[0]+1]; print('one warm body',bs,'T %d (%d-%d) K chi2 %.1f; predicts Ks light %.4f mJy'%(c[1],min(ok),max(ok),c[0],c[2]))
