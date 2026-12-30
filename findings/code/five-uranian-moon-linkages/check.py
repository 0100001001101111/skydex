"""Verify the 36 reported positions and the separate comparison fits. Run with Python 3."""
import csv
import math
from pathlib import Path

root = Path(__file__).resolve().parent

def read(folder, name, sep=","):
    with (folder / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader((r for r in f if not r.startswith("#")), delimiter=sep))

def check_fit(folder, fit, points, needs_psv):
    key = fit["solution"]
    assert len(points) == int(fit["positions"])
    assert len(set(p["utc"][:10] for p in points)) == int(fit["nights"])
    assert len(set(p["utc"][:4] for p in points)) == int(fit["seasons"])
    if needs_psv:
        raw = read(folder, key + ".psv", "|")
        assert len(raw) == len(points)
        assert (folder / (key + "-elements.txt")).is_file()
        for a, b in zip(raw, points):
            assert a["trkSub"] == key
            assert a["obsTime"] == b["utc"] and a["stn"] == b["stn"]
            for field in ("ra","dec"):
                assert abs(float(a[field]) - float(b[field])) < 1e-8
    for method in ("find_orb", "cerati"):
        square = [float(p[method+"_east_as"])**2 + float(p[method+"_north_as"])**2 for p in points]
        rms = math.sqrt(sum(square)/len(square))
        # The printed residual components are rounded.
        assert abs(rms - float(fit[method+"_rms_as"])) < 0.0008
    print(key, len(points), "positions checked")

appendix = root / "appendix"
for folder, names, total in [(root, {"M12","M1","M2","M3","M4"}, 36), (appendix, {"M5","M6"}, 12)]:
    tab = read(folder, "catalog.csv")
    pts = read(folder, "positions.csv")
    assert set(r["track"] for r in tab) == names == set(r["track"] for r in pts)
    assert len(pts) == total
    state = {r["track"]:r for r in read(folder, "cerati.csv")}
    for row in tab:
        label = row["track"]
        assert state[label]["converged"] == "1"
        assert state[label]["key"] == row["solution"]
        check_fit(folder, row, [p for p in pts if p["track"] == label], True)
    extra = read(folder, "alternate_positions.csv")
    for row in read(folder, "comparisons.csv"):
        key = row["solution"]
        if key in {r["solution"] for r in tab}:
            continue
        check_fit(folder, row, [p for p in extra if p["solution"] == key], key == "F6Y088")
    for r in read(folder, "december_pairs.csv"):
        assert r["track"] in names
        for n in ("1","2"):
            assert float(r["full_"+n]) >= 5
            assert min(float(r[k+"_"+n]) for k in ("early","late","odd","even")) >= 1.5
            assert float(r["reverse_"+n]) < 2.6
trials = read(appendix, "M5_pairings.csv")
assert len(trials) == 720 and sum(float(r["score"]) >= 3 for r in trials) == 716
print("Five reported tracks, 36 positions. M5 and M6 are separate.")
