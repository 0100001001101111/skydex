# planets whose period differs from ExoFOP: dip strength on both timetables (local curves, QLP and SPOC)
from full import *
T={r['TOI']:(float(r['Period (days)']),float(r['Epoch (BJD)'])) for r in csv.DictReader(open('toi.csv')) if r['Period (days)'] and r['Epoch (BJD)']}
N=['TOI-3398.01','TOI-7851.01','TOI-2454.01','TOI-2465.01','TOI-4637.01','TOI-5819.01','TOI-6256.01','TOI-2514.01','TOI-6048.01','TOI-2495.01','TOI-7822.01']
def one(n):
    c=C[n]; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; p,q=T[n[4:]]; out=[]
    for s,(t,y) in data(c).items():
        cad=1/48 if np.median(np.diff(t))>.015 else 1/96; H=max(.4,2.2*dur)
        L=[]
        for a,b in((P,t0),(p,q)):
            O=loc2(t,y,a,b,dur,H,4,cad); F=np.linspace(.08,.92,18); Z=[av(v) for f in F if (v:=loc2(t,y,a,b+f*a,dur,H,4,cad))]; L.append((av(O),1.4826*np.median(abs(np.array(Z)-np.median(Z))),len(O)) if O else (np.nan,np.nan,0))
        out.append((s,L))
    J=2461406.5; d=((J-t0)/P); k=np.round(d); x=t0+k*P; e=(x-q+p/2)%p-p/2; return n,P,p,out,abs(e)*24
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        for n,P,p,o,e in ex.map(one,N): print('%-12s entry %.5f ExoFOP %.5f, apart on 1 Jan 2027 %.0f h |'%(n,P,p,e),' | '.join('%s entry %.0f+-%.0f (%.1f), ExoFOP %.0f+-%.0f (%.1f)'%(s,*L[0][:2],L[0][0]/L[0][1],*L[1][:2],L[1][0]/L[1][1]) for s,L in o))
