"""Match the shuffled Keck estimates to the original velocities and an external orbit."""
import hashlib

import numpy as np

from orbit import ROOT, RATIO, fit, read, rms, velocity

# Hash of the original CSV as recorded before opening the date key.
DIGEST = "e043d660b8ca917b66406554d1468e494c8e3e9f7f10841400eead2fae6e456f"


def compare(rows, z):
    frozen = ROOT / "blind_estimates.csv"
    # Restore the original CSV line endings after a possible text checkout.
    crlf = frozen.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    if hashlib.sha256(crlf).hexdigest() != DIGEST:
        raise ValueError("The shuffled answer table changed")
    blind = {r["visit"]: r for r in read(frozen)}
    dates = {r["date"]: r["visit"] for r in read(ROOT / "blind_key.csv")}
    if (len(rows) != 6 or set(dates) != {r["date"] for r in rows}
            or set(dates.values()) != set(blind) or len(blind) != 6):
        raise ValueError("Expected a one-to-one mapping for all six nights")
    jd = np.array([float(r["jd"]) for r in rows])
    pred = z[6] - RATIO * (velocity(z, jd) - z[6])
    ref, check, split = [], [], []
    for row in rows:
        other = blind[dates[row["date"]]]
        pair = bool(row["red"])
        if pair != bool(row["blue"]) or pair != bool(other["cool_high_bary_kms"]):
            raise ValueError("The two reductions disagree on which visits split")
        split.append(pair)
        ref.append([float(row["blue"] or row["center"]), float(row["red"] or "nan")])
        check.append([float(other["cool_low_or_blend_bary_kms"]),
                      float(other["cool_high_bary_kms"] or "nan")])
    ref, check, split = map(np.array, (ref, check, split))
    if split.sum() != 5 or any((np.diff(a[split], axis=1) <= 0).any() for a in (ref, check)):
        raise ValueError("Expected five pairs in ascending velocity order")
    diff = check[split] - ref[split]
    # The January blend appears on the plot but never contributes to the RMS.
    mid = np.nanmean(check, axis=1)
    delta = mid[split] - pred[split]
    if not np.isfinite(np.r_[diff.flatten(), delta]).all():
        raise ValueError("Missing or non-finite split-night values")
    print("UT        ID       blind velocities      predicted center    (km/s)")
    for r, pair, expected in zip(rows, check, pred):
        high = f"{pair[1]:8.2f}" if np.isfinite(pair[1]) else "  blend "
        print(r["date"], dates[r["date"]], f"{pair[0]:10.2f}", high, f"{expected:13.2f}")
    print(f"{diff.size} velocities on {split.sum()} nights")
    print(f"Blind minus original, RMS {rms(diff):.4f}, largest absolute {abs(diff).max():.2f} km/s")
    print(f"Blind midpoints versus prediction, RMS {rms(delta):.4f} km/s")
    print(f"Original midpoints versus prediction, RMS {rms(ref[split].mean(1)-pred[split]):.4f} km/s")
    return pred, check, split, mid, rms(diff), rms(delta)


if __name__ == "__main__":
    compare(read(ROOT / "measurements.csv"), fit())
