"""Recomputes the numbers of the follow-up from the attached tables and the parent's limits.json.  Standard library only.
Run from the repository root:  python3 findings/followups/tess-69-sector-kilonova-search-null/code/ztf-open-events/check_results.py"""
import collections, csv, hashlib, json, math, os, re
H = os.path.dirname(os.path.abspath(__file__)); PARENT = os.path.join(H, "..", "..", "..", "..", "code", "tess-69-sector-kilonova-search-null", "limits.json")
def rows(n):
    with open(os.path.join(H, n), encoding="utf-8") as f: return list(csv.DictReader(f))
def upper(n, cl=0.9):
    a, b = 0.0, 60.0
    for _ in range(100):
        m = (a + b) / 2; p = math.exp(-m) * sum(m ** k / math.factorial(k) for k in range(n + 1)); a, b = (m, b) if p > 1 - cl else (a, m)
    return a
with open(os.path.join(H, "FROZEN.txt"), encoding="utf-8") as f: lines = re.findall(r"^([0-9a-f]{64})  (\S+)$", f.read(), re.M)
for s, n in lines:
    with open(os.path.join(H, n), "rb") as f: assert hashlib.sha256(f.read()).hexdigest() == s, n
print("frozen files unchanged: %d" % len(lines))
V = rows("event_verdicts.csv"); print("events:", dict(collections.Counter(r["verdict"] for r in V if r["kind"] == "event")), " controls:", dict(collections.Counter(r["verdict"] for r in V if r["kind"] == "positive")))
off = [r for r in V if r["kind"] == "offset"]; share = lambda r: float(re.search(r"usable data: (\d+) %", r["why"]).group(1)) if "usable data" in r["why"] else 0.0
print("offset fields: %d, with data for more than half of the area in the detection window: %d, with a find: %d" % (len(off), sum(share(r) > 50 for r in off), sum(r["verdict"] == "confirmed" for r in off)))
with open(PARENT, encoding="utf-8") as f: L = json.load(f)
v = L["volume"]["limit_per_gpc3_yr"]["90"]["f"]; a = L["per_area"]["galaxy 17.5-18.5"]["limit_per_deg2_yr"]["90"]["f"]
for text, k in (("both struck", 2), ("only J1153+4327 struck", 1)): print("%s: N = %d, %.0f per Gpc3 and year; T 17.5 to 18.5 near galaxies N = %d, %.4f per square degree and year" % (text, 10 - k, v * upper(10 - k) / upper(10), 8 - k, a * upper(8 - k) / upper(8)))
M = {(float(r["east_arcsec"]), float(r["north_arcsec"])): [(float(r[f + "_expected_sigma"]), float(r[f + "_measured_sigma"])) for f in "rg"] for r in rows("core_map_J0312-1030.csv")}
for T in (18.02, 16.34):
    k = 10 ** (0.4 * (18.02 - T)); good = [any(e * k >= 8 and abs(m) < 5 for e, m in x) for x in M.values()]; near = [g for (p, x), g in zip(M.items(), good) if math.hypot(p[0] - 5.1, p[1] + 15.5) <= 3]
    print("J0312-1030 with a TESS peak of %.2f: %.1f %% of the area excluded, %d of %d places within 3 arcsec of Mrk 1071" % (T, 100 * sum(good) / len(good), sum(near), len(near)))
