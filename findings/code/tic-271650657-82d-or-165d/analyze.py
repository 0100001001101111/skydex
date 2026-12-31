"""Rebuilds the numbers for TIC 271650657 from the two light-curve tables beside this file.

Needs numpy, pandas and scipy. Times are BTJD (BJD in TDB minus 2,457,000).
Run: python3 analyze.py   (about a minute; writes chart.csv and results.json)
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
EVENTS = [(17, -10), (77, 0), (84, 1)]           # sector, orbit number at 165 days
GUESS = (3420.542, 165.0213)
SPAN = 1.0                                       # days of light used on each side of a dip
STAR = dict(tmag=9.3246, radius=0.8812, radius_err=0.05, mass=0.99, teff=5610.0)
TARGET_G, NEIGHBOUR_G = 9.787, 19.757            # Gaia magnitudes, neighbour 4.3 arcsec away
rng = np.random.default_rng(271650657)

dips = pd.read_csv(HERE / "dips_10min.csv")
full = pd.read_csv(HERE / "light_curve_30min.csv")


def shape(u, length, ingress):
    """Trapezoid, 1 at mid-dip; length is first to last contact."""
    return np.clip((length / 2 - np.abs(u)) / ingress, 0, 1)


def solve(u, y, g):
    X = np.c_[np.vander(u / SPAN, 4), -g]        # cubic trend plus the dip
    c = np.linalg.lstsq(X, y, rcond=None)[0]
    return c, X @ c


def pieces(column, shift=None):
    out = []
    for i, (s, n) in enumerate(EVENTS):
        d = dips[dips.sector == s]
        t, y = d.btjd.to_numpy(), d[column].to_numpy()
        m = np.abs(t - GUESS[0] - n * GUESS[1]) < SPAN
        out.append((n, t[m], (y if shift is None else shift[i])[m]))
    return out


def joint(data):
    """One time, period, length and edge for all dips, one shared depth."""
    def model(p):
        t0, P, L, I = GUESS[0] + p[0], GUESS[1] + p[1], p[2] / 24, p[3] / 24
        num = den = 0; keep = []
        for n, t, y in data:
            u = t - t0 - n * P; g = shape(u, L, I); V = np.vander(u / SPAN, 4)
            Q = np.linalg.qr(V)[0]; gy, gg = y - Q @ (Q.T @ y), g - Q @ (Q.T @ g)
            w = 1 / np.var(gy); num -= w * gg @ gy; den += w * gg @ gg; keep.append((gy, gg, w))
        depth = num / den
        return depth, np.concatenate([np.sqrt(w) * (a + depth * b) for a, b, w in keep])
    f = least_squares(lambda p: model(p)[1], [0, 0, 6.5, 0.8], bounds=([-.1, -.02, 3, .15], [.1, .02, 11, 3]), x_scale=[.01, .001, 1, .3])
    return np.r_[GUESS[0] + f.x[0], GUESS[1] + f.x[1], f.x[2:], model(f.x)[0]]


def bootstrap(column, runs=200):
    best = joint(pieces(column)); parts = []
    for n, t, y in pieces(column):
        u = t - best[0] - n * best[1]; g = shape(u, best[2] / 24, best[3] / 24)
        c, fit = solve(u, y, g); X = np.vander(u / SPAN, 4)
        parts.append((n, t, X @ c[:4] - best[4] * g, y - fit))
    draws = [joint([(n, t, m + np.roll(r, rng.integers(5, len(r) - 5))) for n, t, m, r in parts]) for _ in range(runs)]
    return best, np.std(draws, 0)


def window(t, y, c, length):
    u = t - c; m = np.abs(u) < SPAN
    g = shape(u[m], length, .12 * length)
    if (u[m] < -length / 2).sum() < 14 or (u[m] > length / 2).sum() < 14 or (g > .5).sum() < .7 * length * .88 * 48:
        return np.nan
    return solve(u[m], y[m], g)[0][-1]


R = {}
for col in ("corrected", "raw"):
    b, e = bootstrap(col)
    R[col] = dict(mid_btjd=[b[0], e[0]], period_d=[b[1], e[1]], length_h=[b[2], e[2]], edge_h=[b[3], e[3]], depth_percent=[100 * b[4], 100 * e[4]])
best = [R["corrected"][k][0] for k in ("mid_btjd", "period_d", "length_h", "edge_h")]
t0, P, L, I = best[0], best[1], best[2] / 24, best[3] / 24

R["dips"] = []; chart = []
for n, t, y in pieces("corrected"):
    s = [a for a, k in EVENTS if k == n][0]; u = t - t0 - n * P; g = shape(u, L, I); c, _ = solve(u, y, g)
    yr = [q for q in pieces("raw") if q[0] == n][0][2]
    sec = full[full.sector == s]; T = sec.btjd.to_numpy(); row = dict(sector=s, mid_btjd=t0 + n * P, depth_percent=100 * c[-1], raw_depth_percent=100 * solve(u, yr, g)[0][-1])
    for col in ("corrected", "raw"):
        k = np.arange(T[0], T[-1], 1 / 12); k = k[np.abs(k - t0 - n * P) > .5 + L]
        q = np.array([window(T, sec[col].to_numpy(), a, L) for a in k]); q = q[np.isfinite(q)]
        d = window(T, sec[col].to_numpy(), t0 + n * P, L)
        row[col + "_other_windows_as_deep"] = f"{int((q >= d).sum())} of {len(q)}"
    R["dips"].append(row)
    flat = y / (np.vander(u / SPAN, 4) @ c[:4]); h = np.floor(u * 48)
    for a in np.unique(h):
        m = h == a
        if m.sum() >= 2 and abs(a / 2 + .25) < 16:
            chart.append(dict(dip=f"Sector {s}", hours=round(24 * u[m].mean(), 3), flux=round(np.mean(flat[m]), 6), error=round(np.std(flat - (1 - c[-1] * g)) / np.sqrt(m.sum()), 6)))
chart = pd.DataFrame(chart); depth = R["corrected"]["depth_percent"][0] / 100
chart["model"] = (1 - depth * shape(chart.hours / 24, L, I)).round(6)
for name in chart.dip.unique():                  # one column per dip, for the page's chart
    chart[name.lower().replace(" ", "_")] = chart.flux.where(chart.dip == name)
chart.drop(columns=["dip", "flux"]).sort_values("hours").to_csv(HERE / "chart.csv", index=False)

R["shorter_periods"] = []
for k in range(1, 21):
    extra = []
    for s, d in full.groupby("sector"):
        T = d.btjd.to_numpy()
        for n in range(int(np.ceil((T[0] - t0) / (P / k))), int(np.floor((T[-1] - t0) / (P / k))) + 1):
            if any(abs(n - k * j) < 1e-9 for _, j in EVENTS): continue
            v = window(T, d.corrected.to_numpy(), t0 + n * P / k, L)
            if np.isfinite(v): extra.append(round(100 * v, 3))
    R["shorter_periods"].append(dict(period_d=round(P / k, 4), extra_dips_expected_in_data=len(extra), depths_there_percent=extra))

ratio = np.sqrt(depth); size = ratio * STAR["radius"] * 109.12
R["size_earths"] = [size, size * np.hypot(STAR["radius_err"] / STAR["radius"], .5 * R["corrected"]["depth_percent"][1] / (100 * depth))]
lum = STAR["radius"] ** 2 * (STAR["teff"] / 5772) ** 4
for name, p in (("82.5", P / 2), ("165", P)):
    a = (STAR["mass"] * (p / 365.25) ** 2) ** (1 / 3)
    central = 24 * p / np.pi * np.arcsin(STAR["radius"] * .00465047 * (1 + ratio) / a)
    R[name + "_day_orbit"] = dict(distance_au=a, light_vs_earth=lum / a ** 2, central_crossing_h=central)
R["deepest_dip_neighbour_could_make_percent"] = {"same_colour": 100 * 10 ** (-.4 * (NEIGHBOUR_G - TARGET_G)), "very_red_star": 100 * 10 ** (-.4 * (NEIGHBOUR_G - 1.69 - STAR["tmag"]))}
(HERE / "results.json").write_text(json.dumps(R, indent=1, default=float))
print(json.dumps(R, indent=1, default=float))
