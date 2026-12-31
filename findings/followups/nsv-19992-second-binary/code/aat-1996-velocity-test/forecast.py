"""Conditional predictions for June 1996 using only later stellar velocities.

A short Keplerian for the cooler component plus a slow outer term constrained
by timing, astrometry and bright-pair velocities. The same 43 post-1996 data
points are used for each model. Positive velocities are receding in km/s.
"""

import csv
import json
import os
from pathlib import Path

for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
with (HERE / "training.csv").open() as f:
    rows = list(csv.DictReader(f))
cfg = json.loads((HERE / "constraints.json").read_text())
t = np.array([float(r["BJD_TCB"]) for r in rows])
y = np.array([float(r["kms"]) for r in rows])
n = 22
assert len(t) == 43 and min(t) > 2451000
assert all(r["frame"] == "absolute" for r in rows[:n])
sigma = np.array([float(r["sigma"]) for r in rows[:n]])
day = np.unique([int(r["id"]) // 1000000 for r in rows[n:]], return_inverse=True)[1]
mean = np.array(cfg["outer_mean"])
L = np.array(cfg["outer_Cholesky"])
W = np.linalg.inv(np.linalg.cholesky(np.array(cfg["uc_cov"]) + np.eye(21) * 0.5**2))
test = np.array(cfg["test_BJD_TCB"])
tau = 2 * np.pi


def evaluate(x, times, linked):
    P, e, tp, cx, cy, cosi, gamma = mean + L @ x[9:16]
    M = (((times - 2457000 - tp) * tau / P + np.pi) % tau) - np.pi
    E = M + 0.85 * e * np.sign(M)
    for _ in range(7):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    a, b, w = np.cos(E), np.sin(E), np.sqrt(1 - e * e)
    delay = cx * (a - e) + cy * w * b
    v = (-cx * b + cy * w * a) * tau / P / (1 - e * a) * 299792.458 / 86400 * (1 + 1.550519768e-8)
    q = x[6] if linked else 0.0
    # Star C moves oppositely to the bright binary, including light time.
    period, amp, e, omega, phi, offset = x[:6]
    M = ((times - 2456820.5 + q * delay / 86400) * tau / period + phi - omega + np.pi) % tau - np.pi
    E = M.copy()
    for _ in range(9):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    anomaly = np.arctan2(np.sqrt(1 - e * e) * np.sin(E), np.cos(E) - e)
    c = amp * (np.cos(anomaly + omega) + e * np.cos(omega))
    return c + offset - q * v - v, gamma + v


def fit(linked):
    # x[7] and the last element are unused slots retained from the full model.
    seed = np.r_[
        19.074, 26.94, 0.44, -1.34, 1.05, (-0.5 if linked else -17.0), 3.0, 0.0, 0.0, np.zeros(11)
    ]
    low = np.r_[18.96, 15.0, 0.02, -2.5, -1.0, -50.0, 0.05, -10.0, -10.0, np.full(11, -5.0)]
    high = np.r_[19.18, 38.0, 0.85, 0.5, 3.0, 25.0, 6.0, 10.0, 10.0, np.full(11, 5.0)]
    free = np.ones(20, bool)
    free[[7, -1]] = False
    free[6] = linked

    def put(z):
        x = seed.copy()
        x[free] = z
        return x

    def residual(z):
        x = put(z)
        v, ab = evaluate(x, t, linked)
        v[:n] += ab[:n]
        v[n:] += x[8] + 0.65 * x[16 + day]
        priors = np.r_[x[9:], x[7] / 1.25, x[8]]
        if linked:
            priors = np.r_[priors, x[5]]
        return np.r_[(y[:n] - v[:n]) / sigma, W @ (y[n:] - v[n:]), priors]

    def solve(p):
        start = seed.copy()
        start[0] = p
        return least_squares(
            residual,
            start[free],
            bounds=(low[free], high[free]),
            x_scale="jac",
            jac="3-point",
            max_nfev=100,
            ftol=1.0e-9,
            xtol=2.0e-10,
        )

    best = min((solve(p) for p in np.arange(19.002, 19.156, 0.009)), key=lambda r: r.cost)
    final = solve(best.x[0])
    if not final.success:
        raise RuntimeError(final.message)
    x = put(final.x)
    return x[0], evaluate(x, test, linked)[0] + x[8]


if __name__ == "__main__":
    with (HERE / "predictions.csv").open() as f:
        target = {r["case"]: r for r in csv.DictReader(f)}
    for case in ("base", "unrelated"):
        p, v = fit(case == "base")
        print(case, "period", round(p, 6), "1996 velocities", v, "mean", round(v.mean(), 3))
        if max(abs(v - [float(target[case][k]) for k in ("H1", "H2")])) > 0.02:
            raise RuntimeError("Investigate solver or input differences")
