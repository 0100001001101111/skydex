"""Documented correction after the rules were frozen (2026-12-31).  The frozen files stay as they are; no threshold changes.
Run:  python3 correct_atlas.py

Fault: convert_atlas.py reads the date of the reference sky (WPDATE).  In 51 of 2121 event images ATLAS did not write this line;
these images were skipped with an error and counted as missing, so J1916+6535 and J0944-3602 became "incomplete".
The images are otherwise normal.  All of them lie outside the detection window (-0.25 to +10 days).
Correction: an image without the date gets the reference "undated" for its filter and camera, with a baseline of its own by the
unchanged rule (min_exposures).  It is never mixed with dated images.
The script changes this one line in memory, keeps the tables of the frozen run in frozen_run/, runs search_atlas.py and
prints every verdict that differs."""
import csv, os, shutil, sys, time, types
H = os.path.dirname(os.path.abspath(__file__)); OLD = 'ref = str(h["WPDATE"]).replace("-", "")'; NEW = 'ref = str(h.get("WPDATE", "undated")).replace("-", "")'
TABLES = ("area_verdicts.csv", "area_sources.csv", "area_unavailable.csv", "nights.csv")

def corrected():
    """convert_atlas.py with this one line changed."""
    p = os.path.join(H, "convert_atlas.py")
    with open(p, encoding="utf-8") as f: s = f.read()
    if s.count(OLD) != 1: sys.exit("convert_atlas.py is not the frozen file. Nothing was done.")
    m = types.ModuleType("convert_atlas"); m.__file__ = p; exec(compile(s.replace(OLD, NEW), p, "exec"), m.__dict__); return m

def verdicts(folder):
    with open(os.path.join(folder, "area_verdicts.csv"), encoding="utf-8") as f: return {r["name"]: (r["verdict"], r["area_excluded"]) for r in csv.DictReader(f)}

def main():
    keep = os.path.join(H, "frozen_run")
    if not os.path.exists(keep):
        lack = [t for t in TABLES if not os.path.exists(os.path.join(H, t))]
        if lack: sys.exit("Run search_atlas.py first. Missing: " + ", ".join(lack))
        os.makedirs(keep + ".part", exist_ok=True)
        for t in TABLES: shutil.copy2(os.path.join(H, t), keep + ".part")
        os.rename(keep + ".part", keep)
    print(time.strftime("%H:%M:%S ") + "start", flush=True); sys.modules["convert_atlas"] = corrected()
    import search_atlas; search_atlas.main()
    a, b = verdicts(keep), verdicts(H); print("\nChanged by the correction:")
    for n in b:
        if a.get(n) != b[n]: print("  %-16s %s, area %s  ->  %s, area %s" % (n, *a.get(n, ("-", "-")), *b[n]))
    print(time.strftime("%H:%M:%S ") + "done")
if __name__ == "__main__": main()
