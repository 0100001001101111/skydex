"""How much light can the second star give? Every share f2 has one mass share that keeps the sky wobble right."""
from plant import *
S9=-S0
def ktot(M): a=(M*(P/365.25)**2)**(1/3); return 29.7847*a/(P/365.25)*np.sin(np.radians(INC))/np.sqrt(1-e*e)
VL=.74
def sw(f2,M=.55): k=ktot(M); B=f2+VL/k; return B*k,(1-B)*k
def model(j,f2,M,third=0.):
    k1,k2=sw(f2/(1-third),M); return (1-third-f2)*(interp(d_[j]-k1*S9[j]))+f2*interp(d_[j]+k2*S9[j])+(third*interp(d_[j]) if third else 0*interp(d_[j]))
d_=[d[1] for d in D]
def test(f2,M,third,Y=None):
    k1,k2=sw(f2/(1-third),M); vs=[k1*S9,-k2*S9]; fs=[1-third-f2,f2]
    if third: vs.append(z); fs.append(third)
    return fit(vs,fs,Y=Y)
def run(a):
    f2,M,third,kind,s=a; r=np.random.default_rng(5000+s); q=r.permutation(len(D)); Y=None
    if kind!='real':
        Y=[]
        for j,d in enumerate(D):
            n=np.interp(d[1],D[q[j]][1],RES[q[j]])*SG[j]/SG[q[j]]
            m=(model(j,f2,M,third) if kind=='two' else interp(d[1]-VL*S9[j]))@T0; Y.append(1+m+n)
    # score: this pair against the dark-companion model
    return fit([VL*S9],[1.],Y=Y)-test(f2,M,third,Y)
if __name__=='__main__':
    print('total swing for 0.45 0.55 0.65 suns:',[round(ktot(m),1) for m in (.45,.55,.65)])
    print('score > 0 favours the shining companion. share, total mass, third light | real | planted dark | planted shining')
    L=[(f,.55,0.) for f in (.02,.05,.1,.15,.2,.25,.3,.35,.4,.45,.478)]+[(.45,.45,0.),(.45,.65,0.),(.33,.55,.3),(.25,.55,.5)]; n=40
    with Pool(9) as p: r=p.map(run,[l+('real',0) for l in L]+[l+(k,s) for l in L for k in ('dark','two') for s in range(n)],chunksize=10)
    o=open('share_flip.csv','w'); o.write('share,mass,third,real,dark,dark_sd,shine,shine_sd\n')
    for i,l in enumerate(L):
        x=np.array(r[len(L)+2*n*i:len(L)+2*n*(i+1)]).reshape(2,n); print(l,'%.1f | %.1f +- %.1f | %.1f +- %.1f'%(r[i],x[0].mean(),x[0].std(),x[1].mean(),x[1].std()),' real from shining %.1f sd, from dark %.1f sd'%((r[i]-x[1].mean())/x[1].std(),(r[i]-x[0].mean())/x[0].std())); o.write(','.join('%.3f'%q for q in l+(r[i],x[0].mean(),x[0].std(),x[1].mean(),x[1].std()))+'\n')
