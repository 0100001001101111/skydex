"""One mass sets everything: total light, wobble, mass ratio, height above the neighbours' line, and eclipse shape. Sum of chi2 for each kind of third body, for three apertures and with a date-free check."""
import numpy as np,pandas as pd,shape as s
from shape import *
from shape2 import binned
from cases import rad
import light as Li
from scipy.optimize import least_squares
grid=np.linspace(.3,1.1,801); T=np.array([Li.L(x) for x in grid]); MGg=-2.5*np.log10(T[:,0])
def height(F,a,b): c=-2.5*np.log10(T[:,a]/T[:,b]); return np.interp(2.5*np.log10(F[a]/F[b]),-c,MGg)+2.5*np.log10(F[0])
def lightpart(mi,kind):
    best=None
    for a0 in (.1,.7):
        o=least_squares(lambda y:Li.res([mi,*y],kind,0),[a0,Li.PX,Li.q3,0],bounds=([0,1.1,.7,-.6],[2.5,1.5,1.,.6])); best=o if best is None or o.cost<best.cost else best
    M3,pair,third=Li.parts([mi,*best.x],kind); F=pair+third; r=best.fun; h=.5*(height(F,1,2)+height(F,0,5)); return dict(M3=M3,light=(r[:8]**2).sum(),wob=r[-1]**2,other=(r[8:11]**2).sum(),h=h,high=((.465-h)/.17)**2,share=(pair/F)[8]/2)
def shapepart(C,mi,share): 
    e=1e-3; r=rad(mi); return fit(C,([r*.95,0,0,share*.93,share*.93],[r*1.05,2,2,share*1.07,share*1.07]))
if __name__=='__main__':
    S=(61,62,63,64,88,89,90,95); out=[]
    for ap in (2.2,1.5,3.):
        with PE(8) as ex: A=np.vstack(list(ex.map(s.one,[(q,ap) for q in S])))
        C=binned(A)
        for kind,ms in (('K',np.arange(.42,.605,.02)),('dark',np.arange(.60,.785,.02))):
            for mi in ms:
                l=lightpart(mi,kind); o=shapepart(C,mi,l['share']); tot=l['light']+l['wob']+l['other']+l['high']+2*o.cost; out.append(dict(ap=ap,kind=kind,m=mi,**l,shape=2*o.cost,bA=o.x[1],bB=o.x[2],tot=tot))
    d=pd.DataFrame(out); d.to_csv('joint.csv',index=False); print(d[d.ap==2.2].round(3).to_string(index=False))
    for ap,g in d.groupby('ap'): 
        b=g.loc[g.groupby('kind').tot.idxmin()].set_index('kind'); print('aperture',ap,'best:',b[['m','M3','light','wob','other','high','share','shape','bA','bB','tot']].round(2).to_string(),'\n   K minus dark: %.1f'%(b.tot['K']-b.tot['dark']))
