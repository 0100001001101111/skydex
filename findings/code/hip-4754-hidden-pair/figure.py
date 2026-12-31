"""Recreate the six-epoch correlation waterfall with the blind velocity markers."""
import argparse
from datetime import datetime
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from scipy.interpolate import PchipInterpolator

from compare_blind import compare
from orbit import ROOT, fit, read

BG, PAPER, TEXT = "#0c171f", "#fff8e9", "#c5d6db"
RULE, CYAN, GOLD = "#283f49", "#87e6ef", "#ffc270"


def plot(folder, destination):
    rows = read(folder / "measurements.csv")
    profiles = read(folder / "profiles.csv")
    pred, blind, split, *_ = compare(rows, fit())

    mpl.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 14,
        "axes.facecolor": BG, "axes.labelcolor": TEXT,
        "xtick.color": TEXT, "ytick.color": PAPER, "axes.unicode_minus": True,
    })
    fig = plt.figure(figsize=(10.8, 8.6), dpi=156, facecolor=BG)
    ax = fig.add_axes([.198, .125, .633, .776])
    ax.set_frame_on(False)
    ax.set(xlim=(-52, 52), ylim=(0, 6))
    ax.set_xticks([-50, -25, 0, 25, 50], ["−50", "−25", "0", "+25", "+50"])
    ax.tick_params(length=0, pad=10)
    ax.set_xlabel("Velocity relative to the predicted center (km/s)", labelpad=13, size=15)
    for x in (-50, -25, 25, 50):
        ax.axvline(x, color=RULE, lw=.8)
    ax.axvline(0, color=TEXT, lw=1.1, dashes=(2, 3), alpha=.86)
    for y in range(7):
        ax.axhline(y, color=RULE, lw=.8)
    dates, gaps = [], []
    grid = np.linspace(-52, 52, 800)
    cmap = LinearSegmentedColormap.from_list("rise", [BG, "#123444", "#256472", "#44abbb"])
    for i, (row, ref, pair) in enumerate(zip(rows, pred, blind)):
        dates.append(datetime.strptime(row["date"], "%Y%m%d").strftime("%d %b %Y"))
        gaps.append(f"{pair[1]-pair[0]:.1f}" if split[i] else "Blend")
        speed, corr = np.array([[float(p["velocity"]), float(p["correlation"])]
                                for p in profiles if p["date"] == row["date"]]).T
        x = speed - ref
        # A shape-preserving interpolator connects samples along a single row.
        # Apply the same vertical scale to all dates. No interpolation between nights.
        fn = PchipInterpolator(x, corr)
        base = 5.38-i
        profile = base+1.23*fn(grid)
        if profile.min() <= 5-i or profile.max() >= 6-i:
            raise ValueError("Check the profile scale for this input")
        fill = ax.fill_between(grid, base, np.maximum(base, profile), facecolor="none")
        shade = ax.imshow(np.linspace(0, 1, 200)[:, None], origin="lower", aspect="auto",
                          extent=(-52, 52, base, base+.56), cmap=cmap, zorder=1.5)
        shade.set_clip_path(fill.get_paths()[0], ax.transData)
        ax.plot([-52, 52], [base, base], color=RULE, lw=.75)
        ax.plot(grid, profile, color=CYAN, lw=1.7)
        # Horizontal location comes exclusively from the two-order blind fit.
        # Height is for display, not a second measured strength.
        u = pair[np.isfinite(pair)] - ref
        h = base+1.23*fn(u)
        ax.vlines(u, h-.084, h+.084, color=BG, lw=5.8, zorder=4)
        ax.vlines(u, h-.067, h+.067, color=GOLD, lw=3.5, zorder=5)

    ticks = np.arange(5.5, 0, -1.)
    ax.set_yticks(ticks, dates, family="DejaVu Sans Mono", size=13.2)
    right = ax.secondary_yaxis("right")
    right.set_yticks(ticks, gaps, family="DejaVu Sans Mono", size=14.5)
    right.spines[:].set_visible(False)
    right.tick_params(length=0, pad=15, labelcolor=GOLD)
    fig.text(.168, .939, "Night (UT)", color=TEXT, ha="right", va="center")
    fig.text(.514, .939, "Predicted center", color=TEXT, ha="center", va="center")
    fig.text(.903, .939, "Split (km/s)", color=GOLD, ha="center", va="center")
    destination.parent.mkdir(exist_ok=True, parents=True)
    fig.savefig(destination, format="webp", pil_kwargs={"quality": 91, "method": 6})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT)
    parser.add_argument("--out", type=Path, default=Path("hip4754.webp"))
    args = parser.parse_args()
    plot(args.input, args.out)
