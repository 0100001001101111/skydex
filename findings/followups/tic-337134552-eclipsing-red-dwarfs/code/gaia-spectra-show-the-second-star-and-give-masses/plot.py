import re
s=[l for l in open('sb2b.txt') if l.startswith('profile')][0]; p=re.findall(r'\((-?\d+), np.float64\((-?[\d.]+)\)',s)
open('p_swing.csv','w').write('x,y\n'+''.join('%s,%s\n'%a for a in p))
