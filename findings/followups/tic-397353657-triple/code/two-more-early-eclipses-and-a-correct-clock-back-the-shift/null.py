"""Final measurement in Sector 1751 (circle 1.8 px) and a check on empty places: how often does a stretch without an eclipse look like the missing piece at the start of the data?"""
from clean import *
S=dict(ra=70.7945458817766,de=17.9888419866493,pma=3.,pmd=-98.9); m=lambda t:np.abs(((t-T0)/H+.5)%1-.5+15/1440/H)*H*1440<75
t,f,r,s,b=clean('tc/T_1751.zip',S,m,3,.6,1.8); grid=np.arange(-75,45.1,1.); print('scatter %.5f per image'%s)
def ch(x,q,dep,line=True):
    c=[]
    for z in grid:
        y=q+dep*shape(x-z,20.9,3.33)
        if line: A=np.c_[np.ones(len(x)),x/200]; y=y-A@np.linalg.lstsq(A,y,rcond=None)[0]
        c.append((y**2).sum()/s**2)
    return np.array(c)
tot=0
for n in(1144,1147,1148):
    x=(t-T0-n*H)*1440; g=(x>-170)&(x<170); c=ch(x[g],r[g],.0174 if n%2 else .0183); none=r[g]; A=np.c_[np.ones(g.sum()),x[g]/200]; none=none-A@np.linalg.lstsq(A,none,rcond=None)[0]; n0=(none**2).sum()/s**2; d=c-c.min(); ok=grid[d<1]; print('%d (%s): shift %+.0f (%+.0f to %+.0f); chi2 above best: on time %.1f, four-sector clock +7 %.1f, mirror -12.6 %.1f, entry -23.3 %.1f, no eclipse at all %.1f; images %d'%(n,'secondary' if n%2 else 'primary',grid[d.argmin()],ok.min(),ok.max(),*[np.interp(v,grid,d) for v in(0,7,-12.6,-23.3)],n0-c.min(),g.sum()))
    if n!=1148: tot=tot+c
tot=tot-tot.min(); print('two cut ones together: %+.0f; on time worse by %.1f, +7 by %.1f, -12.6 by %.1f, -23.3 by %.1f'%(grid[tot.argmin()],*[np.interp(v,grid,tot) for v in(0,7,-12.6,-23.3)]))
# real noise: averages over 20 minutes away from eclipses
out=~m(t); k=np.floor(t/(20/1440)); a=np.array([r[out&(k==i)].mean() for i in np.unique(k[out]) if (out&(k==i)).sum()>=5]); print('20-minute averages: spread %.5f, expected from single images %.5f -> factor %.2f on errors'%(mad(a),s/6**.5,mad(a)/(s/6**.5)))
for n,nm in((1144,'first cut eclipse'),(1147,'second cut eclipse'),(1148,'whole eclipse')):
    x=(t-T0-n*H)*1440; g=(x>-130)&(x<170); q=np.floor(x[g]/10); pd.DataFrame(dict(x=[x[g][q==i].mean() for i in np.unique(q)],y=[100*r[g][q==i].mean() for i in np.unique(q)])).round(3).to_csv(f'p_{n}.csv',index=False)
z=np.arange(-130,171,4.); pd.DataFrame(dict(x=z,y=-1.83*shape(z+23.3,20.9,3.33))).round(3).to_csv('p_early.csv',index=False); pd.DataFrame(dict(x=z,y=-1.83*shape(z,20.9,3.33))).round(3).to_csv('p_ontime.csv',index=False)
