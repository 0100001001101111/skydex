"""Draws the figure from the tables and the fits in fit.py. usage: python figure.py OUTPUT.png"""
import sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, fit as F
INK,BLUE,GREY="#1d2430","#2b66c4","#9aa4b2"
plt.rcParams.update({"font.size":12,"axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":GREY,"text.color":INK,"axes.labelcolor":"#333c4b","xtick.color":"#333c4b","ytick.color":"#333c4b"})
f,(a,b,c)=plt.subplots(1,3,figsize=(16,5.2))
d=F.table("fold"); g=np.linspace(-12,12,500); k=abs(d["hours"])<12; a.errorbar(d["hours"][k],d["brightness"][k]*100,d["error"][k]*100,fmt="o",ms=4,lw=1,color=BLUE,label="TESS, 10-minute averages"); a.plot(g,F.dip(g,F.chain(.4)[4],.4)*100,color=INK,lw=2,zorder=3,label="Fit, 40% of the light from a third star")
a.set(xlabel="Hours from the middle of the dip",ylabel="Brightness (%)",xlim=(-12,12),ylim=(99.3,100.36)); a.set_title("The main dip, every 23.753 days",loc="left",fontweight="bold"); a.legend(frameon=False,loc="upper left",fontsize=10.5)
t,v,e,E,O,K,sK,chi,c0,m=F.speeds(); i=int(chi.argmin()); p=np.linspace(0,1,400); b.errorbar(((t-F.T0)/F.P)%1,v-m[i],e,fmt="o",ms=5,lw=1,color=BLUE,label=f"Gaia DR4, {len(v)} speeds"); b.plot(p,K[i]*F.wave(F.T0+p*F.P,E[i],O[i]),color=INK,lw=2,zorder=3,label="Best orbit"); b.axhline(0,color=GREY,lw=1,zorder=0)
b.set(xlabel="Part of the orbit (0 = main dip)",ylabel="Speed (km/s)",xlim=(0,1),ylim=(-26,30)); b.set_title("The star moves with the dips",loc="left",fontweight="bold"); b.legend(frameon=False,loc="upper center",fontsize=10.5,ncol=2)
y,A,psi,yr,ins,q,r,_=F.position_fit(); x=np.linspace(0,180,361); s=F.sig(q.x,x*F.RAD); c.fill_between(x,-s,s,color=GREY,alpha=.35,lw=0,label="Fitted scatter"); c.plot(np.degrees(psi)%180,r,"o",ms=6,color=BLUE,label=f"Gaia DR4, {len(r)} passes"); w=q.x[2]/F.RAD%180; c.axvline(w,color=INK,lw=1.5,ls="--",label=f"Largest scatter, {w:.0f}°"); c.axhline(0,color=GREY,lw=1,zorder=0)
c.set(xlabel="Scan angle on the sky (degrees)",ylabel="Distance from the expected position (mas)",xlim=(0,180),xticks=range(0,181,30),ylim=(-1.9,2.7)); c.set_title("Positions scatter in one direction",loc="left",fontweight="bold"); c.legend(frameon=False,loc="upper right",fontsize=10.5)
for u in (a,b,c): u.grid(alpha=.25)
f.suptitle("TIC 230133616",x=.012,ha="left",fontweight="bold",fontsize=16); f.tight_layout(); f.savefig(sys.argv[1],dpi=130)
