"""Size of the star's orbit from the speeds divided by the size from the sky, with Gaia's published orbit numbers, before and after the distance correction. Above 1: the light moves less than the star."""
import csv
g={r['source_id']:r for r in csv.DictReader(open('g4.csv'))};m={r['source_id']:r for r in csv.DictReader(open('mass.csv'))};K={'345412574298262656':11.0}
O={}
for r in csv.DictReader(open('orb.csv')):O.setdefault(r['source_id'],{}).update({k:v for k,v in r.items() if v and not(r['solution_type']=='SB1' and k not in('semi_amplitude_primary','semi_amplitude_primary_error'))})
import math
for s,o in O.items():
    f=lambda k:float(o[k]);k=float(o.get('semi_amplitude_primary') or K[s]);P,e,i=f('period'),f('eccentricity'),math.radians(f('inclination'));a=k*P/365.25*math.sqrt(1-e*e)/(2*math.pi*4.74047)/math.sin(i);w=float(g[s]['parallax']);z=float(g[s]['tentative_parallax_bias']);q=m[s];ek=float(o.get('semi_amplitude_primary_error') or 0)/k
    print(s,'speeds/sky %.3f, after the distance correction %.3f (+- %.3f from the speed)'%(a/(f('semi_major_axis')/w),a/(f('semi_major_axis')/(w-z)),ek*a/(f('semi_major_axis')/(w-z))),'| Gaia: companion %.2f (%.2f-%.2f), its light / light of the star %.3f (%.3f to %.3f)'%tuple(float(q[x]) for x in('m2','m2_lower','m2_upper','fluxratio','fluxratio_lower','fluxratio_upper')))
