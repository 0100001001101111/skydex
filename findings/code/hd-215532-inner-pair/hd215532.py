#!/usr/bin/env python3
"""Replay HD 215532 spectroscopy with public Gaia DR4 RVS observations.

Run python hd215532.py [--out results]. Requires requests, numpy, scipy,
pandas and astropy. Downloads two anonymous ESA archive CSV products.
Reproduces target-specific detection, period search and time-split test.
This is not a population survey or a measurement of priority.
"""
import argparse, hashlib, io, json, os
from pathlib import Path
from types import SimpleNamespace

for variable in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[variable] = "1"

import numpy as np
import pandas as pd
import requests
from astropy.timeseries import LombScargle
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares, linear_sum_assignment
from scipy.signal import find_peaks

sid = 6503212194230117760
standard = 4345775217221821312
# Public Gaia DR4 NSS Orbital row used for initial guesses only.
# Source ID above in https://cdn.gea.esac.esa.int/Gaia/gdr4/Non-single_stars/NssTwoBodyOrbit/data/region=B102/sector_001/NssTwoBodyOrbit_B102_001_001.parquet
# Orbital spectroscopy refits P, T, e, omega. Times are TCB days from JD 2455197.5.
p = SimpleNamespace(
    period=922.6497071823796,
    t_periastron=-356.2793746560791,
    eccentricity=0.31210309007536663,
    arg_periastron=164.40540932811672,
)
EXPECTED = {
    sid: "f5707265ee90cfed02035b7252cbcff85de613fae1f84740a15e49689091d9dc",
    standard: "cd0c79ef0e02bbfd620f119e31b1be88584e77c867ca95f8e46b306c7cce3096",
}
C = 299792.458  # km/s
lam = np.array([850.035, 854.444, 866.452])  # Ca II vacuum lines in nm
w = 846 + 0.025 * np.arange(961)  # vacuum, barycentric


def acquire(source):
    path = Path(f"gaia_dr4_{source}.csv")
    url = "https://gea.esac.esa.int/data-server/data"
    query = dict(
        ID=str(source),
        RELEASE="Gaia DR4",
        RETRIEVAL_TYPE="EPOCH_SPECTRUM_RVS",
        DATA_STRUCTURE="DATAMODEL_GAIA",
        FORMAT="csv",
    )
    if not path.exists():
        for attempt in range(3):
            try:
                r = requests.get(url, params=query, timeout=90)
                r.raise_for_status()
                payload = r.content
                if not payload.startswith(b"solution_id,"):
                    raise ValueError(f"Unexpected ESA response for {source}: {payload[:75]!r}")
                break
            except (requests.RequestException, ValueError):
                if attempt == 2:
                    raise
        path.write_bytes(payload)
    payload = path.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    print(
        source,
        digest,
        (
            "original byte hash"
            if digest == EXPECTED[source]
            else "changed bytes; verify release, schema and rows"
        ),
    )
    table = pd.read_csv(io.BytesIO(payload))
    if not ((table.source_id == source).all() and table.transit_id.is_unique):
        raise ValueError("Invalid source or duplicate transit")
    return table


def read(sid, stage="discover"):
    d = archive[sid]
    if stage == "discover":
        d = d[d.obs_time_rv < 3000.0]
    elif stage == "confirm":
        d = d[d.obs_time_rv >= 3000.0]
    elif stage == "standard" and sid == standard:
        pass
    else:
        raise ValueError(stage)

    d = d.sort_values("obs_time_rv")

    def ary(x):
        return np.array([np.fromstring(z[1:-1].replace("null", "nan"), sep=",") for z in x])

    f = ary(d.flux)
    e = ary(d.flux_error)
    assert f.shape == e.shape and f.shape[1] == 961
    ok = np.isfinite(f) & np.isfinite(e) & (e > 0)
    good = (
        (ok.sum(axis=1) > 780)
        & (~d.is_contaminated.values.astype(bool))
        & (d.deblended_ccds.values == 0)
    )
    return d[good].drop(columns=["flux", "flux_error"]).reset_index(drop=True), f[good], e[good]


# Empirical 18 Sco reference. Set its velocity from the three calcium cores.
# Each profile is continuum-subtracted by the same high-pass filter.


def template():
    d, f, e = read(4345775217221821312, "standard")
    y = 1 - np.nanmedian(f, axis=0)
    pars = []
    for l in lam:
        v = C * np.log(w / l)
        k = abs(v - 12.0) < 110.0
        x = v[k]

        def obj(p):
            return (
                p[0]
                + p[1] * x
                + p[2] * np.exp(-0.5 * ((x - p[3]) / p[4]) ** 2)
                + p[5] * np.exp(-0.5 * ((x - p[3]) / p[6]) ** 2)
            ) - y[k]

        z = least_squares(obj, [0.03, 0.0, 0.45, 12.0, 15.0, 0.2, 55.0])
        pars.append(z.x)
    return y, np.mean([p[3] for p in pars])


def filt(y):
    return y - gaussian_filter1d(y, 7.0, axis=-1)


def mask(reg):
    if reg == "all":
        return (w > 846.6) & (w < 869.4)
    d = abs(C * np.log(w[None, :] / lam[:, None]))
    if reg == "metal":
        return mask("all") & (d.min(0) > 285.0)
    if reg == "ca":
        return mask("all") & (d.min(0) < 245.0)
    return d[int(reg)] < 245.0


def lib(reg, sd=[0.0, 10.0, 20.0, 32.0], v=np.arange(-210.0, 211.0, 3.0)):
    y, v0 = template()
    L = []
    ids = []
    for s in sd:
        z = gaussian_filter1d(y, s / 8.75) if s else y
        a = np.interp(w[None, :] * np.exp((v0 - v[:, None]) / C), w, z)
        L.append(filt(a)[:, mask(reg)])
        ids += [(k, s) for k in v]
    return np.stack(L).reshape(-1, L[0].shape[-1]), np.array(ids)


def pursuit(f, e, L, ids, reg="all", power=4):
    s = np.nanmedian(e)
    q = np.isfinite(f) & np.isfinite(e) & (e > 0) & (e < 3 * s) & (abs(f - 1.0) < max(1.0, s * 6))
    z = np.interp(w, w[q], 1 - f[q])
    y = filt(z)[mask(reg)] * q[mask(reg)]
    k = L * q[mask(reg)]
    wgt = np.maximum(np.linalg.norm(k, axis=1), 1.0e-6)
    sel = []
    res = y
    for i in range(power):
        corr = (k @ res) / wgt
        if sel:
            corr[(abs(ids[:, 0, None] - ids[None, sel, 0]) < 34).any(1)] = 0
        j = np.argmax(corr)
        if corr[j] < max(0.025, s * 2.0):
            break
        sel.append(j)
        for it in range(3):
            for t, j in enumerate(sel):
                others = [si for si in sel if si != j]
                kr = k[others] if others else None
                if not others:
                    res = y
                    wn = wgt
                else:
                    Q = np.linalg.qr(kr.T, mode="reduced")[0]
                    res = y - Q @ (Q.T @ y)
                    wn = np.sqrt(np.clip(wgt**2 - ((k @ Q) ** 2).sum(axis=1), 1.0e-10, None))
                score = (k @ res) / wn
                score[abs(ids[:, 0] - ids[j, 0]) > 24] = 0
                if others:
                    score[(abs(ids[:, 0, None] - ids[None, others, 0]) < 34).any(1)] = 0
                sel[t] = np.argmax(score)
        co = np.linalg.lstsq(k[sel].T, y, rcond=None)[0]
        res = y - co @ k[sel]
    if len(sel) == 0:
        return []
    se = np.sqrt(np.diag(np.linalg.pinv(k[sel] @ k[sel].T))) * s
    return [
        (int(ids[j, 0]), int(ids[j, 1]), round(float(a), 3), round(float(a / u), 1))
        for j, a, u in zip(sel, co, se)
    ]


# Exploration. Greedy matching pursuit uses no orbital velocities.
# The Gaia astrometric phase curve gives an initial common drift correction only.
# Refine the 25 strongest trial frequencies with robust sinusoidal fits.


def afunc(t, p):
    M = 2 * np.pi * (t - (2457936.875 - 2455197.5 + p.t_periastron)) / p.period
    E = M.copy()
    e = p.eccentricity
    for j in range(10):
        E -= (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
    nu = np.arctan2(np.sqrt(1.0 - e**2) * np.sin(E), np.cos(E) - e)
    omega = np.deg2rad(p.arg_periastron)
    return np.cos(nu + omega) + e * np.cos(omega)


def initial(reg="all"):
    d, f, e = read(sid)
    L, ids = lib(reg)
    ps = [pursuit(a, b, L, ids, reg) for a, b in zip(f, e)]
    rows = []
    for t, tid, u in zip(d.obs_time_rv, d.transit_id, ps):
        v, a = u[0][0], u[0][2]
        other = sorted(
            [k for k in u[1:] if abs(k[0] + 17.0) < 100.0 and k[2] > 0.115], key=lambda k: -k[2]
        )
        x, b, y, c = np.nan, np.nan, np.nan, np.nan
        if len(other) == 2:
            x, b = other[0][0], other[0][2]
            y, c = other[1][0], other[1][2]
        elif len(other) == 1:
            if other[0][2] > 0.27:
                x, b = other[0][0], other[0][2]
            else:
                y, c = other[0][0], other[0][2]
        rows.append(dict(t=t, tid=tid, A=v, B=x, C=y, a=a, b=b, c=c))
    z = pd.DataFrame(rows)
    z.to_csv("initial_" + reg + ".csv", index=False)
    return z


def trial(z):
    t = z.t.to_numpy()
    h = afunc(t, p)
    m = z.a.to_numpy() < 0.70
    A = np.stack([np.ones(len(t)), h], axis=1)
    b = np.linalg.lstsq(A[m], z.A.to_numpy()[m], rcond=None)[0]

    print("primary", b, "std", np.std(z.A.to_numpy()[m] - A[m] @ b))
    bt = z.B.to_numpy()
    ct = z.C.to_numpy()
    k = np.isfinite(bt) & np.isfinite(ct)
    fit = least_squares(
        lambda r: r[0] * h[k] + (bt[k] + r[1] * ct[k]) / (1 + r[1]) - b[0],
        [b[1] * 0.55, 0.9],
        loss="soft_l1",
    )
    print("q", fit.x, "std", fit.fun.std())
    y = np.where(np.isfinite(bt), bt - b[0] + fit.x[0] * h, -fit.x[1] * (ct - b[0] + fit.x[0] * h))
    z["u"] = h
    z["Bcorr"] = y
    z["G"] = b[0] - h * fit.x[0]
    z["Afit"] = A @ b
    z.to_csv("initial_v.csv", index=False)

    mask = np.isfinite(y)
    ls = LombScargle(t[mask], y[mask])
    freqs = np.arange(1 / 40, 2.5, 1 / 32000)
    power = ls.power(freqs)
    peaks = find_peaks(power, distance=14)[0]
    best = peaks[np.argsort(power[peaks])[::-1][:25]]
    rows = []
    for j in best:
        fq = freqs[j]
        P = 1.0 / fq
        co = np.linalg.lstsq(
            np.stack(
                [
                    np.cos(2 * np.pi * fq * (t[mask] - 2300)),
                    np.sin(2 * np.pi * fq * (t[mask] - 2300)),
                ],
                axis=1,
            ),
            y[mask],
            rcond=None,
        )[0]
        u = np.array([fq, *co])

        def evalp(z):
            ph = 2 * np.pi * z[0] * (t[mask] - 2300)
            return z[1] * np.cos(ph) + z[2] * np.sin(ph)

        m = least_squares(
            lambda z: evalp(z) - y[mask], u, x_scale="jac", loss="soft_l1", f_scale=3.0
        )
        amp = np.hypot(*m.x[1:])
        rms = np.std(m.fun)
        g0 = np.median(abs(m.fun))
        rows.append(
            dict(
                f0=fq,
                power=power[j],
                P=1 / m.x[0],
                amp=amp,
                phase=np.arctan2(m.x[2], m.x[1]),
                rms=rms,
                mad=g0,
                cost=m.cost,
            )
        )
    out = pd.DataFrame(rows).sort_values("cost")
    print(out.head(3).to_string(index=False))
    out.to_csv("periods.csv", index=False)
    return out


# Joint discovery fit to all usable pixels. z0 contains rounded exploratory
# guesses only. Final parameters all refit from discovery flux. B2 terms
# interpolate between unsmoothed and 10 km/s additional Gaussian smoothing.
# Differential amplitudes a,b,c multiply a stellar line template. They do
# not measure photometric light ratios. Second harmonics approximate modest
# eccentricity, with additional first-order outer light-travel correction.

a0 = np.array([p.period, p.t_periastron, p.eccentricity, p.arg_periastron])
names = (
    "gamma KA KBC P_in angle KB KC h2 c2 P_out Tperi eccentricity omega a b c B2A B2B B2C".split()
)
z0 = np.array(
    [
        -17.48,
        23.5893,
        11.8113,
        9.857438,
        2.525786,
        62.94,
        65.69,
        0.0,
        0.0,
        *a0,
        0.53,
        0.34,
        0.2,
        0.1,
        0.1,
        0.1,
    ]
)


# h2 and c2 = second harmonic cosine/sine amplitudes in units of inner K.
def velocities(t, z, rotate=0.0, aux=False):
    g, ka, kbc, pin, ph, kb, kc, h2, c2, P, tp, ec, omega = z[:13]
    M = 2 * np.pi * (t - (2457936.875 - 2455197.5 + tp)) / P
    E = M.copy()
    for j in range(8):
        E -= (E - ec * np.sin(E) - M) / (1.0 - ec * np.cos(E))
    q = np.sqrt(1.0 - ec**2)
    nu = np.arctan2(q * np.sin(E), np.cos(E) - ec)
    omega = np.deg2rad(omega)
    h = np.cos(nu + omega) + ec * np.cos(omega)
    # z_BC positive away from observer, delay is in days. First order in v/c.
    delay = (
        -kbc
        * P
        * q
        / (2 * np.pi * C)
        * ((np.cos(E) - ec) * np.sin(omega) + q * np.sin(E) * np.cos(omega))
    )
    theta = 2 * np.pi * ((t - delay - 2300.0) / pin + rotate) + ph
    s = np.cos(theta) + h2 * np.cos(2.0 * theta) + c2 * np.sin(2.0 * theta)
    if aux:
        return (theta / (2 * np.pi)) % 1.0, g - kbc * h, h
    return np.column_stack([g + ka * h, g - kbc * h + kb * s, g - kbc * h - kc * s])


X = C * np.log(w / w[0])


def profile(v, b2, reg="all"):
    x = X[mask(reg)][None, None, :] - v[:, :, None] + vs
    t = T(x)
    return t[..., 0] + t[..., 1] * b2[None, :, None]


def dataprep(f, e, reg="all"):
    s = np.nanmedian(e, axis=1)
    q = (
        np.isfinite(f)
        & np.isfinite(e)
        & (e > 0)
        & (e < 3 * s[:, None])
        & (abs(f - 1.0) < np.maximum(1.0, s[:, None] * 6.0))
    )
    y = filt(np.stack([np.interp(w, w[b], 1 - a[b]) for a, b in zip(f, q)]))
    return y[:, mask(reg)], q[:, mask(reg)] / s[:, None]


def fitmodel(reg="all", mode="free", start=z0):
    d, f, e = read(sid)
    t = d.obs_time_rv.to_numpy()
    y, W = dataprep(f, e, reg)
    it = np.arange(len(start))
    if mode == "fixed":
        it = np.setdiff1d(it, [9, 10, 11, 12])
    if mode == "circle":
        it = np.setdiff1d(it, [7, 8])

    def extend(x):
        z = start.copy()
        z[it] = x
        return z

    def err(z):
        v = velocities(t, z)
        yhat = np.einsum("ijk,j->ik", profile(v, z[16:19], reg), z[13:16])
        return (yhat - y) * W

    def fun(x):
        return err(extend(x)).ravel()

    def jac(x):
        z = extend(x)
        vv = velocities(t, z)
        delta = 1.0e-7 * np.maximum(1.0, abs(z))
        dvdz = np.stack(
            [(velocities(t, z + dz) - vv) / delta[j] for j, dz in enumerate(np.diag(delta)[:13])],
            axis=-1,
        )
        coord = X[mask(reg)][None, None, :] - vv[:, :, None] + vs
        u = T(coord)
        D = T(coord, 1)
        Jv = -(D[..., 0] + D[..., 1] * z[None, 16:19, None]) * z[None, 13:16, None]
        colV = np.einsum("ijk,ijl->ikl", Jv, dvdz)
        colA = (u[..., 0] + u[..., 1] * z[None, 16:19, None]).transpose((0, 2, 1))
        colB = (u[..., 1] * z[None, 13:16, None]).transpose((0, 2, 1))
        return (np.concatenate([colV, colA, colB], axis=2)[:, :, it] * W[:, :, None]).reshape(
            -1, len(it)
        )

    bounds = np.tile(np.array([[-np.inf, np.inf]]), (len(start), 1))
    bounds[16:] = [0.0, 1.4]
    mat = least_squares(fun, start[it], jac=jac, bounds=bounds[it].T, x_scale="jac", max_nfev=35)
    z = extend(mat.x)
    blocks = np.cumsum(np.r_[0, np.diff(t) > 2.0])
    J = mat.jac
    B = np.linalg.pinv(J, rcond=1e-10)
    U = np.stack(
        [
            ((B * mat.fun[None, :]).reshape(len(it), len(t), -1)[:, blocks == j, :]).sum(
                axis=(1, 2)
            )
            for j in np.unique(blocks)
        ]
    )
    V = U.T @ U * len(U) / (len(U) - 1)
    cov = np.zeros((len(z), len(z)))
    cov[np.ix_(it, it)] = V
    print(
        reg,
        mode,
        "fit",
        mat.success,
        "n",
        len(t),
        "blocks",
        len(U),
        "rms",
        np.sqrt(np.mean(mat.fun**2)),
    )
    print(pd.DataFrame(dict(val=z, cluster_SE=np.sqrt(np.diag(cov))), index=names).to_string())
    return z, cov


def forecast(t, z, cov):
    v = velocities(t, z)
    delta = 1.0e-7 * np.maximum(1.0, abs(z))
    jac = np.stack(
        [(velocities(t, z + dz) - v) / delta[j] for j, dz in enumerate(np.diag(delta))], axis=-1
    )
    se = np.sqrt(np.einsum("ijk,kl,ijl->ij", jac, cov, jac))
    return pd.DataFrame(
        dict(
            t=t,
            A=v[:, 0],
            B=v[:, 1],
            C=v[:, 2],
            sA=se[:, 0],
            sB=se[:, 1],
            sC=se[:, 2],
            sep=np.diff(np.sort(v, axis=1), axis=1).min(1),
        )
    )


# Later predictions use timestamps and quality metadata only. The confirmation
# arrays are decoded later by validate("confirm").


def predict(z, cov):
    # metadata only for future visits
    d = archive[sid][["obs_time_rv", "transit_id", "is_contaminated", "deblended_ccds"]]
    d = d[d.obs_time_rv >= 3000.0].sort_values("obs_time_rv").reset_index(drop=True)
    r = forecast(d.obs_time_rv.to_numpy(), z, cov)
    r["tid"] = d.transit_id
    r["clean_hint"] = (d.is_contaminated == False) & (d.deblended_ccds == 0)
    r["block"] = np.cumsum(np.r_[0, np.diff(r.t) > 2.0])
    r.to_csv("forecast_rvs.csv", index=False)
    print("Predictions recorded for", len(r), "later transits.")


# Fixed checks. First recover velocity peaks blind, then match the centroids
# to A,B,C. Separately project an absorption template for C off nuisance
# A and B depths, centroids, widths and constant in each visit.
# The scores below are descriptive, not calibrated Gaussian significances.

regs = ["all", "metal", "ca", "0", "1", "2"]


def data(stage):
    d, f, e = read(sid, stage)
    t = d.obs_time_rv.to_numpy()
    v = velocities(t, z)
    a = pd.DataFrame(
        dict(
            t=t,
            tid=d.transit_id,
            A=v[:, 0],
            B=v[:, 1],
            C=v[:, 2],
            sep=np.diff(np.sort(v, axis=1), axis=1).min(1),
            block=np.cumsum(np.r_[0, np.diff(t) > 2.0]),
        )
    )
    if stage == "confirm":
        u = pd.read_csv("forecast_rvs.csv").set_index("tid").loc[a.tid]
        assert np.max(abs(a[["A", "B", "C"]].to_numpy() - u[["A", "B", "C"]].to_numpy())) < 1e-5
        a["block"] = u.block.to_numpy()
    return a, f, e


def automatic(a, f, e):
    L, ids = lib("all")
    d = []
    for star, g, h in zip(a.itertuples(), f, e):
        ps = pursuit(g, h, L, ids, "all")
        ps = np.asarray([u for u in ps if u[2] > 0.085 and u[3] > 4.0]).reshape(-1, 4)
        t = np.array([star.A, star.B, star.C])
        measurements = np.full((3, 4), np.nan)
        ii, jj = linear_sum_assignment(abs(t[:, None] - ps[None, :, 0]))
        measurements[ii] = ps[jj]
        err = measurements[:, 0] - t
        ok = (abs(err) <= 8.0).all()
        d.append(
            dict(
                vA=measurements[0, 0],
                vB=measurements[1, 0],
                vC=measurements[2, 0],
                dA=err[0],
                dB=err[1],
                dC=err[2],
                ampC=measurements[2, 2],
                zC=measurements[2, 3],
                ok=ok,
            )
        )
    b = pd.concat([a, pd.DataFrame(d)], axis=1)
    s = b[b.sep >= 40.0]
    print("automatic sep>=40", len(s), "visits", s.block.nunique(), "blocks")
    print(s.drop(columns=["tid"]).round(2).to_string(index=False))
    print(
        "passing visits",
        s.ok.sum(),
        "blocks",
        s[s.ok].block.nunique(),
        "C signs",
        np.unique(np.sign(s[s.ok].C)),
    )
    return b


def basis(v, reg):
    # flexible A and B depths, broadening templates and small velocity errors.
    u = X[mask(reg)][None, None, :] - v[:, :, None] + vs
    p = T(u)
    d = T(u, 1)
    B = z[None, 16:19, None]
    L = p[..., 0] + B * p[..., 1]
    D = d[..., 0] + B * d[..., 1]
    J = np.concatenate(
        [L[:, :2, :], D[:, :2, :], p[:, :2, :, 1], np.ones_like(L[:, :1, :])], axis=1
    )
    return J, L[:, 2, :]


def project(y, W, J, cc):
    ww = W[:, None, :]
    Q = np.linalg.qr((J * ww).transpose(0, 2, 1), mode="reduced")[0]
    k = cc * ww
    k -= np.einsum("ipj,irj->irp", Q, np.einsum("ipj,irp->irj", Q, k))
    return np.einsum("irp,ip->ir", k, y * W), np.sum(k * k, axis=2), k * ww


def testreg(a, f, e, reg):
    v = a[["A", "B", "C"]].to_numpy()
    t = a.t.to_numpy()
    y, W = dataprep(f, e, reg)
    J, L = basis(v, reg)
    offsets = np.arange(-65.0, 66.0)
    alt = v[:, 2:3] + offsets
    rot = np.arange(1, 100) / 100.0
    trial = np.column_stack([velocities(t, z, q)[:, 2] for q in rot])
    cc = profile(np.column_stack([alt, trial]), np.full(len(offsets) + len(rot), z[18]), reg)
    num, den, _ = project(y, W, J, cc)
    j = 65
    snr = num / np.sqrt(den)
    per = pd.DataFrame(
        dict(
            reg=reg,
            tid=a.tid,
            block=a.block,
            sep=a.sep,
            amp=num[:, j] / den[:, j],
            snr=snr[:, j],
            offset=offsets[np.argmax(snr[:, : len(offsets)], axis=1)],
            num=num[:, j],
            den=den[:, j],
        )
    )
    rows = []
    for group, keep in [("sep40", a.sep.to_numpy() >= 40.0), ("all", np.ones(len(t), bool))]:
        n = num[keep].sum(0)
        d = den[keep].sum(0)
        zc = n / np.sqrt(d)
        ip = np.argmax(zc[: len(offsets)])
        rotzc = zc[len(offsets) :]
        decoy = rotzc[(rot >= 0.1) & (rot <= 0.9)]
        groups = per[keep].groupby("block").sum(numeric_only=True)
        stats = groups.num / groups.den**0.5
        robust = groups.num / groups.den
        ss = robust.std() / np.sqrt(len(robust))
        rows.append(
            dict(
                reg=reg,
                group=group,
                n=keep.sum(),
                blocks=len(stats),
                amp=n[j] / d[j],
                snr=zc[j],
                ideal_se=1.0 / np.sqrt(d[j]),
                equal_block_amp=robust.mean(),
                block_se=ss,
                sign=(stats > 0).sum(),
                strong=(stats > 4.0).sum(),
                maxoffset=offsets[ip],
                snrpeak=zc[ip],
                bestdecoy=decoy.max(),
                diff=zc[j] - decoy.max(),
            )
        )
    return per, pd.DataFrame(rows)


def validate(stage):
    a, f, e = data(stage)
    auto = automatic(a, f, e)
    auto.to_csv("auto_" + stage + ".csv", index=False)
    rr = [testreg(a, f, e, reg) for reg in regs]
    df = pd.concat([r[0] for r in rr])
    rs = pd.concat([r[1] for r in rr])
    df.to_csv("proj_" + stage + ".csv", index=False)
    rs.to_csv("results_" + stage + ".csv", index=False)
    print(rs.round(4).to_string(index=False))
    return auto, rs


# Calibration injects A+B and A+B+C at the actual forecast times with
# empirical wavelength-correlated residuals drawn per block from earlier data.
# This measures a subset of the tests under a specified surrogate only.


def sims(n=10000):
    d, f, e = data("discover")
    q = pd.read_csv("forecast_rvs.csv")
    q = q[q.clean_hint & (q.sep >= 40.0)].reset_index(drop=True)
    v = q[["A", "B", "C"]].to_numpy()
    vd = d[["A", "B", "C"]].to_numpy()
    nblk = np.unique(q.block)
    b = np.searchsorted(nblk, q.block.to_numpy())
    # One residual per predicted independent block, repeated within block, preserves pixel covariance.
    # One Gaussian template miscentring at 3 km/s per component and block.
    rng = np.random.default_rng(31120042)
    ids = rng.integers(len(d), size=(n, len(nblk)))
    shifts = rng.normal(size=(n, len(nblk), 3)) * 3.0
    byreg = {}
    for reg in ["all", "metal", "ca"]:
        Y, W = dataprep(f, e, reg)
        residual = Y - np.einsum("ijk,j->ik", profile(vd, z[16:], reg), z[13:16])
        J, K = basis(v, reg)
        s = np.median(np.nanmedian(e, axis=1))
        wgt = np.ones((len(q), Y.shape[1])) / s
        _, den, F = project(K, wgt, J, K[:, None, :])
        den = den.sum()
        F = F[:, 0, :]
        rp = F @ residual.T
        rv = rp[np.arange(len(v))[None, :], ids[:, b]].sum(axis=1)
        grid = np.arange(-22.0, 22.01, 0.25)
        for j in [0, 1, 2]:
            gp = profile(v[:, j, None] + grid[None, :], np.full(len(grid), z[16 + j]), reg)
            pre = np.einsum("ivp,ip->iv", gp, F)
            a = np.sum([np.interp(shifts[:, b[i], j], grid, pre[i]) for i in range(len(v))], axis=0)
            if j < 2:
                rv += a * z[13 + j]
            else:
                byreg[reg] = (rv, a, den)
        print(
            reg,
            "n",
            n,
            "null fitted c",
            np.percentile(rv / den, [0.1, 50, 99, 99.9, 100]),
            "ideal SE",
            1 / np.sqrt(den),
            "scatter",
            rv.std() / den,
        )
    rows = []
    for depth in [0, 0.025, 0.05, 0.075, 0.10, 0.125, 0.15, z[15], 0.225]:
        passed = np.ones(n, dtype=bool)
        for reg in ["all", "metal", "ca"]:
            rv, a, den = byreg[reg]
            amp = (rv + a * depth) / den
            cut = 10 if reg == "all" else 6
            passed &= amp * np.sqrt(den) > cut
            if reg == "all":
                passed &= (amp > 0.10) & (amp < 0.30)
        rows.append(dict(depth=depth, n=n, passed=passed.sum(), rate=passed.mean()))
    u = pd.DataFrame(rows)
    print("Subset: all, metallic, and Ca nominal SNR and amplitude gates alone")
    print(u.to_string(index=False))
    u.to_csv("calibration.csv", index=False)


def verify(auto, summary):
    sel = auto[auto.sep >= 40.0]
    ok = sel[sel.ok]

    def result(reg, group="sep40"):
        return summary[(summary.reg == reg) & (summary.group == group)].iloc[0]

    full = result("all")
    whole = result("all", "all")
    checks = {
        "blind_three_peaks": len(ok) >= 6
        and ok.block.nunique() >= 4
        and ok.C.min() < 0 < ok.C.max(),
        "separated_profile": 0.10 < full.amp < 0.30
        and full.snr > 10
        and abs(full.maxoffset) <= 6
        and full.strong >= 4,
        "independent_windows": result("metal").snr > 6
        and result("ca").snr > 6
        and sum(result(str(i)).snr > 4 for i in range(3)) >= 2,
        "all_visits": whole.snr > 10 and abs(whole.maxoffset) <= 6 and whole.snr > whole.bestdecoy,
    }
    checks = {key: bool(val) for key, val in checks.items()}
    print("Held-out criteria", checks)
    Path("checks.json").write_text(json.dumps(checks, indent=2))
    return all(checks.values())


def plotdata(train, test):
    # Include each independently resolved visit even if the velocities fail
    # the match threshold. Do not assign arbitrary velocities to blended visits.
    out = pd.concat(
        [train.assign(split="discovery"), test.assign(split="holdout")], ignore_index=True
    )
    phase, center, h = velocities(out.t.to_numpy(), z, aux=True)
    out["JD_TCB"] = out.t + 2455197.5
    out["inner_phase"] = phase
    out["BC_center_kms"] = center
    out["outer_h"] = h
    out["B_minus_center_kms"] = out.vB - center
    out["C_minus_center_kms"] = out.vC - center
    out["B_curve_kms"] = out.B - center
    out["C_curve_kms"] = out.C - center
    out["resolved_selection"] = out.sep >= 40.0
    cols = [
        "tid",
        "split",
        "JD_TCB",
        "inner_phase",
        "BC_center_kms",
        "B_minus_center_kms",
        "C_minus_center_kms",
        "B_curve_kms",
        "C_curve_kms",
        "vA",
        "vB",
        "vC",
        "A",
        "B",
        "C",
        "outer_h",
        "sep",
        "block",
        "ampC",
        "zC",
        "ok",
    ]
    out[out.resolved_selection][cols].to_csv("velocities.csv", index=False, float_format="%.9f")
    # Model curves are predictions, never measurements.
    u = np.linspace(0.0, 1.0, 501)
    q = 2 * np.pi * u
    s = np.cos(q) + z[7] * np.cos(2 * q) + z[8] * np.sin(2 * q)
    pd.DataFrame(dict(inner_phase=u, B_curve_kms=z[5] * s, C_curve_kms=-z[6] * s)).to_csv(
        "inner_curve.csv", index=False, float_format="%.9f"
    )
    ref = velocities(out.t.to_numpy(), z)
    pd.DataFrame(
        dict(
            tid=out.tid,
            split=out.split,
            JD_TCB=out.JD_TCB,
            inner_phase=phase,
            A_kms=ref[:, 0],
            B_kms=ref[:, 1],
            C_kms=ref[:, 2],
            BC_center_kms=center,
            resolved_selection=out.resolved_selection,
        )
    ).to_csv("predictions.csv", index=False, float_format="%.9f")


def main():
    global archive, T0, vs, T, z
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results"))
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    print("Output directory", args.out.resolve())
    os.chdir(args.out)
    archive = {key: acquire(key) for key in [sid, standard]}
    T0, vs = template()
    T = CubicSpline(
        X,
        np.stack([filt(T0), filt(gaussian_filter1d(T0, 10.0 / 8.75)) - filt(T0)], axis=1),
        extrapolate=False,
    )
    print("18 Sco template velocity", vs)
    trial(initial())
    z, cov = fitmodel()
    Path("fit.json").write_text(
        json.dumps(dict(names=names, z=z.tolist(), cov=cov.tolist(), sid=sid, vs=vs), indent=2)
    )
    predict(z, cov)
    train, _ = validate("discover")
    sims()
    test, summary = validate("confirm")
    passed = verify(test, summary)
    plotdata(train, test)
    if not passed:
        raise SystemExit("One or more held-out criteria failed")


if __name__ == "__main__":
    main()
