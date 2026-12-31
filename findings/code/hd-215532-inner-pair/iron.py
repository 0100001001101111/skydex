"""Measure the median profile of 185 photospheric iron lines with no velocity forecast.

The returned rows are correlation-free intensity measurements. Wavelengths are
from the electronic table accompanying Sousa et al. (2007), VizieR J/A+A/469/783.
"""

import argparse
import csv
from io import BytesIO
from hashlib import sha256
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

HERE = Path(__file__).resolve().parent
SPEED = 299792.458  # km/s
V = np.arange(-155.0, 155.05, 0.25)  # km/s
SKIP = [
    (4805, 4910),
    (5155, 5198),
    (5285, 5330),
    (5760, 5810),
    (5860, 5930),
    (6250, 6340),
    (6450, 6615),
]


def fetch(url, dest, expected=None, params=None):
    """Reuse a local copy. Verify the archive hash before accepting FITS bytes."""
    if dest.exists():
        blob = dest.read_bytes()
    else:
        response = requests.get(url, params=params, timeout=100)
        response.raise_for_status()
        blob = response.content
    if expected and sha256(blob).hexdigest() != expected:
        raise ValueError(f"Unexpected checksum for {dest.name}. Check the archive release.")
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(blob)
    return blob


def wavelengths(cache):
    text = fetch(
        "https://vizier.idia.ac.za/viz-bin/asu-tsv",
        cache / "sousa.tsv",
        params={"-source": "J/A+A/469/783", "-out.all": 1, "-out.max": 5000},
    )
    rows = [
        s.split()
        for s in text.decode("utf-8", errors="replace").splitlines()
        if s.strip() and s.split()[0].isdigit()
    ]
    lam = sorted(
        float(r[1])
        for r in rows
        if 4300 < float(r[1]) < 6750
        and 30 <= float(r[4]) < 140
        and not any(a <= float(r[1]) <= b for a, b in SKIP)
    )
    if len(lam) != 185:
        raise ValueError("Expected 185 iron lines. Inspect the VizieR response.")
    return np.array(lam)


def observation(row, cache):
    dp = row["dp_id"]
    if not dp.startswith("ADP.2022-08-") or set(dp) - set("ADP.0123456789-:T"):
        raise ValueError("Unexpected ESO product identifier")
    path = cache / (dp.replace(":", "-") + ".fits")
    blob = fetch("https://dataportal.eso.org/dataPortal/file/" + dp, path, row["sha256"])
    with fits.open(BytesIO(blob), memmap=False) as t:
        h = t[0].header
        if not (
            h["SPECSYS"] == "BARYCENT"
            and h["PROG_ID"] == "109.2317.001"
            and h["OBJECT"].replace(" ", "") == "HD215532"
            and t[1].columns["WAVE"].unit.lower() == "angstrom"
            and abs(h["MJD-OBS"] - float(row["mjd_obs"])) < 1.0e-5
        ):
            raise ValueError("Unexpected target, velocity frame, wavelength unit or time")
        w, y = (np.array(t[1].data[k][0], float) for k in ("WAVE", "FLUX"))
        mid = h["MJD-OBS"] + h["EXPTIME"] / 172800.0
    return w, y, mid


def absorption(w, y, lam):
    samples = np.interp(lam[:, None] * np.exp(V[None, :] / SPEED), w, y)
    return 1.0 - samples / np.nanpercentile(samples, 90, axis=1)[:, None]


def peaks(profile):
    i = find_peaks(profile, distance=11 / 0.25, prominence=0.012)[0]
    return np.sort(V[i[np.argsort(-profile[i])[:3]]])


def measure(out, cache):
    out.mkdir(parents=True, exist_ok=True)
    mask = wavelengths(cache)
    with (HERE / "harps-manifest.csv").open() as fp:
        rows = list(csv.DictReader(fp))
    if len(rows) != 11:
        raise ValueError("The experiment uses all 11 HARPS exposures.")
    table, maxima = [], []
    for i, row in enumerate(rows):
        w, y, t = observation(row, cache)
        lines = absorption(w, y, mask)
        groups = [lines, lines[: len(mask) // 2], lines[len(mask) // 2 :]]
        for name, split in zip(("all", "blue", "red"), groups):
            p = gaussian_filter1d(np.nanmedian(split, axis=0), 1.25 / 0.25)
            q = peaks(p)
            maxima.append(
                [
                    i,
                    row["dp_id"],
                    f"{t:.8f}",
                    name,
                    len(split),
                    len(q),
                    *[f"{x:.2f}" for x in q],
                    *[""] * (3 - len(q)),
                ]
            )
            if name == "all":
                table.append(p)
                print(row["dp_id"], "strongest peaks (km/s)", q)
    with (out / "iron-peaks.csv").open("w", newline="") as fp:
        wr = csv.writer(fp, lineterminator="\n")
        wr.writerow(
            [
                "exposure",
                "dp_id",
                "mjd_utc_mid",
                "mask",
                "lines",
                "n_peaks_up_to_3",
                "left",
                "middle_or_second",
                "right",
            ]
        )
        wr.writerows(maxima)
    np.savetxt(
        out / "iron-profiles.csv",
        np.column_stack([V] + table),
        delimiter=",",
        header="velocity_kms," + ",".join(f"depth_{i}" for i in range(len(rows))),
        comments="",
        fmt="%.8f",
    )
    return np.array(table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results"))
    a = parser.parse_args()
    measure(a.out, a.out / "archive")
