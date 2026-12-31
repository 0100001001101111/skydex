"""Depth of the dips in ZTF green and red against TESS, for the three stars. Dip shape and clock from the TESS light of the entry; only the depth is free. Controls: the same dip planted with the TESS depth at 200 other phases, nothing planted, small shifts, odd and even dips, two halves of the years. -> colour.csv, p_*.csv"""
from ground import *
F=pd.read_csv('entry/folded.csv'); R=[]
def shape_(tic):
    d=F[F.tic==tic]; h=d.hours.values; m=-1085.7*np.log(d.flux.values); e=1085.7*d.error.values; L=C.duration_h[tic]; m=m-np.median(m[abs(h)>L*.75]); b=None
    for D in np.arange(.7*L,1.4*L,.05):
        for q in np.arange(0,.9,.05):
            w=trap(h,1,D,D*q); a=(w*m/e**2).sum()/(w*w/e**2).sum(); s=(((m-a*w)/e)**2).sum()
            if b is None or s<b[0]: b=(s,D,q,a,(w*w/e**2).sum()**-.5)
    return b[1:]
def meas(h,M,e,D,q,sel=True):
    w=trap(h,1,D,D*q)*sel; j=(w>0)&np.isfinite(M); b=(w[j]**2/e[j]**2).sum(); return ((w[j]*M[j]/e[j]**2).sum()/b if b else np.nan,b**-.5 if b else np.nan,int(j.sum()))
if __name__=='__main__':
    for tic in S:
        D,q,a,ae=shape_(tic); P=C.period_d[tic]; print('\nTIC',tic,'TESS shape: %.2f h long, flat part %.2f, depth %.1f +- %.1f mmag'%(D,q,a,ae))
        both=[]
        for b in 'gr':
            L=load(tic)
            if 'ZTF '+b not in L: continue
            t,m,e,g=L['ZTF '+b]; h=fold(t,tic); M,sp=clean(t,m,e,g,abs(h)>D/2+.2,3 if tic==82202335 else 0); s=1.48*np.nanmedian(abs(M)); M=np.clip(M,-4*s,99); e=np.maximum(e,s); x=meas(h,M,e,D,q)
            pl=[];no=[]
            for u in np.linspace(.08,.92,200): k=fold(t,tic,u); pl.append(meas(k,M+trap(k,a,D,D*q),e,D,q)[0]); no.append(meas(k,M,e,D,q)[0])
            pl,no=np.array(pl),np.array(no); er=max(np.nanstd(no),x[1]); print('ZTF %s points %d scatter %.0f | depth %.1f +- %.1f from %d | planted TESS depth: %.1f +- %.1f, range %.1f to %.1f, as low as real %d of 200 | nothing planted: %.1f +- %.1f, as deep as real %d of 200'%(b,len(t),s,x[0],er,x[2],np.nanmean(pl),np.nanstd(pl),np.nanmin(pl),np.nanmax(pl),(pl<=x[0]).sum(),np.nanmean(no),np.nanstd(no),(no>=x[0]).sum()))
            E=np.round((t-C.t0_bjd_tdb[tic]+2457000)/P).astype(int); Y=t<np.median(t[abs(h)<D/2]); print('   even %.1f +- %.1f (%d) odd %.1f +- %.1f (%d) | early %.1f +- %.1f late %.1f +- %.1f'%(*meas(h,M,e,D,q,E%2==0),*meas(h,M,e,D,q,E%2!=0),*meas(h,M,e,D,q,Y)[:2],*meas(h,M,e,D,q,~Y)[:2]),'| shifted by -0.2/-0.1/+0.1/+0.2 h:',[round(float(meas(h-y,M,e,D,q)[0]),1) for y in (-.2,-.1,.1,.2)]); R.append((tic,b,x[2],x[0],er,a,ae)); both.append((x[0],er))
            if tic==377390231:
                o=open('p_%s.csv'%b,'w'); o.write('x,y\n')
                for c in np.arange(-3,3.01,.5): i=(abs(h-c)<.25)&np.isfinite(M); w=1/e[i]**2; o.write('%.2f,%.1f\n'%(c,-(w*M[i]).sum()/w.sum()))
        if len(both)==2: x=np.array(both); w=1/x[:,1]**2; v=(x[:,0]*w).sum()/w.sum(); print('  both bands %.1f +- %.1f; TESS minus ZTF %.1f = %.1f sigma'%(v,w.sum()**-.5,a-v,(a-v)/np.hypot(w.sum()**-.5,ae)))
    d=F[F.tic==377390231]; h=d.hours.values; m=1085.7*np.log(d.flux.values); w=1/d.error.values**2; o=open('p_t.csv','w'); o.write('x,y\n')
    for c in np.arange(-3,3.01,.5): i=abs(h-c)<.25; o.write('%.2f,%.1f\n'%(c,(m[i]*w[i]).sum()/w[i].sum()))
    pd.DataFrame(R,columns='tic,band,points,depth_mmag,err,tess_mmag,tess_err'.split(',')).to_csv('colour.csv',index=False,float_format='%.2f')
