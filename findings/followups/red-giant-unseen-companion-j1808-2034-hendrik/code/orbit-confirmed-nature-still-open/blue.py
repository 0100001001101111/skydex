# SkyMapper colours: our star against field stars on the same dust-and-giant line (same telescope and filters)
import numpy as np,glob
X=[]
for f in sorted(glob.glob('sm_*.tsv')):
    L=[l.rstrip('\n').split('\t') for l in open(f) if l.strip() and l[0]!='#']
    for r in L[3:]:
        try: X.append([float(x) if x.strip() else np.nan for x in r[:11]])
        except ValueError: pass
X=np.unique(np.array(X),axis=0); ra,de,fl,g,eg,r,er,i,ei,z,ez=X.T; s=np.hypot((ra-272.07621)*.936,de+20.5801)*3600; j=s.argmin(); print('stars',len(X),'target sep %.1f'%s[j],X[j].round(3))
ok=np.isfinite(g+r+i+z)&(eg<.04)&(er<.04)&(ei<.04)&(ez<.04); ok[j]=False
def test(lab,x,y,w=.12):
    k=ok&(abs(x-x[j])<w); a,b=x[k],y[k]; p=np.polyfit(a,b,1)
    for _ in range(8): d=b-np.polyval(p,a); m=np.median(d); q=1.4826*np.median(abs(d-m)); u=abs(d-m)<2.5*q; p=np.polyfit(a[u],b[u],1)
    d=b-np.polyval(p,a); q=1.4826*np.median(abs(d)); o=y[j]-np.polyval(p,x[j]); print('  %s: target %.3f at %.3f, offset %+.3f, scatter %.3f, n %d, slope %.2f, share of stars as blue %.3f'%(lab,y[j],x[j],o,q,k.sum(),p[0],(d<=o).mean())); return o
test('g-r at r-i',r-i,g-r); test('g-r at i-z',i-z,g-r); test('g-r at r-z',r-z,g-r); test('g-i at i-z',i-z,g-i); test('r-i at i-z',i-z,r-i)
