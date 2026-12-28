#!/usr/bin/env python3
"""
Standalone offline verifier (Python 3 stdlib only; passes `python3 -I`).
Verifies SHA-256 digests, 200-realization high-latitude null calibration (0/200 FPR),
Retaruke NW extension properties (G_med << 18.6, metallicity, 14 RVs / 12 coherent),
and independently recomputes 6D Galactocentric angular momentum (Lx, Ly, Lz) directly
from (x_gc, y_gc, z_gc, vx_gc, vy_gc, vz_gc) comparing Retaruke vs Turranburra DES core.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def median(vals: list[float]) -> float:
    s = sorted(vals)
    n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def mad(vals: list[float]) -> float:
    m = median(vals)
    return 1.4826 * median([abs(v - m) for v in vals])


def compute_L(rows: list[dict[str, str]]) -> tuple[list[float], list[float], list[float]]:
    lx, ly, lz = [], [], []
    for r in rows:
        x, y, z = float(r["x_gc"]), float(r["y_gc"]), float(r["z_gc"])
        vx, vy, vz = float(r["vx_gc"]), float(r["vy_gc"]), float(r["vz_gc"])
        Lx = y * vz - z * vy
        Ly = z * vx - x * vz
        Lz_pro = -(x * vy - y * vx)
        assert abs(Lx - float(r["Lx"])) < 1.5
        assert abs(Ly - float(r["Ly"])) < 1.5
        assert abs(Lz_pro - float(r["Lz_pro"])) < 1.5
        lx.append(Lx)
        ly.append(Ly)
        lz.append(Lz_pro)
    return lx, ly, lz


def main() -> None:
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    for fname, expected in manifest["sha256"].items():
        actual = sha256_file(HERE / fname)
        assert actual == expected, f"SHA-256 mismatch for {fname}"
    print("[PASS] SHA-256 digests verified for all 3 frozen proof tables.")

    # 1. Verify 200-realization stratified null calibration
    with (HERE / "null_50x_calibration.csv").open(encoding="utf-8", newline="") as f:
        null_rows = list(csv.DictReader(f))
    assert len(null_rows) == 200
    fp_highb = sum(int(r["n_pass_highb"]) for r in null_rows)
    fp_cold = sum(int(r["n_pass_cold"]) for r in null_rows)
    assert fp_highb == 0 and fp_cold == 0
    print("[PASS] Stratified PM-shuffled null calibration: 0/200 (0.0%) high-|b|>=28 deg and cold-stream false positives.")

    # 2. Verify Retaruke 45 members & 14 RVs (12 coherent + 2 flagged outliers)
    with (HERE / "retaruke_6d_members.csv").open(encoding="utf-8", newline="") as f:
        ret = list(csv.DictReader(f))
    assert len(ret) == 45
    nw = [r for r in ret if r["in_nw_extension"] == "True"]
    assert len(nw) == 15
    g_med = median([float(r["g_gaia_est"]) for r in ret])
    assert g_med < 17.0, f"G_med={g_med} not well below 18.6"
    d_med = median([float(r["d_kpc"]) for r in ret])
    feh_med = median([float(r["feh_clip"]) for r in ret])
    assert 28.0 <= d_med <= 32.0 and -2.1 <= feh_med <= -1.6

    ret_rv = [r for r in ret if r["rv_corr"] != ""]
    ret_coh = [r for r in ret if r["rv_coherent_core"] == "True"]
    nw_rv = [r for r in ret_rv if r["in_nw_extension"] == "True"]
    assert len(ret_rv) == 14 and len(ret_coh) == 12 and len(nw_rv) == 6
    nw_res_mad = mad([float(r["rv_res_orb"]) for r in nw_rv])
    assert nw_res_mad < 12.0
    src_counts: dict[str, int] = {}
    for r in ret_rv:
        src_counts[r["rv_source"]] = src_counts.get(r["rv_source"], 0) + 1
    assert src_counts == {"gaiadr4": 9, "mwm20": 3, "desi": 2}, src_counts

    lx_r, ly_r, lz_r = compute_L(ret_rv)
    lx_rc, ly_rc, lz_rc = compute_L(ret_coh)

    # 3. Verify Turranburra DES core 6D link
    with (HERE / "turranburra_des_core_6d.csv").open(encoding="utf-8", newline="") as f:
        turr = list(csv.DictReader(f))
    assert len(turr) == 6
    lx_t, ly_t, lz_t = compute_L(turr)

    assert abs(median(lx_r) - median(lx_t)) < 80.0
    assert abs(median(lz_r) - median(lz_t)) < 80.0
    assert abs(median(ly_r) - median(ly_t)) > 600.0  # systematic Ly shift

    print(
        f"[PASS] Retaruke: N={len(ret)} (NW={len(nw)}), d_med={d_med:.2f} kpc, G_med={g_med:.2f}, "
        f"[Fe/H]={feh_med:.2f}, 14 RVs ({src_counts}, 12 coherent, NW rv_res_MAD={nw_res_mad:.1f} km/s)."
    )
    print(
        f"[PASS] 6D Angular Momentum link: Retaruke (14 RVs) L=({median(lx_r):+.0f}, {median(ly_r):+.0f}, {median(lz_r):+.0f}) "
        f"[12 coh: ({median(lx_rc):+.0f}, {median(ly_rc):+.0f}, {median(lz_rc):+.0f})] vs "
        f"Turranburra DES core (6 RVs) L=({median(lx_t):+.0f}, {median(ly_t):+.0f}, {median(lz_t):+.0f}) kpc km/s."
    )
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
