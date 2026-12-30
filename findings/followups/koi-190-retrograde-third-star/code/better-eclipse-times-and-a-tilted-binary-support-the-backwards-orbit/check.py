"""Control: the same three-body code on the times of the entry; and own times without the 0.4 min error floor"""
import nb,fit,json,numpy as np,pandas as pd
from scipy.optimize import least_squares
E=pd.read_csv('src/eclipse_times.csv',comment='#'); K=E[E.source=='Kepler']; R=json.load(open('fit_1.json')); B=pd.read_csv('best.csv')
def run(ep,D,nm):
    fit.ep=nb.ep=ep
    for fam in('forward','backward'):
        q=[r for r in R if r[3] and (r[2]<90)==(fam=='forward')][0]; r=least_squares(fit.res,q[1],args=(True,D),bounds=(fit.lo,fit.hi),x_scale=[.03,2,.1,.1,.3,8,8],diff_step=1e-5,max_nfev=60); f=r.fun[:-1]; print(f'{nm} {fam}: chi2 {2*r.cost:.1f} for {len(ep)}, rms {np.std(f*D[1]):.2f} min, m {r.x[0]:.3f} P {r.x[1]:.1f} mutual {fit.mut(r.x):.0f} e {r.x[2]**2+r.x[3]**2:.2f}')
run(K.epoch.values.astype(int),(K.oc_min.values,K.tc_err_min.values),'times of the entry')
run(B.epoch.values.astype(int),(B.oc.values,B.err.values),'raw-light times, no floor')
run(B.epoch.values.astype(int),(B.oc.values,np.hypot(B.err.values,.4)),'raw-light times, 0.4 min floor')
