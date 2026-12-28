"""(1) BD-05 4107 and other giants in the same relation. (2) Do the ultraviolet-bright controls have companions?"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from cold import *
    k=al&np.isfinite(A['mh']);S['mh']=np.array([-.1]);B,r,p,s=go('x',k,base+[lambda q:q['mh']]);B0,r0,p0,s0=go('x',al,base)
N=dict(l.strip().split(',') for l in open('names.csv'))
U={x['source_id']:x for x in csv.DictReader(open('targets_nuv.csv'))}
print('slopes: colour %.1f dust %.1f brightness %.2f metal %.2f'%(p[1],p[3],p[4],p[5]))
for i,x in U.items():
    c=float(x['bp_rp']);G=float(x['phot_g_mean_mag']);M=G+5*np.log10(float(x['parallax']))-10;mh=f(x['mh_gspspec'])
    if not 1.15<c<1.5:continue
    w=np.array([1,c-c0,(c-c0)**2,float(x['e_bv'])-.015,M+.17]);n=float(x['nuv_mag'])-G
    print(N[i],'colour %.2f M %.1f dust %.2f metal %s: excess %.2f (no metal term %.2f)'%(c,M,float(x['e_bv']),mh,(np.r_[w,mh]@p if mh==mh else np.nan)-n,w@p0-n))
if __import__('os').path.exists('dr4b.csv'):
    from scipy.stats import fisher_exact
    T={x['source_id']:x for x in csv.DictReader(open('dr4b.csv'))}
    sg=np.array([i in T and (T[i]['radial_velocity_origin'].startswith('nss') or f(T[i]['ruwe'])>1.4 or f(T[i]['rv_renormalised_gof'])>4) for i in B['id']]);ok=np.array([i in T for i in B['id']])
    for cut in(-.5,-.8):
        b=ok&(r<cut);n=ok&(abs(r)<.2);print('excess >',-cut,': companion signs',sg[b].sum(),'/',b.sum(),' normal',sg[n].sum(),'/',n.sum(),'p=%.2g'%fisher_exact([[sg[b].sum(),b.sum()-sg[b].sum()],[sg[n].sum(),n.sum()-sg[n].sum()]])[1])
else:open('idsB.txt','w').write(','.join(B['id']))
