"""Time of every eclipse with the fitted shape; separate clocks for the two eclipses; ground data; sizes, and temperature from brightness and distance."""
import numpy as np,pandas as pd,re
from ecl import *
p=np.loadtxt('best.csv',delimiter=',',skiprows=1); B=np.loadtxt('boot.csv',delimiter=',',skiprows=1); o=[]
for q in EV:
    g=ev==q; best=[]
    sh=np.arange(-.03,.0301,.001)
    for s_ in sh: m=flux(t[g]-s_,p,(.35,.25),ex[g]); A=np.c_[m,np.ones(g.sum()),t[g]-t[g].mean()]/e[g][:,None]; b=np.linalg.lstsq(A,y[g]/e[g],rcond=None)[0]; best.append(((y[g]/e[g]-A@b)**2).sum())
    best=np.array(best); red=max(1,best.min()/(g.sum()-4)); i=best.argmin(); i=min(max(i,2),len(sh)-3); a,b_,c=np.polyfit(sh[i-2:i+3],best[i-2:i+3],2); o.append((ev[g][0]//10,ty[g][0],-b_/2/a,(red/a)**.5))
o=np.array(o); print('eclipse shifts (cycle, type, minutes, error)',[(int(a),int(b),round(c*1440,1),round(d*1440,1)) for a,b,c,d in o])
z=[]
for k in(0,1): g=o[:,1]==k; W=1/o[g,3]**2; X_=np.c_[np.ones(g.sum()),o[g,0]]; C=np.linalg.inv((X_*W[:,None]).T@X_); b=C@((X_*W[:,None]).T@o[g,2]); r=((o[g,2]-X_@b)**2*W).sum()/(g.sum()-2); z.append((p[1]+b[1],(C[1,1]*max(r,1))**.5)); print(('primary','secondary')[k],'period %.6f +- %.6f, chi2/dof %.2f'%(*z[-1],r))
dP=z[1][0]-z[0][0]; er=np.hypot(z[0][1],z[1][1]); print('difference of the two periods %.6f +- %.6f d; gap change per year %.2f +- %.2f min'%(dP,er,dP*365.25/p[1]*1440,er*365.25/p[1]*1440))
G=pd.read_csv('entry/ground.csv'); G['t']=G.bjd_tdb-2457000; print('ground years',G.groupby('band').t.agg(lambda v:'%.1f-%.1f'%(2014.94+v.min()/365.25,2014.94+v.max()/365.25)).to_dict())
for bd,x in G[G.band!="z"].groupby("band"):
    m=flux(x.t.values,p,(.35,.25),np.full(len(x),.001)); mm=-2.5*np.log10(1+m); w=1/np.hypot(x.mag_unc,.02)**2; A=np.c_[mm,np.ones(len(x))]; C=np.linalg.inv((A*w.values[:,None]).T@A); b=C@((A*w.values[:,None]).T@x.delta_mag.values); print(bd,'points in eclipse',(m<-.03).sum(),'depth against the model %.2f +- %.2f'%(b[0],C[0,0]**.5))
m=flux(np.array([T_:=2524.65411693-1802.5]),p,(.35,.25),np.array([.0005]))[0]; print('Gaia pass in eclipse: predicted %.3f mag, seen 0.190 (G) 0.195 (BP) 0.195 (RP)'%(-2.5*np.log10(1+m)))
f=np.linspace(0,p[1],40001); d,a=geom(p[0]+f,*p[:4],p[6]); R1=p[4]/(1+p[5]); R2=R1*p[5]; print('r1 %.4f r2 %.4f; surface light ratio %.2f'%(R1,R2,p[7]/(1-p[7])/p[5]**2)); print('bootstrap surface ratio %.2f +- %.2f, r1 +- %.4f r2 +- %.4f, e %.3f +- %.3f'%(np.mean(B[:,7]/(1-B[:,7])/B[:,5]**2),np.std(B[:,7]/(1-B[:,7])/B[:,5]**2),np.std(B[:,4]/(1+B[:,5])),np.std(B[:,4]*B[:,5]/(1+B[:,5])),np.mean(np.hypot(B[:,2],B[:,3])),np.std(np.hypot(B[:,2],B[:,3]))))
print('longest flat part: second eclipse hidden for %.1f h'%(24*(((d<R1-R2)&~a).sum())*f[1]))
rows=[]
for l in open('eem.txt'):
    v=l.split()
    if len(v)>14 and re.match(r'^[ABFG]\d',v[0]) and l[0]!='#':
        try: rows.append((float(v[1]),float(v[3]),float(v[11])))
        except ValueError: pass
Q=np.array(sorted(rows))
for M in(3.2,4.,4.8):
    A=(M*(p[1]/365.25)**2)**(1/3)*215.03; r=[]
    for Te in(6500,7000,7500,8000,8500,9000,10000): bc,c0=np.interp(Te,Q[:,0],Q[:,1]),np.interp(Te,Q[:,0],Q[:,2]); AG=1.9*(1.320-c0); S=(R1**2+R2**2)*A**2; MG=4.74-2.5*np.log10(S*(Te/5772)**4)-bc; r.append((Te,round(10**((14.387-MG-AG+5)/5)/1000,2),round(AG,1)))
    print('total mass %.1f: radii %.2f %.2f; temperature, distance in kpc, dust:'%(M,R1*A,R2*A),r)
print('Gaia distance %.2f kpc (with +0.03 mas offset %.2f)'%(1/.37858,1/.40858))
