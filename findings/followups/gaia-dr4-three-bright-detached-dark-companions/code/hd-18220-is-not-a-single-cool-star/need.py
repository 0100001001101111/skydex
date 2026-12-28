"""How much visible light must a hidden dwarf give to explain the ultraviolet of HD 18220? Compared with the other limits."""
import io,contextlib,numpy as np,csv
from cold import *
with contextlib.redirect_stdout(io.StringIO()):
    S['mh']=np.array([-.10]);k=al&np.isfinite(A['mh']);B,r,p,s=go('x',k,base+[lambda q:q['mh']])
D=[x for x in csv.DictReader(open('dwarfs1_nuv.csv')) if x['mh_gspspec'] and abs(float(x['mh_gspspec'])+.1)<.2 and float(x['e_bv'])<.05]
g=lambda k:np.array([float(x[k]) for x in D]);dG=g('phot_g_mean_mag');dM=dG+5*np.log10(g('parallax'))-10;dN=g('nuv_mag')-dG;dF=g('fuv_mag')
G0,N0=S['G'][0],S['N'][0];mu=G0-S['M'][0];rng=np.random.default_rng(0)
X0=lambda c,M,mh:np.array([1,c-c0,(c-c0)**2,S['ebv'][0]-.015,M+.17,mh])
print('excess at metallicity -0.10: %.2f mag; controls as bright %d of %d'%(-((N0-G0)-X0(S['c'][0],S['M'][0],-.1)@p),np.sum(r<=(N0-G0)-X0(S['c'][0],S['M'][0],-.1)@p),len(r)))
for n in(1,2):
    out=[]
    for _ in range(4000):
        mh=rng.normal(-.1,.12);c=S['c'][0]+.012+rng.normal(0,.01)
        gN=G0+.03+X0(c,S['M'][0],mh)@p+rng.normal(0,s)
        need=10**(-.4*N0)-10**(-.4*gN);cn=-2.5*np.log10(need)-mu        # absolute NUV of the hidden light
        q=rng.normal(0,.3);f=np.linspace(3,6,301)
        a=np.polyfit(dM[np.abs(dM-4.6)<1.2],dN[np.abs(dM-4.6)<1.2],2) if _==0 else a
        tot=f+np.polyval(a,f)+q-2.5*np.log10(n);i=np.argmin(abs(tot-cn));out.append((f[i],100*n*10**(-.4*(f[i]+mu-G0)),cn))
    o=np.array(out);print(n,'dwarf(s): M_G each %.2f, share %.1f %% (68%%: %.1f-%.1f, 95%%: %.1f-%.1f), hidden light NUV abs %.2f'%(np.median(o[:,0]),*np.percentile(o[:,1],[50,16,84,2.5,97.5]),np.median(o[:,2])))
q=(dF>0);print('dwarfs FUV-NUV by M_G:',[(m,round(float(np.median((dF-g('nuv_mag'))[q&(abs(dM-m)<.25)])),1),int((q&(abs(dM-m)<.25)).sum())) for m in(3.65,4,4.5,5)],'hidden light of target: %.1f'%(S['F'][0]-(-2.5*np.log10(10**(-.4*N0)-10**(-.4*(G0+9.68))))))
