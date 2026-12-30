"""1 airmass correction of the pixel result; 2 placebo steps in the quiet years; 3 ASAS-SN: 2018 drop, Dec 2020, late 2026, each star in turn; 4 search for a repeat"""
import pandas as pd,numpy as np
S=2274129833990167680; mad=lambda v:1.4826*(v-v.median()).abs().median()
def me(x): x=x.dropna(); return x.median(),1.253*mad(x)/max(1,len(x))**.5,len(x)
d=pd.read_csv('phot.csv'); air=d.groupby('mjd')[['air','see']].first()
W={'before':(58190,58312),'drop':(58313,58450),'aut2020':(59060,59180),'dec2020':(59180,59250),'spr2021':(59250,59400),'ref':(60440,60700),'2025':(60700,61100)}
print('1. pixels, 2.5 px, straight line in airmass and seeing fitted to the quiet images (MJD 60440-61100)')
for b in('zg','zr'):
    q=pd.read_csv(f'lc_{b}.csv').set_index('mjd').off.dropna(); a=air.reindex(q.index,method='nearest',tolerance=1e-5); k=q.index>60440
    X=np.c_[np.ones(len(q)),a.air-1.4,a.see-2]; kk=np.array(k)
    for _ in range(3): c=np.linalg.lstsq(X[kk],q.values[kk],rcond=None)[0]; r=q.values-X@c; kk=np.array(k)&(abs(r)<3*1.4826*np.median(abs(r[np.array(k)])))
    z=pd.Series(q.values-X@c,q.index); print(b,'slope per airmass %+.3f, per arcsec %+.3f'%(c[1],c[2]))
    v={n:me(z[(z.index>=l)&(z.index<h)]) for n,(l,h) in W.items()}
    print('  ',' '.join('%s %+.3f+-%.3f(%d)'%(n,*x) for n,x in v.items()),'| airmass',' '.join('%s %.2f'%(n,a.air[(a.index>=l)&(a.index<h)].median()) for n,(l,h) in W.items()))
    print('   step %+.3f+-%.3f'%(v['drop'][0]-v['before'][0],np.hypot(v['drop'][1],v['before'][1])))
print('2. placebo: same window lengths (122 d, 137 d) slid through ZTF light curve 2022-01 to 2026-01')
z=pd.read_csv('ztf.csv'); z=z[z.catflags==0]; print(z.groupby(['field','filtercode']).mjd.agg(['size','min','max']).round(0).to_string())
for b in('zg','zr'):
    x=z[(z.filtercode==b)&(z.field==867)].set_index('mjd').mag; n=x.groupby((x.index+.3).astype(int)).median()
    f=lambda t:(n[(n.index>=t)&(n.index<t+137)],n[(n.index>=t-122)&(n.index<t)]); a,c=f(58313); real=a.median()-c.median(); P=[]
    for t in range(59730,60925,5):
        a,c=f(t)
        if min(len(a),len(c))>=8: P.append((t,a.median()-c.median()))
    P=np.array(P); print(b,'real %+.3f; %d placebo positions, largest %+.3f, smallest %+.3f, scatter %.4f'%(real,len(P),P[:,1].max(),P[:,1].min(),P[:,1].std()))
print('3. ASAS-SN g, change between windows for the star and each comparison star')
o=pd.read_csv('asassn_nightly.csv'); ids=[c for c in o if c not in('camera','n')]
T=[('2018 drop','br',(58313,58450),(58000,58313)),('Dec 2020','bB',(59180,59250),(59060,59400)),('Dec 2020','br',(59180,59250),(59060,59400))]+[(f'Oct-Dec 2026 vs {n}',c,(61314,61420),w) for c in('br','cB') for n,w in(('Jan-Sep 2026',(61040,61314)),('Oct-Dec 2025',(60949,61041)))]
R=[]
for n,c,(l,h),(p,q) in T:
    y=o[o.camera==c]; A=y[(y.n>=l)&(y.n<h)]; B=y[(y.n>=p)&(y.n<q)&~((y.n>=l)&(y.n<h))]; r={}
    for i in ids:
        if min(A[i].notna().sum(),B[i].notna().sum())<4: continue
        a,b_=me(A[i]),me(B[i]); r[i]=(a[0]-b_[0],np.hypot(a[1],b_[1]),a[2])
    if str(S) not in r: print(n,c,'too few nights',len(A),len(B)); continue
    s=r[str(S)]; blue=('2273302382771505024','2276592430799302912','2274076297221555968'); cs=[v[0] for k,v in r.items() if k!=str(S) and k not in blue]
    print('%-32s %s star %+.3f+-%.3f (%d nights) | %d comparison stars: rms %.3f, %+.3f to %+.3f | others in the blue list %s'%(n,c,*s,len(cs),np.sqrt(np.mean(np.square(cs))),min(cs),max(cs),' '.join('%+.3f'%r[k][0] for k in blue if k in r)))
    R.append((n,c,*s,np.sqrt(np.mean(np.square(cs))),min(cs),max(cs)))
pd.DataFrame(R,columns='test camera change err nights comp_rms comp_min comp_max'.split()).round(4).to_csv('asassn_tests.csv',index=False)
print('4. repeat? ZTF field 867 by 60-day bins from Oct 2024, against 2022-01 to 2024-09')
for b in('zg','zr'):
    x=z[(z.filtercode==b)&(z.field==867)].set_index('mjd').mag; n=x.groupby((x.index+.3).astype(int)).median(); n=n-n[(n.index>59580)&(n.index<60584)].median(); g=n[n.index>=60584]
    q=g.groupby(((g.index-60584)//60)*60+60614).agg(['median','size',mad]); print(b,'last night',g.index.max(),' '.join('%d:%+.3f(%d)'%(i,r['median'],r['size']) for i,r in q.iterrows()))
    gg=np.diff(n.index[n.index>60300]); i=np.argsort(gg)[-3:]; print('   longest gaps',[(int(n.index[n.index>60300][j]),int(gg[j])) for j in i])
    m=n.groupby(((n.index-58180)//45)*45+58202).agg(['median','size']); m=m[m['size']>2]; pd.DataFrame({'year':(2018+(m.index-58119)/365.25).round(3),'off':(100*m['median']).round(2)}).to_csv(f'p_{b}.csv',index=False)
