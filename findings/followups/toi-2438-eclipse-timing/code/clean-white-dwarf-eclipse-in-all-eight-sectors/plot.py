"""Plot data: TESS (sectors 98 to 108, 3-minute steps, scaled to the depth in Gaia) and Gaia G"""
from times import *; import json
f=json.load(open('fit.json')); dd=[];yy=[]
for s in (98,106,107,108):
    t,y,n,ex=D[s]; d=dt(t,f['p'],f['t0']); q=np.abs(d)<72; dep=-np.median(y[np.abs(d)<16]); b=np.median(y[(np.abs(d)>25)&q]); dd+=list(d[q]); yy+=list(1+.717*(y[q]-b)/(dep+b))
dd,yy=np.array(dd),np.array(yy)
with open('p_tess.csv','w') as o:
    o.write('minutes,light\n')
    for a in np.arange(-72,72,3.): m=(dd>=a)&(dd<a+3); o.write('%.1f,%.3f\n'%(a+1.5,np.mean(yy[m])))
g=gaia('4871'); d=dt(g[:,0],f['p'],f['t0']); q=np.abs(d)<72; open('p_gaia.csv','w').write('minutes,light\n'+''.join('%.1f,%.3f\n'%x for x in sorted(zip(d[q],g[q,1]))))
