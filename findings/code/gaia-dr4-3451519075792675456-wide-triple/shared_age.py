"""Shared-age fit of both stars. Needs PARSEC 1.2S isochrones (https://stev.oapd.inaf.it/cgi-bin/cmd_3.7):
Gaia EDR3 magnitudes, log age 8.9 to 10.12 in steps of 0.04, [M/H] -1.5 to 0.2 in steps of 0.1, no extinction.
Run: python3 shared_age.py CASE isochrones1.dat [isochrones2.dat ...]   CASE 1 = disc-like star, 2 = no assumption on metallicity or dust."""
import numpy as np,sys
I=[]
for t in sys.argv[2:]:
    for l in open(t):
        if l[0]=='#': continue
        p=l.split(); lab=int(float(p[9]))
        if lab<=3 and float(p[3])>.5: I.append([float(p[1]),float(p[2]),float(p[3]),float(p[5]),float(p[7]),float(p[-3]),float(p[-2])-float(p[-1]),float(p[8])])
I=np.array(I);keys=np.unique(I[:,:2].round(3),axis=0);print('isochrones',len(keys))
A0=np.linspace(.4,2.2,19);pl=np.linspace(.46,.62,17)
RG,RE=.858,.4396
def ga(x,m,s): return np.exp(-.5*((x-m)/s)**2)/s
def run(label,mhp,avp,gA=14.2266,colA=1.0919,sc=.03,sG=.03,plx=(.535,.021),young=None):
    rows=[];MA=[];WA=[];ZB=[];ZA=[];kk=[]
    for mh,la in keys:
        q=I[(I[:,0].round(3)==mh)&(I[:,1].round(3)==la)];q=q[np.argsort(q[:,2])]
        # densify in initial mass so subgiant steps are smooth
        mi=q[:,2];u=np.concatenate([np.linspace(a,b,6,endpoint=False) for a,b in zip(mi[:-1],mi[1:]) if b>a]);
        m0,uu=np.unique(mi,return_index=True);f=lambda c:np.interp(u,m0,q[uu,c]);w=np.gradient(u)*u**-2.3
        G,C,Mn=f(5),f(6),f(3);wt=np.exp(np.log(10)*la)/1e10
        for av in A0:
            for p in pl:
                dm=-5*np.log10(p)+10;pr=mhp(mh)*avp(av)*ga(p,*plx)*wt
                a=w*ga(G+dm+RG*av,gA,sG)*ga(C+RE*av,colA,sc);b=w*ga(G+dm+RG*av,16.0918,sG)
                sa,sb=a.sum(),b.sum()
                if sa*sb*pr>0: rows.append([mh,la,av,p,pr,sa,sb,(a*Mn).sum()/sa,(b*Mn).sum()/sb,(a*f(4)).sum()/sa])
    r=np.array(rows);W=r[:,4]*r[:,5]*r[:,6]
    def qn(x): i=np.argsort(x);c=np.cumsum(W[i])/W.sum();return [round(float(np.interp(z,c,x[i])),2) for z in(.16,.5,.84)]
    age=10**r[:,1]/1e9
    # evidence: coeval vs same mh,av,plx but independent ages
    import collections
    ca=collections.defaultdict(float);cb=collections.defaultdict(float);ab=0;pw=collections.defaultdict(float)
    for x in r:
        k=tuple(x[[0,2,3]]);wa=10**x[1]/1e10;b0=x[4]/wa;ca[k]+=wa*x[5];cb[k]+=wa*x[6];pw[k]=b0
    na=sum(10**l/1e10 for l in np.unique(keys[:,1]))
    ab=sum(pw[k]*ca[k]*cb[k] for k in ca)/na**2;co=W.sum()/na
    print('%-36s age %s Gyr  [M/H] %s  A0 %s  M_A %s  M_B %s  Teff_A %s  coeval/not = %.1f'%(label,qn(age),qn(r[:,0]),qn(r[:,2]),qn(r[:,7]),qn(r[:,8]),[round(10**x) for x in qn(r[:,9])] if 0 else round(float(10**np.average(r[:,9],weights=W))),co/ab),flush=True)
    return r,W
flat=lambda x:1.
gs=lambda m,s:(lambda x:float(np.exp(-.5*((x-m)/s)**2)))
jobs={'1':('disc [M/H], dust 1.2+-0.3',gs(-.2,.25),gs(1.2,.3),{}),'2':('flat [M/H], flat dust',flat,flat,{}),'3':('metal-poor -1.2 (B as listed)',gs(-1.2,.1),gs(1.2,.3),{}),'4':('6% hidden light inside A',gs(-.2,.25),gs(1.2,.3),dict(gA=14.2266+.063)),'5':('no parallax bias correction',gs(-.2,.25),gs(1.2,.3),dict(plx=(.473,.019)))}
j=jobs[sys.argv[1]];r,W=run(j[0],j[1],j[2],**j[3])
