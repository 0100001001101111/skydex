"""HD 178774: could the companion be one ordinary star? For each star mass and light motion the orbit gives a companion mass; a normal star of that mass gives a certain light, and so a certain light motion. Where both agree the solution is consistent; its chi2 is compared with a dark companion."""
from grif import *
MM=[1.0,1.33,1.61,1.86,2.05,2.3,2.75,3.4,3.9,4.7];MG=[4.6,3.3,2.45,1.85,1.45,1.05,.45,-.25,-.65,-1.1]   # Gaia G of normal stars (Pecaut & Mamajek table; B stars from MV), about 0.3 mag uncertain
g4=next(r for r in csv.DictReader(open('g4.csv')) if r['source_id'].startswith('4305'))
def one(a):
    M1,b=a;d,q=prep('h17');c,q=gfit(d,M1,[q],beta=b,use=False);return M1,b,c,q[6]
if __name__=='__main__':
    from multiprocessing import Pool
    Bs=np.arange(.40,1.101,.05);J=[(m,b) for m in(3.5,3.9,4.3,4.8,5.2) for b in Bs]
    with Pool(6) as p:X=p.map(one,J,chunksize=3)
    Gt=float(g4['phot_g_mean_mag']);w=float(g4['parallax'])-float(g4['tentative_parallax_bias'])
    x=[r for r in X if r[0]==4.3];m=min(r[2] for r in x);print('star 4.3: light motion: chi2 above best, companion: '+', '.join('%.2f: %.1f, %.2f'%(r[1],r[2]-m,r[3]) for r in x))
    for AG,lab in((1.20,'Gaia dust'),(.9,'less dust'),(1.5,'more dust')):
        T=Gt-AG+5*np.log10(w/100);print('%s: total absolute G %.2f'%(lab,T))
        for M1 in(3.5,3.9,4.3,4.8,5.2):
            x=[r for r in X if r[0]==M1];b=np.linspace(.4,1.1,701);c=np.interp(b,Bs,[r[2] for r in x]);M=np.interp(b,Bs,[r[3] for r in x])
            for off in(0.,.5):
                l=np.minimum(10**(-.4*(np.interp(M,MM,MG)+off-T)),.95);need=1-l*(M1+M)/M;z=b-need;k=np.where(z[:-1]*z[1:]<0)[0];dark=np.interp(1,b,c)
                print('   star %.1f, normal star%s: '%(M1,' 0.5 mag fainter' if off else '')+('; '.join('companion %.2f, light %.3f, light motion %.2f, chi2 %+.1f against dark'%(M[i],l[i],b[i],c[i]-dark) for i in k) or 'no consistent solution'))
