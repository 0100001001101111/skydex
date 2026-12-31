"""Positions (table of the entry), ground speeds (public tables, m/s) and Gaia speeds of the seven stars."""
import csv,numpy as np
S={'HD 87899':(89.32,.41,.39,1513.0,.6714),'HD 154697':(141.53,.32,.31,1843.3,.1625),'HD 103459':(110.3,2.9,2.6,1831.3,.7112),'HIP 39064':(57.2,1.1,1.2,3521.4,.3778),'HD 225155':(77.7,3.9,5.0,2276.2,.32),'HD 11131':(58.2,1.1,1.1,3358.8,.6756),'HD 17155':(66.2,1.3,1.3,1426.,.7751)}
T0=2457936.875   # J2017.5
def tsv(f):
    L=[l.rstrip('\n').split('\t') for l in open(f) if l[0]!='#' and l.strip()]; return [dict(zip(L[0],[x.strip() for x in l])) for l in L[3:] if l[0].strip().isdigit()]
def ground(n):
    k=n.replace(' ',''); o=[]
    for r in tsv('d/cor.tsv'):
        if r['Star']==k: o.append((r['Inst'],float(r['BJD'])-T0,float(r['RV']),float(r['e_RV'])))
    if n=='HD 87899':
        L=[l.rstrip('\n').split('\t') for l in open('d/s_87899.tsv')]; o=[('SOPHIE',float(l[2])-T0,1e3*float(l[3]),1e3*float(l[4])) for l in L if len(l)==8 and l[0].strip().isdigit() and l[2].strip().startswith('5')]; o=[(a,b+2400000 if b<-1e6 else b,c,d) for a,b,c,d in o]
    f={'HIP 39064':'d/cls_65430.tsv'}.get(n)
    if f: o=[('HIRES_'+r['Inst'],float(r['BJD'])-T0,float(r['RVel']),float(r['e_RVel'])) for r in tsv(f)]
    if n=='HD 103459': o=[('HIRES',float(r['BJD'])-T0,float(r['RV']),float(r['e_RV'])) for r in tsv('d/h1.tsv')]
    return o
def gaia(n):
    R=csv.DictReader(open('d/rv_%s.csv'%n.replace(' ',''))); return np.array([(float(r['obs_time_rv'])+2455197.5-T0,1e3*float(r['radial_velocity']),1e3*float(r['radial_velocity_error'])) for r in R if r['rv_validity_flag'].lower()=='true' and r['radial_velocity'] and r['obs_time_rv']])
def visits(n):
    r=[r for r in csv.DictReader(open('gaia_visits.csv')) if r['star']==n]; return [np.array([float(x[k]) for x in r]) for k in ('days_from_j2017_5','position_mas','error_mas','scan_angle_rad','parallax_factor')]
if __name__=='__main__':
    for n in S:
        g=ground(n); I=sorted({x[0] for x in g}); print(n,'ground',{i:sum(x[0]==i for x in g) for i in I},'days %.0f..%.0f'%(min(x[1] for x in g),max(x[1] for x in g)),'Gaia speeds',len(gaia(n)),'visits',len(visits(n)[0]))
