"""How far does each family tilt the binary, and what eclipse width does that give, for every possible starting tilt?"""
from nb import *
from fit import mut
c0=.07238; a=(G*(mA+mB)*(P/2/np.pi)**2)**(1/3); v=2*np.pi*a/P; half=c0*v   # half chord in au
RS=.00465047; print('half chord %.3f Rsun (= smallest possible radius), a %.1f Rsun'%(half/RS,a/RS))
OBS=[((303,304,330,331),1.029,.165),((361,362,363,364),1.225,.217),((390,391,392,393),1.036,.176),((436,437),1.041,.065),((450,451),1.042,.107),((452,453),.948,.084)]
allep=np.concatenate([ep,[303,304,330,331,361,362,363,364,390,391,392,393,436,437,450,451,452,453]]); rng=np.random.default_rng(0)
def one(p):
    o,b=sky(p,allep); return o,b/a
if __name__=='__main__':
    out={}
    for fam in('forward','backward'):
        ch=np.load(f'mc_{fam}.npy'); ch=ch[rng.choice(len(ch),250,replace=False)]
        with Pool(9) as pl: R=pl.map(one,ch)
        T=np.degrees(np.array([r[1] for r in R])); T=T-T[:,[np.argmin(abs(ep-58))]]; O=np.array([r[0] for r in R]); k=len(ep)
        print(fam,'tilt (deg) relative to mid Kepler: Kepler end',np.percentile(T[:,k-1],[16,50,84]).round(3)); 
        for n in(303,363,391,437,451): j=k+list(allep[k:]).index(n); print('   epoch',n,'year %.1f'%(2009.0+(T0+n*P)/365.25),np.percentile(T[:,j],[2.5,16,50,84,97.5]).round(2))
        res=[]
        for be in np.arange(-.9,.91,.02):
            Rst=half/np.sqrt(1-be*be); W2=1-(be+np.radians(T)*a/Rst)**2; w=np.where(W2>0,np.sqrt(np.clip(W2,0,None)/(1-be*be)),0.)
            c=np.zeros(len(T)); xs=ep*P/1000; sl=np.array([np.polyfit(xs,q[:k],1)[0] for q in w])*100; ck=((sl+.77)/.4)**2; vals=[]
            for ns,m,s in OBS:
                j=[k+list(allep[k:]).index(n) for n in ns]; mw=w[:,j].mean(1); c+=((mw-m)/s)**2; vals.append(np.median(mw))
            res.append((be,Rst/RS,np.median(c),c.min(),np.median(c+ck),(c+ck).min(),np.median(sl),*vals))
        q=pd.DataFrame(res,columns='b_over_R R_sun tess_med tess_min all_med all_min kepler_drift w2019 w2021 w2022 w2024a w2024b w2024c'.split()); q.round(3).to_csv(f'tilt_{fam}.csv',index=False); print(q.iloc[::5].round(2).to_string(index=False)); i=q.all_min.argmin(); print('best over starting tilts:',q.iloc[i].round(3).to_dict()); q2=q[q.R_sun>1.1]; print('  best TESS-only chi2 (6 widths)',q.tess_min.min().round(1),'; with R>1.1:',q2.tess_min.min().round(1),' all:',q2.all_min.min().round(1))
        # timing forecast for TESS after the fit to Kepler
        X=np.column_stack([np.ones(k),ep]); w=1/er; F=[]
        for o in O: cc,*_=np.linalg.lstsq(X*w[:,None],(oc-o[:k])*w,rcond=None); F.append(o[k:]+cc[0]+cc[1]*allep[k:])
        F=np.array(F); print('   forecast O-C min:',{int(n):(np.median(F[:,j]).round(1),F[:,j].std().round(1)) for j,n in enumerate(allep[k:])})
