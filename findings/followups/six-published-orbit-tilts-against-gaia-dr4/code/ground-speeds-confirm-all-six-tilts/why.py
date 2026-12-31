"""Do the new orbits reproduce the motions used for the published tilts? Gaia DR3 motion (simulated with the real visits inside the DR3 time window),
and the 25-year motion between Hipparcos and Gaia. Straight-line motion of the pair from the joint fit."""
import csv,numpy as np
from multiprocessing import Pool
from joint import *
DR3={r['source_id']:r for r in csv.DictReader(open('dr3.csv'))}; ID={r['star']:r['gaia_dr4_source_id'] for r in csv.DictReader(open('gaia_visits.csv'))}
def pos(t,p,i):
    P,e,f,Om,w,a,plx=p; X,Y,_=kep(np.asarray(t,float),P,e,f); ci=np.cos(i); cO,sO,cw,sw=np.cos(Om),np.sin(Om),np.cos(w),np.sin(w); return a*((cw*sO+sw*cO*ci)*X+(-sw*sO+cw*cO*ci)*Y),a*((cw*cO-sw*sO*ci)*X+(-sw*cO-cw*sO*ci)*Y)
def five(t,y,s,q,pf): D=np.c_[np.sin(q),np.cos(q),(t+547.9)/365.25*np.sin(q),(t+547.9)/365.25*np.cos(q),pf]; th=np.linalg.lstsq(D/s[:,None],y/s,rcond=None)[0]; return th
def one(n):
    s=Star(n); s.rvfit(); P,e,f=s.rx[1:4]; i0=s.ast(P,e,f)[3]; best=min((s.fit(np.radians(j),True) for j in (i0,180-i0)),key=lambda o:o.cost); p,i=best.x[:7],best.x[7]; it=np.degrees(np.arccos(np.cos(i)))
    ra,de=pos(s.t,p,i); z=s.y-p[6]*s.pf-ra*s.sn-de*s.cs; c=np.linalg.lstsq(s.base/s.s[:,None],z/s.s,rcond=None)[0]; mu=c[2:4]
    k=(s.t>-1073)&(s.t<-34); real=five(s.t[k],s.y[k],s.s[k],s.q[k],s.pf[k]); d=DR3[ID[n]]; pub3=np.array([float(d['pmra']),float(d['pmdec'])]); e3=np.array([float(d['pmra_error']),float(d['pmdec_error'])])
    h=[x.rstrip('\n').split('\t') for x in open('d/hgca_%s.tsv'%n.replace(' ',''))]; h=dict(zip(h[0],[x.strip() for x in h[-1]])); assert h['Gaia']==ID[n],n; hg=np.array([float(h['pmRAhg']),float(h['pmDEhg'])]); ehg=np.array([float(h['e_pmRAhg']),float(h['e_pmDEhg'])]); eg=np.array([float(h['e_pmRA']),float(h['e_pmDE'])])
    # orbit part of the Hipparcos-Gaia motion: mean place in Hipparcos years (1989.85-1993.21) and the DR3 five-parameter place at 2016.0
    th=np.linspace(-10099,-8872,400); hx,hy=(five(np.r_[th,th]-0,np.r_[np.zeros(400)+pos(th,p,i)[0],pos(th,p,i)[1]],np.ones(800),np.r_[np.full(400,np.pi/2),np.zeros(400)],np.zeros(800)),0) if 0 else (pos(th,p,i)[0].mean(),pos(th,p,i)[1].mean())
    def orbpart(p,i):
        ra,de=pos(s.t,p,i); g=five(s.t[k],ra[k]*s.sn[k]+de[k]*s.cs[k],s.s[k],s.q[k],s.pf[k]); a,b=pos(th,p,i); return g[2:4],(g[:2]-np.array([a.mean(),b.mean()]))/24.75
    dg,dh=orbpart(p,i); obs=pub3-hg; pred=dg-dh
    out='%s  tilt %.2f, visits inside the DR3 window %d\n  DR3 motion published %.2f %.2f; same visits, straight line %.2f %.2f; errors in the HGCA %.2f %.2f\n'%(n,it,k.sum(),*pub3,*real[2:4],*eg)
    out+='  25-year motion: Hipparcos-Gaia %.2f %.2f +- %.2f %.2f; our pair motion + orbit %.2f %.2f\n'%(*hg,*ehg,*(mu+dh))
    out+='  change of motion (DR3 minus 25-year): used %.2f %.2f, expected from our orbit %.2f %.2f, difference %.2f %.2f mas/yr, in catalogue errors %.1f %.1f; size of the change %.2f, expected %.2f\n'%(*obs,*pred,*(obs-pred),*((obs-pred)/np.hypot(eg,ehg)),np.hypot(*obs),np.hypot(*pred))
    # tilt that the change of motion alone would give: speeds fix K,P,e,f,w and the parallax; free: tilt, direction
    K=s.rx[0]; w=p[4]; g=[]
    for j in np.radians(np.r_[np.arange(20,161,.25)]):
        aa=K*P*86400*np.sqrt(1-e*e)/(2*np.pi*np.sin(j)*AU*1e3)*p[6]; q=[P,e,f,0,w,aa,p[6]]; b=1e9
        for Om in np.arange(0,2*np.pi,np.pi/45):
            q[3]=Om; x,y=orbpart(q,j) if 0 else fast(s,q,j,k,th); b=min(b,((((x-y)-obs)/np.hypot(eg,ehg))**2).sum())
        g.append((b,np.degrees(j)))
    g=np.array(g); m=g[g[:,0].argmin()]; ok=g[g[:,0]<g[:,0].min()+1][:,1]; out+='  tilt from the change of motion alone: best %.1f, within 1 sigma %.1f to %.1f (published %.1f, ours %.1f)'%(m[1],ok.min(),ok.max(),S[n][0],it); gs=[g[np.abs(g[:,1]-v).argmin(),0]-g[:,0].min() for v in (S[n][0],it)]; out+='; chi2 above best: published %.1f, ours %.1f'%tuple(gs)
    return out
def fast(s,q,j,k,th):
    if not hasattr(s,'M'):
        D=np.c_[s.sn[k],s.cs[k],(s.t[k]+547.9)/365.25*s.sn[k],(s.t[k]+547.9)/365.25*s.cs[k],s.pf[k]]/s.s[k][:,None]; s.M=np.linalg.pinv(D)/s.s[k][None]; X,Y,_=kep(s.t[k],*q[:3]); s.XY=(X,Y); X,Y,_=kep(th,*q[:3]); s.H=(X.mean(),Y.mean()); s.B=[np.c_[s.M@(u*s.sn[k]),s.M@(u*s.cs[k])] for u in s.XY]
    ci=np.cos(j); cO,sO,cw,sw=np.cos(q[3]),np.sin(q[3]),np.cos(q[4]),np.sin(q[4]); a=q[5]; A,B=cw*cO-sw*sO*ci,cw*sO+sw*cO*ci; F,G=-sw*cO-cw*sO*ci,-sw*sO+cw*cO*ci
    r=a*(s.B[0]@[B,A]+s.B[1]@[G,F]); h=a*np.array([B*s.H[0]+G*s.H[1],A*s.H[0]+F*s.H[1]]); return r[2:4],(r[:2]-h)/24.75
if __name__=='__main__':
    with Pool(7) as p:
        for r in p.imap(one,S): print(r,flush=True)
