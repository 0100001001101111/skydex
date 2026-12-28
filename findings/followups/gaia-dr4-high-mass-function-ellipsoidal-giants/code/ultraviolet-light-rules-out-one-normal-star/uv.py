"""Could one normal star be the companion? Its near-ultraviolet light (GALEX) against what is seen. NUV-G of normal stars is measured on nearby dwarfs."""
import csv,numpy as np
R=[r for f in('dw_nuv.csv','dh_nuv.csv') for r in csv.DictReader(open(f))];v=lambda r,k:float(r[k] or 0)
E=np.array([.86*v(r,'e_bv') for r in R]);c=np.array([v(r,'bp_rp') for r in R])-1.3*E;g=np.array([v(r,'phot_g_mean_mag') for r in R])-2.5*E;n=np.array([v(r,'nuv_mag') for r in R]);k=(n>14.5)&(E<.06);n=n-7.5*E;x,y=c[k],(n-g)[k]
p=np.polyfit(x,y,3)
for _ in range(5):d=y-np.polyval(p,x);s=1.48*np.median(abs(d));q=abs(d)<3*s;p=np.polyfit(x[q],y[q],3)
print('dwarfs',k.sum(),'NUV-G at BP-RP .2 .4 .6 .8 1.0:',np.round(np.polyval(p,[.2,.4,.6,.8,1.]),2),'scatter %.2f'%s)
# normal stars: mass, absolute G, BP-RP (Pecaut & Mamajek table, rounded)
M=np.array([.70,.80,.88,.98,1.06,1.13,1.21,1.33,1.44,1.50,1.61,1.75,1.86,2.0,2.18]);MG=np.array([6.9,6.0,5.4,4.8,4.4,4.0,3.7,3.3,2.95,2.8,2.5,2.2,1.9,1.55,1.2]);CO=np.array([1.24,1.02,.94,.82,.75,.70,.63,.56,.50,.47,.38,.32,.22,.14,.08])
nuv=lambda m,dm,e:np.interp(m,M,MG)+dm+np.polyval(p,np.interp(m,M,CO))+7.5*e
G={r['source_id']:r for r in csv.DictReader(l for a,l in enumerate(open('g4.csv')) if a==0 or not l.startswith('solution_id'))};U={r['source_id']:r for r in csv.DictReader(open('g4x_nuv.csv'))}
O={r['source_id']:r for r in csv.DictReader(open('nss.csv'))}
def m2(f,m1,si=1.):
    a,b=.05,20.
    for _ in range(60):
        m=(a+b)/2
        if (m*si)**3/(m+m1)**2<f:a=m
        else:b=m
    return m
FIT={'5679':(.24,2.01),'5494':(.28,1.60),'4454':(.39,1.40)}
for i,u in U.items():
    r=G[i];o=O[i];w=v(r,'parallax')-v(r,'tentative_parallax_bias');dm=10-5*np.log10(w);e1,e2=v(u,'e_bv')*.86,v(r,'ag')/2.5;obs=v(u,'nuv_mag');f=float(o['semi_amplitude_primary'])**3*float(o['period'])/9.6525e6
    print(i,'NUV seen %.2f +- %.2f, E(B-V) map %.3f Gaia %.3f, distance %.2f kpc, f(M) %.3f'%(obs,v(u,'nuv_magerr'),e1,e2,1/w,f))
    for nm,m1,mm in(('lightest case: giant .25, edge-on',.25,m2(f,.25)),('giant 1.0, edge-on',1.,m2(f,1.)),('fit with a normal star',*FIT[i[:4]])):
        b=[nuv(mm,dm,e) for e in(e1,e2)];h=[nuv(mm/2,dm,e)-.753 for e in(e1,e2)];print('  %-34s companion %.2f suns: NUV of one normal star %.1f to %.1f -> too bright by %.1f to %.1f mag; of two equal stars %.1f to %.1f'%(nm,mm,min(b),max(b),obs-max(b),obs-min(b),min(h),max(h)))
    ok=[m for m in np.arange(.7,2.2,.01) if nuv(m,dm,max(e1,e2))>=obs-.5];print('  heaviest normal star the NUV allows (0.5 mag slack, more dust): %.2f suns'%(max(ok) if ok else np.nan))
w=csv.writer(open('points_uv.csv','w'));w.writerow(['mass','bright_5679','bright_5494','bright_4454'])
def ex(i,m):
    r,u=G[i],U[i];q=v(r,'parallax')-v(r,'tentative_parallax_bias');return v(u,'nuv_mag')-nuv(m,10-5*np.log10(q),max(v(u,'e_bv')*.86,v(r,'ag')/2.5))
for m in np.arange(1.,2.16,.05):w.writerow(['%.2f'%m]+['%.2f'%ex(next(i for i in U if i.startswith(s)),m) for s in('5679','5494','4454')])
