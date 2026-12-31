"""Offline test of one 1996 UCLES night and the independent UVES measurements."""

from pathlib import Path
import csv
import os

for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np
from orbit_check import field, fit, read, rms

HERE = Path(__file__).resolve().parent


def maxima(v, curves):
    """Grid search, with a parabolic vertex for interior maxima."""
    idx = np.argmax(curves, axis=1)
    i = np.clip(idx, 1, len(v) - 2)
    a, b, d = (curves[np.arange(len(i)), i + k] for k in (-1, 0, 1))
    peak = v[i] + 0.5 * (v[1] - v[0]) * (a - d) / np.where(a - 2 * b + d == 0, 1e-10, a - 2 * b + d)
    return np.where(i == idx, peak, v[idx])


def check():
    profiles = np.genfromtxt(HERE / "profiles.csv", names=True, delimiter=",")
    v = profiles["km_s"]
    block = np.loadtxt(HERE / "blocks.csv", delimiter=",", skiprows=1)
    assert np.all(v == block[:, 0]) and np.all(v == np.arange(-150, 150.01, 1.5))
    g, d = block[:, 1:].T.reshape(2, 32, 201)
    norm = np.sqrt(d.sum(axis=0))
    score = g.sum(axis=0) / norm
    assert np.allclose(score, profiles["star"], atol=1e-8)
    j = np.argmax(score)
    names = profiles.dtype.names[1:]
    peaks = dict(zip(names, maxima(v, np.stack([profiles[key] for key in names]))))
    print("Template maxima relative to the A pair in km/s")
    for key in names:
        print(f"{key:18} {peaks[key]:+8.3f}")
    npos = (g[:, j] > 0).sum()
    print("Positive wavelength blocks at winning grid point", npos, "of 32")
    with (HERE / "predictions.csv").open() as f:
        pred = {r["case"]: (float(r["H1"]) + float(r["H2"])) / 2 for r in csv.DictReader(f)}
    for k in ("base", "unrelated", "drifting"):
        print(
            f'{k:12} forecast {pred[k]:+7.3f}, observed minus forecast {peaks["star"]-pred[k]:+7.3f}'
        )
    # Keep common wavelengths paired across the exposures and trial velocities.
    rng = np.random.default_rng(1999581)
    counts = rng.multinomial(32, np.ones(32) / 32, size=4999)
    draws = maxima(v, (counts @ g) / np.sqrt((counts @ d).clip(min=1e-10)))
    interval = np.percentile(draws, [2.5, 97.5])
    print("Conditional 95% block interval, km/s", np.round(interval, 3))
    rng = np.random.default_rng(1999580)
    signs = rng.choice([-1.0, 1.0], size=(19999, 32))
    reached = ((signs @ g / norm).max(axis=1) >= score[j]).sum()
    print("Sign-flip maxima reaching observed peak", reached, "of 19999, conditional only")
    print("Drop each wavelength quarter")
    leave = np.ones((4, 32)) - np.repeat(np.eye(4), 8, axis=1)
    print(maxima(v, leave @ g / np.sqrt(leave @ d)))
    assert abs(peaks["star"] - 28.0087) < 0.001 and abs(peaks["sky"] - 11.21) < 0.01
    assert npos == 30 and reached == 0 and np.allclose(interval, [25.34, 31.41], atol=0.01)

    held = read(HERE / "holdout.csv")
    delta = field(held, "red_free_kms") - field(held, "pred_kms")
    assert np.allclose(delta, field(held, "red_error_kms"), atol=2e-6)
    mask = abs(delta) <= 4
    failed = [r["id"] for r, ok in zip(held, mask) if not ok]
    assert len(held) == 17 and failed == ["r03", "r17"]
    print(
        "UVES red proximity",
        mask.sum(),
        "of",
        len(held),
        "misses",
        failed,
        "median absolute error",
        round(np.median(abs(delta)), 3),
    )
    data = read(HERE / "velocities.csv")
    t = field(data, "HJD_UTC_minus_2400000p5")
    p, e = fit(t, field(data, "extra_star_kms"))
    print(
        f"26-epoch UVES fit, P={p[0]:.6f} d, e={p[1]:.5f}, K={p[4]:.3f} km/s, RMS={rms(e):.3f} km/s"
    )
    assert abs(p[0] - 19.07352) < 0.0002 and 0.35 < rms(e) < 0.37
    print("Checks passed.")


if __name__ == "__main__":
    check()
