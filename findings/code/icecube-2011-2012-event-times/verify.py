"""Check the factor of ten offline, and optionally repair the official file.

python3 verify.py                          checks alerts_check.csv and seconds_by_season.csv
python3 verify.py IC86_I_exp.csv out.csv   writes repaired times for the 2011-12 season file
Only use the repair on the 2011-12 season (IC86_I). Other seasons are fine.
"""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def split(mjd):
    """Day, whole second and stored fraction, without rounding the decimals."""
    day, dec = mjd.split(".")
    sec = int(dec) * 86400 / 10 ** len(dec)
    whole = int(sec + 0.05)          # the stored fraction never exceeds about 0.1 s
    return int(day), whole, sec - whole

def repair(mjd):
    day, whole, frac = split(mjd)
    return day, whole + 10 * frac    # day, second of day

if len(sys.argv) == 3:
    n = 0
    with open(sys.argv[1]) as f, open(sys.argv[2], "w") as out:
        out.write("stored_mjd,repaired_mjd_day,repaired_second_of_day\n")
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            t = line.split()[0]
            d, s = repair(t)
            out.write(f"{t},{d},{s:.3f}\n")
            n += 1
    print("repaired", n, "events")
else:
    rows = list(csv.DictReader(open(os.path.join(HERE, "alerts_check.csv"))))
    diff = []
    for r in rows:
        h, m, s = r["published_time_utc"].split()[1].split(":")
        diff.append(repair(r["stored_mjd"])[1] - (int(h) * 3600 + int(m) * 60 + float(s)))
    print(len(rows), "alerts; largest difference after repair: %.3f s" % max(map(abs, diff)))
    for r in csv.DictReader(open(os.path.join(HERE, "seconds_by_season.csv"))):
        v = [int(x) for k, x in r.items() if k.startswith("events_")]
        near = (v[0] + v[-1]) / sum(v)
        print(f"{r['release']:22s} {r['season']:18s} {int(r['events']):7d} events, {100 * near:5.1f}% in the first or last tenth", "<-- fault" if near > 0.9 else "")
