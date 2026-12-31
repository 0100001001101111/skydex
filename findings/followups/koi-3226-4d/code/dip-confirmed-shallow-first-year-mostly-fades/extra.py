"""First year of KOI-3226 with and without the first ten days (quarter 0), and the plot files (python3 extra.py)"""
import sys,numpy as np
def tools(kic,fl):
    s=open('test.py').read().split('for name,P,T0 in C:')[0]; sys.argv=['x',kic,fl]; g={}; exec(s,g); return g
for fl,out in(('PDC','p_pdc.csv'),('SAP','p_sap.csv')):
    g=tools('005544450',fl); (_,P,T0),(_,P2,T2)=g['C']; M,Q,a,b=g['dips'](P,T0,1,[(P2,T2)]); dep=g['dep']
    def diff(Q,a,b,lo): x,y=dep(a[(Q>=lo)&(Q<=4)],b[(Q>=lo)&(Q<=4)]),dep(a[Q>4],b[Q>4]); return x,y,(y[0]-x[0])/np.hypot(x[1],y[1])
    rng=np.random.default_rng(9); R={lo:diff(Q,a,b,lo) for lo in(0,1)}; Z={0:[],1:[]}
    while len(Z[0])<1000:
        p=P*rng.uniform(.93,1.07); m,q2,a2,b2=g['dips'](p,T0+rng.uniform(0,p),1,[(P,T0),(P2,T2)])
        if len(m)<.4*len(M) or ((q2>=1)&(q2<=4)).sum()<5: continue
        for lo in Z: Z[lo].append(diff(q2,a2,b2,lo)[2])
    for lo in(1,0): x,y,z=R[lo]; print('%s quarters %d-4: %.0f +- %.0f ppm, later %.0f +- %.0f ppm, difference %.1f sigma; as large at %d of 1000 other clocks'%(fl,lo,*x,*y,z,(np.abs(Z[lo])>=abs(z)).sum()))
    with open(out,'w') as f:
        f.write('x,y\n')
        for k in np.unique(Q): f.write('%d,%.1f\n'%(k,dep(a[Q==k],b[Q==k])[0]))
s=np.loadtxt('d/scan_006198256_PDC.csv',delimiter=',',skiprows=1); e=np.linspace(2,10,401); i=np.digitize(s[:,0],e)
with open('p_scan.csv','w') as f:
    f.write('x,y\n')
    for k in range(1,401): j=i==k; m=np.flatnonzero(j)[s[j,1].argmax()]; f.write('%.4f,%.2f\n'%tuple(s[m]))
