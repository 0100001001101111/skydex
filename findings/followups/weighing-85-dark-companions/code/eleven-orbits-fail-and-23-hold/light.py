# verdict for the 34: share of the light the companion can give (from wobble seen / wobble needed), against a pair of normal stars of that mass
import json,csv,numpy as np
from vel import C,N
S={r['s']:r for r in json.load(open('sky.json'))}; V={r['s']:r for r in json.load(open('vel.json'))}; M=np.array(sorted((float(r['mass']),float(r['abs_g'])) for r in csv.DictReader(open('src/main_sequence.csv')) if r['abs_g'])); out=[]
for s,c in C.items():
    if s not in S or s not in V: continue
    r=S[s]; m1=float(c['m1'] or c['m1_from_colour']); m2=r['mass'][2]; k=m2/(m1+m2); f=[(1-x)*k for x in(r['size'][2],r['size'][0],r['size'][4])]; L=[x/(1-x) for x in f]; g=float(c['abs_g']); st=g+2.5*np.log10(1+max(L[0],0)); pr=2*10**(-.4*(np.interp(m2/2,M[:,0],M[:,1])-st)) if m2/2<M[-1,0] else 9.; out.append((s,bool(c['light']),V[s]['e'],V[s]['at'],V[s]['null'][1],r['size'][2],r['size'][0],r['size'][4],L[0],L[1],pr,r['mass'],r['tilt'],c['m2'],c['light'],V[s]['P'],c['distance_pc'],r['chi']))
print('controls (weighed by Gaia): light here / Gaia; mass here / Gaia')
for o in out:
    if o[1]: print(' ',o[0],'light %+.3f (up to %.3f) / %s | mass %.2f / %s'%(o[8],o[9],o[14],o[11][2],o[13]))
print('the 34')
w=csv.writer(open('verdict.csv','w')); w.writerow('gaia_dr4,distance_pc,period_days,eccentricity,velocity_scatter_explained,best_of_shuffled,wobble_seen_over_needed,low_95,high_95,companion_mass,mass_low_95,mass_high_95,tilt,companion_light,light_up_to,pair_light,verdict'.split(','))
for o in sorted((o for o in out if not o[1]),key=lambda o:(o[2]>.2,float(o[16]))):
    bad=o[2]>.2; v='listed orbit fails' if bad else 'dark, not a normal pair' if o[9]<o[10] else 'orbit real, pair not excluded'
    if o[0]=='3566106883398704384': v='orbit real, wobble hidden by a third body'
    w.writerow([o[0],o[16],round(o[15],4),o[2],round(o[3],2),round(o[4],2),*o[5:8],round(o[11][2],2),round(o[11][0],2),round(o[11][4],2),round(o[12][2]),round(o[8],3),round(o[9],3),round(o[10],2),v]); print(' ',o[0],'e %.2f wobble ratio %.2f (%.2f-%.2f) mass %.2f (%.2f-%.2f) tilt %.0f light %.2f up to %.2f pair %.2f | %s'%(o[2],o[5],o[6],o[7],o[11][2],o[11][0],o[11][4],o[12][2],o[8],o[9],o[10],v))
