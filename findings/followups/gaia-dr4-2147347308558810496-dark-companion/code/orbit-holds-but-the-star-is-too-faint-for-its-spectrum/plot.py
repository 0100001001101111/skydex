"""Plot data: how faint a star is for its colour against how metal-poor its spectrum looks."""
import pandas as pd,numpy as np
d=pd.read_csv('spec_controls.csv')
for k,n in(('normal','p_normal.csv'),('faint','p_faint.csv')): d[d.kind==k][['x','score']].round(3).to_csv(n,index=False)
# target: same formula as sd.csv (dust: small 0.02 and large 0.09), brightness relative to the median 6.54
for eb in(.0198,.07): print('dust',eb,'offset %.2f'%(16.83+5*np.log10(1.433/100)-2.5*eb-6.54),'colour %.3f'%(1.3435-1.3*eb))
x=16.83+5*np.log10(1.433/100)-2.5*.0198-6.54; print('fainter for its colour by',x); open('p_star.csv','w').write('x,score\n%.3f,-62.4\n'%x)
s=pd.read_csv('sd.csv',comment='#'); s=s[(s.bp_mag-s.rp_mag-1.3*s.ebv).between(1.20,1.32)]; m=s.g_mag+5*np.log10(s.plx/100)-2.5*s.ebv-6.54; print('SDSS stars as faint or fainter %.4f'%(m>x).mean())
print('faint controls with score below 0:',(d[d.kind=='faint'].score<0).sum(),'below -62.4:',(d[d.kind=='faint'].score<-62.4).sum()); print(d[(d.kind=='faint')].sort_values('score').head(3).to_string())
