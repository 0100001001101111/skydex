"""Plot early_maps.csv with Python 3, NumPy and Matplotlib. No peak recentering."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

root = Path(__file__).resolve().parent
def records(name):
    with (root / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def draw(output):
    rows = records("early_maps.csv")
    nights = records("early_scores.csv")
    ink, muted, accent = "#102e43", "#445e70", "#81efe6"
    colors = LinearSegmentedColormap.from_list(
        "sky", ["#050e1b","#142639","#2b4d66","#4f7d91","#a5bdb7","#ffecb9","#fffdf4"])
    colors.set_bad("#566273")
    fig = plt.figure(figsize=(10.4, 8.8), dpi=116, facecolor="white")
    def text(x, y, s, size=10, color=ink, weight="normal", align="left"):
        fig.text(x, y, s, fontsize=size, color=color, ha=align, va="center", fontweight=weight)
    text(.05,.948,"S/2023 U 1   /   Six nights before 2008",21,weight="bold")
    text(.05,.898,"The cross marks the orbit prediction. Each score is measured there, before searching for a peak.",11,muted)
    for j,title in enumerate(("CFHT  ·  2004", "Subaru  ·  2005", "Subaru  ·  2007")):
        text(.05 + .31*j, .833, title, 14,weight="bold")
    for i,n in enumerate(nights):
        stamp = [r for r in rows if r["utc"] == n["utc"]]
        scale = float(stamp[0]["step_arcsec"])
        image = np.array([[float(x) if x != "NA" else np.nan for x in r["scores"].split()] for r in stamp])
        assert abs(image[len(image)//2,len(image)//2] - float(n["fixed"])) < .00001
        w = len(image)*scale/2
        x = .05 + .31*(i//2)
        y = .48 - .356*(i%2)
        ax = fig.add_axes([x,y,.277,.277*10.4/8.8])
        im = ax.imshow(image,origin="lower",extent=[-w,w,-w,w],cmap=colors,vmin=-2.5,vmax=7.5,interpolation="nearest")
        ax.set_xlim(2.22,-2.22)
        ax.set_ylim(-2.22,2.22)
        ax.axis("off")
        for phi in np.arange(4)*np.pi/2:
            r = np.array([.26,.58])
            for c,lw in (("#071728",3.1),(accent,1.6)):
                ax.plot(np.cos(phi)*r,np.sin(phi)*r,color=c,lw=lw,solid_capstyle="butt")
        ax.text(.044,.944,["Sep 15","Sep 16","Aug 2","Aug 3","Oct 16","Oct 17"][i],
                color="white",fontsize=11,weight="bold",transform=ax.transAxes,va="top",
                bbox=dict(fc="#0c2034",alpha=.88,ec="none",pad=4))
        ax.text(.958,.053,f"{float(n['fixed']):+.2f}",fontsize=13,ha="right",va="bottom",
                transform=ax.transAxes,color="white",weight="bold",bbox=dict(fc="#0c2034",ec="none",pad=4))
        if not i:
            ax.plot([1.90,.90],[-1.84,-1.84],color="white",lw=2)
            ax.text(1.40,-1.71,"1″",color="white",ha="center",fontsize=10)
    text(.05,.078,"North up, east left. Every panel spans 4.44″.",10,weight="bold")
    text(.05,.04,"2004 uses the two 2007 positions. Both Subaru pairs use the original 2008–25 orbit.",10,muted)
    text(.593,.081,"Score",10,muted,weight="bold")
    cax = fig.add_axes([.655,.079,.291,.014])
    cb = fig.colorbar(im,cax=cax,orientation="horizontal",ticks=[-2,0,2,4,6])
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=8,colors=muted,length=2)
    fig.savefig(output)
    plt.close(fig)

if __name__ == "__main__":
    draw("early-seasons.png")
