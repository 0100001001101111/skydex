"""How much do the times move with the settings? Every whole eclipse with 8 choices of baseline, image-shift correction, width of the window and shape; and with circles of 1.8 and 3.3 pixels"""
from times import *
from cover import S,one
import lcbase
B={0:(82.,3.),1:(73.,2.5)}
def ap(a):
    s,r=a; d,i=load(f'tc/T_{s}.zip',268.207742931112,68.4549812853947,47.4,32.6,ap=r); d['sector']=s; return d[d.q==0]
if __name__=='__main__':
    O=pd.read_csv('own.csv'); PR=pd.read_csv('predict.csv').set_index('halfcycle'); G=[s for s in S if s not in(17,20,23,47)]
    from multiprocessing import Pool
    with Pool(9) as p: AP={r:pd.concat(p.map(ap,[(s,r) for s in G])) for r in(1.8,3.3)}
    V=[]
    for q in O.itertuples():
        n=q.halfcycle; c=T0+(n//2)*P+(n%2)*ph*P; w,k=B[n%2]; row={'n':n,'s':q.sector,'used':q.used}
        for lab,DD,half,deg,hp in(('base',D,.28,2,True),('no shifts',D,.28,2,False),('line',D,.28,1,True),('cubic',D,.28,3,True),('short',D,.19,2,True),('circle1.8',AP[1.8],.28,2,True),('circle3.3',AP[3.3],.28,2,True)):
            g=DD[(DD.sector==q.sector)&(np.abs(DD.t-c)<half)].sort_values('t'); row[lab]=fit(g,c,w,k,deg=deg,hp=hp)[0]-PR.best[n]
        # first and second half of the eclipse separately: asymmetry = trouble
        V.append(row)
    V=pd.DataFrame(V); c=V.columns[3:]; V[c]=V[c]-V.loc[V.used,c].median(); V['spread']=V[c].std(axis=1); V.round(3).to_csv('settings.csv',index=False); print('minus the model of the entry (offset of shared eclipses removed)'); print(V[~V.used].round(2).to_string(index=False)); print('shared eclipses: spread of residual per setting',{k:round(mad(V.loc[V.used,k]),2) for k in c},' rms base',round((V.loc[V.used,'base']**2).mean()**.5,2)); print('largest among the 50 shared:',V[V.used].assign(a=V.base.abs()).sort_values('a').tail(5)[['n','s','base','circle1.8','no shifts']].round(2).to_string(index=False))
