"""How much bluer would the giant look if its companion were one normal star, or two equal normal stars? Absolute magnitudes of normal stars (after Pecaut and Mamajek) and of the giant from its infrared light"""
import numpy as np,pandas as pd
M=np.array([1.0,1.2,1.4,1.6,1.8,2.0,2.3,2.8,3.3,3.7,4.5,6.]); V=np.array([4.8,4.1,3.3,2.8,2.3,1.9,1.3,.5,-.2,-.5,-1.0,-1.7]); BV=np.array([.65,.53,.41,.30,.21,.14,.04,-.05,-.11,-.13,-.16,-.19]); UB=np.array([.13,.02,-.02,.06,.10,.10,.03,-.12,-.38,-.45,-.55,-.68])
f=lambda m,q:np.interp(m,M,q); mags=lambda m:np.array([f(m,V)+f(m,BV)+f(m,UB),f(m,V)+f(m,BV),f(m,V)])     # U, B, V
T=np.array([4250,4500,4750]); VK=[2.90,2.53,2.22]; bv=[1.27,1.11,.98]; ub=[1.30,1.03,.78]
m=pd.read_csv('masses.csv'); c=pd.read_csv('src/catalog.csv').set_index('source_id'); u=pd.read_csv('uv.csv'); add=lambda a,b:-2.5*np.log10(1+10**(-.4*(b-a)))
W=dict(Umag=(1,0,0),uPSF=(1,0,0),vPSF=(.5,.5,0)); O=[]
for s,r in zip('ABCD',m.itertuples()):
    t=c.teff_K[r.source_id]; g=r.MK+np.interp(t,T,VK); G=np.array([g+np.interp(t,T,bv)+np.interp(t,T,ub),g+np.interp(t,T,bv),g]); print('%s giant M_V %.2f'%(s,g))
    for q in u[u.star==s].itertuples():
        for nm,mass in(('lower',r.M2_2 if 0 else r.M2_16),('middle',r.M2_50)):
            R=[]
            for k in(1,2):
                C=mags(mass/k)-2.5*np.log10(k); d=add(G,C); w=W[q.band]; blue=sum(a*b for a,b in zip(w,d)); gg=(d[1]+d[2])/2; R.append(blue-gg)
            print('   %s-g, companion %.1f suns (%s): one star %+.2f, two equal stars %+.2f | seen %+.2f+-%.2f'%(q.band[0],mass,nm,*R,q.diff,q.scatter)); O.append((s,q.band,mass,*R,q.diff,q.scatter))
pd.DataFrame(O,columns='star band mass one two seen scatter'.split()).round(2).to_csv('hide.csv',index=False)
