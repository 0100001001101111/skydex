"""Run with Python 3 from any directory. Uses the attached tables only."""
import csv
import math
from pathlib import Path
from collections import defaultdict
from datetime import datetime, timezone

here = Path(__file__).resolve().parent

def load(name):
    with (here / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

catalog = {v["id"]: v for v in load("catalog.csv")}
obs = defaultdict(list)
for row in load("positions.csv"):
    obs[row["id"]].append(row)
    assert 0 <= float(row["ra_deg"]) < 360
    assert -90 <= float(row["dec_deg"]) <= 90
    dt = datetime.fromisoformat(row["utc"].replace("Z", "+00:00"))
    assert abs(dt.timestamp() / 86400 + 40587 - float(row["mjd_utc"])) < 1.2e-8
assert set(obs) == set(catalog)

def mean(series, field):
    return sum(float(r[field]) for r in series) / len(series)

def point(series):
    return [mean(series, k) for k in ("mjd_utc", "ra_deg", "dec_deg")]

def split(rows):
    if any(r[k] == "" for r in rows for k in ("early","late","odd","even","reverse")):
        return "incomplete"
    scores = [r["night_contrast"] or r["contrast"] for r in rows]
    if not all(scores):
        return "incomplete"
    high = min(map(float, scores)) >= 4
    halves = min(float(r[k]) for r in rows for k in ("early","late","odd","even")) >= 1.5
    low = max(float(r["reverse"]) for r in rows) < 2.6
    return "pass" if high and halves and low else "below cut"

two = {v["id"]: v for v in load("two_nights.csv")}
first = {v["id"] for v in load("first_look.csv")}
for key, entry in catalog.items():
    parts = defaultdict(list)
    for row in obs[key]:
        parts[row["utc"][:10]].append(row)
    dates = sorted(parts)
    assert len(dates) == int(entry["nights"]) in (2, 3)
    assert len(obs[key]) == int(entry["positions"])
    assert split(obs[key]) == entry["split_screen"]
    t, a, b = point(parts[dates[0]])
    u, c, d = point(parts[dates[-1]])
    hours = 24 * (u - t)
    ve = (c - a) * math.cos(math.radians((b + d) / 2)) * 3600 / hours
    vn = (d - b) * 3600 / hours
    for col, value in (("east_as_h",ve), ("north_as_h",vn), ("elapsed_h",hours)):
        assert abs(float(entry[col]) - value) <= 0.000006
    assert (key in two) == (len(dates) == 2)
    if key in two:
        for col, value in (("ra_deg_1",a),("dec_deg_1",b),("ra_deg_2",c),("dec_deg_2",d)):
            assert abs(float(two[key][col]) - value) < 1e-8
        assert (key in first) == (split(obs[key]) == "pass" and entry["queue"] != "prior T09")
for row in load("motion.csv"):
    e = two[row["id"]]
    assert all(row[k] == e[k] for k in ("east_as_h","north_as_h"))
assert {r["id"] for r in load("motion.csv")} == {k for k, t in two.items() if t["utc_1"].startswith("2024-12-02")}
assert {r["id"] for r in load("aliases.csv")} == set(catalog)
for r in load("alternative_positions.csv"):
    assert set(r["shared_with"].split()) <= set(catalog)
for r in load("possible_links.csv"):
    assert r["track_a"] in catalog and r["track_b"] in catalog
print(len(catalog), "tracks,", len(two), "pairs,", len(catalog)-len(two), "triples,", len(first), "first looks,", sum(map(len, obs.values())), "positions")
