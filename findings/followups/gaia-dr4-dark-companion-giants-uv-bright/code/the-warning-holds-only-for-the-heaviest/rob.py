"""Is the drop at F 0.35-0.75 real? Other cuts, matched giants, hidden brightness; and the entry's own cuts for the heaviest class."""
from uvb import *
D=k>=.9;Z=ok&(P>300)
def fr(q,cut=1.):return f'{np.sum(exc[q]>cut)}/{q.sum()} = {100*np.mean(exc[q]>cut):.0f}%'
bins=((0,.1),(.1,.2),(.2,.35),(.35,.75),(.75,99))
for n,q in(('all cuts',Z),('dust<0.1, |b|>20',Z&(e<.1)&(abs(b)>20)),('colour<1.4',Z&(c<1.4)),('G<10.5',Z&(G<10.5)),('kappa error<0.05',Z&(ek<.05)),('faint giants M>0.3',Z&(M>.3)),('bright giants M<0.3',Z&(M<=.3))):
    print(n.ljust(20),' | '.join(f'F {a}-{z}: {fr(q&D&(F>=a)&(F<z))}' for a,z in bins))
print('threshold 0.5 mag    ',' | '.join(f'F {a}-{z}: {fr(Z&D&(F>=a)&(F<z),.5)}' for a,z in bins))
# matched: each giant with F .35-.75 gets 3 giants with F .2-.35 of the same colour, brightness and kappa
H=np.where(Z&D&(F>=.35)&(F<.75))[0];Q=np.where(Z&D&(F>=.2)&(F<.35))[0];sel=[]
for h in H:
    d=((c[Q]-c[h])/.06)**2+((M[Q]-M[h])/.3)**2+((k[Q]-k[h])/.05)**2;sel+=list(Q[np.argsort(d)[:3]])
sel=np.array(sel);print('matched: F .35-.75',np.sum(exc[H]>1),len(H),'vs F .2-.35',np.sum(exc[sel]>1),len(sel),'kappa medians',np.median(k[H]).round(3),np.median(k[sel]).round(3),'M',np.median(M[H]).round(2),np.median(M[sel]).round(2),'c',np.median(c[H]).round(2),np.median(c[sel]).round(2))
u=np.unique(sel);print('  p=%.1g (each matched giant once: %d/%d)'%(fisher_exact([[np.sum(exc[H]>1),np.sum(exc[H]<=1)],[np.sum(exc[u]>1),np.sum(exc[u]<=1)]])[1],np.sum(exc[u]>1),len(u)))
rng=np.random.default_rng(1);B=[np.mean(exc[rng.choice(H,len(H))]>1) for _ in range(3000)];print('  F .35-.75 bright share 95%% range %.0f-%.0f%%'%tuple(100*np.percentile(B,[2.5,97.5])))
# hidden near-ultraviolet brightness
hid=-2.5*np.log10(np.clip(10**(-.4*N)-10**(-.4*exp_),1e-12,None))-(G-M)-7.5*e
for a,z in bins:
    q=Z&D&(F>=a)&(F<z)&(exc>1);print(f'F {a}-{z}: hidden light, abs NUV 25/50/75%',np.percentile(hid[q],[25,50,75]).round(1),'share with far-UV detection',np.mean(FU[q]>0).round(2))
# entry's cut for the heaviest: colour<2, G<11, also stars whose normal brightness would be below the GALEX limit
A2=(F>=.75)&(k>=.9)&(P>300);J=A2&(c<2)&(G<11);print('heaviest class with GALEX match',A2.sum(),'entry cut',J.sum(),'bright',np.sum(exc[J]>1),'| all matches bright',np.sum(exc[A2]>1),' quality cuts',np.sum(A2&use),np.sum(exc[A2&use]>1))
C2=(F<.1)&(k>=.9)&(P>300)&(c<2)&(G<11)&(ek<.12);print('same cut, light companions: ',fr(C2))
n=[i for i in H if exc[i]<.3 and ek[i]<.08];print('heavy, dark, ultraviolet-normal',len(n),'of',len(H))
w=csv.writer(open('quiet.csv','w'));w.writerow('source_id,ra,dec,G,bp_rp,M_G,period,F,F_err,kappa,kappa_err,uv_excess'.split(','))
ra,de=g('ra'),g('dec')
for i in sorted(n,key=lambda i:G[i]):w.writerow([ids[i],round(ra[i],5),round(de[i],5),round(G[i],2),round(c[i],2),round(M[i],2),round(P[i],1),round(F[i],3),round(eF[i],3),round(k[i],3),round(ek[i],3),round(exc[i],2)])
