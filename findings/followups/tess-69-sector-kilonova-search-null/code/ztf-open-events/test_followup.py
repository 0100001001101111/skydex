"""Tests with artificial light curves and imitated server answers.  Sends nothing to any service.
Run:  python test_followup.py"""
import contextlib, csv, importlib.util, io, json, math, os, random, shutil, subprocess, sys, tempfile, types, unittest
H = os.path.dirname(os.path.abspath(__file__))
def load(name, folder=H):
    s = importlib.util.spec_from_file_location(name, os.path.join(folder, name + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
ev = load("evaluate"); T0 = 59200.0; flux = ev.flux
E1 = flux(19.3) / 5                                   # error of one ATLAS exposure with limit 19.3

def series(e=E1, src=lambda dt: 0.0, n=4, flt="o", off=0.0, spread=1.0, ref=None, seed=1):
    R = random.Random(seed); out = []
    for d in range(-60, 61):
        for k in range(n):
            dt = d + 0.3 + 0.01 * k; out.append(dict(mjd=T0 + dt, filt=flt, f=R.gauss(src(dt) + off, e * spread), e=e, ref=ref or flt, bad=""))
    return out
def flash(mag, tau=1.09): return lambda dt: flux(mag) * math.exp(-dt / tau) if dt >= 0 else 0.0
def J(obs, T=17.5, q=None): return ev.judge(obs, T0, T, q)["verdict"]
Z = flux(20.5) / 5                                    # error of one ZTF exposure with limit 20.5

def put(path, text):
    with open(path, "w", encoding="utf-8") as f: f.write(text)
    return path

class Rules(unittest.TestCase):
    def test_empty_place(self): self.assertEqual(J(series()), "refuted"); self.assertEqual(J(series(), 19.5), "not testable")
    def test_flash(self): self.assertEqual(J(series(src=flash(17.5))), "confirmed")
    def test_no_data(self): self.assertEqual(J([]), "not testable")
    def test_flash_in_one_exposure_per_night(self): self.assertEqual(J(series(Z, flash(17.5), 1, "r")), "confirmed")
    def test_single_bright_exposure_is_unclear(self):
        o = series(Z, n=1, flt="r")
        for x in o:
            if abs(x["mjd"] - T0 - 0.3) < 0.01: x["f"] = 20 * Z
        self.assertEqual(J(o), "unclear, inspect")
    def test_negative_level_does_not_hide_light(self): self.assertEqual(J(series(src=flash(18.5), off=-flux(18.4))), "confirmed")
    def test_constant_level(self): self.assertEqual(J(series(off=5 * E1)), "refuted")
    def test_two_zero_levels(self): self.assertEqual(J(series(Z, n=1, flt="r", off=40 * Z, ref="a") + series(Z, n=1, flt="r", off=-40 * Z, ref="b", seed=2)), "refuted")
    def test_removed_bright_exposure_blocks_refutation(self):
        o = series(src=flash(17.5, 0.2))
        for x in o:
            if 0 <= x["mjd"] - T0 < 1: x["bad"] = "chi2"
        self.assertEqual(J(o), "unclear, inspect")
    def test_no_baseline(self):
        o = [x for x in series() if -5 < x["mjd"] - T0 < 20]; self.assertEqual(J(o), "not testable")
    def test_variable(self): self.assertEqual(J(series(src=lambda dt: 12 * E1 * (abs(dt) % 20 < 4))), "variable source at the place")
    def test_one_bad_night_counts_once(self):
        o = series()
        for x in o:
            if 24.2 < x["mjd"] - T0 < 24.9: x["mjd"] += 0.5; x["f"] = 20 * E1
        self.assertEqual(ev.judge(o, T0, 17.5)["null"], 1)
    def test_control_needs_a_rise(self):
        self.assertEqual(J(series(off=5 * E1), q=-20), "refuted")
        self.assertEqual(J(series(src=lambda dt: flux(17) if dt > -12 else 0.0), q=-20), "confirmed")
    def test_false_alarms(self):
        v = [J(series(spread=1.5, seed=s)) for s in range(300)]; self.assertLessEqual(sum(x != "refuted" for x in v), 3, v)
    def test_faintest_flash_is_rarely_refuted(self):
        for T in (17.0, 17.8, 18.2):
            v = [J(ev.with_flash(series(seed=s), T0, T), T) for s in range(200)]; self.assertLessEqual(v.count("refuted"), 10, T)

AH = "###MJD m dm uJy duJy F err chi/N RA Dec x y maj min phi apfit mag5sig Sky Obs"
def aline(o, chi=1.0, x=5000): return "%.6f 19 0.1 %.3f %.3f %s 0 %.2f 10.0 -10.0 %d 5000 2.5 2.4 10.0 -0.4 19.3 20.5 02a" % (o["mjd"], o["f"], o["e"], o["filt"], chi, x)
COL = ("index field ccdid qid filter pid infobitssci sciinpseeing scibckgnd scisigpix zpmaginpsci zpmaginpsciunc zpmaginpscirms clrcoeff clrcoeffunc ncalmatches exptime adpctdif1 adpctdif2 diffmaglim zpdiff programid jd rfid "
       "forcediffimflux forcediffimfluxunc forcediffimsnr forcediffimchisq forcediffimfluxap forcediffimfluxuncap forcediffimsnrap aperturecorr dnearestrefsrc nearestrefmag nearestrefmagunc nearestrefchi nearestrefsharp refjdstart refjdend procstatus").split()
def zline(**k):
    d = dict.fromkeys(COL, "1"); d.update(filter="ZTF_r", infobitssci="0", scisigpix="8", zpdiff="26.3", jd="2459200.8", forcediffimflux="500", forcediffimfluxunc="20", procstatus="0"); d.update(k); return " ".join(d[c] for c in COL)

class Files(unittest.TestCase):
    def setUp(self): self.d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.d)
    def put(self, text):
        return put(os.path.join(self.d, "f.txt"), text)
    def test_atlas(self):
        o = series()[0]; r = ev.atlas(self.put("\n".join([AH, aline(o), aline(o, chi=4), aline(o, x=20)]))); self.assertEqual([x["bad"] for x in r], ["", "chi2", "chip edge"])
        with self.assertRaises(SystemExit): ev.atlas(self.put("<html>error</html>\nx y"))
    def test_ztf(self):
        body = "\n".join([zline(), zline(procstatus="56"), zline(procstatus="57"), zline(forcediffimflux="null"), zline(forcediffimflux="-99999", forcediffimfluxunc="-99999"), zline(scisigpix="40"), zline(zpdiff="25.3", forcediffimflux=str(500 / 10 ** 0.4))])
        plain = ", ".join(COL); wrapped = ", ".join(COL[:20]) + ",\n" + ", ".join(COL[20:])
        for head in (plain, "# " + plain, wrapped):
            r = ev.ztf(self.put("# text\n# index = number\n" + head + "\n" + body)); self.assertEqual([x["bad"] for x in r], ["", "processing status", "", "background noise", ""]); self.assertAlmostEqual(r[0]["f"], r[-1]["f"], 3)
        with self.assertRaises(SystemExit): ev.ztf(self.put("# nothing\n" + body))

class Answer:
    def __init__(s, code=200, js=None, text="", headers=None): s.status_code, s.js, s.text, s.headers = code, js, text, headers or {}
    def json(s): return s.js
class Queries(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.d)
        self.rq = types.ModuleType("requests"); self.rq.RequestException = type("RequestException", (Exception,), {})
        old = sys.modules.get("requests"); sys.modules["requests"] = self.rq
        self.addCleanup(lambda: sys.modules.__setitem__("requests", old) if old else sys.modules.pop("requests", None))
    def atlas(self, answers, name="A"):
        q = load("query_atlas"); q.OUT = self.d; self.slept = []; q.time = types.SimpleNamespace(sleep=self.slept.append, time=lambda: 0); it = iter(answers)
        def request(*a, **k):
            x = next(it)
            if isinstance(x, Exception): raise x
            return x
        self.rq.request = request; r = dict(name=name, ra_deg="1", dec_deg="2", mjd_min="3", mjd_max="4")
        with contextlib.redirect_stdout(io.StringIO()): m = q.one(r, {})
        return m, sorted(os.listdir(self.d))
    def test_atlas_good(self):
        a = [Answer(429, headers={"Retry-After": "7"}), Answer(201, {"url": "t"}), Answer(502, text="<html>"), self.rq.RequestException("x"), Answer(200, {"finishtimestamp": None}), Answer(200, {"finishtimestamp": 1, "result_url": "r"}), Answer(text=AH + "\n" + aline(series()[0]))]
        self.assertEqual(self.atlas(a), ("saved, 1 measurements", ["A.txt"])); self.assertEqual(self.slept[0], 7)
    def test_atlas_error_page_is_not_saved_as_data(self):
        self.assertEqual(self.atlas([Answer(201, {"url": "t"}), Answer(200, {"finishtimestamp": 1, "result_url": "r"}), Answer(404, text="<html>")])[1], ["A.failed", "A.pending"])
    def test_atlas_error_message(self): self.assertEqual(self.atlas([Answer(201, {"url": "t"}), Answer(200, {"finishtimestamp": 1, "error_msg": "bad"})])[1], ["A.failed"])
    def test_atlas_empty(self): self.assertEqual(self.atlas([Answer(201, {"url": "t"}), Answer(200, {"finishtimestamp": 1, "result_url": "r"}), Answer(text=AH + "\n")])[1], ["A.empty"])
    def test_ztf_keeps_no_password(self):
        import unittest.mock as mock
        q = load("query_ztf"); q.H = self.d; q.OUT = os.path.join(self.d, "z"); q.ANS = os.path.join(q.OUT, "answers"); q.PAUSE_S = 0; q.P["frozen_on_points_and_atlas"] = "2027-01-01"
        with open(os.path.join(self.d, "targets.csv"), "w") as f: f.write("name,kind,ztf,ra_deg,dec_deg,mjd_min,mjd_max\nA,event,yes,1,2,3,4\n")
        self.rq.get = lambda *a, **k: Answer(text="<b>Error</b> for a%40b.c with se&amp;cret"); out = io.StringIO()
        with mock.patch.dict(os.environ, ZTF_EMAIL="a@b.c", ZTF_USERPASS="se&cret", ZTF_HTTP_USER="uuu", ZTF_HTTP_PASS="ppp"), mock.patch.object(sys, "argv", ["q"]), contextlib.redirect_stdout(out): q.main()
        with open(os.path.join(q.ANS, "A.txt")) as f: t = f.read()
        self.assertNotIn("cret", t + out.getvalue()); self.assertNotIn("%40", t); self.assertIn("CHECK", out.getvalue())

class Lock(unittest.TestCase):
    """No event is asked before its rules are frozen."""
    def test_lock(self):
        from unittest import mock
        with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f: n = sum(r["kind"] == "positive" and r["query"] == "yes" for r in csv.DictReader(f))
        q = load("query_atlas"); q.P["frozen_on_points_and_atlas"] = None; seen = []; q.token = lambda: "x"; q.one = lambda r, h: seen.append(r["kind"]) or "x"; q.OUT = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, q.OUT); out = io.StringIO()
        for a in (["q"], ["q", "event"], ["q", "offset"]):
            with mock.patch.object(sys, "argv", a), contextlib.redirect_stdout(out): q.main()
        self.assertEqual(seen, ["positive"] * n); self.assertIn("locked", out.getvalue()); i = load("query_ztf_images"); i.P["frozen_on"] = None; i.fetch = lambda name, *a: seen.append(name) or 0; seen.clear()
        for a in (["q"], ["q", "event"]):
            with mock.patch.object(sys, "argv", a), contextlib.redirect_stdout(out): i.main()
        self.assertEqual(seen, ["SN2020cxd", "SN2022npv", "SN2024jgr"]); i.P["frozen_on"] = "2027-01-01"; seen.clear()
        with mock.patch.object(sys, "argv", ["q", "event"]), contextlib.redirect_stdout(out): i.main()
        self.assertEqual(len(seen), 9); self.assertTrue(all(x.startswith("J") for x in seen))

class Pipeline(unittest.TestCase):
    """Whole run in a temporary copy: files in the services' formats, all controls, one event with a flash."""
    def test_run(self):
        d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, d)
        for f in ("evaluate.py", "make_targets.py", "prereg.json", "open_events.csv"): shutil.copy(os.path.join(H, f), d)
        run = lambda s: subprocess.run([sys.executable, os.path.join(d, s)], capture_output=True, text=True, check=True).stdout
        run("make_targets.py"); os.makedirs(os.path.join(d, "data", "atlas")); os.makedirs(os.path.join(d, "data", "ztf"))
        with open(os.path.join(d, "targets.csv"), encoding="utf-8") as f: T = [r for r in csv.DictReader(f) if r["query"] == "yes"]
        def fill(kinds):
            for i, r in enumerate(T):
                if r["kind"] not in kinds: continue
                t = float(r["peak_mjd"]); m = float(r["T_peak"]); src = (lambda dt: flux(m) if dt > -2 else 0.0) if r["kind"] == "positive" else flash(m) if r["name"] == "J1919+4131" else (lambda dt: 0.0)
                S = [dict(o, mjd=o["mjd"] - T0 + t) for o in series(src=src, seed=i)]; put(os.path.join(d, "data", "atlas", r["name"] + ".txt"), "\n".join([AH] + [aline(o) for o in S]))
                if r["ztf"] == "yes":
                    k = 10 ** (0.4 * (26.3 - 23.9)); S = [dict(o, mjd=o["mjd"] - T0 + t) for o in series(Z, src, 1, "r", seed=1000 + i)]
                    put(os.path.join(d, "data", "ztf", r["name"] + ".txt"), "\n".join([", ".join(COL)] + [zline(jd="%.6f" % (o["mjd"] + 2400000.5), forcediffimflux="%.3f" % (o["f"] * k), forcediffimfluxunc="%.3f" % (o["e"] * k)) for o in S]))
        def table(fn):
            with open(os.path.join(d, fn), encoding="utf-8") as f: return {r["name"]: r for r in csv.DictReader(f)}
        fill(("positive",)); o = run("evaluate.py"); self.assertIn("confirmed: 3 of 3", o); self.assertIn("offset positions incomplete", o); self.assertNotIn("WARNING", o)
        fill(("event", "offset")); o = run("evaluate.py"); V = table("verdicts.csv"); self.assertNotIn("STOP", o); self.assertIn("WARNING", o)
        self.assertEqual(V["J1919+4131"]["verdict"], "confirmed"); self.assertEqual(V["J1250-1429"]["verdict"], "dark at the listed point"); self.assertEqual(V["J0111-7114"]["verdict"], "not testable"); self.assertEqual(V["J1919+4131"]["controls"], "ok")
        self.assertEqual(sum(r["verdict"] == "confirmed" for r in V.values()), 4)
if __name__ == "__main__": unittest.main()
