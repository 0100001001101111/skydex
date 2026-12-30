"""Eclipse in every TESS sector near the entry's clock: time and strength (box with sloping edges on a straight baseline)"""
from base import *
k='4871'; p,t0=P[k],T0[k]; D={}
def ecl(d,w,ed,ex):
    x=np.linspace(-ex/2,ex/2,3 if ex<5 else 11); return np.mean([np.clip((w/2+ed/2-np.abs(d+q))/ed,0,1) for q in x],0)
for s in SEC[k]:
    z=np.load(f'own_4871_s{s}.npz'); t,y=z['t'],z['S'][:,0]; D[s]=(t,y,1.4826*np.median(np.abs(y)),np.median(np.diff(t))*1440)
def sector(s,p=p,w=33.,ed=6.,O=np.arange(-60,61,1.)):
    t,y,n,ex=D[s]; c=[]
    for o in O:
        d=dt(t,p,t0+o/1440); q=np.abs(d)<150; x=ecl(d[q],w,ed,ex); a=np.c_[np.ones(q.sum()),x]; r=np.linalg.lstsq(a,y[q],rcond=None)[0]; c.append((((y[q]-y[q].mean())**2).sum()-((y[q]-a@r)**2).sum())/n**2*np.sign(-r[1]))
    c=np.array(c); return O[c.argmax()],max(c.max(),0)**.5
if __name__=='__main__':
    for s in SEC[k]: print('sector',s,'day %.0f'%np.median(D[s][0]),'eclipse late by %.0f min, strength %.1f'%sector(s),'noise %.2f'%D[s][2])
    for s in SEC[k]:
        t,y,n,ex=D[s]; d=dt(t,p,t0); print(s,[(round(float(l)),round(float(np.mean(y[(d>=l)&(d<l+10)])),1)) for l in range(-60,60,10) if ((d>=l)&(d<l+10)).any()],'eclipses',len(set(np.round((t[np.abs(d)<20]-t0)/(p/1440)))))
