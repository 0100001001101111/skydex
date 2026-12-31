import re
t=open('ctl.txt').read(); p=re.findall(r'B swing (\d+): (-?[\d.]+)',t); open('p_swing.csv','w').write('x,y\n'+''.join('%s,%s\n'%q for q in p)); m=re.search(r'max (-?[\d.]+)',t).group(1); open('p_rand.csv','w').write('x,y\n0,%s\n90,%s\n'%(m,m)); open('p_zero.csv','w').write('x,y\n0,0\n90,0\n')
