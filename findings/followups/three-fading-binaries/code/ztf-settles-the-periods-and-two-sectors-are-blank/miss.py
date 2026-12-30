"""ZTF exposures that covered the star but gave no measurement: do they fall in the predicted eclipses?"""
import sys,json; from base import *
for k in ('9893','5185'):
    f=json.load(open(f'fit_{k}.json')); p,t0,w=f['p']/1440,f['t0'],f['w']
    r=list(csv.DictReader(open(f'ep/m_{k}.csv'))); z=list(csv.DictReader(open(f'ep/z_{k}.csv'))); det=np.sort([float(x['mjd'])+2400000.5 for x in z])
    j=np.array([float(x['obsjd']) for x in r]); b=np.array([x['filtercode'] for x in r]); lim=np.array([float(x['maglimit']) for x in r]); inf=np.array([int(x['infobits']) for x in r]); ex=np.array([float(x['exptime']) for x in r])
    q=(b!='zi')&(lim>19.6)&(inf<33554432); near=np.min(np.abs(j[:,None]-det),1)*86400
    grp=np.array([x['filtercode']+x['field']+'_'+x['ccdid']+'_'+x['qid'] for x in r]); ok={g:(near[(grp==g)&q]<60).mean() if ((grp==g)&q).any() else 0 for g in set(grp)}; print('chips',{g:(int(((grp==g)&q).sum()),round(float(v),2)) for g,v in ok.items()}); q&=np.array([ok[g]>.5 for g in grp])   # only chips on which the star is normally measured
    d=dt(btjd(j,k),p,t0); mis=near>60; ins=np.abs(d)<w/2
    from scipy.stats import fisher_exact; a,b1,c,d1=(q&ins&mis).sum(),(q&ins&~mis).sum(),(q&~ins&mis).sum(),(q&~ins&~mis).sum(); print('chance',fisher_exact([[a,b1],[c,d1]],alternative='greater')[1]); print(k,'good exposures',q.sum(),'| without a measurement',(q&mis).sum(),'| in eclipse:',(q&ins).sum(),'of them missing',(q&ins&mis).sum(),'| outside:',(q&~ins).sum(),'missing',(q&~ins&mis).sum())
    for i in np.where(q&ins)[0]: print('   in eclipse: %.4f %s limit %.1f  %.1f min  %s'%(btjd(j[i],k)[0],b[i],lim[i],d[i],'no measurement' if mis[i] else 'measured'))
