"""Every eclipse that falls on TESS data, and which ones the entry left out"""
from lcbase import *
from multiprocessing import Pool
import glob
T0,P,ph=1706.955,28.9624522,.33106209
S=sorted(int(f.split('_')[-1][:-4]) for f in glob.glob('tc/T_*.zip'))
def one(s):
    d,i=load(f'tc/T_{s}.zip',268.207742931112,68.4549812853947,47.4,32.6,ap=2.6); d['sector']=s; return d,i
if __name__=='__main__':
    with Pool(9) as p: R=p.map(one,S)
    D=pd.concat([r[0] for r in R]); D.to_pickle('all.pkl'); e=pd.read_csv('src/events.csv'); have=set(e.halfcycle); fc=pd.read_csv('src/events.csv').set_index('halfcycle')
    print({s:(round(r[1]['x'],1),round(r[1]['y'],1),r[1]['flux']) for s,r in zip(S,R)})
    for n in range(-6,140):
        c=T0+(n//2)*P+(n%2)*ph*P; g=D[np.abs(D.t-c)<.3]; m=(g.t-c)*1440
        if len(g) and n not in have: cad=np.median(np.diff(np.sort(g.t)))*1440; k=g[np.abs(m)<75]; print(n,'secondary' if n%2 else 'primary','%.3f'%c,'sectors',sorted(g.sector.unique()),'images %d, within 75 min %d (good %d of %.0f expected)'%(len(g),len(k),(k.q==0).sum(),150/cad),'covers %+.0f..%+.0f'%(m.min(),m.max()),'quality',dict(g.q[(g.q>0)&(np.abs(m)<100)].value_counts()))
