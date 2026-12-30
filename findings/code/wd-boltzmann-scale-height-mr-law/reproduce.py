#!/usr/bin/env python3
"""Pure-stdlib offline verification script for the One-Constant Exact-Limit
Boltzmann Scale-Height White-Dwarf Mass-Radius-Temperature-Composition Law.

Runs cleanly under `python3 -I reproduce.py` with zero third-party packages
and zero network calls. Verifies SHA-256 digests of all nine frozen CSV tables
and recomputes every metric, parameter uncertainty, baseline (including exact
closed-form PL3 and Poly6), visual-benchmark residual, Hot-vs-Cool drift,
reverse transfer, full Bedard+20 thick/thin grid check, and all three
adversarial mock controls directly from the frozen data tables.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib
import random
import statistics

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"

# Fundamental physical constants (CODATA / IAU 2015)
K_B = 1.380649e-23
M_P = 1.67262192369e-27
C_LIGHT = 2.99792458e8
G_MSUN_C_RSUN_KMS = 0.636500
M_CH = 1.454
R_STAR = 0.01122


def nauenberg_R(m: float) -> float:
    x = max(1e-6, min(0.999999, m / M_CH))
    return R_STAR * math.sqrt(1.0 - x ** (4.0 / 3.0)) / (x ** (1.0 / 3.0))


def nauenberg_M_of_R(r: float) -> float:
    y = (r / R_STAR) ** 2
    x = 2.0 / (y + math.sqrt(y * y + 4.0))
    return M_CH * (x ** 1.5)


def nauenberg_vg_of_R(r: float) -> float:
    return G_MSUN_C_RSUN_KMS * nauenberg_M_of_R(r) / r


def xi_of_MT(m: float, teff: float, mu_atm: float = 1.0) -> float:
    r0 = nauenberg_R(m)
    vg0 = G_MSUN_C_RSUN_KMS * m / r0
    return (K_B * teff) / (mu_atm * M_P * C_LIGHT * (vg0 * 1000.0)) * 1e5


def R_boltzmann(m: float, teff: float, xi0: float, mu_atm: float = 1.0) -> float:
    xi = max(1e-9, xi_of_MT(m, teff, mu_atm=mu_atm))
    return nauenberg_R(m) * (1.0 + math.exp(-xi0 / xi))


def R_linear_xi(m: float, teff: float, a: float) -> float:
    return nauenberg_R(m) * (1.0 + a * xi_of_MT(m, teff))


def R_t_only(m: float, teff: float, a: float) -> float:
    return nauenberg_R(m) * (1.0 + a * (teff / 10000.0))


def R_pl3(m: float, teff: float, p: list[float]) -> float:
    lm = math.log10(max(0.05, min(1.44, m)))
    lt = math.log10(max(1000.0, min(200000.0, teff))) - 4.0
    return 10.0 ** (p[0] + p[1] * lm + p[2] * lt)


def R_poly6(m: float, teff: float, p: list[float]) -> float:
    lm = math.log10(max(0.05, min(1.44, m)))
    lt = math.log10(max(1000.0, min(200000.0, teff))) - 4.0
    return 10.0 ** (p[0] + p[1] * lm + p[2] * lt + p[3] * lm * lm + p[4] * lm * lt + p[5] * lt * lt)


def invert_pl3_vg(p: list[float], r_obs: float, teff: float) -> float:
    """Exact closed-form monotone inversion of PL3: log10 R = p0 + p1*log10 M + p2*(log10 T - 4)."""
    lr = math.log10(r_obs)
    lt = math.log10(max(1000.0, min(200000.0, teff))) - 4.0
    lm = (lr - p[0] - p[2] * lt) / p[1]
    m_sol = max(0.08, min(M_CH - 1e-4, 10.0 ** lm))
    return G_MSUN_C_RSUN_KMS * m_sol / r_obs


def invert_poly6_vg(p: list[float], r_obs: float, teff: float) -> float:
    """Exact quadratic-formula inversion of Poly6 in log10 M, selecting the physical WD branch."""
    lr = math.log10(r_obs)
    lt = math.log10(max(1000.0, min(200000.0, teff))) - 4.0
    a = p[3]
    b = p[1] + p[4] * lt
    c = p[0] + p[2] * lt + p[5] * lt * lt - lr
    m_lo, m_hi = 0.08, M_CH - 1e-4
    lm_lo, lm_hi = math.log10(m_lo), math.log10(m_hi)
    candidates = [lm_lo, lm_hi]
    if abs(a) < 1e-12:
        if abs(b) > 1e-12:
            candidates.append(-c / b)
    else:
        disc = b * b - 4.0 * a * c
        if disc >= 0.0:
            sd = math.sqrt(disc)
            candidates.append((-b - sd) / (2.0 * a))
            candidates.append((-b + sd) / (2.0 * a))
        else:
            candidates.append(-b / (2.0 * a))
    # Pick candidate inside [lm_lo, lm_hi] minimizing |log10 R_pred - lr| (preferring decreasing branch dR/dM < 0)
    best_m = m_lo
    best_err = 1e99
    for lm in candidates:
        lm_c = max(lm_lo, min(lm_hi, lm))
        mv = 10.0 ** lm_c
        err = abs(math.log10(R_poly6(mv, teff, p)) - lr)
        # Mild tie-break toward negative-slope physical WD branch (2*a*lm + b < 0)
        slope = 2.0 * a * lm_c + b
        pen = 0.0 if slope < 0 else 1e-4
        if err + pen < best_err:
            best_err = err + pen
            best_m = mv
    return G_MSUN_C_RSUN_KMS * best_m / r_obs


def bisect_root(fn, lo: float = 0.08, hi: float = M_CH - 1e-4, tol: float = 1e-8) -> float:
    flo, fhi = fn(lo), fn(hi)
    if flo * fhi > 0:
        return lo if abs(flo) < abs(fhi) else hi
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        fmid = fn(mid)
        if abs(hi - lo) < tol or fmid == 0.0:
            return mid
        if flo * fmid <= 0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return 0.5 * (lo + hi)


def invert_vg(r_fn, r_obs: float, teff: float) -> float:
    m_sol = bisect_root(lambda m: r_fn(m, teff) - r_obs)
    return G_MSUN_C_RSUN_KMS * m_sol / r_obs


def golden_min(fn, a: float, b: float, tol: float = 1e-6) -> float:
    gr = (math.sqrt(5.0) - 1.0) / 2.0
    c = b - gr * (b - a)
    d = a + gr * (b - a)
    fc, fd = fn(c), fn(d)
    for _ in range(80):
        if abs(b - a) < tol:
            break
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a)
            fc = fn(c)
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a)
            fd = fn(d)
    return 0.5 * (a + b)


def solve_weighted_ols(X: list[list[float]], y: list[float], w: list[float]) -> list[float]:
    """Exact pure-stdlib weighted linear least squares via Gauss-Jordan with partial pivoting."""
    p = len(X[0])
    A = [[0.0] * (p + 1) for _ in range(p)]
    for row, yv, wv in zip(X, y, w):
        for i in range(p):
            wi = wv * row[i]
            A[i][p] += wi * yv
            for j in range(p):
                A[i][j] += wi * row[j]
    for col in range(p):
        piv = max(range(col, p), key=lambda r: abs(A[r][col]))
        A[col], A[piv] = A[piv], A[col]
        div = A[col][col]
        for j in range(col, p + 1):
            A[col][j] /= div
        for r in range(p):
            if r != col:
                fac = A[r][col]
                for j in range(col, p + 1):
                    A[r][j] -= fac * A[col][j]
    return [A[i][p] for i in range(p)]


def fit_pl3_ols(M: list[float], T: list[float], R: list[float], w: list[float], idxs: list[int]) -> list[float]:
    X, y, ww = [], [], []
    for i in idxs:
        lm = math.log10(M[i])
        lt = math.log10(T[i]) - 4.0
        X.append([1.0, lm, lt])
        y.append(math.log10(R[i]))
        ww.append(w[i])
    return solve_weighted_ols(X, y, ww)


def fit_poly6_ols(M: list[float], T: list[float], R: list[float], w: list[float], idxs: list[int]) -> list[float]:
    X, y, ww = [], [], []
    for i in idxs:
        lm = math.log10(M[i])
        lt = math.log10(T[i]) - 4.0
        X.append([1.0, lm, lt, lm * lm, lm * lt, lt * lt])
        y.append(math.log10(R[i]))
        ww.append(w[i])
    return solve_weighted_ols(X, y, ww)


def load_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def metrics_arr(y_true: list[float], y_pred: list[float], relative_pct: bool = False) -> dict[str, float]:
    if relative_pct:
        res = [(yt - yp) / yt * 100.0 for yt, yp in zip(y_true, y_pred)]
    else:
        res = [yt - yp for yt, yp in zip(y_true, y_pred)]
    n = len(res)
    mean_r = sum(res) / n
    rmse = math.sqrt(sum(r * r for r in res) / n)
    crmse = math.sqrt(sum((r - mean_r) ** 2 for r in res) / n)
    med = statistics.median(res)
    smad = 1.4826 * statistics.median([abs(r - med) for r in res])
    return {"rmse": round(rmse, 4), "bias": round(mean_r, 4), "crmse": round(crmse, 4), "smad": round(smad, 4)}


def delta_bic(y_true: list[float], pa: list[float], ka: int, pb: list[float], kb: int, centered: bool = False) -> float:
    ra = [yt - yp for yt, yp in zip(y_true, pa)]
    rb = [yt - yp for yt, yp in zip(y_true, pb)]
    if centered:
        ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
        ra = [r - ma for r in ra]
        rb = [r - mb for r in rb]
    n = len(y_true)
    mse_a = sum(r * r for r in ra) / n
    mse_b = sum(r * r for r in rb) / n
    return round(n * math.log(mse_a) + ka * math.log(n) - (n * math.log(mse_b) + kb * math.log(n)), 2)


def hot_cool_drift(y_true: list[float], y_pred: list[float], teffs: list[float], t_lo: float, t_hi: float) -> dict[str, float]:
    hot = [yt - yp for yt, yp, tv in zip(y_true, y_pred, teffs) if tv >= t_hi]
    cool = [yt - yp for yt, yp, tv in zip(y_true, y_pred, teffs) if tv < t_lo]
    mh, mc = sum(hot) / len(hot), sum(cool) / len(cool)
    vh = sum((x - mh) ** 2 for x in hot) / (len(hot) - 1)
    vc = sum((x - mc) ** 2 for x in cool) / (len(cool) - 1)
    se = math.sqrt(vh / len(hot) + vc / len(cool))
    diff = mh - mc
    return {"diff_kms": round(diff, 3), "se_kms": round(se, 3), "sigma": round(diff / se, 2), "n_hot": len(hot), "n_cool": len(cool)}


def boot_win_rate_crmse(y_true: list[float], pa: list[float], pb: list[float], n_boot: int = 1000, seed: int = 42, rel: bool = False) -> float:
    rng = random.Random(seed)
    ra = [(yt - yp) / yt * 100.0 if rel else (yt - yp) for yt, yp in zip(y_true, pa)]
    rb = [(yt - yp) / yt * 100.0 if rel else (yt - yp) for yt, yp in zip(y_true, pb)]
    n = len(ra)
    wins = 0
    for _ in range(n_boot):
        sa = sb = sa2 = sb2 = 0.0
        for _ in range(n):
            idx = rng.randrange(n)
            a, b = ra[idx], rb[idx]
            sa += a; sa2 += a * a
            sb += b; sb2 += b * b
        va = sa2 / n - (sa / n) ** 2
        vb = sb2 / n - (sb / n) ** 2
        if va < vb:
            wins += 1
    return round(wins / n_boot * 100.0, 1)


def verify_sha256() -> dict[str, str]:
    manifest = json.loads((DATA / "frozen_manifest.json").read_text(encoding="utf-8"))
    expected = manifest["data_sha256"]
    verified = {}
    for fname, exp_hex in sorted(expected.items()):
        fp = DATA / fname
        if not fp.is_file():
            raise RuntimeError(f"Missing frozen data file: {fname}")
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != exp_hex:
            raise RuntimeError(f"SHA-256 mismatch for {fname}: got {got}, expected {exp_hex}")
        verified[fname] = got
    return verified


def main() -> int:
    verified_digests = verify_sha256()
    print(f"[PASS] Verified SHA-256 digests for {len(verified_digests)} frozen data tables.")

    # Load all frozen observational tables
    p17 = load_csv("parsons17_debs.csv")
    r25 = load_csv("raddi25_uves_wb.csv")
    p23 = load_csv("pasquini23_hyades_espresso.csv")
    vis = load_csv("visual_astrometric_benchmarks.csv")
    wb = load_csv("sdss_gaia_dr4_wb_clean.csv")
    sv = load_csv("sdssv_clean_da.csv")
    es = load_csv("esdss_disjoint_clean_da.csv")

    # Exact unique WD accounting across all channels
    r25_ids = {int(r["gaia_dr3_source_id"]) for r in r25}
    wb_ids = {int(r["wd_source_id"]) for r in wb}
    sv_ids = {int(r["gaia_dr3_source_id"]) for r in sv}
    es_ids = {int(r["gaia_dr3_source_id"]) for r in es}
    assert len(r25_ids) == len(r25), "Duplicate Gaia IDs in raddi25_uves_wb.csv!"
    assert len(wb_ids & r25_ids) == 0, "Overlap between WB_DR4 and Raddi+25!"
    assert len(sv_ids & es_ids) == 0, "Overlap between SDSS-V and eSDSS!"
    union_gaia_ids = r25_ids | wb_ids | sv_ids | es_ids
    n_channel_rows = len(p17) + len(r25) + len(p23) + len(vis) + len(wb) + len(sv) + len(es)
    n_unique_wds = len(union_gaia_ids) + len(p17) + len(p23) + len(vis)
    overlap_audit = {
        "total_channel_rows": n_channel_rows,
        "unique_wds_total": n_unique_wds,
        "unique_unseen_wds": n_unique_wds - len(p17),
        "wb_in_sdssv": len(wb_ids & sv_ids),
        "wb_in_esdss": len(wb_ids & es_ids),
        "raddi25_in_esdss": len(r25_ids & es_ids),
    }
    print(f"[SAMPLE AUDIT] {n_unique_wds:,} unique WDs ({n_unique_wds - len(p17):,} unseen + {len(p17)} DEB train; {n_channel_rows:,} channel evaluations; WB in SDSS-V/eSDSS = {overlap_audit['wb_in_sdssv']}/{overlap_audit['wb_in_esdss']}, Raddi25 in eSDSS = {overlap_audit['raddi25_in_esdss']}).")

    # 1. Fit all parametric models on Parsons+17 DEBs (N=26, 25 binary systems) + system-grouped 5-fold CV
    M_p = [float(r["M_dyn"]) for r in p17]
    eM_p = [float(r["e_M_dyn"]) for r in p17]
    T_p = [float(r["teff_K"]) for r in p17]
    R_p = [float(r["R_rsun"]) for r in p17]
    eR_p = [float(r["e_R_rsun"]) for r in p17]
    R_b20_p = [float(r["R_B20_thick"]) for r in p17]
    sys_p = [r["sys_id"] for r in p17]

    sig_p = [math.sqrt((er / r) ** 2 + (0.45 * em / m) ** 2 + 0.02 ** 2) for er, r, em, m in zip(eR_p, R_p, eM_p, M_p)]
    w_p = [1.0 / (s * s) for s in sig_p]
    w_mean = sum(w_p) / len(w_p)
    w_p = [w / w_mean for w in w_p]

    def fit_xi0_sub(idxs):
        return golden_min(lambda x0: sum(w_p[i] * ((R_p[i] - R_boltzmann(M_p[i], T_p[i], x0)) / R_p[i]) ** 2 for i in idxs), 0.5, 15.0)

    def fit_lin_sub(idxs):
        return golden_min(lambda a: sum(w_p[i] * ((R_p[i] - R_linear_xi(M_p[i], T_p[i], a)) / R_p[i]) ** 2 for i in idxs), 0.0, 0.5)

    def fit_t1_sub(idxs):
        return golden_min(lambda a: sum(w_p[i] * ((R_p[i] - R_t_only(M_p[i], T_p[i], a)) / R_p[i]) ** 2 for i in idxs), 0.0, 0.5)

    all_idx = list(range(len(p17)))
    xi0_full = fit_xi0_sub(all_idx)
    a_lin_full = fit_lin_sub(all_idx)
    a_t1_full = fit_t1_sub(all_idx)
    pl3_full = fit_pl3_ols(M_p, T_p, R_p, w_p, all_idx)
    poly6_full = fit_poly6_ols(M_p, T_p, R_p, w_p, all_idx)

    # System-grouped 1,000-resample bootstrap SE & 95% CI on xi_0
    rng_boot = random.Random(42)
    uniq_sys = sorted(set(sys_p))
    sys_groups = [[i for i, s in enumerate(sys_p) if s == us] for us in uniq_sys]
    boot_xi0 = []
    for _ in range(1000):
        idxs_b = []
        for _ in range(len(sys_groups)):
            idxs_b.extend(sys_groups[rng_boot.randrange(len(sys_groups))])
        boot_xi0.append(fit_xi0_sub(idxs_b))
    boot_xi0.sort()
    xi0_se = statistics.stdev(boot_xi0)
    xi0_ci95 = [boot_xi0[25], boot_xi0[974]]

    # System-grouped 5-fold CV on Parsons+17
    sys_fold = {s: i % 5 for i, s in enumerate(uniq_sys)}
    oof = {k: [0.0] * len(p17) for k in ("N72", "T1", "Xi1_lin", "PL3", "Poly6", "B20_thick", "Xi1_exp")}
    oof["N72"] = [nauenberg_R(m) for m in M_p]
    oof["B20_thick"] = R_b20_p
    for k in range(5):
        tr = [i for i in all_idx if sys_fold[sys_p[i]] != k]
        te = [i for i in all_idx if sys_fold[sys_p[i]] == k]
        xk = fit_xi0_sub(tr)
        lk = fit_lin_sub(tr)
        tk = fit_t1_sub(tr)
        plk = fit_pl3_ols(M_p, T_p, R_p, w_p, tr)
        p6k = fit_poly6_ols(M_p, T_p, R_p, w_p, tr)
        for i in te:
            oof["Xi1_exp"][i] = R_boltzmann(M_p[i], T_p[i], xk)
            oof["Xi1_lin"][i] = R_linear_xi(M_p[i], T_p[i], lk)
            oof["T1"][i] = R_t_only(M_p[i], T_p[i], tk)
            oof["PL3"][i] = R_pl3(M_p[i], T_p[i], plk)
            oof["Poly6"][i] = R_poly6(M_p[i], T_p[i], p6k)

    deb_cv = {m: metrics_arr(R_p, oof[m], relative_pct=True) for m in oof}
    print(f"[DEB CV, N=26] xi0={xi0_full:.4f}+/-{xi0_se:.4f} (95% CI [{xi0_ci95[0]:.4f}, {xi0_ci95[1]:.4f}]) x 10^-5")
    for m in ("N72", "T1", "Xi1_lin", "PL3", "Poly6", "B20_thick", "Xi1_exp"):
        d = deb_cv[m]
        print(f"  DEB CV {m:10s}: RMSE={d['rmse']:5.2f}%, cRMSE={d['crmse']:5.2f}%, sMAD={d['smad']:5.2f}%, bias={d['bias']:+5.2f}%")

    # 2. Evaluate Visual/Astrometric/Microlensing Dynamical Benchmarks (N=4: 2 DA + 2 He-atm)
    vis_out = []
    for row in vis:
        mv, tv, rv = float(row["M_dyn"]), float(row["teff_K"]), float(row["R_rsun"])
        mu = 1.0 if row["atm_type"] == "DA" else 2.0
        r_e_mu1 = R_boltzmann(mv, tv, xi0_full, mu_atm=1.0)
        r_e_mu = R_boltzmann(mv, tv, xi0_full, mu_atm=mu)
        r_n = nauenberg_R(mv)
        r_b = float(row["R_B20_matched"])
        rec = {
            "name": row["name"], "atm_type": row["atm_type"], "M_dyn": mv, "teff_K": tv, "R_obs": rv,
            "err_N72_pct": round((rv - r_n) / rv * 100.0, 2),
            "err_Xi1_exp_mu1_pct": round((rv - r_e_mu1) / rv * 100.0, 2),
            "err_Xi1_exp_matched_mu_pct": round((rv - r_e_mu) / rv * 100.0, 2),
            "err_B20_matched_pct": round((rv - r_b) / rv * 100.0, 2),
        }
        vis_out.append(rec)
    print("[VISUAL BENCHMARKS N=4]:", [(v["name"], v["atm_type"], f"Xi1={v['err_Xi1_exp_matched_mu_pct']:+.2f}%", f"B20={v['err_B20_matched_pct']:+.2f}%") for v in vis_out])

    # 3. Blind Zero-Shot External Transfers (ALL 7 models on ALL 5 gravitational-redshift channels!)
    channels = {}
    hot_cool_all = {}
    for ch_name, rows, rcol, tcol, ycol, hc_lo, hc_hi in [
        ("Raddi25_UVES_WB", r25, "R_rsun", "teff_K", "vg_kms", 15000.0, 15000.0),
        ("Pasquini23_Hyades_ESPRESSO", p23, "R_rsun", "teff_K", "vg_kms", None, None),
        ("SDSS_GaiaDR4_WB", wb, "radius_phot", "teff_phot", "vg_coadd", 14000.0, 14000.0),
        ("SDSSV_Clean_DA", sv, "radius_phot", "teff_phot", "rv_corv_asym_corr", 10000.0, 16000.0),
        ("eSDSS_Disjoint_DA", es, "radius_phot", "teff_phot", "rv_corv_asym_corr", 10000.0, 16000.0),
    ]:
        R_arr = [float(r[rcol]) for r in rows]
        T_arr = [float(r[tcol]) for r in rows]
        y_arr = [float(r[ycol]) for r in rows]
        preds = {
            "N72": [nauenberg_vg_of_R(rv) for rv in R_arr],
            "T1": [invert_vg(lambda m, t: R_t_only(m, t, a_t1_full), rv, tv) for rv, tv in zip(R_arr, T_arr)],
            "Xi1_lin": [invert_vg(lambda m, t: R_linear_xi(m, t, a_lin_full), rv, tv) for rv, tv in zip(R_arr, T_arr)],
            "PL3": [invert_pl3_vg(pl3_full, rv, tv) for rv, tv in zip(R_arr, T_arr)],
            "Poly6": [invert_poly6_vg(poly6_full, rv, tv) for rv, tv in zip(R_arr, T_arr)],
            "B20_thick": [float(r["vg_B20_thick"]) for r in rows],
            "Xi1_exp": [invert_vg(lambda m, t: R_boltzmann(m, t, xi0_full), rv, tv) for rv, tv in zip(R_arr, T_arr)],
        }
        res_ch = {"N": len(rows)}
        for m in preds:
            res_ch[m] = metrics_arr(y_arr, preds[m])
        res_ch["dBIC_raw_vs_N72"] = delta_bic(y_arr, preds["Xi1_exp"], 1, preds["N72"], 0, False)
        res_ch["dBIC_ctr_vs_N72"] = delta_bic(y_arr, preds["Xi1_exp"], 1, preds["N72"], 0, True)
        res_ch["dBIC_ctr_vs_T1"] = delta_bic(y_arr, preds["Xi1_exp"], 1, preds["T1"], 1, True)
        res_ch["dBIC_ctr_vs_Xi1_lin"] = delta_bic(y_arr, preds["Xi1_exp"], 1, preds["Xi1_lin"], 1, True)
        res_ch["dBIC_ctr_vs_PL3"] = delta_bic(y_arr, preds["Xi1_exp"], 1, preds["PL3"], 3, True)
        res_ch["dBIC_ctr_vs_Poly6"] = delta_bic(y_arr, preds["Xi1_exp"], 1, preds["Poly6"], 6, True)
        # Bootstrap cRMSE win rates vs each baseline
        res_ch["boot_crmse_win_pct"] = {
            b: boot_win_rate_crmse(y_arr, preds["Xi1_exp"], preds[b], n_boot=1000, seed=42)
            for b in ("N72", "T1", "Xi1_lin", "PL3", "Poly6", "B20_thick")
        }
        channels[ch_name] = res_ch
        if hc_lo is not None:
            hot_cool_all[ch_name] = {
                m: hot_cool_drift(y_arr, preds[m], T_arr, hc_lo, hc_hi)
                for m in ("N72", "Xi1_exp", "B20_thick")
            }
        print(
            f"[{ch_name:26s} N={len(rows):4d}] Xi1_exp: RMSE={res_ch['Xi1_exp']['rmse']:6.3f} cR={res_ch['Xi1_exp']['crmse']:6.3f} sM={res_ch['Xi1_exp']['smad']:6.3f}"
            f" | PL3 cR={res_ch['PL3']['crmse']:6.3f} | Poly6 cR={res_ch['Poly6']['crmse']:6.3f} | B20 cR={res_ch['B20_thick']['crmse']:6.3f} | N72 cR={res_ch['N72']['crmse']:6.3f}"
            f" | dBICc(N72/PL3/P6)={res_ch['dBIC_ctr_vs_N72']:+.1f}/{res_ch['dBIC_ctr_vs_PL3']:+.1f}/{res_ch['dBIC_ctr_vs_Poly6']:+.1f}"
        )

    # 4. Reverse transfer: fit xi_0 strictly on Raddi+25 (N=49 unique) + 200-resample bootstrap SE -> blind DEB prediction
    R_r25 = [float(r["R_rsun"]) for r in r25]
    T_r25 = [float(r["teff_K"]) for r in r25]
    vg_r25 = [float(r["vg_kms"]) for r in r25]
    w_r25 = [1.0 / (max(float(r["e_vg_kms"]), 1.5) ** 2) for r in r25]

    def fit_xi0_r25(idxs):
        return golden_min(lambda x0: sum(w_r25[i] * (vg_r25[i] - invert_vg(lambda m, t: R_boltzmann(m, t, x0), R_r25[i], T_r25[i])) ** 2 for i in idxs), 1.0, 12.0, tol=1e-4)

    xi0_rev = fit_xi0_r25(list(range(len(r25))))
    rng_rev = random.Random(137)
    boot_rev = [fit_xi0_r25([rng_rev.randrange(len(r25)) for _ in range(len(r25))]) for _ in range(200)]
    xi0_rev_se = statistics.stdev(boot_rev)
    m_deb_rev = metrics_arr(R_p, [R_boltzmann(m, t, xi0_rev) for m, t in zip(M_p, T_p)], relative_pct=True)
    # Also reverse-fit T1 and Xi1_lin on Raddi+25 (N=49) for full parity
    a_t1_rev = golden_min(lambda a: sum(w_r25[i] * (vg_r25[i] - invert_vg(lambda m, t: R_t_only(m, t, a), R_r25[i], T_r25[i])) ** 2 for i in range(len(r25))), 0.0, 0.3, tol=1e-4)
    a_lin_rev = golden_min(lambda a: sum(w_r25[i] * (vg_r25[i] - invert_vg(lambda m, t: R_linear_xi(m, t, a), R_r25[i], T_r25[i])) ** 2 for i in range(len(r25))), 0.0, 0.3, tol=1e-4)
    m_deb_rev_t1 = metrics_arr(R_p, [R_t_only(m, t, a_t1_rev) for m, t in zip(M_p, T_p)], relative_pct=True)
    m_deb_rev_lin = metrics_arr(R_p, [R_linear_xi(m, t, a_lin_rev) for m, t in zip(M_p, T_p)], relative_pct=True)
    diff_sig = (xi0_full - xi0_rev) / math.hypot(xi0_se, xi0_rev_se)
    print(f"[REVERSE Raddi25(49)->DEB] xi0_rev={xi0_rev:.4f}+/-{xi0_rev_se:.4f} ({diff_sig:+.2f}s) | Blind DEB RMSE={m_deb_rev['rmse']:.2f}% (sMAD={m_deb_rev['smad']:.2f}%, bias={m_deb_rev['bias']:+.2f}%) vs T1={m_deb_rev_t1['rmse']:.2f}% vs Xi1_lin={m_deb_rev_lin['rmse']:.2f}%")

    # 5. Post-hoc FULL Bedard+20 thick (N=3,136) & thin (N=3,260, zero-free-param mu=2) grid check
    bgrid = load_csv("bedard20_grid_eval.csv")
    tk_rows = [r for r in bgrid if r["envelope"] == "thick"]
    tn_rows = [r for r in bgrid if r["envelope"] == "thin"]
    m_grid_da = metrics_arr([float(r["R_rsun"]) for r in tk_rows], [R_boltzmann(float(r["mass"]), float(r["teff"]), xi0_full, mu_atm=1.0) for r in tk_rows], relative_pct=True)
    m_grid_db_mu2 = metrics_arr([float(r["R_rsun"]) for r in tn_rows], [R_boltzmann(float(r["mass"]), float(r["teff"]), xi0_full, mu_atm=2.0) for r in tn_rows], relative_pct=True)
    print(f"[BEDARD+20 FULL GRID] Thick DA (N={len(tk_rows)}): RMSE={m_grid_da['rmse']:.2f}% (bias={m_grid_da['bias']:+.2f}%) | Thin DB (N={len(tn_rows)}, mu=2): RMSE={m_grid_db_mu2['rmse']:.2f}% (bias={m_grid_db_mu2['bias']:+.2f}%)")

    # 6. Adversarial Null & Positive-Control Mocks (ALL recomputed in pure stdlib!)
    rng = random.Random(2026)
    # 6a. 200x shuffled-Teff null on Raddi+25 (N=49)
    real_r25_rmse = channels["Raddi25_UVES_WB"]["Xi1_exp"]["rmse"]
    shuf_rmses = []
    for _ in range(200):
        t_shuf = list(T_r25)
        rng.shuffle(t_shuf)
        preds_s = [invert_vg(lambda m, t: R_boltzmann(m, t, xi0_full), rv, tv) for rv, tv in zip(R_r25, t_shuf)]
        shuf_rmses.append(metrics_arr(vg_r25, preds_s)["rmse"])
    shuf_p = sum(1 for v in shuf_rmses if v <= real_r25_rmse) / len(shuf_rmses)
    shuf_mean = sum(shuf_rmses) / len(shuf_rmses)
    shuf_std = math.sqrt(sum((v - shuf_mean) ** 2 for v in shuf_rmses) / len(shuf_rmses))
    print(f"[SHUFFLED-Teff NULL 200x, N=49] real={real_r25_rmse:.3f} vs shuffled={shuf_mean:.3f}+/-{shuf_std:.3f} km/s (p={shuf_p:.4f})")

    # 6b. 100x zero-T Nauenberg truth + G<19.5 flux-cut selection mock
    mock_dcrmse = []
    for _ in range(100):
        r_obs_l, t_obs_l, vg_obs_l = [], [], []
        for _ in range(250):
            m_tr = max(0.30, min(1.35, rng.gauss(0.62, 0.16)))
            t_tr = math.exp(rng.uniform(math.log(6000.0), math.log(35000.0)))
            d_pc = rng.uniform(15.0, 220.0)
            r_tr = nauenberg_R(m_tr)
            g_mag = 15.0 - 2.5 * math.log10((r_tr / 0.013) ** 2 * (t_tr / 12000.0) ** 3.2 * (50.0 / d_pc) ** 2)
            if g_mag < 19.5 and d_pc < 200.0:
                r_obs_l.append(r_tr * (1.0 + rng.gauss(0.0, 0.02)))
                t_obs_l.append(t_tr * (1.0 + rng.gauss(0.0, 0.03)))
                vg_obs_l.append(G_MSUN_C_RSUN_KMS * m_tr / r_tr + rng.gauss(0.0, 2.5))
        c_n72 = metrics_arr(vg_obs_l, [nauenberg_vg_of_R(rv) for rv in r_obs_l])["crmse"]
        c_exp = metrics_arr(vg_obs_l, [invert_vg(lambda m, t: R_boltzmann(m, t, xi0_full), rv, tv) for rv, tv in zip(r_obs_l, t_obs_l)])["crmse"]
        mock_dcrmse.append(c_exp - c_n72)
    mock_mean = sum(mock_dcrmse) / len(mock_dcrmse)
    mock_std = math.sqrt(sum((v - mock_mean) ** 2 for v in mock_dcrmse) / len(mock_dcrmse))
    mock_fake_win = sum(1 for d in mock_dcrmse if d < 0) / len(mock_dcrmse)
    print(f"[ZERO-T FLUX-CUT MOCK 100x] d_cRMSE(Xi1_exp - N72) = {mock_mean:+.3f}+/-{mock_std:.3f} km/s (fake win rate = {mock_fake_win*100:.1f}%)")

    # 6c. 100x planted linear-T truth positive-control mock (pure stdlib CV)
    t1_wins_planted = 0
    for _ in range(100):
        r_obs_m = [R_t_only(m, t, 0.08) * (1.0 + rng.gauss(0.0, 0.03)) for m, t in zip(M_p, T_p)]
        oof_tm = [0.0] * len(p17)
        oof_xm = [0.0] * len(p17)
        for k in range(5):
            tr = [i for i in all_idx if sys_fold[sys_p[i]] != k]
            te = [i for i in all_idx if sys_fold[sys_p[i]] == k]
            at = golden_min(lambda a: sum(((r_obs_m[i] - R_t_only(M_p[i], T_p[i], a)) / r_obs_m[i]) ** 2 for i in tr), 0.0, 0.5, tol=1e-4)
            ax = golden_min(lambda x0: sum(((r_obs_m[i] - R_boltzmann(M_p[i], T_p[i], x0)) / r_obs_m[i]) ** 2 for i in tr), 0.5, 15.0, tol=1e-4)
            for i in te:
                oof_tm[i] = R_t_only(M_p[i], T_p[i], at)
                oof_xm[i] = R_boltzmann(M_p[i], T_p[i], ax)
        if metrics_arr(r_obs_m, oof_tm, True)["rmse"] < metrics_arr(r_obs_m, oof_xm, True)["rmse"]:
            t1_wins_planted += 1
    print(f"[PLANTED LINEAR-T MOCK 100x] T1 beats Xi1_exp in {t1_wins_planted}/100 trials (false-Xi1 rate = {100 - t1_wins_planted}%)")

    summary = {
        "flagship_law": "R(M, T_eff, mu_atm) = R_0(M) * [1 + exp(-xi_0 / xi)], xi = k_B T_eff R_0(M) / (mu_atm m_p G M)",
        "sample_accounting": overlap_audit,
        "fitted_params_parsons17": {
            "xi0_x1e5": round(xi0_full, 6),
            "xi0_se_x1e5": round(xi0_se, 6),
            "xi0_ci95_x1e5": [round(xi0_ci95[0], 6), round(xi0_ci95[1], 6)],
            "a_lin": round(a_lin_full, 6),
            "a_t1": round(a_t1_full, 6),
            "PL3_ols": [round(x, 6) for x in pl3_full],
            "Poly6_ols": [round(x, 6) for x in poly6_full],
        },
        "parsons17_deb_cv_N26": deb_cv,
        "visual_astrometric_benchmarks_N4": vis_out,
        "blind_external_transfers": channels,
        "hot_cool_drift": hot_cool_all,
        "reverse_raddi25_N49_to_deb": {
            "xi0_rev_x1e5": round(xi0_rev, 6),
            "xi0_rev_se_x1e5": round(xi0_rev_se, 6),
            "sigma_agreement_with_deb": round(diff_sig, 2),
            "Xi1_exp": m_deb_rev,
            "Xi1_lin": m_deb_rev_lin,
            "T1": m_deb_rev_t1,
        },
        "bedard20_full_grid_agreement": {
            "n_thick_DA": len(tk_rows), "thick_DA_mu1": m_grid_da,
            "n_thin_DB": len(tn_rows), "thin_DB_mu2_zero_extra_params": m_grid_db_mu2,
        },
        "null_and_selection_controls": {
            "shuffled_teff_raddi25_200x": {
                "real_rmse": real_r25_rmse,
                "shuf_mean": round(shuf_mean, 4),
                "shuf_std": round(shuf_std, 4),
                "p_value": round(shuf_p, 4),
                "samples": [round(v, 4) for v in shuf_rmses],
            },
            "zero_T_flux_cut_mock_100x": {
                "mean_dcrmse_kms": round(mock_mean, 4),
                "std_dcrmse_kms": round(mock_std, 4),
                "fake_win_rate": round(mock_fake_win, 4),
            },
            "planted_linear_T_mock_100x": {
                "T1_wins_of_100": t1_wins_planted,
                "false_Xi1_rate": round((100 - t1_wins_planted) / 100.0, 4),
            },
        },
        "verified_sha256": verified_digests,
    }
    (HERE / "summary_validation.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"[PASS] Wrote summary_validation.json ({n_unique_wds:,} unique WDs across {n_channel_rows:,} channel evaluations).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
