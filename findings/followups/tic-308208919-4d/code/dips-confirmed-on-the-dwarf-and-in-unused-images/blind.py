"""Blind search at the dwarf and at places with no link to it (at least 3 pixels away), for dips and for brightenings.
usage: python blind.py <fmin> <fmax> <part> ; periods 1/fmax..1/fmin days"""
import numpy as np,sys,subprocess
SEC=[2,29,69,96,106,107]; Z={s:dict(np.load(f'cube_s{s}.npz')) for s in SEC}
pos=[(0,0)]+[(a,b) for a in range(-12,13,2) for b in range(-12,13,2) if a*a+b*b>=9 and all(Z[s]['M'][int(Z[s]['iy'])+a,int(Z[s]['ix'])+b]-np.median(Z[s]['M'])<60 for s in SEC)]
T=[];Y=[]
for s in SEC:
    z=Z[s]; n=np.clip(z['S'],-4*1.4826*np.median(np.abs(z['S']),0),4*1.4826*np.median(np.abs(z['S']),0)).std(0); iy,ix=int(z['iy']),int(z['ix'])
    all_=np.stack([z['S'][:,iy+a,ix+b]/n[iy+a,ix+b] for a,b in pos[1:]],1); r=1.4826*np.median(np.abs(all_),1); m=r/np.median(r); good=m<1.4   # noisy images out, judged without the dwarf
    y=np.stack([np.clip(z['S'][:,iy+a,ix+b]/n[iy+a,ix+b],-4,4) for a,b in pos],1); sd=np.array([1.0]*len(pos)); T.append(z['t'][good]); Y.append(y[good]/y[good].std(0)); print(s,len(good),good.sum())
T=np.concatenate(T); Y=np.concatenate(Y).copy(); f0,f1,part=sys.argv[1:4]
open(f'd{part}.bin','wb').write(T.astype('f8').tobytes()+np.round(np.clip(Y,-4.2,4.2)*30).astype('i1').tobytes())
df=.15*(.5/24)/(T.max()-T.min()); subprocess.run(['./bls',f'd{part}.bin',f'o{part}.bin',str(len(T)),str(len(pos)),f0,f1,str(df),str(.5/24)],check=True)
b=open(f'o{part}.bin','rb').read(); n=len(pos); q=np.frombuffer(b,'f4',2*n)**.5; f=np.frombuffer(b,'f8',2*n,8*n); np.savez(f'blind_{part}.npz',q=q.reshape(n,2),f=f.reshape(n,2),pos=pos)
