#!/usr/bin/env python3
"""Pure-stdlib offline reproduction & integrity verifier for:
gaia-dr4-lensed-qso-kinematics-kappa-ext-mst

Runs strictly offline with `python -I reproduce.py` (exit 0, zero third-party
dependencies, zero stderr warnings). Verifies SHA-256 digests, 41-lens roster
deduplication & CSV/JSON parity, TDCOSMO-7 WLS kappa_ext calibration & LOOCV,
120-sightline null distribution & Mann-Whitney test, 4/4 positive-continuum
blind VLT/MUSE controls, GraL J1651 error budget & radial slope, QSO blending,
Guo+2026 cross-check on J0941+0518, and exact 1/H_0 & flat-H_0 D_d-invariant H_0.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def angsep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    sd = math.sin(0.5 * (d2 - d1))
    sr = math.sin(0.5 * (r2 - r1))
    a = min(1.0, max(0.0, sd * sd + math.cos(d1) * math.cos(d2) * sr * sr))
    return math.degrees(2.0 * math.asin(math.sqrt(a))) * 3600.0


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy)


def average_ranks(vals: list[float]) -> list[float]:
    n = len(vals)
    order = sorted(range(n), key=lambda i: vals[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman_rho(xs: list[float], ys: list[float]) -> float:
    return pearson_r(average_ranks(xs), average_ranks(ys))


def wls_line(xs: list[float], ys: list[float], errs: list[float]) -> tuple[float, float, float, float]:
    ws = [1.0 / (e * e) for e in errs]
    s = sum(ws)
    sx = sum(w * x for w, x in zip(ws, xs))
    sy = sum(w * y for w, y in zip(ws, ys))
    sxx = sum(w * x * x for w, x in zip(ws, xs))
    sxy = sum(w * x * y for w, x, y in zip(ws, xs, ys))
    det = s * sxx - sx * sx
    a = (sxx * sy - sx * sxy) / det
    b = (s * sxy - sx * sy) / det
    return a, b, math.sqrt(sxx / det), math.sqrt(s / det)


def mann_whitney_z_greater(x: list[float], y: list[float]) -> tuple[float, float]:
    nx, ny = len(x), len(y)
    comb = x + y
    ranks = average_ranks(comb)
    u = sum(ranks[:nx]) - nx * (nx + 1) / 2.0
    mu = nx * ny / 2.0
    counts: dict[float, int] = {}
    for v in comb:
        counts[v] = counts.get(v, 0) + 1
    n = nx + ny
    tie_term = sum(t * (t * t - 1) for t in counts.values() if t > 1)
    var = (nx * ny / 12.0) * ((n + 1.0) - tie_term / (n * (n - 1.0)))
    z = (u - mu - 0.5) / math.sqrt(var)
    p = 0.5 * math.erfc(z / math.sqrt(2.0))
    return u, p


def combine_lognormal_grid(items: list[dict], prior: str = "jeffreys_inv_h0") -> tuple[float, float, float]:
    """Exact pure-stdlib evaluation of combined D_d-invariant H_0 on [20, 180] km/s/Mpc."""
    n_pts = 641
    grid = [20.0 + i * (160.0 / (n_pts - 1)) for i in range(n_pts)]
    params = []
    for it in items:
        m = it["med"]
        sd = 0.5 * (math.log((m + it["err_hi"]) / m) + math.log(m / (m - it["err_lo"])))
        params.append((math.log(m), sd))
    logp = []
    for h in grid:
        lh = math.log(h)
        lp = sum(-0.5 * ((lh - mu) / sd) ** 2 for mu, sd in params)
        if prior == "jeffreys_inv_h0":
            lp -= lh
        logp.append(lp)
    mmax = max(logp)
    ps = [math.exp(v - mmax) for v in logp]
    tot = sum(ps)
    cdf = []
    acc = 0.0
    for p in ps:
        acc += p / tot
        cdf.append(acc)

    def q(target: float) -> float:
        for i in range(1, len(cdf)):
            if cdf[i] >= target:
                f = (target - cdf[i - 1]) / max(cdf[i] - cdf[i - 1], 1e-12)
                return grid[i - 1] + f * (grid[i] - grid[i - 1])
        return grid[-1]

    h16, h50, h84 = q(0.16), q(0.50), q(0.84)
    return h50, h50 - h16, h84 - h50


def main() -> int:
    # 1. Verify sealed SHA-256 manifest
    manifest = json.loads((HERE / "manifest_sha256.json").read_text(encoding="utf-8"))
    asset_fig = HERE.parents[1] / "assets" / HERE.name / "figure.webp"
    for fname, meta in manifest.items():
        fpath = (asset_fig if (fname == "figure.webp" and asset_fig.is_file()) else HERE / fname)
        assert fpath.is_file(), f"Missing frozen file: {fname}"
        assert fpath.stat().st_size == meta["bytes"], f"Size mismatch on {fname}"
        assert sha256_file(fpath) == meta["sha256"], f"SHA-256 mismatch on {fname}"
    print(f"[PASS] SHA-256 manifest verified ({len(manifest)}/{len(manifest)} files byte-exact)")

    webp_path = asset_fig if asset_fig.is_file() else (HERE / "figure.webp")
    webp_bytes = webp_path.read_bytes()
    assert len(webp_bytes) <= 153_600, f"figure.webp exceeds 150 KB: {len(webp_bytes)}"
    assert webp_bytes[:4] == b"RIFF" and webp_bytes[8:12] == b"WEBP"
    assert b"EXIF" not in webp_bytes and b"XMP " not in webp_bytes
    print(f"[PASS] figure.webp verified ({len(webp_bytes)} B <= 153600 B, 0 B EXIF/XMP)")

    # 2. Load frozen tables
    with (HERE / "master_41_lens_audit.csv").open("r", encoding="utf-8", newline="") as f:
        master = list(csv.DictReader(f))
    with (HERE / "random_120_sightlines.csv").open("r", encoding="utf-8", newline="") as f:
        rands = list(csv.DictReader(f))
    kin = json.loads((HERE / "kinematics_and_blending.json").read_text(encoding="utf-8"))
    mst = json.loads((HERE / "mst_h0_summary.json").read_text(encoding="utf-8"))
    by_id = {r["lens_id"]: r for r in master}

    # 3. Roster counts, deduplication & CSV/JSON parity
    cohorts: dict[str, int] = {}
    for row in master:
        cohorts[row["cohort"]] = cohorts.get(row["cohort"], 0) + 1
    assert len(master) == 41 and cohorts == {"PRIMARY_30": 30, "SKYDEX_BENCH_4": 4, "TDCOSMO_7": 7}
    min_sep = min(
        angsep_arcsec(float(master[i]["ra_deg"]), float(master[i]["dec_deg"]),
                      float(master[j]["ra_deg"]), float(master[j]["dec_deg"]))
        for i in range(len(master)) for j in range(i + 1, len(master))
    )
    assert min_sep > 5800.0
    assert abs(float(by_id["J0941+0518"]["z_s"]) - mst["new_gaia_dr4_kinematic_lenses"]["J0941_0518_BOSS"]["z_s"]) < 1e-4
    print(f"[PASS] 41-lens roster & CSV/JSON parity verified (min sep = {min_sep:.1f}\")")

    # 4. TDCOSMO-7 kappa_ext WLS calibration, Spearman/Pearson & LOOCV
    td_pub = {
        "B1608+656": (0.100, 0.040),
        "RXJ1131-1231": (0.074, 0.045),
        "HE0435-1223": (0.006, 0.0275),
        "SDSS1206+4332": (-0.003, 0.029),
        "WFI2033-4723": (0.047, 0.047),
        "PG1115+080": (0.006, 0.027),
        "DES0408-5354": (-0.0452, 0.0302),
    }
    td_rows = [r for r in master if r["cohort"] == "TDCOSMO_7"]
    zx = [float(r["zeta_1r"]) for r in td_rows]
    ux = [v - 1.0 for v in zx]
    ky = [td_pub[r["lens_id"]][0] for r in td_rows]
    ke = [td_pub[r["lens_id"]][1] for r in td_rows]

    a_hat, b_hat, _, _ = wls_line(ux, ky, ke)
    r_p = pearson_r(zx, ky)
    rho_s = spearman_rho(zx, ky)
    resids = [y - (a_hat + b_hat * u) for u, y in zip(ux, ky)]
    rms = math.sqrt(sum(d * d for d in resids) / len(resids))
    chi2 = sum((d / e) ** 2 for d, e in zip(resids, ke))
    loo_res = []
    for i in range(len(ux)):
        ai, bi, _, _ = wls_line([ux[j] for j in range(len(ux)) if j != i],
                                [ky[j] for j in range(len(ux)) if j != i],
                                [ke[j] for j in range(len(ux)) if j != i])
        loo_res.append(ky[i] - (ai + bi * ux[i]))
    loo_rms = math.sqrt(sum(d * d for d in loo_res) / len(loo_res))

    cal = kin["kappa_ext_calibration"]["tdcosmo7_calibration"]
    assert abs(a_hat - cal["intercept_a"]) < 2e-4 and abs(b_hat - cal["slope_b"]) < 2e-4
    assert abs(r_p - cal["pearson_r"]) < 5e-4 and abs(rho_s - cal["spearman_rho"]) < 5e-4
    assert abs(loo_rms - cal["loocv_rms"]) < 5e-4
    print(f"[PASS] TDCOSMO-7 kappa_ext WLS verified: a={a_hat:+.4f}, b={b_hat:+.4f}, rho={rho_s:.4f}, r={r_p:.4f}, RMS={rms:.4f}, LOOCV={loo_rms:.4f}, chi2={chi2:.2f}/5")

    # 5. Random-120 null & PRIMARY_30 population overdensity
    assert len(rands) == 120
    rz = [float(r["zeta_1r"]) for r in rands]
    rk = [float(r["kappa_ext_hat"]) for r in rands]
    pz = [float(r["zeta_1r"]) for r in master if r["cohort"] == "PRIMARY_30" and r["low_b_flag"] != "True"]
    assert len(pz) == 28
    _, p_mw = mann_whitney_z_greater(pz, rz)
    p_json = kin["kappa_ext_calibration"]["primary30_vs_random120"]["mw_p_greater"]
    assert abs(statistics.median(rz) - 1.0) < 0.01 and abs(statistics.fmean(rk) - (-0.0029)) < 0.001
    assert abs(p_mw - p_json) < 0.0002
    print(f"[PASS] Random-120 null (mean k={statistics.fmean(rk):+.4f}, std={statistics.pstdev(rk):.4f}) vs PRIMARY-30 clean-|b| (N=28, med z1/r={statistics.median(pz):.3f}, MW p={p_json:.4f} [CSV recomp {p_mw:.4f}])")

    # 6. Verify 4/4 positive-continuum blind VLT/MUSE TDCOSMO-7 controls
    td_m = [m for m in kin["muse_kinematics"] if m["cohort"] == "TDCOSMO_7"]
    assert len(td_m) == 4
    frac_diffs_xsl = []
    chi2_m = 0.0
    for m in td_m:
        assert all(s > 10.0 for s in m["snrs"]), f"Low/negative SNR on {m['lens_id']}: {m['snrs']}"
        assert all(pf > 0.90 for pf in m["pos_frac_red"]), f"Negative continuum on {m['lens_id']}: {m['pos_frac_red']}"
        pub, pube = m["prior_sigma_v"], m["prior_sigma_v_err"]
        our, oure = m["ppxf_xsl"]["sigma_kms"], m["ppxf_xsl"]["sigma_tot_err"]
        frac_diffs_xsl.append((our - pub) / pub)
        chi2_m += ((our - pub) ** 2) / (pube ** 2 + oure ** 2)
    mean_off_pct = 100.0 * statistics.fmean(frac_diffs_xsl)
    assert abs(mean_off_pct) < 2.0 and chi2_m < 4.0
    print(f"[PASS] 4/4 positive-continuum TDCOSMO-7 blind MUSE controls verified: mean offset = {mean_off_pct:+.2f}%, chi2 = {chi2_m:.2f}/4")

    # 7. Verify PRIMARY_30 census & GraL J1651 error budget + radial slope
    readiness: dict[str, int] = {}
    for r in master:
        if r["cohort"] == "PRIMARY_30":
            readiness[r["kinematic_status"]] = readiness.get(r["kinematic_status"], 0) + 1
    assert readiness == {
        "MEASURED_CLEAN_MUSE_IFU": 1,
        "MEASURED_CLEAN_FIBER_BOSS_DESI": 1,
        "MEASURED_MODERATE_BLEND_DESI": 1,
        "QSO_FIBER_BLENDED_NO_DEFLECTOR": 10,
        "NO_ARCHIVAL_DEFLECTOR_SPEC": 17,
    }
    m1651 = next(m for m in kin["muse_kinematics"] if m["lens_id"] == "GraL J1651-0417")
    eb = m1651["error_budget"]
    q_tot = round(math.hypot(eb["sigma_stat_poly_err"], eb["sigma_split_half_sys"]), 2)
    assert abs(q_tot - eb["sigma_total_quadrature"]) < 1e-6
    assert abs(q_tot - float(by_id["GraL J1651-0417"]["sigma_star_err_kms"])) < 0.02
    assert abs(q_tot - mst["new_gaia_dr4_kinematic_lenses"]["GraL_J1651_0417"]["sigma_err"]) < 0.05
    apc = m1651["aperture_curve"]
    slope_ap = math.log(apc[-1]["sigma_kms"] / apc[0]["sigma_kms"]) / math.log(apc[-1]["ap_r_arcsec"] / apc[0]["ap_r_arcsec"])
    assert -0.09 < slope_ap < -0.03
    print(f"[PASS] PRIMARY-30 census verified; GraL J1651 error budget hypot(12.17, 9.5)={q_tot}, radial slope={slope_ap:.3f}")

    # 8. Verify J0941 BOSS/DESI/Guo+26 & J0907 QSO leakage
    fb = kin["fiber_kinematics_and_blending"]
    boss_scaled = fb["J0941+0518"]["ppxf_boss_xsl"]["sigma_kms"] * ((0.75 / 1.0) ** (-0.066))
    desi_j0941 = fb["J0941+0518"]["desi_fastspecfit"]["sigma_kms"]
    z_j0941 = abs(boss_scaled - desi_j0941) / math.hypot(fb["J0941+0518"]["ppxf_boss_xsl"]["sigma_tot_err"], fb["J0941+0518"]["desi_fastspecfit"]["err"])
    z_guo26 = abs(fb["J0941+0518"]["ppxf_boss_xsl"]["sigma_kms"] - fb["J0941+0518"]["guo2026_prior"]["sigma_kms"]) / math.hypot(fb["J0941+0518"]["ppxf_boss_xsl"]["sigma_tot_err"], fb["J0941+0518"]["guo2026_prior"]["err"])
    assert z_j0941 < 0.5 and z_guo26 < 2.0
    leak = fb["J0907+6224"]["qso_leak_checks"]
    assert leak["CIV_1549"]["snr_excess"] > 6.0 and leak["MgII_2798"]["snr_excess"] > 8.0
    print(f"[PASS] J0941 BOSS-vs-DESI={z_j0941:.2f}s, BOSS-vs-Guo+26={z_guo26:.2f}s; J0907 leakage CIV={leak['CIV_1549']['snr_excess']}s, MgII={leak['MgII_2798']['snr_excess']}s")

    # 9. Independently recompute D_d-invariant H_0 on [20, 180] under BOTH 1/H_0 & flat-H_0 priors (tight 0.6 km/s/Mpc parity!)
    nl = mst["new_gaia_dr4_kinematic_lenses"]
    cc = mst["combined_constraints"]
    g2_inv, _, _ = combine_lognormal_grid([nl["GraL_J1651_0417"]["H0_mst"], nl["J0941_0518_BOSS"]["H0_mst"]], "jeffreys_inv_h0")
    g2_flt, _, _ = combine_lognormal_grid([nl["GraL_J1651_0417"]["H0_mst"], nl["J0941_0518_BOSS"]["H0_mst"]], "flat_linear_h0")
    p3_inv, _, _ = combine_lognormal_grid([nl["GraL_J1651_0417"]["H0_mst"], nl["J0941_0518_BOSS"]["H0_mst"], nl["J0907_6224_deblended"]["H0_mst"]], "jeffreys_inv_h0")
    p3_flt, _, _ = combine_lognormal_grid([nl["GraL_J1651_0417"]["H0_mst"], nl["J0941_0518_BOSS"]["H0_mst"], nl["J0907_6224_deblended"]["H0_mst"]], "flat_linear_h0")

    assert abs(g2_inv - cc["dd_invariant_gold2"]["H0_med"]) < 0.6
    assert abs(g2_flt - cc["dd_invariant_gold2_flat_linear_prior"]["H0_med"]) < 0.6
    assert abs(p3_inv - cc["dd_invariant_primary3"]["H0_med"]) < 0.6
    assert abs(p3_flt - cc["dd_invariant_primary3_flat_linear_prior"]["H0_med"]) < 0.6
    print(
        f"[PASS] D_d-invariant H0 parity verified on [20, 180]: "
        f"Gold-2(1/H0)={cc['dd_invariant_gold2']['H0_med']:.1f} [recomp {g2_inv:.1f}], "
        f"Gold-2(flat)={cc['dd_invariant_gold2_flat_linear_prior']['H0_med']:.1f} [recomp {g2_flt:.1f}] | "
        f"Primary-3(1/H0)={cc['dd_invariant_primary3']['H0_med']:.1f} [recomp {p3_inv:.1f}], "
        f"Primary-3(flat)={cc['dd_invariant_primary3_flat_linear_prior']['H0_med']:.1f} [recomp {p3_flt:.1f}]"
    )
    print("ALL OFFLINE VERIFICATION CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
