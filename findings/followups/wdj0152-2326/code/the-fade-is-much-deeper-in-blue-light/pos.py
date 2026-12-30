"""Position of the light when the star is faint, against its Gaia position, and shape against field stars"""
exec(open('dphot.py').read().split("if __name__")[0])
Q=pd.read_csv('decam.csv')
for f in sorted(glob.glob('dw/cut/A_*_img.fits')):
    k=f.split('/')[-1][2:-9]; q=Q[Q.f==k]
    if not len(q) or q.band.iloc[0]=='Y' or q.e.iloc[0]>.1: continue
    H=fits.getheader(f); a=fits.getdata(f).astype(float); W=WCS(H); y=(H['P_MJD-OB']-51544.5)/365.25-17.5; D=[];T=None
    for r in N[(N.iso&N.G.between(17,20.5))|(N.source_id==S)].itertuples():
        x,z=[float(v) for v in W.all_world2pix(r.ra+r.pmra*y/3.6e6/c,r.dec+r.pmdec*y/3.6e6,0)]; i,j=int(round(z)),int(round(x))
        if not(20<j<a.shape[1]-21 and 20<i<a.shape[0]-21): continue
        s=a[i-20:i+21,j-20:j+21]; d=np.hypot(*(np.indices(s.shape)-20)); s=s-np.median(s[d>14]); p,o=x-j+20,z-i+20; u,v=p,o; ii,jj=np.indices(s.shape)
        for _ in range(12): w=np.exp(-((jj-u)**2+(ii-v)**2)/2/2.**2)*s; u,v=u+2*((w*jj).sum()/w.sum()-u),v+2*((w*ii).sum()/w.sum()-v)
        if r.source_id==S: T=(u-p,v-o)
        elif np.hypot(u-p,v-o)<5: D.append((u-p,v-o))
    D=np.array(D); m=np.median(D,axis=0); s=1.48*np.median(abs(D-m)); print(k,'share %.2f'%q.f1.iloc[0],'offset x %+.3f y %+.3f arcsec'%tuple((np.array(T)-m)*.263),'| field spread %.3f'%(s*.263),'| circles %.2f %.2f %.2f'%tuple(q[['f0','f1','f2']].iloc[0]))
