"""Which of the three spectral peaks had previously published velocities?

This descriptive audit follows the spectral tests. No orbit uses these labels.
"""

import argparse
import io
from pathlib import Path
import numpy as np
import pandas as pd
from iron import fetch

URL = (
    "https://gea.esac.esa.int/data-server/data?ID=6503212194230117760"
    "&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_DOUBLE"
    "&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv"
)
EXPECTED = "62231b19e1bbbdfa59f8a78a41f9772332f8a4b97f196c4ce380d7bf2a15c91e"


def audit(out):
    blob = fetch(URL, out / "archive" / "gaia-double.csv", EXPECTED)
    tab = pd.read_csv(io.BytesIO(blob))
    if len(tab) != 60 or not (tab.source_id == 6503212194230117760).all():
        raise ValueError("Check Gaia product selection")
    peaks = pd.read_csv(out / "velocities.csv")
    v = peaks.merge(tab, left_on="tid", right_on="transit_id", validate="one_to_one")
    if not (
        len(v) == 23 and v.rv_validity_flag_primary.all() and v.rv_validity_flag_secondary.all()
    ):
        raise ValueError("Missing source or invalid published velocity")
    cols = [
        "tid",
        "split",
        "vA",
        "vB",
        "vC",
        "radial_velocity_primary",
        "radial_velocity_secondary",
    ]
    dr4 = v[cols[-2:]].to_numpy()
    local = v[["vA", "vB", "vC"]].to_numpy()
    delta = np.abs(dr4[:, :, None] - local[:, None, :])
    for j, key in enumerate(("primary_peak", "secondary_peak")):
        v[key] = np.where(
            delta[:, j, :].min(axis=1) < 10,
            np.array(list("ABC"))[delta[:, j, :].argmin(axis=1)],
            "?",
        )
        cols.append(key)
    counts = (delta.min(axis=1) < 10).sum(axis=0)
    print("Gaia velocity within 10 km/s of each well-separated A, B and C peak", counts)
    if list(counts) != [23, 22, 1]:
        raise ValueError("Inspect changed peak assignments")
    v[cols].to_csv(out / "catalogue.csv", index=False, lineterminator="\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, default=Path("hd215532-results"))
    audit(ap.parse_args().out)
