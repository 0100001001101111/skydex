"""Three eclipses of Sector 1751 (one whole, two cut by gaps) and the same windows cut out of whole eclipses of other sectors"""
from lc import *
from concurrent.futures import ProcessPoolExecutor as PE
D={s:pd.read_csv(f'lc_{s}.csv') for s in(43,44,70,71,1751)}; G={s:d[(d.q==0)&(np.abs(d.cx)<8*mad(d.cx))&(np.abs(d.cy)<8*mad(d.cy))].reset_index(drop=True) for s,d in D.items()}
if __name__=='__main__':
    print('whole eclipses, own light curves'); O=[]
    for s in G:
        for n in range(-2,1152):
            c=T0+n*H; g=G[s][np.abs(G[s].t-c)<.09]
            m=(g.t-c)*1440
            if len(g)==0 or (m<-60).sum()<2 or (m>60).sum()<2 or (np.abs(m)<100).sum()<.8*200*60/(np.median(np.diff(G[s].t))*86400): continue
            r=dip(G[s],c,half=.25); O.append((s,n,n%2,c+r[0]/1440,r[0],r[1],r[2],r[3]))
    O=pd.DataFrame(O,columns='sector n secondary t shift err depth scatter'.split()); e=pd.read_csv('src/eclipses.csv'); j=O.merge(e,left_on='n',right_on='halfcycle',how='left'); O.round(5).to_csv('own_times.csv',index=False)
    df=j['shift']-j.oc_min; print(len(O),'measured;',j.halfcycle.notna().sum(),'also in the entry; own minus entry: median %+.2f, spread %.2f min'%(df.median(),mad(df.dropna())))
    for s,g in O.groupby('sector'): print('  sector %d: n %2d, shift pri %+.2f sec %+.2f (spread %.2f, median error %.2f) depth pri %.4f sec %.4f, light scatter %.5f'%(s,len(g),g['shift'][g.secondary==0].median(),g['shift'][g.secondary==1].median(),mad(g['shift']),g.err.median(),g.depth[g.secondary==0].median(),g.depth[g.secondary==1].median(),g.scatter.median()))
    print(O[O.sector==1751].round(4).to_string(index=False))
