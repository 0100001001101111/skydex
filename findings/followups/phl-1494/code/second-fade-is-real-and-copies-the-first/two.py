"""The two fades side by side: brightness against the 2024-25 level, by time since the drop. First fade: ZTF's own light curve; second: the pixels (2.5-pixel circle) and ZTF's light curve"""
import pandas as pd,numpy as np
z=pd.read_csv('ztf.csv'); z=z[(z.catflags==0)&(z.field==301)]; T1=(58190,58305); T2=(60723,60900); t1,t2=np.mean(T1),np.mean(T2); print('drop 1 between %d and %d, drop 2 between %d and %d: %.1f years apart (%.1f to %.1f)'%(*T1,*T2,(t2-t1)/365.25,(T2[0]-T1[1])/365.25,(T2[1]-T1[0])/365.25))
rng=np.random.default_rng(1); H=[]; bt=lambda v:np.std([np.median(rng.choice(v,len(v))) for _ in range(500)])
for b in('zg','zr'):
    x=z[z.filtercode==b].set_index('mjd').mag; x=x-x[(x.index>60480)&(x.index<60740)].median(); p=pd.read_csv(f'lc_{b}.csv').set_index('mjd').off.dropna()
    print(b,'level in 2021-22, 2022-23, 2023-24 against 2024-25:',' '.join('%+.3f'%x[(x.index>a)&(x.index<a+300)].median() for a in(59390,59755,60120)))
    for a,e in((60,200),(200,330),(440,560),(560,700),(790,1050),(1150,1300)):
        f=x[(x.index>t1+a)&(x.index<t1+e)].values; s=p[(p.index>t2+a)&(p.index<t2+e)].values; c=x[(x.index>t2+a)&(x.index<t2+e)].values; print('  days %d-%d'%(a,e),'first %+.3f+-%.3f (%d)'%(np.median(f),bt(f),len(f)) if len(f)>3 else '-','second, pixels %+.3f+-%.3f (%d)'%(np.median(s),bt(s),len(s)) if len(s)>3 else '-','catalogue %+.3f+-%.3f (%d)'%(np.median(c),bt(c),len(c)) if len(c)>3 else '')
    if b=='zg':
        for n,y,t in(('p_first.csv',x[x.index<60400],t1),('p_second.csv',p[p.index>60700],t2)):
            y=y[y.index>t+20]; k=((y.index-t)//45).astype(int); q=y.groupby(k).agg(['median','size']); q=q[q['size']>1]; pd.DataFrame({'day':q.index*45+22,'off':(100*q['median']).round(2)}).to_csv(n,index=False)
p=pd.read_csv('lc_zi.csv').set_index('mjd').off.dropna(); a=p[p.index<60750].values; f=p[p.index>60880].values; d=np.median(f)-np.median(a); e=np.hypot(bt(a),bt(f)); print('i band: all images before the drop (%d) against after (%d): %+.3f +- %.3f'%(len(a),len(f),d,e)); m=np.sort(np.r_[a,f]); n=[np.median(q[:len(f)])-np.median(q[len(f):]) for q in (rng.permutation(np.r_[a,f]) for _ in range(5000))]; print('  shuffled as large: %.4f'%np.mean(np.array(n)>=d))
d=pd.read_csv('phot.csv'); S=5106303390063163008; d['b']=d.f.str.extract(r'_(z[gri])_')[0]; 
o={}
for c in [s for s in d.sid.unique() if s!=S]: pass
print('last images',{b:float(d[(d.b==b)].mjd.max()) for b in('zg','zr','zi')}); q=pd.read_csv('lc_zg.csv').set_index('mjd').off; print('image of 17 February 2025:',q[(q.index>60715)&(q.index<60730)].round(3).to_dict(),'February 2025:',q[(q.index>60690)&(q.index<60715)].round(3).to_dict()); print('from 7 October 2026 on:',{b:pd.read_csv(f'lc_{b}.csv').set_index('mjd').off.loc[lambda v:v.index>61320].agg(['median','size']).round(3).to_dict() for b in('zg','zr','zi')})
