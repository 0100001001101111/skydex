"""Plot data: Gaia readings of two stars against the joint clock"""
for k in ('5919','6003'):
    r=[x.split(',') for x in open(f'fold_{k}.csv').read().split()[1:]]; r=sorted((float(a),float(b)) for a,b in r if abs(float(a))<45); open(f'p_{k}.csv','w').write('minutes,light\n'+''.join('%.1f,%.2f\n'%x for x in r))
