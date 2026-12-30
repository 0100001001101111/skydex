# the weak or odd cases in SPOC / TESS-SPOC light curves, same method; second dip near half phase for TOI-1655.01
import full; from full import *
def j2(n):
    c=C[n]; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; R=data(c)
    if 'SPOC' not in R: return n,None
    t,y=R['SPOC']; cad=1/48 if np.median(np.diff(t))>.015 else 1/96; H=max(.4,2.2*dur); O=loc2(t,y,P,t0,dur,H,4,cad); F=np.linspace(.05,.95,46); Z=np.array([(f,av(v)) for f in F if min(f,1-f)*P>1.2*dur and (v:=loc2(t,y,P,t0+f*P,dur,H,4,cad))]); sd=1.4826*np.median(abs(Z[:,1]-np.median(Z[:,1]))); h=av(loc2(t,y,P,t0+P/2,dur,H,4,cad)); o,e=[[x for x in O if x[0]%2==k] for k in(1,0)]
    return n,float(c['depth_ppm']),len(O),av(O),sd,av(O)/sd,h/sd,Z[:,1].max()/sd,av(o) if o else 0,av(e) if e else 0
if __name__=='__main__':
    N=['TOI-1655.01','TOI-2289.91','TOI-5504.91','TOI-4318.01','TOI-4322.01','TOI-6078.02','TIC 154940895.91','TIC 316447391.91','TIC 453624696.93','TIC 70123637.91','TOI-6652.01','TIC 149927512.91']
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(j2,N): print(r if r[1] is None else '%-18s SPOC entry %.0f n %d depth %.0f+-%.0f z %.1f half %.1f other max %.1f odd %.0f even %.0f'%r)
