"""Reproduce the held-out two- versus three-template Gaia RVS prediction."""

import argparse
import csv
import hashlib
import io
from pathlib import Path

import numpy as np
from scipy.signal.windows import tukey

from orbits import PARAM, veltri

SOURCE = "6503212194230117760"
URL = (
    f"https://gea.esac.esa.int/data-server/data?ID={SOURCE}&RELEASE=Gaia+DR4"
    "&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv"
)
EXPECTED_HASH = "f5707265ee90cfed02035b7252cbcff85de613fae1f84740a15e49689091d9dc"
C = 299792.458
WAVE = 846.0 + np.arange(961) * 0.025
U = C * np.log(WAVE / 846)
GRID = np.linspace(U[2], U[-3], 956)
CENTRES = C * np.log(np.array([850.035, 854.444, 866.452]) / 846)
BANDS = np.arange(15, 181)
FREQ = 2 * np.pi * np.fft.rfftfreq(len(GRID), GRID[1] - GRID[0])[BANDS]
LABELS = ["ecc", "subset01", "subset02", "subset12"]
COLUMNS = [[0, 1, 2], [0, 1], [0, 2], [1, 2]]


def read_gaia(path):
    if path:
        raw = path.read_bytes()
    else:
        import requests

        response = requests.get(URL, timeout=120)
        response.raise_for_status()
        raw = response.content
    digest = hashlib.sha256(raw).hexdigest()
    print("Gaia input SHA256", digest)
    if digest != EXPECTED_HASH:
        print("Input bytes differ from the original release retrieval. Check row content.")
    rows = csv.DictReader(
        line for line in io.StringIO(raw.decode("utf-8-sig")) if not line.startswith("#")
    )
    rows = sorted(rows, key=lambda row: float(row["obs_time_rv"]))
    if len(rows) != 60 or len({r["transit_id"] for r in rows}) != 60:
        raise ValueError("Expected 60 distinct Gaia DR4 transits")
    if any(r["source_id"] != SOURCE for r in rows):
        raise ValueError("Mismatched Gaia source")
    t = np.array([float(r["obs_time_rv"]) for r in rows])
    flux = np.array([np.fromstring(r["flux"].strip("()"), sep=",") for r in rows])
    if flux.shape != (60, 961) or np.sum(t < 3000) != 35:
        raise ValueError("Unexpected wavelength grid or epoch split")
    late = [r for r in rows if float(r["obs_time_rv"]) >= 3000]
    flagged = sum(
        r["is_contaminated"].lower() != "false" or int(r["deblended_ccds"]) != 0 for r in late
    )
    print(f"Training 35, later 25, later contaminated or deblended {flagged}")
    return t, flux, [r["transit_id"] for r in rows], flagged


def fourier(flux, mode):
    """Fixed observer-frame band tapers applied before transforming line depths."""
    d = np.min(abs(GRID[None, :] - CENTRES[:, None]), axis=0)
    window = tukey(len(GRID), 0.07)
    if mode == "Ca":
        window *= np.clip((350 - d) / 110, 0, 1)
    if mode.startswith("metal"):
        window *= np.clip((d - 290) / 95, 0, 1)
        if mode != "metal":
            sign = int(mode[5:])
            window *= np.clip(0.5 + sign * (GRID - GRID[len(GRID) // 2]) / 220, 0, 1)
    spectra = []
    for f in flux:
        valid = np.isfinite(f)
        line = np.interp(GRID, U[valid], 1 - f[valid])
        centred = (line - np.median(line)) * window
        spectra.append(np.fft.rfft(centred, norm="ortho")[BANDS])
    return np.array(spectra).T


def design(velocities):
    return np.exp(-1j * FREQ[:, None, None] * velocities[None, :, :])


def project(A, y):
    """Solve independent complex linear systems, one per Fourier mode."""
    star = A.conj().transpose(0, 2, 1)
    matrix = star @ A + 0.00001 * np.eye(A.shape[2])
    return np.linalg.solve(matrix, star @ y[:, :, None])


def component_rvs(model, coeff, y, predicted):
    """Vary one velocity over an integer grid while holding other tracks fixed."""
    shifted = model * coeff.transpose(0, 2, 1)
    resid = y - shifted.sum(axis=2)
    trial = np.arange(-125, 126.0)
    found = []
    for j in range(3):
        data = resid + shifted[:, :, j]
        template = np.exp(1j * FREQ[:, None] * trial[None, :]).T
        corr = np.real((template * coeff[:, j, 0].conj()[None, :]) @ data)
        rv = trial[np.argmax(corr, axis=0)]
        dist = abs(predicted[:, j, None] - np.delete(predicted, j, axis=1))
        isolated = dist.min(axis=1) > 35
        found.append((rv, isolated))
    return found


def score(t, y, params):
    early = t < 3000
    late_t = t[~early]
    groups = np.cumsum(np.r_[0, np.diff(late_t) > 0.5])
    err = []
    for label, cols in zip(LABELS, COLUMNS):
        v = veltri(t, params[label])[:, cols]
        coeff = project(design(v[early]), y[:, early])
        model = design(v[~early])
        residual = (model @ coeff)[:, :, 0] - y[:, ~early]
        err.append(np.sum(abs(residual) ** 2, axis=0))
        if label == "ecc":
            pred = v[~early]
            rvs = component_rvs(model, coeff, y[:, ~early], pred)
    err = np.array(err)
    total = err.sum(axis=1)
    best = 1 + np.argmin(total[1:])
    gain = 1 - total[0] / total[best]
    wins = sum((err[best, groups == i] - err[0, groups == i]).sum() > 0 for i in np.unique(groups))
    return err, best, gain, wins, groups, pred, rvs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Local Gaia CSV. Default downloads from ESA.")
    parser.add_argument("--out", type=Path, help="Optional per-transit result CSV.")
    parser.add_argument(
        "--refit", action="store_true", help="Repeat local early orbit optimization."
    )
    args = parser.parse_args()
    t, flux, ids, flagged = read_gaia(args.csv)
    params = PARAM
    if args.refit:
        from refit import refit

        params = refit(t[:35], fourier(flux[:35], "all"), design, project, FREQ)
    output = []
    passed = flagged <= 2
    for mode in ["all", "Ca", "metal", "metal-1", "metal+1"]:
        sse, best, gain, wins, group, pred, found = score(t, fourier(flux, mode), params)
        count = len(np.unique(group))
        print(
            f"{mode:8}  best {LABELS[best]}  gain {gain:.4%}  groups {wins}/{count}"
            f"  SSE {np.round(sse.sum(axis=1), 6)}"
        )
        if mode in ["all", "Ca", "metal"]:
            passed &= count >= 8 and gain >= {"all": 0.15, "Ca": 0.20, "metal": 0.07}[mode]
        if mode in ["all", "metal"]:
            passed &= wins >= 0.8 * count
            for j, (rv, isolated) in enumerate(found):
                errors = abs(rv[isolated] - pred[isolated, j])
                n = len(errors)
                hits = sum(errors < 10)
                mad = np.median(errors)
                print(f"  track {j}: {hits}/{n} isolated within 10 km/s, median |error| {mad:.3f}")
                if mode == "all":
                    passed &= n >= 4 and hits >= 0.75 * n
                else:
                    passed &= n >= 4 and mad <= 6
        for i, transit in enumerate(ids[35:]):
            output.append(
                [
                    mode,
                    transit,
                    t[35 + i],
                    group[i],
                    *sse[:, i],
                    *pred[i],
                    *[rv[i] for rv, _ in found],
                    *[int(ok[i]) for _, ok in found],
                ]
            )
    if args.out:
        with args.out.open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(
                [
                    "band",
                    "transit_id",
                    "t",
                    "group",
                    "sse012",
                    "sse01",
                    "sse02",
                    "sse12",
                    "pred0",
                    "pred1",
                    "pred2",
                    "rv0",
                    "rv1",
                    "rv2",
                    "isolated0",
                    "isolated1",
                    "isolated2",
                ]
            )
            writer.writerows(output)
    print("Locked holdout criteria", "PASS" if passed else "FAIL")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
