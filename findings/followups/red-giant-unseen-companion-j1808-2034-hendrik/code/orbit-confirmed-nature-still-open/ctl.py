# control giants: OGLE stretched giants of the Galactic bulge with a similar period, brightness and wave
import numpy as np,json
I={}
for l in open('ogle_ident.dat'):
    if 'ELL' in l[:20]: r=l.split(); h=[float(x) for x in l[24:35].replace(':',' ').split()] if 0 else None; s=[w for w in r if w.count(':')==2]; a,b=[ [float(x) for x in w.replace('-','').replace('+','').split(':')] for w in s[:2]]; I[r[0]]=((a[0]+a[1]/60+a[2]/3600)*15,(-1 if s[1][0]=='-' else 1)*(b[0]+b[1]/60+b[2]/3600))
R=[]
for l in open('ogle_ell.dat'):
    r=l.split()
    try: i,v,p,t0,a1=[float(x) for x in r[1:6]]
    except ValueError: continue
    R.append((r[0],*I[r[0]],i,v,p,a1,float(r[6]) if len(r)>6 else np.nan))
n=[r for r in R if np.hypot((r[1]-272.07621)*.936,r[2]+20.5801)*3600<5]; print('our star in OGLE:',n); print('ellipsoidal',len(R),'periods',np.percentile([r[5] for r in R],[5,50,95]))
S=[r for r in R if 25<r[5]<120 and 12.3<r[3]<14.6 and 1.8<r[4]-r[3]<4.2 and .10<r[6]<.32]; print('controls',len(S)); json.dump(S,open('ctl.json','w'))
