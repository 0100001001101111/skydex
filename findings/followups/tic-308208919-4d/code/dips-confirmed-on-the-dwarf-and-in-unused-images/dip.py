"""Dip of TIC 308208919 with the published times fixed: strength, per sector, other phases, other places in the image, bright/dark images."""
import numpy as np,json
P,T0=4.277488,2460054.0906-2457000; DUR=.40; ZERO=20.44; TM=16.212; FL=10**(.4*(ZERO-TM))
RESP={2:.83,29:.93,69:.83,96:.71,106:.91,107:.95}  # share of a star's light that the spot fit returns, from two isolated stars (scale.py)
SEC=[2,29,69,96,106,107]; Z={s:dict(np.load(f'cube_s{s}.npz')) for s in SEC}
def share(t,cad,shift,dur=DUR,P=P):
    h=(t-T0-shift+P/2)%P-P/2; h=np.abs(h)*24
    return np.clip(np.minimum(h+cad/2,dur/2)-np.maximum(h-cad/2,-dur/2),0,None)/cad
OFF=range(-9,10)
def noise(s): return 1.4826*np.median(np.abs(Z[s]['S']),0)
N={s:noise(s) for s in SEC}
def use(s,which):
    z=Z[s]; b=z['bg']; lim=np.percentile(b,60) if which!='all' else None
    return np.ones(len(b),bool) if which=='all' else (b<=lim if which=='dark' else b>lim)
def fit(shift,secs=SEC,which='all',dur=DUR,dy=0,dx=0,full=False):
    a=b=0
    for s in secs:
        z=Z[s]; g=share(z['t'],float(z['cad']),shift,dur); u=(g>0)&use(s,which); g=g[u]
        if full:
            iy,ix=int(z['iy']),int(z['ix']); y=z['S'][u][:,iy-11:iy+12,ix-11:ix+12]/RESP[s]; n=N[s][iy-11:iy+12,ix-11:ix+12]/RESP[s]
            y=np.clip(y,-5*n,5*n); a=a-np.tensordot(g,y,1)/n**2; b=b+(g*g).sum()/n**2
        else:
            iy,ix=int(z['iy'])+dy,int(z['ix'])+dx; n=N[s][iy,ix]/RESP[s]; y=np.clip(z['S'][u,iy,ix]/RESP[s],-5*n,5*n)
            a-=(g*y).sum()/n**2; b+=(g*g).sum()/n**2
    return a/b,b**-.5
if __name__=='__main__':
    rng=np.random.default_rng(1); sh=rng.uniform(.06,P-.06,1000)
    def rep(name,**k):
        d,e=fit(0,**k); z=np.array([(lambda v:v[0]/v[1])(fit(x,**k)) for x in sh]); f=max(1,1.4826*np.median(np.abs(z-np.median(z))))
        r=dict(depth=round(float(d/FL*100),2),err=round(float(e*f/FL*100),2),sigma=round(float(d/e/f),1),best_other=round(float(z.max()/f),1),widen=round(float(f),2)); print(name,r,flush=True); return r
    out={'all':rep('all')}
    for s in SEC: out[f's{s}']=rep(f's{s}',secs=[s])
    for w in ('dark','bright'): out[w]=rep(w,which=w)
    for q in (.3,.4,.5,.6,.7,.8): out[f'dur{q}']=rep(f'dur{q}',dur=q)
    m,e=fit(0,full=True); z=m/e; out['map']=np.round(z,1).tolist(); c=z.copy(); c[9:14,9:14]=0
    print('map at dwarf %.1f'%z[11,11],'best elsewhere (>2 px) %.1f'%c.max(),'most negative %.1f'%c.min(),'scatter %.2f'%c.std(),'places',(c!=0).sum())
    print(np.round(z[7:16,7:16],1)); json.dump(out,open('dip.json','w'))
    # fine time offset and period from TESS alone
    best=[(fit(x)[0]/fit(x)[1],x*24*60) for x in np.arange(-20,21,2)/1440]; print('best offset min',max(best))
