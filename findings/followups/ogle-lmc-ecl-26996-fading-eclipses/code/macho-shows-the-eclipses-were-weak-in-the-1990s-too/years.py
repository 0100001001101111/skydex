"""No model of the stars: light in the eclipse windows year by year (01166, 26996), and every faint night by date"""
import sys,numpy as np,lc
N=sys.argv[1]; q=np.load(f'd/geo_{N}_lin.npy')[0,1:]; T0,P=q[:2]; D=[]
if N=='01166': D+=[(3,'I'),(3,'V')]
D=[(f'O{a}{b}',*lc.ogle(N,str(a),b)) for a,b in D+[(4,'I'),(4,'V')]]
if N=='26996': D=[('M'+b,*lc.macho(band=b)) for b in 'rb']+D
T=[];Y=[];E=[];Z=[]
for i,(nm,t,y,e) in enumerate(D):
    p=((t-T0)/P)%1; o=((p>.08)&(p<.38))|((p>.6)&(p<.92)); y=y-np.median(y[o]); T.append(t);Y.append(y);E.append(np.full(len(t),1.4826*np.median(np.abs(y[o]))));Z.append(np.full(len(t),i))
t,y,e,z=map(np.concatenate,(T,Y,E,Z)); p=((t-T0)/P)%1; s2={'01166':.526,'26996':.45}[N]
for lo in np.arange({'01166':2001.6,'26996':1992.6}[N],2025,1):
    k=(t>=(lo-1995.8)*365.25)&(t<(lo+1-1995.8)*365.25)
    if k.sum()<8: continue
    o=[]
    for c in (0,s2):
        for h in (.012,.03):
            a=k&(np.abs((p-c+.5)%1-.5)<h); o.append('%6.3f+-%.3f (%d)'%(np.mean(y[a]) if a.any() else np.nan,np.mean(e[a])/max(a.sum(),1)**.5 if a.any() else 0,a.sum()))
    f=k&(y>4*e); print(N,'%.1f-%.1f'%(lo,lo+1),k.sum(),'| primary core',o[0],'wide',o[1],'| secondary core',o[2],'wide',o[3],'| nights >4 sigma faint %d = %.1f%%, deepest %.3f'%(f.sum(),100*f.sum()/k.sum(),np.sort(y[k])[-2]))
