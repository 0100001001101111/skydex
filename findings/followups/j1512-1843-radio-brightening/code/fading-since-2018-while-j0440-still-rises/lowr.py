# RACS-low 2020 -> 2022 at the same frequency: source against isolated compact neighbours; also mid second check
import csv,numpy as np
from cadc import P
f=lambda x:float(x) if x not in('','null') else np.nan
def rd(p): return list(csv.DictReader(open(p)))
for k,(ra,de) in P.items():
    a=rd(f'cat/{k}_low1.csv'); b=rd(f'cat/{k}_low2.csv')
    if len(a)<20: continue
    c=np.cos(np.radians(de)); A=np.array([(f(r['ra']),f(r['dec']),f(r['total_flux_gaussian']),f(r['peak_flux']),f(r['e_total_flux_gaussian']),f(r['maj_axis'])) for r in a]); B=np.array([(f(r['ra']),f(r['dec']),f(r['total_flux']),f(r['peak_flux']),f(r['e_total_flux']),f(r['maj_axis'])) for r in b])
    D=lambda x,y,M:np.hypot((M[:,0]-x)*c,M[:,1]-y)*3600
    R=[]
    for q in B:
        if not 5<q[2]<30 or q[2]/q[3]>1.3 or D(ra,de,q[None])[0]<30: continue
        if (D(q[0],q[1],B)<60).sum()>1: continue
        d=D(q[0],q[1],A); i=d.argmin()
        if d[i]<8 and (d<60).sum()==1: R.append((q[2]/A[i,2],q[3]/A[i,3]))
    R=np.array(R); i=D(ra,de,A).argmin(); j=D(ra,de,B).argmin(); s=B[j,2]/A[i,2]; p=B[j,3]/A[i,3]; m=np.median(R,0); sc=1.4826*np.median(abs(R-m),0)
    print(k,'2020 total %.1f+-%.1f peak %.1f (%.1f" off) 2022 total %.1f+-%.1f peak %.1f (%.1f" off) | ratio total %.2f peak %.2f | %d neighbours median %.2f %.2f scatter %.2f %.2f; as high in total %d, in peak %d; corrected %.2f %.2f'%(A[i,2],A[i,4],A[i,3],D(ra,de,A)[i],B[j,2],B[j,4],B[j,3],D(ra,de,B)[j],s,p,len(R),*m,*sc,(R[:,0]>=s).sum(),(R[:,1]>=p).sum(),s/m[0],p/m[1]))
