"""Star masses from 2MASS K brightness and corrected distance (Mann et al. 2019 relation), independent of Gaia's own mass table."""
import numpy as np
A=[-.642,-.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4]
for n,K,w,e in(('6012744383779376640',10.794,5.747,.031),('5923703183421288064',11.483,3.363,.015)):
    m=K+5*np.log10(w/100);f=lambda m:10**sum(a*(m-7.5)**i for i,a in enumerate(A));print(n,'absolute K %.2f -> %.3f suns (dust 0.05 mag in K: %.3f)'%(m,f(m),f(m-.05)))
