"""Error of the green-minus-red test from the noise of the lead's own spectrum, and the same test with Gaia colours in place of the spectrum"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import ztfcol as z
from ztfcol import *
rng=np.random.default_rng(2); b=Z[1][Z[1].field==804]; M_={}
for q_ in(1,2):
    t_=Z[q_][Z[q_].field==804]; d,j=cKDTree(X(t_.ra,t_.dec)).query(X(p.ra,p.dec)); M_[q_]=np.where(d<1,t_.medianmag.values[j],np.nan)
gr=M_[1]-M_[2]; ok=np.isfinite(gr)&(M_[2]>12.8)
def test(tgt,lo,full=False):
    r_=p.iloc[tgt]; pair.RED=W>lo; m=Meter(p,f,e,r_); s=m.idx[ok[m.idx]]; s=s[s!=tgt]; C=m.pc(f[s]); t=m.pc(f[tgt:tgt+1]); n=np.argsort((((C-t)/m.sd)**2)[:,:3].sum(1))[:300]; s=s[n]; C=C[n]; mu=C.mean(0); D=lambda q:np.c_[np.ones(len(q)),(q-mu)/m.sd,((q-mu)/m.sd)[:,:3]**2]; w=np.ones(len(s),bool); y=gr[s]
    for _ in range(6): b_,*_=np.linalg.lstsq(D(C)[w],y[w],rcond=None); q=y-D(C)@b_; sd=1.48*np.median(np.abs(q-np.median(q))); w=np.abs(q)<4*sd
    V_=f[tgt]+rng.normal(size=(400,68))*e[tgt]; return gr[tgt]-(D(t)@b_)[0],sd,np.std(D(m.pc(V_))@b_),m
for lo in(500,650):
    a,sd,own,m=test(i,lo); print('lead, spectrum redward of %d nm: g-r minus prediction %+.3f, scatter of giants %.3f, from its own noise %.3f'%(lo,a,sd,own))
    en=lambda j:np.median(e[j][W>lo]/f[j][W>lo]); c_=[j for j in m.idx[ok[m.idx]] if en(j)>.6*en(i)][:40]; q=np.array([test(j,lo)[0]/np.hypot(*test(j,lo)[1:3]) for j in c_[:25]]); print('  own noise per bin %.3f (typical giant %.3f); %d giants with noisy spectra: spread %.2f in units of the error'%(en(i),np.median([en(j) for j in m.idx[::5]]),len(q),1.48*np.median(np.abs(q-np.median(q))) if len(q)>4 else np.nan))
s=(ok&m.sel); s[i]=False; col=(p.bp-p.rp).values; rr=p.gm.values-p.rp.values; dc=np.abs(col-col[i])<.15; s&=dc; A=np.c_[np.ones(s.sum()),col[s]-col[i],(col[s]-col[i])**2]; y=gr[s]; w=np.ones(len(y),bool)
for _ in range(6): b_,*_=np.linalg.lstsq(A[w],y[w],rcond=None); q=y-A@b_; sd=1.48*np.median(np.abs(q-np.median(q))); w=np.abs(q)<4*sd
print('Gaia colour only: g-r minus field giants of the same BP-RP %+.3f, scatter %.3f, n %d'%(gr[i]-b_[0],sd,s.sum()))
