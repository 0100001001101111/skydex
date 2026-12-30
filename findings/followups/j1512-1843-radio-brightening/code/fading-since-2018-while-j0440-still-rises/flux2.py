# brightness of each source and of its compact neighbours in every VLASS quick-look pass
import glob,csv,warnings,numpy as np; warnings.filterwarnings('ignore')
from multiprocessing import Pool
from scipy.ndimage import maximum_filter
from flux import load,meas
from cadc import P
def one(k):
    ra,de=P[k]; F=sorted(glob.glob(f'im1/{k}_*.fits'),key=lambda f:f[-8:]); D=[load(f) for f in F]; ep=[f[-8:-5] for f in F]; date=[h['DATE-OBS'][:10] for *_,h in D]
    C=[]; r=[i for i,e in enumerate(ep) if e[0]=='2'][0]; d,w,H=D[r]; e0=1.4826*np.nanmedian(abs(d-np.nanmedian(d))); z=np.nan_to_num(d,nan=-1); m=(maximum_filter(z,15)==z)&(z>max(.0015,10*e0))
    for y,x in zip(*np.where(m)):
        a=meas(d,H,x,y)
        if a and a['pt']>1.5 and .8<a['tot']/a['pt']<1.4: s=w.pixel_to_world(a['x'],a['y']); C.append((s.ra.deg,s.dec.deg))
    q=np.array([((a-ra)*np.cos(np.radians(de))*3600,(b-de)*3600) for a,b in C]); keep=[i for i in range(len(C)) if np.hypot(*q[i])>20 and (np.hypot(*(q-q[i]).T)<20).sum()==1]; C=[C[i] for i in keep]; q=q[keep]
    T=[[ (lambda xy: meas(d,H,float(xy[0]),float(xy[1])))(w.world_to_pixel_values(a,b)) for a,b in [(ra,de)]+C] for d,w,H in D]
    ok=[j for j in range(1,len(C)+1) if all(t[j] for t in T)]; O=[]; N=[]
    A=np.array([[t[j]['pt'] for j in ok] for t in T]); Tt=np.array([[t[j]['tot'] for j in ok] for t in T]); E=np.array([[t[j]['rms'] for j in ok] for t in T])
    for i in range(len(F)):
        s=T[i][0]; R=A[i]/A[r]; g=A[r]>2.5; g=g if g.sum()>=8 else A[r]>1.5; med=np.median(R[g]); sc=1.4826*np.median(abs(R[g]-med)); Rt=np.median((Tt[i]/Tt[r])[g])
        O.append(dict(name=k,epoch=ep[i],date=date[i],point=s['pt'],total=s['tot'],peak=s['peak'],rms=s['rms'],scale=med,scale_err=sc/g.sum()**.5,scatter=sc,n=int(g.sum()),scale_total=Rt,corrected=s['pt']/med,corrected_total=s['tot']/Rt))
    M=np.array([o['scale'] for o in O])
    for n,j in enumerate(ok): N.append([k,round(C[j-1][0],5),round(C[j-1][1],5)]+[round(v,3) for v in A[:,n]/M]+['']*(4-len(F)))
    return O,N
if __name__=='__main__':
    K=[k for k in P if k!='J0849']
    with Pool(5) as p: X=p.map(one,K)
    O=[o for a,_ in X for o in a]
    for o in O: print('{name} {epoch} {date} peak {peak:.2f} point {point:.2f} total {total:.2f} rms {rms:.2f} | scale {scale:.3f}+-{scale_err:.3f} scatter {scatter:.3f} n {n} total-scale {scale_total:.3f} | corrected {corrected:.2f} total {corrected_total:.2f}'.format(**o))
    w=csv.DictWriter(open('flux.csv','w'),O[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows([{a:(round(float(b),3) if isinstance(b,float) else b) for a,b in o.items()} for o in O])
    w=csv.writer(open('neighbours.csv','w'),lineterminator='\n'); w.writerow('name ra dec pass1 pass2 pass3 pass4'.split()); [w.writerows(n) for _,n in X]
