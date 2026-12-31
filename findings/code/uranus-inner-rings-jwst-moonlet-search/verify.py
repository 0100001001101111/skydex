"""Recompute James Mifflin's reported tests from the extracted JWST measurements.

Python 3.10+ and NumPy. Run without -O. No network or archive access.
"""
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RAD = np.pi / 180
DAY = 86400


def data(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def match(name, **kv):
    return next(r for r in data(name) if all(r[k] == v for k, v in kv.items()))


def frequency(a):
    """Azimuthal and apsidal frequencies in degrees per day, radius in km."""
    x = (25559. / a) ** 2
    j2, j4, j6 = .003509291, -.000035522, .0000005
    m = 1 + 1.5*j2*x - 15/8*j4*x**2 + 35/16*j6*x**3
    k = 1 - 1.5*j2*x + 45/8*j4*x**2 - 175/16*j6*x**3
    n = np.sqrt(5793939. / a**3 * m) * (DAY * 180 / np.pi)
    return n, n*(1 - np.sqrt(k/m))


def rings():
    """The two supplied profiles are already transported to the same epoch."""
    rec = data("profile")
    N = len(rec)
    np.testing.assert_allclose([float(x["degree"]) for x in rec], np.arange(1440)/4)
    def profiles(which):
        return np.array([[float(x[f"plain_all_r{j}_{which}"]) for x in rec]
                         for j in (6, 5, 4)])
    a, b = profiles("main"), profiles("other")
    freq = np.arange(N//2 + 1)
    product = np.fft.rfft(a).conj() * np.fft.rfft(b)
    n, _ = frequency(np.array([41837.092, 42234.893, 42571.124]))
    shifts = n * (epochs["P"] - epochs["O"]) / DAY
    for multiplier, test in [(0, "forward"), (-1, "frozen_centers"), (-2, "back_between")]:
        phase = np.exp(1j*RAD*multiplier*shifts[:, None]*freq)
        c = np.fft.irfft(product*phase, n=N) / N
        measured = match("rings_motion", test=test)
        expected = [float(measured[x]) for x in ("r6", "r5", "r4")]
        np.testing.assert_allclose(c[:, 0], expected, atol=1e-9, rtol=0)
        print(test, "mean correlation", round(c[:, 0].mean(), 6))
        if multiplier == 0:
            corr = c.mean(axis=0)
            better = int(np.sum(corr[1:] >= corr[0]))
            assert better == int(measured["other_ge"])
            print("Equal or larger common rotations:", better, "/", N-1)
    def normalize(v):
        return (v-v.mean(axis=1, keepdims=True))/v.std(axis=1, keepdims=True)
    omit = []
    for j in range(12):
        keep = np.arange(N)//120 != j
        omit.append((normalize(a[:, keep])*normalize(b[:, keep])).mean())
    print("Minimum after deleting one 30 degree sector:", round(min(omit), 6))
    assert round(min(omit), 4) == .0899
    return corr


def mapping(key, fold):
    """Linearized epicycle projected into the visit's circular search coordinates."""
    groups = {}
    for r in data("times"):
        if r["visit"] == key:
            groups.setdefault(int(r["shutter"]), []).append(float(r["tdb_mjd0_s"]))
    ordered = sorted(groups.values(), key=np.mean)
    if fold != "full":
        ordered = ordered[int(fold)::2]
    days = (np.concatenate(ordered)-epochs["O"])/DAY
    pivot = (epochs[key]-epochs["O"])/DAY
    g = frequency(radius)[1]
    w = RAD*(rate-g)*days
    # Eccentric displacements in radial and tangential coordinates.
    x = -np.stack([np.cos(w), np.sin(w)], axis=1)
    y = 2*np.stack([np.sin(w), -np.cos(w)], axis=1)
    derivative = (frequency(radius+.01)[0]-frequency(radius-.01)[0])/.02
    beta = radius * RAD * derivative * (days-pivot)
    first = (x.mean(0)+(beta-beta.mean()) @ y / len(days))/(1+np.var(beta))
    second = y.mean(0)-beta.mean()*first
    return np.stack([first, second])


def transfer(pfold="full", ofold="full"):
    """Return errors at P (from O) and at O (from P), in km."""
    def projected(key, fold):
        r = pos[key]
        if fold == "full":
            a, angle = float(r["radius_km"]), float(r["longitude_deg"])
        else:
            h = match("picks", k=key, fold=fold)
            a, angle = float(h["r"]), float(h["lon"])
        dp = (angle-float(r["guide_phase_deg"])+180) % 360 - 180
        return np.array([a-radius, dp*radius*RAD]), mapping(key, fold)
    def chord(u, v):
        transverse = 2*math.sqrt((radius+u[0])*(radius+v[0]))*math.sin((u[1]-v[1])/(2*radius))
        return math.hypot(u[0]-v[0], transverse)
    p, mp = projected("P", pfold)
    o, mo = projected("O", ofold)
    return chord(p, mp @ np.linalg.solve(mo, o)), chord(o, mo @ np.linalg.solve(mp, p))


def zeta():
    dt = (epochs["O"]-epochs["P"])/DAY
    print("October separation (hours, trial turns):", round(dt*24, 6), round(dt*rate/360, 6))
    errors = transfer()
    target = match("october", mode="catalog", model="full")
    np.testing.assert_allclose(errors, [float(target[k]) for k in ("P_error", "O_error")], atol=.001)
    halves = transfer("0", "1") + transfer("1", "0")
    row = match("pairs", arm="target")
    np.testing.assert_allclose(halves, [float(row[k]) for k in ("P_0", "O_1", "P_1", "O_0")], atol=.001)
    print("Errors at P and O (km):", np.round(errors, 3))
    print("Alternating groups, P0 O1 P1 O0 (km):", np.round(halves, 3))
    trials = [x for x in data("pairs") if x["arm"] == "unrelated"]
    valid = [x for x in trials if x["split_complete"] == "1"]
    as_good = sum(float(x["split"]) <= max(halves) for x in valid)
    assert (len(trials), len(valid), as_good) == (992, 49, 25)
    print("Mismatched pairs, complete, as close or closer:", len(trials), len(valid), as_good)
    for mode in ("base", "primary", "negative"):
        cells = {(int(r["dr"]), int(r["dp"])): float(r["score"]) for r in data("cells")
                 if r["mask"] == mode and r["valid"] == "1"}
        local = [v for (y, x), v in cells.items() if abs(y) <= 2 and abs(x) <= 3 and (y, x) != (0, 0)]
        assert len(local) == 34
        margin = cells[0, 0] - max(local)
        decision = match("peak", mask=mode, step="0")
        assert abs(margin-float(decision["margin"])) < 1e-8
        assert int(margin >= 0 and cells[0, 0] >= 1.6) == int(decision["selected"])
        print("Oct 6 original grid cell, margin:", mode, round(margin, 6))
    shape = [r for r in data("shapes") if r["dose"] == "10" and r["arm"] in ("point", "packet")]
    assert sum(int(r["unresolved"]) for r in shape) == sum(int(r["n"]) for r in shape) == 32
    print("Unresolved 10 nJy shape tests: 32/32")
    losses = [float(r["delta"]) for r in data("omissions")]
    assert len(losses) == 10 and max(losses) < 0
    print("Oct 2026 path score differences after omissions:", round(min(losses), 3), "to", round(max(losses), 3))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the numeric checks.")
    pos = {r["visit"]: r for r in data("positions")}
    epochs = {k: float(v["tdb_s"]) for k, v in pos.items()}
    radius = float(pos["O"]["guide_radius_km"])
    rate = float(pos["O"]["guide_rate_deg_day"])
    assert len(set(x["exposure"] for x in data("exposures"))) == 42
    zeta()
    curve = rings()
    # The interactive plot shows the central 24 degrees. All shifts enter the test.
    chart = HERE / "alignment.csv"
    points = [(j/4, round(float(curve[j]), 8)) for j in range(-48, 49)]
    if chart.exists():
        assert [(float(r["offset"]), float(r["mean"])) for r in data("alignment")] == points
        print("All 97 chart points verified.")
    else:
        with chart.open("x", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["offset", "mean"])
            w.writerows(points)
    for r in data("alpha")[:4]:
        gain = 2 * (float(r["all_logLR"]) - float(r["primary_logLR"]))
        assert abs(gain - float(r["heldout_2logLR"])) < 1e-8
        print("t2_02 predictive gain:", r["model"], round(gain, 4))
