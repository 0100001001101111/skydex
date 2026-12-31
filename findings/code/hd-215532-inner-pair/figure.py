"""Render the two-panel figure from iron.py and hd215532.py product tables."""

import argparse
from datetime import datetime, timedelta, timezone
from io import BytesIO
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, PowerNorm
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd
from PIL import Image

HERE = Path(__file__).resolve().parent
BG, INK, SOFT, DIM, RULE = "#10171e", "#f4f3ed", "#c4cdd5", "#a8b7c1", "#394752"
CYAN, GOLD = "#72d9e8", "#ffbc68"
SERIF, MONO = "DejaVu Serif", "DejaVu Sans Mono"


def minutes(mjd):
    base = datetime(1858, 11, 17, tzinfo=timezone.utc)
    return (base + timedelta(days=float(mjd), seconds=30)).strftime("%H:%M")


def draw(folder, output):
    spect = pd.read_csv(folder / "iron-profiles.csv")
    labels = pd.read_csv(folder / "iron-peaks.csv")
    labels = labels[(labels["mask"] == "all") & (labels.exposure < 8)]
    times = [minutes(t) for t in labels.mjd_utc_mid]
    stars = pd.read_csv(folder / "velocities.csv")
    model = pd.read_csv(folder / "inner_curve.csv")
    assert len(labels) == 8 and len(stars) == 23 and sum(stars.split == "holdout") == 8
    mpl.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "axes.unicode_minus": True,
            "axes.linewidth": 0.6,
            "text.color": INK,
            "axes.edgecolor": RULE,
            "axes.labelcolor": SOFT,
            "axes.facecolor": BG,
            "xtick.color": DIM,
            "ytick.color": DIM,
        }
    )
    fig = plt.figure(figsize=(10.8, 10.1), dpi=156, facecolor=BG)
    tx = fig.text
    tx(0.05, 0.948, "HD 215532", family=SERIF, fontsize=24, va="center")
    tx(
        0.947,
        0.949,
        "ESO / HARPS     24 Aug 2022",
        family=MONO,
        color=SOFT,
        ha="right",
        va="center",
        fontsize=12,
    )
    tx(0.12, 0.898, "UTC", ha="right", color=DIM, family=MONO, va="center", fontsize=11.6)
    x0, left, right = 0.05, 0.135, 0.94
    ax = fig.add_axes([left, 0.615, right - left, 0.255])
    depth = spect[[f"depth_{i}" for i in range(8)]].to_numpy().T
    v = spect.velocity_kms.to_numpy()
    cm = LinearSegmentedColormap.from_list(
        "iron", ["#070c12", "#1c2b36", "#4c6375", "#aebfcc", "#fbf7e8"]
    )
    norm = PowerNorm(0.59, vmin=0.025, vmax=0.245, clip=True)
    im = ax.imshow(
        depth,
        origin="upper",
        extent=[v[0] - 0.125, v[-1] + 0.125, 7.5, -0.5],
        cmap=cm,
        norm=norm,
        aspect="auto",
        interpolation="nearest",
    )
    ax.set_yticks(range(8), times, fontfamily=MONO, fontsize=12)
    ax.set_xlim(-96, 48)
    ax.set_xticks(np.arange(-80, 41, 20))
    ax.tick_params(axis="x", length=3, pad=6, labelsize=12)
    ax.tick_params(axis="y", length=0, pad=11)
    ax.set_xlabel("Radial velocity (km/s)", labelpad=7, fontsize=13)
    for i in range(1, 8):
        ax.axhline(i - 0.5, color=BG, lw=2.2 if i % 2 == 0 else 0.7)
    for col, name, color in [
        ("left", "B", CYAN),
        ("middle_or_second", "A", INK),
        ("right", "C", GOLD),
    ]:
        x = labels[col].iloc[0]
        ax.text(
            x,
            1.108,
            name,
            transform=ax.get_xaxis_transform(),
            ha="center",
            va="center",
            color=color,
            weight="bold",
            fontsize=15,
        )
        ax.scatter(
            [labels[col].iloc[-1]],
            [-0.012],
            marker="^",
            s=30,
            color=color,
            clip_on=False,
            zorder=5,
            transform=ax.get_xaxis_transform(),
        )
        ax.plot(
            [x, x],
            [1.007, 1.056],
            transform=ax.get_xaxis_transform(),
            lw=1.5,
            color=color,
            clip_on=False,
        )
    tx(0.05, 0.513, "Median absorption in 185 iron lines", color=SOFT, fontsize=12.5, va="center")
    bar = fig.add_axes([0.638, 0.508, 0.248, 0.011])
    bar.imshow(
        np.linspace(0.025, 0.245, 200)[None, :],
        norm=norm,
        aspect="auto",
        cmap=cm,
        extent=[0, 1, 0, 1],
    )
    bar.axis("off")
    tx(0.624, 0.513, "2.5%", color=DIM, family=MONO, fontsize=11.5, ha="right", va="center")
    tx(0.892, 0.513, "24.5%", color=DIM, family=MONO, fontsize=11.5, ha="left", va="center")
    fig.add_artist(
        Line2D([x0, 0.95], [0.471, 0.471], color=RULE, lw=0.8, transform=fig.transFigure)
    )
    tx(0.05, 0.423, "The 9.856-day orbit", family=SERIF, fontsize=20.0, va="center")
    tx(
        0.947,
        0.423,
        "Gaia RVS     23 spectra",
        family=MONO,
        color=SOFT,
        ha="right",
        va="center",
        fontsize=12,
    )
    ax = fig.add_axes([left, 0.108, right - left, 0.258])
    ax.set_xlim(-0.012, 1.012)
    ax.set_ylim(-83, 83)
    ax.set_yticks([-60, -30, 0, 30, 60])
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "¼", "½", "¾", "1"])
    ax.tick_params(axis="both", length=0, pad=9)
    ax.tick_params(axis="x", labelsize=14)
    ax.tick_params(axis="y", labelsize=12)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.grid(axis="y", color=RULE, alpha=0.72, lw=0.55)
    ax.axhline(0, color="#687987", lw=0.8)
    ax.set_xlabel("Fraction of one orbit", labelpad=7, fontsize=13)
    ax.set_ylabel("Velocity in inner orbit (km/s)", labelpad=9, fontsize=12)
    for star, color in [("B", CYAN), ("C", GOLD)]:
        ax.plot(model.inner_phase, model[star + "_curve_kms"], lw=2.1, color=color, zorder=2)
        for group, marker, size in [("discovery", "o", 52), ("holdout", "D", 60)]:
            p = stars[stars.split == group]
            ax.scatter(
                p.inner_phase,
                p[star + "_minus_center_kms"],
                s=size,
                marker=marker,
                edgecolor=BG if group == "discovery" else color,
                facecolor=color if group == "discovery" else BG,
                lw=1.55,
                zorder=4,
            )
        ax.text(
            0.777,
            48 if star == "B" else -49,
            star,
            weight="bold",
            fontsize=15,
            color=color,
            ha="center",
            va="center",
        )
    for x, label, marker in [
        (0.133, "Early Gaia spectra", "o"),
        (0.597, "Later test spectra", "D"),
    ]:
        fig.add_artist(
            Line2D(
                [x],
                [0.027],
                marker=marker,
                ms=6.6,
                mew=1.5,
                markerfacecolor=SOFT if marker == "o" else BG,
                markeredgecolor=SOFT,
                transform=fig.transFigure,
            )
        )
        tx(x + 0.021, 0.027, label, color=SOFT, va="center", fontsize=12.5)
    buf = BytesIO()
    fig.savefig(buf, format="png", facecolor=BG)
    plt.close(fig)
    img = Image.open(buf).convert("RGB")
    for quality in (95, 92, 90, 88, 85, 82, 80):
        b = BytesIO()
        img.save(b, "WEBP", method=6, quality=quality)
        if b.tell() < 150000:
            output.parent.mkdir(exist_ok=True, parents=True)
            output.write_bytes(b.getvalue())
            print(output, img.size, quality, b.tell())
            return
    raise ValueError("Check figure size before submission.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tables", type=Path, default=HERE)
    parser.add_argument("--output", type=Path, default=Path("orbits.webp"))
    args = parser.parse_args()
    draw(args.tables, args.output)
