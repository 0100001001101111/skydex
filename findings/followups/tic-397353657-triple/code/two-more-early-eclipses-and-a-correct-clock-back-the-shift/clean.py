"""Sector 1751 again with image shifts and stray light removed: helpers are trained on the light outside all eclipses, together with a slow curve for each unbroken piece of data"""
from lc import *
def clean(p,S,mask,npc=3,knot=.6,ap=2.6):
    Z=zipfile.ZipFile(p); n=[a for a in Z.namelist() if a.endswith('.fits')][0]; h=fits.open(io.BytesIO(Z.read(n))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); q=d['QUALITY'].astype(int); ok=(q==0)&np.isfinite(t)&np.isfinite(F).all((1,2)); t,F=t[ok],F[ok]
    b,_=load(p,ap=ap,**S); b=b[b.q==0].reset_index(drop=True); x,y=_['x'],_['y']; Y,X=np.mgrid[:F.shape[1],:F.shape[2]]; R=np.hypot(X-x,Y-y); D=F-np.median(F,0); D=D-np.median(D[:,R>4],1)[:,None,None]; O=D[:,R>3.5]; O=np.clip(O/np.array([mad(v) for v in O.T]),-6,6); pc=np.linalg.svd(O-O.mean(0),full_matrices=False)[0][:,:npc]*len(t)**.5
    H=np.column_stack([b.cx/mad(b.cx),b.cy/mad(b.cy),(b.sky-b.sky.median())/mad(b.sky),(b.cx/mad(b.cx))**2,(b.cy/mad(b.cy))**2,pc]); H=np.clip(H,-8,8); out=~mask(t); seg=np.cumsum(np.r_[0,np.diff(t)>.15]); A=[]
    for s in np.unique(seg):
        g=seg==s; L=t[g].max()-t[g].min(); k=max(1,int(round(L/knot))); T=np.linspace(t[g].min(),t[g].max(),k+1)
        for i in range(k+1): e=np.zeros(k+1); e[i]=1; A.append(np.where(g,np.interp(t,T,e),0))
    A=np.column_stack([np.array(A).T,H]); w=out.copy()
    for _ in range(6): c,*_r=np.linalg.lstsq(A[w],b.f.values[w],rcond=1e-8); r=b.f.values-A@c; w=out&(np.abs(r)<4*mad(r[w]))
    nb=np.shape(A)[1]-H.shape[1]; return t,b.f.values-H@c[nb:],b.f.values-A@c,mad(r[w]),b
if __name__=='__main__':
    S=dict(ra=70.7945458817766,de=17.9888419866493,pma=3.,pmd=-98.9)
    m=lambda t:np.abs(((t-T0)/H+.5)%1-.5+15/1440/H)*H*1440<75    # hides from 90 minutes before to 60 minutes after the clock time
    grid=np.arange(-75,45.1,1.)
    for npc,knot,ap in((3,.6,2.6),(0,.6,2.6),(6,.6,2.6),(3,1.2,2.6),(3,.4,2.6),(3,.6,1.8),(3,.6,3.3)):
        t,f,r,s,b=clean('tc/T_1751.zip',S,m,npc,knot,ap); L={}
        for n in(1144,1147,1148):
            x=(t-T0-n*H)*1440; g=(x>-170)&(x<170); 
            for lab in('level','free line'):
                ch=[]
                for z in grid:
                    q=r[g]+(.0174 if n%2 else .0183)*shape(x[g]-z,20.9,3.33)
                    if lab=='free line': A=np.c_[np.ones(g.sum()),x[g]/200]; q=q-A@np.linalg.lstsq(A,q,rcond=None)[0]
                    ch.append((q**2).sum()/s**2)
                ch=np.array(ch)-min(ch); ok=grid[ch<1]; L[n,lab]=(grid[ch.argmin()],ok.min(),ok.max(),*[np.interp(v,grid,ch) for v in(0,-12.6,-23.3)])
        print('helpers %d, slow curve %.1f d, circle %.1f px: scatter %.5f'%(npc,knot,ap,s)); print('\n'.join('    %d %-9s shift %+.0f (%+.0f to %+.0f); worse at 0: %.1f, at -12.6: %.1f, at -23.3: %.1f'%(n,l,*v) for (n,l),v in L.items()))
        if (npc,knot,ap)==(3,.6,2.6): pd.DataFrame(dict(t=t,f=f,r=r)).round(6).to_csv('clean_1751.csv',index=False)
