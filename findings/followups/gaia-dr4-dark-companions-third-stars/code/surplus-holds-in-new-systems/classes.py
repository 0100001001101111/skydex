# our own sorting of Gaia's sky orbits, without GAMS: is the companion too heavy for its lack of light? (ratio A of Shahaf et al. 2019)
import csv,glob,numpy as np
MS=np.array(sorted((float(r['mass']),float(r['abs_g'])) for r in csv.DictReader(open('src/main_sequence.csv')) if r['abs_g']))
G=lambda m:np.interp(m,MS[:,0],MS[:,1])
o=np.argsort(MS[:,1]); mass=lambda g:np.interp(g,MS[o,1],MS[o,0])
def lim(m1,n):  # largest A that n equal normal stars can cause
    q=np.linspace(.02,1.0*n,400)[None,:]; m1=np.atleast_1d(m1)[:,None]; F=n*10**(-.4*(G(q*m1/n)-G(m1))); A=q/(1+q)**(2/3)*(1-F*(1+q)/(q*(1+F))); return A.max(1)
gm=np.linspace(.15,2,186); L1=lim(gm,1); L2=lim(gm,2)
Q=np.linspace(0,20,20001); AQ=Q/(1+Q)**(2/3)
def load(files):
    c=dict(s=[],**{k:[] for k in('ra','dec','plx','eplx','pmra','epmra','pmdec','epmdec','P','e','a0','ea0','g','col','b','sig','typ')}); key=dict(ra='ra',dec='dec',plx='parallax',eplx='parallax_error',pmra='pmra',epmra='pmra_error',pmdec='pmdec',epmdec='pmdec_error',P='period',e='eccentricity',a0='a0',ea0='ea0',g='g',col='bp_rp',b='b',sig='significance')
    for f in files:
        for r in csv.DictReader(open(f)):
            try: v={k:float(r[n]) for k,n in key.items()}
            except ValueError: continue
            c['s'].append(int(r['source_id'])); c['typ'].append(r['solution_type']); [c[k].append(x) for k,x in v.items()]
    c={k:np.array(v) for k,v in c.items()}; _,i=np.unique(c['s'],return_index=True)  # one orbit a star: the most significant
    k=np.lexsort((-c['sig'],c['s'])); s=c['s'][k]; k=k[np.r_[True,s[1:]!=s[:-1]]]; c={a:v[k] for a,v in c.items()}
    M=c['g']+5*np.log10(c['plx']/100); c['M']=M; c['m1']=mass(M); c['A']=c['a0']/c['plx']*c['m1']**(-1/3)*(c['P']/365.25)**(-2/3); c['eA']=c['A']*np.hypot(np.hypot(c['ea0']/c['a0'],c['eplx']/c['plx']),.03); c['l1']=np.interp(c['m1'],gm,L1); c['l2']=np.interp(c['m1'],gm,L2); c['q']=np.interp(c['A'],AQ,Q); c['m2']=c['q']*c['m1']; c['vt']=4.74*np.hypot(c['pmra'],c['pmdec'])/c['plx']
    return c
if __name__=='__main__':
    C=load(sorted(glob.glob('orb/s*.csv'))); print('orbits',len(C['s'])); print('limits at 0.4 0.6 0.8 1.0 Suns, one star, two stars',np.round(np.interp([.4,.6,.8,1],gm,L1),3),np.round(np.interp([.4,.6,.8,1],gm,L2),3))
    R={int(r['source_id']):r for f in('strict_list','looser_orbits') for r in csv.DictReader(open(f'src/{f}.csv'))}; S={int(r['source_id']) for r in csv.DictReader(open('src/strict_list.csv'))}
    ist=np.isin(C['s'],list(S)); isl=np.isin(C['s'],list(set(R)-S)); print('in strict',ist.sum(),'looser',isl.sum()); d=C['A']>C['l2']; z=(C['A']-C['l2'])/C['eA']; 
    for t in(0,1,2,2.33,3): print('A above the two-star limit by',t,'sigma:',(z>t).sum(),'share of strict',round((z[ist]>t).mean(),2),'looser',round((z[isl]>t).mean(),2))
    print('below one-star limit',(C['A']<C['l1']).sum(),'strict among them',(C['A'][ist]<C['l1'][ist]).mean()); k=np.where(ist)[0]; print('companion mass here minus entry',np.round(np.percentile([C['m2'][i]-float(R[int(C['s'][i])]['dark_mass']) for i in k],[16,50,84]),3)); print('types',dict(zip(*np.unique(C['typ'],return_counts=True))))
