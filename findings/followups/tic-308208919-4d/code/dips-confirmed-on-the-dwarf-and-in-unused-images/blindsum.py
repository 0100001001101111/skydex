"""Summary of the blind search over periods of 1 to 10 days: strongest dip signal at the dwarf and at every quiet place"""
import numpy as np,glob
Zs=[np.load(f) for f in sorted(glob.glob('blind_p?.npz'))]; q=np.stack([z['q'][:,0] for z in Zs]); f=np.stack([z['f'][:,0] for z in Zs]); pos=Zs[0]['pos']; k=q.argmax(0); b=q.max(0); p=1/f[k,np.arange(len(b))]
print('parts',len(Zs),'dwarf: strongest %.2f at %.6f d'%(b[0],p[0]),'| next parts',np.sort(q[:,0])[::-1][:4].round(2)); e=np.sort(b[1:])[::-1]
print('quiet places',len(e),'median %.2f'%np.median(e),'highest',e[:6].round(2)); i=np.argsort(-b[1:])[:4]+1; print([(tuple(int(x) for x in pos[j]),round(float(b[j]),2),round(float(p[j]),4)) for j in i])
m,s=e.mean(),e.std(); beta=s*6**.5/np.pi; mu=m-.5772*beta; x=1-np.exp(-np.exp(-(b[0]-mu)/beta)); print('Gumbel curve through them: chance per star %.1e'%x,'; among 1630 stars %.2f'%(1-(1-x)**1630))
