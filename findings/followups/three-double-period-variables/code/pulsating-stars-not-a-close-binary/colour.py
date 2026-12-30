"""Green/red amplitude ratio of known pulsators (DSCT) and contact binaries (EW) of the same colour, ZTF catalogue of Chen et al. 2020"""
import zipfile,numpy as np,csv
from freq import F,ztf,lsq,amp
R={'DSCT':[],'EW':[]}; f=zipfile.ZipFile('chen/t2.zip').open('Table2.txt'); hdr=0
for l in f:
    l=l.decode()
    if l[:4]!='ZTFJ': continue
    ty=l[203:211].strip()
    if ty not in R: continue
    b=float(l[40:49])
    try: ra,g,r,ag,ar,ng,nr,per=float(l[30:39]),float(l[89:95]),float(l[96:102]),float(l[175:180]),float(l[181:186]),int(l[130:133]),int(l[134:138]),float(l[50:62])
    except ValueError: continue
    if 14<g<17 and -.3<g-r<.15 and ar>.05 and ng>60 and nr>60:
        q=np.radians([ra,b]); lat=np.degrees(np.arcsin(np.sin(q[1])*np.sin(np.radians(27.128))+np.cos(q[1])*np.cos(np.radians(27.128))*np.cos(q[0]-np.radians(192.859))))
        if abs(lat)>15: R[ty].append((per*1440,g-r,ag/ar))
w=csv.writer(open('known.csv','w')); w.writerow(['type','period_min','g_minus_r','ratio']); [w.writerow([k,*['%.3f'%x for x in q]]) for k in R for q in R[k]]
for k in R:
    a=np.array(R[k]); print('%s: %d stars, g/r amplitude ratio median %.2f, middle 68%%: %.2f to %.2f, middle 95%%: %.2f to %.2f; median period %.0f min'%(k,len(a),*np.percentile(a[:,2],[50,16,84,2.5,97.5]),np.median(a[:,0])))
for k,(a,b) in F.items():
    Z=ztf(k); q={}
    for n in ('zg','zr'):
        t,y,e=Z[n]; c,r=lsq(t,y,e,[a,b]); s=r.std()*np.sqrt(2/len(t)); q[n]=[(amp(c,i),s) for i in (0,1)]
    for i in (0,1):
        (g,pg),sg=q['zg'][i]; (r,pr),sr=q['zr'][i]; x=g/r; dp=((pg-pr)/2/np.pi+.5)%1-.5; print('%s cycle %d: g %.1f r %.1f mmag, ratio %.2f +- %.2f, phase g minus r %+.3f +- %.3f'%(k,i+1,g,r,x,x*np.hypot(sg/g,sr/r),dp,np.hypot(sg/g,sr/r)/2/np.pi))
