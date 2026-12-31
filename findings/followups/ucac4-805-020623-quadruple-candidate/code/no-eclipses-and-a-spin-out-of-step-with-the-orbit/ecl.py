"""Are there eclipses at the times when the two inner stars line up? Depth at both times, against the same measure at 200 other phases, and planted dips."""
import numpy as np
P,TP,e,w=4.25881,2457936.875-.956913-2457000,.0592,np.radians(217.)
def tc(a): f=a-w; E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f/2)); return TP+P*(E-e*np.sin(E))/2/np.pi
T=[tc(np.pi/2),tc(3*np.pi/2)]; S=(14,20,21,40,41,47,74); LC=[np.loadtxt('lc_%d.csv'%s,delimiter=',',skiprows=1).T for s in S]
def prep(add=None):
    o=[]
    for t,f in LC:
        f=f.copy()
        if add: f*=1-add[1]*(abs(((t-add[0]+P/2)%P)-P/2)<add[2]/2)
        y=np.full(len(t),np.nan)
        for i in range(len(t)):
            k=(abs(t-t[i])<.45)&(abs(t-t[i])>.11)
            if k.sum()>25 and t[k].min()<t[i]-.2 and t[k].max()>t[i]+.2: b=np.polyfit(t[k]-t[i],f[k],2); y[i]=f[i]/b[-1]-1
        g=np.isfinite(y); o.append((t[g],y[g]))
    return o
def depth(L,T0,W): # deepest mean dip of 3 h within +-W of the time, joined over sectors
    b=[]
    for c in np.arange(-W,W+.001,.03): b.append(-np.median(np.concatenate([y[abs(((t-T0-c+P/2)%P)-P/2)<.05] for t,y in L]))*1e6)
    return max(b)
L=prep(); r=np.random.default_rng(1); N=np.array([depth(L,x,.12) for x in r.uniform(0,P,200)])
print('points',sum(len(a) for a,_ in L)); print('dip when the companion is in front %.0f ppm, behind %.0f ppm; at 200 random phases middle %.0f, 95%% %.0f, largest %.0f'%(depth(L,T[0],.12),depth(L,T[1],.12),np.median(N),np.percentile(N,95),N.max()))
for D in (.002,.005,.02): print('planted dip of %.1f%% lasting 3 h: found %.0f ppm'%(100*D,depth(prep((T[0],D,.125)),T[0],.12)))
R1,R2,M=.75,.42,1.22; a=(M*(P/365.25)**2)**(1/3)*215.03; print('separation %.1f Suns; a red dwarf of 0.42 Suns would graze if tilt is within %.1f deg of edge-on, full depth %.0f%%'%(a,np.degrees(np.arcsin((R1+R2)/a)),100*(R2/R1)**2))
