# picks the dark companions and their ordinary partners
import csv,glob,sys,numpy as np
from scipy.spatial import cKDTree
from classes import load
C=load(sorted(glob.glob('orb/s*.csv'))); E=set()
for f in('strict_list','looser_orbits'): E|={int(r['source_id']) for r in csv.DictReader(open(f'src/{f}.csv'))}
S={int(r['source_id']) for r in csv.DictReader(open('src/strict_list.csv'))}
ok=np.isin(C['typ'],['Orbital','AstroSpectroSB1'])&(C['m1']>.2)&(C['m1']<1.2)&(C['col']>.5)&(C['col']<3.5); bins=np.arange(.5,3.6,.1); k=np.digitize(C['col'],bins); med=np.array([np.median(C['M'][ok&(k==i)]) if (ok&(k==i)).sum()>5 else 99 for i in range(len(bins)+1)]); C['dM']=C['M']-med[k]; ok&=abs(C['dM'])<1
z=(C['A']-C['l2'])/C['eA']; dark=ok&(z>3); ordi=ok&(C['A']<C['l1'])&(C['a0']/C['ea0']>5); C['z']=z
print('usable',ok.sum(),'dark',dark.sum(),'ordinary',ordi.sum())
F=np.c_[np.log(C['plx'])/.15,C['g']/.5,C['col']/.15,np.sqrt(abs(C['b']))/1.,np.log(C['P'])/.4]; io=np.where(ordi)[0]; idk=np.where(dark)[0]; T=cKDTree(F[io]); d,j=T.query(F[idk],k=10); 
if __name__=='__main__':
    in_=np.isin(C['s'][idk],list(E)); st=np.isin(C['s'][idk],list(S)); m=C['m2'][idk]
    for n,g in(('strict',st),('looser',in_&~st),('new',~in_)): print(n,g.sum(),'below 0.8:',(g&(m<.8)).sum(),'0.85-2.5:',(g&(m>=.85)&(m<2.5)).sum(),'above 2.5:',(g&(m>=2.5)).sum(),'| ecc median',round(float(np.median(C['e'][idk][g])),2),'| dM median',round(float(np.median(C['dM'][idk][g])),2),'| z median',round(float(np.median(z[idk][g])),1),'vt',round(float(np.median(C['vt'][idk][g]))),'| P',np.round(np.percentile(C['P'][idk][g],[10,50,90])),'| match distance',round(float(np.median(d[g,-1])),2))
    u=np.unique(j); print('ordinary partners used',len(u)); w=csv.writer(open('hosts.csv','w')); w.writerow(['source_id','ra','dec','parallax','dark'])
    for a in list(idk)+list(io[u]): w.writerow([C['s'][a],C['ra'][a],C['dec'][a],round(C['plx'][a],4),int(dark[a])])
