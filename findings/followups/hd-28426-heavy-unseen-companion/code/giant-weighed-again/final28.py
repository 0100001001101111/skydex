"""HD 28426: companion mass with every error included, and the light of possible companions"""
import re,numpy as np,csv
L=[l for l in open('grif.txt') if re.match(r'with Griffin, giant 1\.(05|15|25|35|45|55)',l)];m=[float(l.split('giant ')[1][:4]) for l in L];c=[float(re.search(r'companion ([\d.]+)',l)[1]) for l in L]
rng=np.random.default_rng(1);N=200000;T=rng.normal(4766,90,N);n=rng.normal(32.7,.8,N);R=11.83*(1+rng.normal(0,.025,N));M1=n/3090*R**2*np.sqrt(T/5777)*(1+rng.normal(0,.05,N));M2=np.interp(M1,m,c)+rng.normal(0,.035,N)+np.where(M1<m[0],(M1-m[0])*.65,0)
print('giant %.2f +- %.2f; companion %.2f (%.2f-%.2f), 0.13%% limit %.2f; chance below 1.38: %.5f, below 1.5: %.4f, below 1.6: %.3f'%(np.median(M1),M1.std(),np.median(M2),*np.percentile(M2,[16,84]),np.percentile(M2,.135),np.mean(M2<1.38),np.mean(M2<1.5),np.mean(M2<1.6)))
MM=[.7,.8,.88,1.,1.13,1.33,1.61,1.86];MG=[6.6,5.9,5.3,4.6,4.05,3.3,2.45,1.85];G=8.653-.127+5*np.log10(2.216/100);M1=np.median(M1);M2=np.median(M2)
for nm,ms in(('one normal star',[M2]),('two equal stars',[M2/2]*2),('1.0 star + 0.76 star',[1.,M2-1.]),('1.1 suns white dwarf + small star',[M2-1.1])):
    f=sum(10**(-.4*(np.interp(x,MM,MG)-G)) for x in ms);l=f/(1+f);print('%s: light share %.3f, light motion %.3f'%(nm,l,1-l*(M1+M2)/M2))
