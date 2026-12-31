"""Generate and cross-check headline measurements from the two telescope replays."""

import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent


def report(out):
    def read(name):
        return pd.read_csv(out / name)

    info = json.loads((out / "fit.json").read_text())
    periods = {
        name: {"days": info["z"][j], "local_block_se_days": float(np.sqrt(info["cov"][j][j]))}
        for j, name in enumerate(info["names"])
        if name in ("P_in", "P_out")
    }
    e = read("predictions.csv")
    g = read("auto_confirm.csv")
    test = g[g.sep >= 40]
    if not (len(e) == 60 and len(g) == 25 and len(test) == 8 and test.ok.all()):
        raise ValueError("Check visit selection or blend criteria")
    sse = read("predictions_late.csv")
    reductions = {}
    for mode in ("all", "Ca", "metal"):
        rows = sse[sse.band == mode]
        pairs = rows[["sse01", "sse02", "sse12"]].sum(axis=0)
        reductions[mode] = 1 - rows.sse012.sum() / pairs.min()
    op = read("measured.csv")
    primary = op[(op.i < 8) & (op.key == 0)]
    shifts = primary.pivot(index="i", columns="star", values="rv")
    change = shifts.iloc[-2:].mean() - shifts.iloc[:2].mean()
    controls = read("optical-controls.csv")
    passed = (
        (controls.err.abs() <= 6)
        & (controls.npositive >= 16)
        & (controls.ratio >= 4)
        & (controls.gain >= 0.35)
        & (controls.scale >= 0.045)
    )
    count = (
        controls.assign(passed=passed)
        .groupby(["injected", "i"])
        .passed.all()
        .groupby(level=0)
        .sum()
    )
    if list(count) != [0, 0, 8]:
        raise ValueError("Control calibration changed")
    iron = read("iron-peaks.csv")
    measurements = iron[(iron["mask"] == "all") & (iron.exposure < 8)]
    p = measurements[["left", "middle_or_second", "right"]].to_numpy()
    # Increasing velocities on this night give B, A, C. This ordering is not assumed in peak extraction.
    ref = pd.read_csv(HERE / "forecast-harps.csv")[["B", "A", "C"]].to_numpy()[:8]
    if not (np.isfinite(p).all() and np.max(np.abs(p - ref)) < 6):
        raise ValueError("Inspect direct iron-line peak positions")
    result = {
        "periods": periods,
        "gaia": {
            "spectra": len(e),
            "early": len(e) - len(g),
            "later": len(g),
            "separated_later": len(test),
            "blocks": int(test.block.nunique()),
            "max_error_kms": test[["dA", "dB", "dC"]].abs().to_numpy().max(),
            "fourier_fractional_sse_reduction": reductions,
        },
        "harps": {
            "frames": int(op.i.nunique()),
            "primary_frames": len(shifts),
            "first_to_last_pair_hours": float(
                24
                * (
                    measurements.mjd_utc_mid.iloc[-2:].mean()
                    - measurements.mjd_utc_mid.iloc[:2].mean()
                )
            ),
            "A_B_C_changes_kms": change.to_dict(),
            "max_error_kms": float(primary.err.abs().max()),
            "min_positive_blocks": int(primary.npositive.min()),
            "iron_lines": int(measurements.lines.iloc[0]),
            "optical_control_pass_counts": count.to_list(),
        },
    }
    for name in [
        "velocities.csv",
        "predictions.csv",
        "predictions_late.csv",
        "inner_curve.csv",
        "measured.csv",
        "iron-peaks.csv",
        "iron-profiles.csv",
        "results_confirm.csv",
        "calibration.csv",
    ]:
        actual, archived = read(name), pd.read_csv(HERE / name)
        # Limit the string comparison to genuinely categorical columns. Preserve full integer IDs.
        pd.testing.assert_frame_equal(actual, archived, check_exact=False, rtol=2e-5, atol=0.0002)
        for col in ("tid", "transit_id", "dp_id"):
            if col in actual and not actual[col].equals(archived[col]):
                raise ValueError("Observation IDs changed")
    print(json.dumps(result, indent=2))
    (out / "summary.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=Path("hd215532-results"))
    report(ap.parse_args().out)
