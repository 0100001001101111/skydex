"""Replay the exploratory two-order analysis of the shuffled HIP 4754 visits.

The fit runs without the six-order velocities, orbit, dates or comparison table.
The visit labels and their barycentric corrections are taken from blind_key.csv.
Only the corrections are used. The recorded choice of one cool component for
star3 and two elsewhere was made during inspection of the blind spectra.
"""

import argparse
import csv
from pathlib import Path
import os

for variable in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
):
    os.environ[variable] = "1"

from functools import lru_cache
import numpy as np
from scipy import linalg, ndimage as ndi, optimize as opt, interpolate as ip, signal

ROOT = Path(__file__).resolve().parent
INPUTS = Path("hip4754-orders")

# Register every frame on the first hot standard's detector grid.
N = 1024
X = np.arange(N, dtype=float)
Z = (X - 512) / 490.0
D = np.genfromtxt(ROOT / "dispersion.csv", delimiter=",", names=True)
C = 299792.458


def L(j, x=X):
    t = x - 512
    d = D[j]
    return d["v0"] + d["step"] * t + d["quad"] * (t / 400) ** 2 + d["cubic"] * (t / 400) ** 3


def mad(a):
    return 1.4826 * np.nanmedian(np.abs(a - np.nanmedian(a)))


def load(f):
    a = np.load(INPUTS / (f + ".npz"))
    return a["flux"].astype(float), a["valid"]


@lru_cache(None)
def hot(j):
    a, b = load("A0")
    y = a[0, j].clip(0.01, 1.08)
    m = b[0, j]
    y = np.interp(X, X[m], y[m])
    return y, ip.CubicSpline(X, y, extrapolate=True)


def coarse(f, j):
    # global offset, then independently on five chunks
    y0, _ = hot(j)
    a = y0 - ndi.gaussian_filter1d(y0, 12.0)
    b = f - ndi.gaussian_filter1d(f, 12.0)
    c = signal.correlate(a, b, mode="same")
    s = c[512 - 55 : 512 + 56].argmax() - 55
    # either drift <= 5 px across chip, or shifts small
    p = []
    w = []
    z = []
    for q in np.array_split(np.arange(65, 960), 6):
        vals = np.array(
            [
                np.sum(a[q + h] * b[q])
                / np.sqrt(np.sum(a[q + h] ** 2) * np.sum(b[q] ** 2) + 1e-10)
                for h in range(s - 4, s + 5)
            ]
        )
        p.append(vals.argmax() - 4 + s)
        w.append(max(vals.max(), 0) ** 3)
        z.append(Z[q].mean())
    return np.polyfit(z, p, 1, w=np.maximum(w, 0.05))[::-1]


def mapx(par):
    return X + par[0] + par[1] * Z + par[2] * (Z**2 - 1 / 3)


def align(y, m, j):
    y = np.interp(X, X[m], y[m])
    y0, spl = hot(j)
    s, r = coarse(y, j)
    # normalize transmission by a global power, optimize continuum and registration
    q = np.where(m & (X + s > 15) & (X + s < 1008) & (X >= 20) & (X <= 1000))[0]
    z = Z[q]
    xx = X[q]
    yy = y[q]

    def res(p):
        a, b, c, k, b0, b1, b2, w = p
        x = xx + a + b * z + c * (z * z - 1 / 3)
        f = spl(x).clip(0.01, 1.10)
        t = f**k
        return (b0 + b1 * z + b2 * z * z) * t + w * t * (1 - t) * (t - 0.5) - yy

    p0 = [s, r, 0.0, 0.9, 1.0, 0.0, 0.0, 0.0]
    lo = [s - 4, r - 4, -2.0, 0.09, 0.75, -0.25, -0.25, -1.5]
    hi = [s + 4, r + 4, 2.0, 4.0, 1.25, 0.25, 0.25, 1.5]
    h = opt.least_squares(res, p0, bounds=(lo, hi), loss="soft_l1", f_scale=0.025, max_nfev=40)
    return h.x


def togrid(y, m, p):
    x = mapx(p)
    q = np.searchsorted(x, X).clip(1, N - 1)
    v = m[q] & m[q - 1] & (X > x[20]) & (X < x[-18]) & (X > 18) & (X < 1007)
    a = ip.CubicSpline(x[m], y[m])(X)
    return np.where(v, a, np.nan), v


@lru_cache(None)
def aligned(f, j):
    a, m = load(f)
    ps = []
    ys = []
    vs = []
    for k in range(len(a)):
        p = align(a[k, j], m[k, j], j)
        y, v = togrid(a[k, j], m[k, j], p)
        ps.append(p)
        ys.append(y)
        vs.append(v)
    return np.array(ys), np.array(vs), np.array(ps)


def coadd(y, v):
    # Observing pairs share a subtraction, do not claim independent
    n = v.sum(0)
    m = n >= len(y) / 2
    b = np.nan_to_num(y)
    yy = b.sum(0) / n.clip(1)
    e = np.sqrt((v * (b - yy) ** 2).sum(0) / (n * (n - 1)).clip(1))
    yy = np.interp(X, X[m], yy[m])
    return yy, m, e


# Model water absorption using the three hot standards.
HOT = ("A0", "A02", "A03")


def smooth(y, s=18):
    return ndi.gaussian_filter1d(y, s)


def highpass(y, w, s=13):
    return y - smooth(y * w, s) / smooth(w, s).clip(1.0e-10)


@lru_cache(None)
def ats(f, j):
    y, v, p = aligned(f, j)
    a, m, e = coadd(y, v)
    return a.clip(0.02, 1.10), m, p[:, 3].mean()


def fitatm(y, m, j, atm_power, omit=None):
    cols = []
    powers = []
    for f in HOT:
        if f == omit:
            continue
        a, v, p = ats(f, j)
        t = (a ** np.clip(atm_power / p, 0.12, 3.0)).clip(0.01, 1.15)
        m &= v
        u = t - 1
        d = ndi.gaussian_filter1d(t, 0.7, order=1)
        d2 = ndi.gaussian_filter1d(t, 0.7, order=2)
        cols.extend([u, Z * u, Z * Z * u, u * u, u**3, d, d2, Z * d, Z * d2, d * u, d2 * u])
        powers.append(t)
    pred = np.mean(powers, 0)
    # prior: mean of transformed hot stars; robust iterative ridge correction
    w = (m * (pred > 0.20)).astype(float)
    cols = np.array(cols).T
    Xhp = highpass(cols.T, w, 14).T
    rhp = highpass(y - pred, w, 14)
    b = np.zeros(Xhp.shape[1])
    for h in range(7):
        resid = rhp - Xhp @ b
        scale = [0.055, 0.035, 0.025, 0.02, 0.018, 0.016, 0.016][h]
        wt = w / (1 + (resid / scale) ** 2)
        A = Xhp.T * wt
        b = np.linalg.solve(A @ Xhp + 0.003 * np.eye(len(b)), A @ rhp)
    pred += cols @ b
    return pred, m


def clean(y, v, p, j, omit=None, mask=0.38):
    a, m, e = coadd(y, v)
    t, m = fitatm(a, m, j, p[:, 3].mean(), omit)
    t = t.clip(0.12, 1.09)
    v = m & (t >= mask)
    # empirical floor and weighting for water-model uncertainty
    r = 1 - a / t
    sig = (
        0.005**2
        + (0.044 * (1 - t)) ** 2
        + (0.040 * np.gradient(t)) ** 2
        + (ndi.median_filter(e, 7)) ** 2
        + (0.35 * e) ** 2
    ) ** 0.5 / t
    sig = sig.clip(0.006, None)
    w = v / sig**2
    hp = highpass(r, w)
    return hp, w, t, r


K = {"warm": "5900_4.5_-1.5_0.4", "metal": "5800_4.5_-1.0_0.0", "cool": "3800_5.0_-1.5_0.4"}


@lru_cache(None)
def temp(k="warm", s=5):
    a = np.load(INPUTS / (K.get(k, k) + ".npz"))
    u = C * np.log(a["wave"] / 16000)
    y = a["F"].astype(float)
    y = smooth(y, s / np.median(np.diff(u)))
    cont = ndi.maximum_filter1d(y, size=401)
    d = 1 - y / smooth(cont, 100)
    return u, d


def template(k, v, j, s=5):
    u, d = temp(k, s)
    return np.interp(L(j) - np.asarray(v)[..., None], u, d)


def gridtemplates(k, V, j, w, s=5):
    return highpass(template(k, V, j, s), w)


def prep(f, idx=slice(None), mask=0.38):
    return [
        clean(*(x[idx] for x in aligned(f, j)), j, f if f in HOT else None, mask) for j in [0, 1]
    ]


# Fit the primary, allowing the strengths of four strong line groups to vary.
V = np.arange(-550, 551, 2.0)
LINES = C * np.log(np.array([14881.80, 15029.10, 15044.37, 15051.81]) / 16000)
SIGS = [4.0, 5.0, 6.0, 8.0, 10.0, 13.0, 17.0, 22.0, 30.0, 40.0]


def groups(k, v, s):
    g = template(k, v, 1, s)
    d = np.abs(L(1)[None, :] - v - LINES[:, None])
    win = np.clip((81 - d) / 19, 0, 1)
    # overlap of two wing functions kept partitioned
    win /= np.maximum(1.0, win.sum(0))
    return np.vstack([np.zeros((4, N)), template(k, v, 0, s)]), np.vstack(
        [g * win, g * (1 - win.sum(0))]
    )


class Scan:
    def __init__(self, data):
        self.data = data
        self.hp = np.concatenate([q[0] for q in data])
        self.w = np.concatenate([q[1] for q in data])
        self.weights = np.sqrt(self.w)
        self.y = self.hp * self.weights
        self.grid = {}

    def norms(self, k):
        if k not in self.grid:
            # Standard narrow template. Broad profiles allowed in nested fits.
            mat = (
                np.hstack([gridtemplates(k, V, j, self.data[j][1]) for j in [0, 1]])
                * self.weights
            )
            n = np.linalg.norm(mat, axis=1)
            self.grid[k] = (mat / n[:, None], n)
        return self.grid[k]

    def vec(self, k, v, s=5, split=False):
        if not split:
            return (
                np.hstack([highpass(template(k, v, j, s), self.data[j][1]) for j in [0, 1]])
                * self.weights
            )
        return (
            np.hstack([highpass(g, self.data[j][1]) for j, g in enumerate(groups(k, v, s))])
            * self.weights
        )

    def pri(self, y, k="warm"):
        g, nn = self.norms(k)
        z = g @ y
        i = z.argmax()
        return V[i], z[i], z[i] / nn[i], z

    def fit(self, y, v, k="warm", s=5, robust=True):
        # Split line strengths for warm null, ridge to enforce common line ratios when poorly measured.
        A = np.atleast_2d(self.vec(k, v, s, split=(k in ("warm", "metal"))))
        l = len(A)
        ridge = 36.0 * (np.eye(l) - np.ones((l, l)) / l)
        b = np.ones(l)
        w = 1.0
        for h in range(4 if robust else 1):
            t = A * w
            b = np.linalg.solve(t @ A.T + ridge + 1e-5 * np.eye(l), t @ y).clip(0, 4)
            r = y - b @ A
            w = (1 + (r / 4) ** 2) ** -0.5
        cost = (
            (32 * ((1 + (r / 4) ** 2) ** 0.5 - 1)).sum() + b @ ridge @ b
            if robust
            else r @ r + b @ ridge @ b
        )
        return cost, b, r

    def fitpri(self, y, v0, k="warm", sigs=SIGS, dist=10):
        best = (np.inf,)
        for s in sigs:
            f = lambda v: self.fit(y, v, k, s)[0]
            rr = opt.minimize_scalar(
                f, bounds=(v0 - dist, v0 + dist), method="bounded", options={"xatol": 0.08}
            )
            if rr.fun < best[0]:
                best = rr.fun, rr.x, s
        cost, v, s = best
        _, b, r = self.fit(y, v, k, s)
        return v, s, b, r, cost


def nuisance(scan, v, s):
    warm = scan.vec("warm", v, s, True)
    deriv = scan.vec("warm", v + 0.5, s, True) - scan.vec("warm", v - 0.5, s, True)
    broad = scan.vec("warm", v, 24, True)
    metal = scan.vec("metal", v, s, True)
    return np.vstack([warm, deriv[:4], broad[:4], metal[4]])


def orthogonal(scan, v, s):
    A = nuisance(scan, v, s)
    return np.linalg.qr(A.T, mode="reduced")[0]


def pre(f, idx=slice(None), mask=0.38, template_key="warm"):
    s = Scan(prep(f, idx, mask))
    v0, z, a, cc = s.pri(s.y, template_key)
    v, width, b, r, c = s.fitpri(s.y, v0, k=template_key)
    Q = orthogonal(s, v, width)
    e = r - Q @ (Q.T @ r)
    return s, v, width, b, e


# Scan one broadened signal and every pair in the relative velocity grid.
U = np.arange(-140, 141, 2.0)
LEVER = 6.0
SEP = 18.0


def maskset(sc, v):
    d = np.min(abs(L(1)[None, :] - LINES[:, None] - v), axis=0)
    full = np.ones(2 * N, bool)
    O52 = np.arange(2 * N) < N
    weak = np.r_[np.ones(N, bool), d > 150]
    clear = np.hstack([q[2] > 0.90 for q in sc.data])
    return {
        "full": full,
        "weak": weak,
        "52": O52,
        "51": ~O52,
        "51weak": weak & ~O52,
        "clear": clear,
        "clearweak": clear & weak,
        "strong": ~weak,
    }


def project(A, msk):
    Q, r, p = linalg.qr(A[:, msk].T, pivoting=True, mode="economic")
    n = (abs(np.diag(r)) > 1.0e-6).sum()
    return Q[:, :n]


def adjusted(sc, v, ww, r, msk, grid):
    mask = msk & (sc.w > 0)
    Q = project(nuisance(sc, v, ww), mask)
    y = r[mask].clip(-LEVER, LEVER)
    y -= Q @ (Q.T @ y)
    G = grid[:, mask]
    G -= G @ Q @ Q.T
    return y, G, mask


def basis(sc, v, k="cool", s=5.0, VV=U):
    return np.hstack([gridtemplates(k, VV + v, j, sc.data[j][1], s) for j in [0, 1]]) * sc.weights


def normed(G):
    n = np.linalg.norm(G, axis=1).clip(0.01)
    return G / n[:, None], n


def solvepair(z, R, n, U=U, sep=SEP):
    # two columns NNLS, evaluating all ordered (low, high) grid pairs
    ci = z[:, None]
    cj = z[None, :]
    den = (1 - R**2).clip(1.0e-5)
    ai = (ci - R * cj) / den
    aj = (cj - R * ci) / den
    ok = (ai > 0) & (aj > 0) & ((U[None, :] - U[:, None]) >= sep)
    gain = np.where(ok, ai * ci + aj * cj, -np.inf)
    i, j = np.unravel_index(gain.argmax(), gain.shape)
    return (
        gain[i, j],
        np.array([i, j]),
        np.array([ai[i, j] / n[i], aj[i, j] / n[j]]),
        np.array([ai[i, j], aj[i, j]]) * np.sqrt(den[i, j]),
    )


def broadkernels():
    delta = U[:, None] - U[None, :]
    ks = {"G5": np.eye(len(U))}
    for s in [7, 10, 14, 18, 24, 32, 40]:
        ks["G" + str(s)] = np.exp(-0.5 * delta**2 / (s**2 - 25))
    for s in [15, 25, 35, 45, 55, 65, 80]:
        # rotation with linear limb darkening epsilon=.6
        g = np.maximum(0.0, 1 - (delta / s) ** 2)
        ks["R" + str(s)] = 0.8 * np.sqrt(g) + 0.3 * np.pi * g
    return {k: g / g.sum(1, keepdims=True) for k, g in ks.items()}


kernels = broadkernels()


def solve(y, G):
    gn, n = normed(G)
    z = gn @ y
    R = gn @ gn.T
    gain, ij, amp, det = solvepair(z, R, n)
    # best broad model via matched-filter convolution after linear projection
    c = z * n
    H = R * np.outer(n, n)
    # batch all kernels
    one = (-np.inf, None, None, None)
    for k, W in kernels.items():
        linear = W @ c
        norm = ((W @ H) * W).sum(1).clip(1.0e-5)
        score = linear.clip(0) ** 2 / norm
        i = score.argmax()
        if score[i] > one[0]:
            one = (score[i], k, i, linear[i] / norm[i])
    return {
        "ij": ij,
        "amp": amp,
        "det": det,
        "z": z,
        "gain": gain,
        "one": one,
        "diff": gain - one[0],
    }


# Joint nonlinear refinement around each grid solution.
S = np.array([2.5, 3.0, 4.0, 5.0, 6.0, 7.0, 9.0, 12.0, 16.0, 22.0])


def interp_vec(sc, k, v, s):
    i = np.searchsorted(S, s).clip(1, len(S) - 1)
    t = (s - S[i - 1]) / (S[i] - S[i - 1])
    return (1 - t) * sc.vec(k, v, S[i - 1], True) + t * sc.vec(k, v, S[i], True)


def design(sc, vs, ss, k="cool"):
    g = interp_vec(sc, "warm", vs[0], ss[0])
    broad = sc.vec("warm", vs[0], 22, True)[:4]
    # Permit primary wing mismatch with regularization.
    G = [g, broad]
    R = [6.0 * (np.eye(5) - np.ones((5, 5)) / 5), 16 * np.eye(4)]
    for v, s in zip(vs[1:], ss[1:]):
        z = interp_vec(sc, k, v, s)
        # disjoint weak order 52 / weak order 51 / quartet, moderate amplitude coherence
        t = np.zeros((3, 2 * N))
        t[0, :N] = z[4, :N]
        t[1, N:] = z[4, N:]
        t[2] = z[:4].sum(0)
        G.append(t)
        R.append(24.0 * (np.eye(3) - np.ones((3, 3)) / 3))
    return np.vstack(G), linalg.block_diag(*R)


def solve_linear(y, G, R):
    w = 1.0
    for i in range(4):
        A = G * w
        b = np.linalg.solve(A @ G.T + R.T @ R + 0.001 * np.eye(len(G)), A @ y)
        r = y - b @ G
        w = (1 + (r / 3.0) ** 2) ** -0.5
    c = (18 * ((1 + (r / 3.0) ** 2) ** 0.5 - 1)).sum() + np.sum((R @ b) ** 2)
    return c, b, r


def optimize(sc, v0, k="cool", s0=None, fitwidth=True, boot=None):
    n = len(v0)
    if s0 is None:
        s0 = np.r_[4.0, np.full(n - 1, 5.0)]
    x0 = np.r_[v0, s0] if fitwidth else np.array(v0)
    bounds = [(z - 6, z + 6) for z in v0] + ([(2.6, 11.0)] * n if fitwidth else [])

    def fun(p, details=False):
        vs = p[:n]
        ss = p[n:] if fitwidth else s0
        G, R = design(sc, vs, ss, k)
        if boot is None:
            q = solve_linear(sc.y, G, R)
        else:
            q = solve_linear(sc.y[boot], G[:, boot], R)
        return q if details else q[0]

    h = opt.minimize(
        fun,
        x0,
        method="L-BFGS-B",
        bounds=bounds,
        options={"ftol": 1.0e-7, "maxiter": 45, "eps": 0.002},
    )
    return h.x, fun(h.x, True), h.success


def measure(visit, bcorr):
    sc, v, ww, b, r = pre(visit)
    y, G, good = adjusted(sc, v, ww, r, maskset(sc, v)["full"], basis(sc, v))
    sol = solve(y, G)
    if visit == "star3":
        seeds = [v, v + U[sol["one"][2]]]
    else:
        seeds = [v, *(v + U[sol["ij"]])]
    result, _, converged = optimize(sc, np.array(seeds))
    if not converged:
        raise RuntimeError(f"{visit} refinement did not converge")
    return result[: len(seeds)] + bcorr, sol["diff"]


def replay():
    with (ROOT / "blind_key.csv").open() as f:
        bcorr = {r["visit"]: float(r["bcorr_kms"]) for r in csv.DictReader(f)}
    fits = {}
    print("Visit    warm   low/blended   high     pair grid gain over single")
    for visit, b in bcorr.items():
        obs, gain = measure(visit, b)
        fits[visit] = obs
        print(visit, " ".join(f"{v:9.2f}" for v in obs).ljust(30), f"{gain:.1f}", flush=True)

    # Read the frozen answers only after all fits have completed.
    with (ROOT / "blind_estimates.csv").open() as f:
        saved = list(csv.DictReader(f))
    if len(fits) != len(saved) or len(saved) != 6:
        raise ValueError("Expected six visits")
    for row in saved:
        fields = ("warm_bary_kms", "cool_low_or_blend_bary_kms", "cool_high_bary_kms")
        ref = [float(row[k]) for k in fields if row[k]]
        np.testing.assert_allclose(fits[row["visit"]], ref, atol=0.05, rtol=0)
    print("All velocities match the blind estimates within 0.05 km/s.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=INPUTS)
    INPUTS = parser.parse_args().input
    replay()
