"""The same eclipse times from the official 2-minute light curves (raw SAP light, only images without a flag), whole and cut"""
from astropy.io import fits
import glob,sys
from times import shp,mad,T0,P,ph,np,pd
def rd(s):
    d=fits.open(f'lc2/S{s}.fits')[1].data; return pd.DataFrame(dict(t=d['TIME'].astype(float),f=d['SAP_FLUX'].astype(float),fp=d['PDCSAP_FLUX'].astype(float),q=d['QUALITY'].astype(int),cx=d['POS_CORR1'].astype(float),cy=d['POS_CORR2'].astype(float))).assign(sector=s)
L=pd.concat([rd(int(f.split('S')[-1][:-5])) for f in glob.glob('lc2/S*.fits')]); L['f']=L.f.astype(float); L=L[np.isfinite(L.t)&np.isfinite(L.f)&np.isfinite(L.cx)]; L['cad']=2.
B={0:(82.,3.),1:(73.,2.5)}; e=pd.read_csv('src/events.csv').set_index('halfcycle'); PR=pd.read_csv('predict.csv').set_index('halfcycle')
def tfit(m,y,n,dep=None,H=None,deg=2,grid=np.arange(-40,40.01,.25)):
    A=[np.ones(len(m))]+[(m/300)**i for i in range(1,deg+1)]+([] if H is None else list(H.T)); Q,_=np.linalg.qr(np.array(A).T); yy=y-Q@(Q.T@y); R=[]
    for z in grid:
        s=-shp(m-z,*B[n%2]); s=s-Q@(Q.T@s); d=(s@yy)/(s@s) if dep is None else dep; R.append((((yy-d*s)**2).sum(),d))
    R=np.array(R); i=R[:,0].argmin(); s2=R[i,0]/(len(m)-6); j=slice(max(0,i-6),i+7); q=np.polyfit(grid[j]-grid[i],(R[j,0]-R[i,0])/s2,2); return grid[i]-q[1]/2/q[0],q[0]**-.5,R[i,1],s2**.5
if __name__=='__main__':
    O=[]; G=L[L.q==0]
    for s in sorted(L.sector.unique()):
        for n in range(-2,140):
            c=T0+(n//2)*P+(n%2)*ph*P; g=G[(G.sector==s)&(np.abs(G.t-c)<.28)].sort_values('t'); m=(g.t.values-c)*1440
            if len(g)<60: continue
            core=np.abs(m-PR.best[n])<90; whole=(m<-105).sum()>20 and (m>105).sum()>20 and core.sum()>.93*90
            if core.sum()<15 or ((m<-105).sum()<20 and (m>105).sum()<20): continue
            H=np.c_[(g.cx-g.cx.median())/mad(g.cx),(g.cy-g.cy.median())/mad(g.cy)]; y=g.f.values/np.median(g.f)
            r=tfit(m,y,n,H=np.clip(H,-6,6)) if whole else (np.nan,)*4; O.append((s,n,n%2,'whole' if whole else 'cut',core.sum()/90,r[0],r[1],r[2],r[3],n in e.index))
    O=pd.DataFrame(O,columns='sector halfcycle secondary kind cover seen err depth scatter used'.split()); O['entry_oc']=O.halfcycle.map(e.oc_min); O['best']=O.halfcycle.map(PR.best); O['linear']=O.halfcycle.map(PR.linear); O['minus_entry']=O.seen-O.entry_oc; O['model']=O.seen-O.best; O.round(4).to_csv('spoc.csv',index=False)
    w=O[(O.kind=='whole')]; u=w[w.used]; print('shared whole eclipses %d: own - entry median %+.2f spread %.2f; minus model rms %.2f'%(len(u),u.minus_entry.median(),mad(u.minus_entry),((u.model-u.model.median())**2).mean()**.5)); print(w[~w.used].drop(columns=['entry_oc','minus_entry']).round(2).to_string(index=False)); print('cut'); print(O[O.kind=='cut'][['sector','halfcycle','cover','used']].round(2).to_string(index=False)); print('sector 81:',w[w.sector==81][['halfcycle','seen','entry_oc','model']].round(2).values.tolist())
