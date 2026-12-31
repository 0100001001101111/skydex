"""Tests without network: python3 test_atlas.py   (the server is imitated after the public source of the ATLAS server)"""
import contextlib, csv, http.server, io, json, os, shutil, tempfile, threading, unittest, zipfile
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import convert_atlas as ca, evaluate as ev, freeze_atlas as fr, query_atlas_images as qa, query_ztf_images as qi, search_atlas as sa, search_images as si
HEAD = "###MJD m dm uJy duJy F err chi/N RA Dec x y maj min phi apfit mag5sig Sky Obs\n"
def row(mjd, obs, m5="19.0", err="0"): return "%.5f 20 0.1 10 5 o %s 1 10 20 200 200 3.0 2.5 30 -0.4 %s 20 %s\n" % (mjd, err, m5, obs)

def image(ra, dec, rng, uJy=0.0, r=None, bad=False):
    h = fits.Header(); h["CTYPE1"], h["CTYPE2"] = "RA---TPV", "DEC--TPV"; s = 1.86 / 3600
    for k, v in dict(CRVAL1=ra, CRVAL2=dec, CRPIX1=200, CRPIX2=200, CD1_1=-s, CD1_2=0.0, CD2_1=0.0, CD2_2=s, PV1_1=1.0, A_ORDER=2, A_2_0=1e-7, B_ORDER=2, B_0_2=1e-7, MAGZPT=21.6, EXPTIME=30.0, WPDATE="2018-12-26").items(): h[k] = v
    d = rng.normal(0, 3, (400, 400)); zp = 21.6 + 2.5 * np.log10(30) - 2.5 * np.log10(ca.Q["flux_factor"])
    if uJy: d[199 - 12:199 + 13, 199 - 12:199 + 13] += ca.star(r) * uJy * 10 ** (0.4 * (zp - ev.ZP))
    if bad: d[:, :] = -31415
    f = io.BytesIO(); fits.PrimaryHDU(d.astype("float32"), h).writeto(f); return f.getvalue()

class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.old = [(m, k, getattr(m, k)) for m, k in ((ca, "H"), (ca, "OUT"), (qa, "H"), (qa, "STATE"), (qa, "BASE"), (qa, "sleep"), (qi, "OUT"), (qi, "centres"), (fr, "H"), (sa, "H"), (ev, "H"), (si, "null_count"), (si, "gaps"))]; self.frozen = ev.P["frozen_on"]
        ca.H = qa.H = fr.H = sa.H = ev.H = self.d; ca.OUT = qi.OUT = os.path.join(self.d, "data", "atlas_images"); qa.STATE = os.path.join(self.d, "state.json"); qa.sleep = lambda s: None
    def tearDown(self):
        for m, k, v in self.old: setattr(m, k, v)
        ev.P["frozen_on"] = self.frozen; shutil.rmtree(self.d)
    def quiet(self, f, *a):
        self.out = io.StringIO()
        with contextlib.redirect_stdout(self.out): return f(*a)

class Search(Base):
    def make(self, flash=True, skip=()):
        """Four exposures a night every third day; a flash of 900 uJy from day 0.2."""
        rng = np.random.default_rng(3); T = HEAD; p = os.path.join(self.d, "EV", "job1"); os.makedirs(p); t0 = 59000.0; k = 0
        for day in np.arange(-56.8, 53, 3):
            for j in range(4):
                o = "02a59%03do%04do" % (k, j); k += 1; l = row(t0 + day + j * .01, o); T += l
                if (skip == "core" and 0 < day < 1 and j == 0): continue
                r = dict(zip(HEAD[3:].split(), l.split()))
                with open(os.path.join(p, o + "_diff.fits"), "wb") as f: f.write(image(150.0, 20.0, rng, 900.0 * (flash and 0 < day < 4), r))
        with open(os.path.join(p, "job1.txt"), "w") as f: f.write(T)
        return t0
    def judge(self, t0, T=17.0):
        qi.OUT = ca.OUT; X, D = si.read("EV", 150.0, 20.0, {"": (0, 0)}); si.null_count = sa.null_count
        return si.judge(X, *D[""], t0, T, None, lambda f, x, y: si.likeness("EV", f, *si.sky(150.0, 20.0, x, y)))
    def test_flash_is_found_in_place_with_right_flux(self):
        t0 = self.make(); self.assertEqual(ca.convert("EV", 150.0, 20.0), (148, 148)); r = self.judge(t0); s = r["sources"][0]
        self.assertEqual(r["verdict"], "confirmed"); self.assertLess(np.hypot(s["dx"], s["dy"]), 1.5); self.assertGreater(s["shape"], .9)
        X, D = si.read("EV", 150.0, 20.0, {"": (0, 0)}); gx, gy = si.grid(); i = int(np.argmin(np.hypot(gx, gy))); f = [D[""][0][k, i] for k, x in enumerate(X) if 0 < x["mjd"] - t0 < 4]; self.assertLess(abs(np.mean(f) / 900 - 1), .06)
    def test_nothing_there_is_refuted(self):
        t0 = self.make(False); ca.convert("EV", 150.0, 20.0); r = self.judge(t0); self.assertEqual(r["verdict"], "refuted"); self.assertEqual(r["false"], 0)
    def test_faint_event_is_not_testable(self):
        t0 = self.make(False); ca.convert("EV", 150.0, 20.0); self.assertEqual(self.judge(t0, 20.5)["verdict"], "not testable")
    def test_absent_image_unavailable_only_after_delivery(self):
        t0 = self.make(False, skip="core"); self.assertEqual(ca.convert("EV", 150.0, 20.0), (148, 147)); qi.OUT = ca.OUT; self.assertEqual([g["counts_as"] for g in sa.gaps("EV", t0)[0]], ["missing"])
        qa.save({"EV": {"done": True}}); g = sa.gaps("EV", t0)[0]; self.assertEqual([(x["counts_as"], x["in_detection_window"]) for x in g], [("unavailable", "yes")])
    def test_masked_broken_and_poor_exposures(self):
        p = os.path.join(self.d, "EV"); os.makedirs(p); rng = np.random.default_rng(1)
        with open(os.path.join(p, "job1.txt"), "w") as f: f.write(HEAD + row(59000, "a") + row(59001, "b") + row(59002, "c", "16.5") + row(59003, "d", err="1"))
        for n in "acd":
            with open(os.path.join(p, n + "_diff.fits"), "wb") as f: f.write(image(150., 20., rng, bad=n == "a"))
        with open(os.path.join(p, "b_diff.fits"), "wb") as f: f.write(b"broken")
        self.assertEqual(self.quiet(ca.convert, "EV", 150.0, 20.0)[0], 4); qi.OUT = ca.OUT; self.assertEqual(si.read("EV", 150.0, 20.0, {"": (0, 0)})[0], [])
    def test_star_shape_turns_with_phi(self):
        p = ca.star(dict(maj=4, min=2, phi=0)); q = ca.star(dict(maj=4, min=2, phi=90)); self.assertGreater(p[12, 14], p[14, 12]); np.testing.assert_allclose(p, q.T, atol=1e-12); self.assertAlmostEqual(p.sum(), 1)

class Server(http.server.BaseHTTPRequestHandler):
    log_message = lambda *a: None
    def send(s, code, body=b"", **h):
        s.send_response(code)
        for k, v in h.items(): s.send_header(k.replace("_", "-"), v)
        s.send_header("Content-Length", str(len(body))); s.end_headers(); s.wfile.write(body)
    def js(s, o, code=200, **h): s.send(code, json.dumps(o).encode(), **h)
    def do_POST(s):
        W = s.server.W; W["log"].append("POST " + s.path); s.rfile.read(int(s.headers.get("Content-Length") or 0))
        if s.path == "/queue/":
            if W["throttle"]: W["throttle"] -= 1; return s.js({}, 429, Retry_After="1")
            return s.js({"id": 7}, 201)
        if W["full"]: return s.js({"error": "Delete some"}, 429)
        if W["exists"]: return s.js({}, 409)
        s.send(302, Location="/queue/?newids=8")
    def do_GET(s):
        W = s.server.W; W["log"].append("GET " + s.path); W["n"] += 1; b = "http://127.0.0.1:%d" % s.server.server_port
        if s.path == "/queue/7/": return s.js({"finishtimestamp": "x" if W["n"] > 1 else None, "queuepos": 3, "result_url": b + "/r.txt", "error_msg": None, "imagerequest_task_id": 8})
        if s.path == "/queue/8/": return s.js({"finishtimestamp": "x", "error_msg": W["err"], "result_imagezip_url": b + "/i.zip"})
        if s.path == "/r.txt": return s.send(200, (HEAD + (row(59000, "a") + row(59001, "b") if W["rows"] else "")).encode())
        if W["cut"]: W["cut"] -= 1; return s.send(200, W["zip"][:50])
        s.send(200, W["zip"])
    def do_DELETE(s): s.server.W["log"].append("DELETE " + s.path); s.send(204)

class Query(Base):
    def setUp(self):
        super().setUp(); self.s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Server); z = io.BytesIO()
        with zipfile.ZipFile(z, "w") as f: f.writestr("x/a_diff.fits", b"1"); f.writestr("../../b_diff.fits", b"2"); f.writestr("x/evil.py", b"3")
        self.W = self.s.W = dict(log=[], n=0, throttle=0, full=False, exists=False, err=None, rows=True, cut=0, zip=z.getvalue()); threading.Thread(target=self.s.serve_forever, daemon=True).start(); qa.BASE = "http://127.0.0.1:%d" % self.s.server_port
        ev.P["frozen_on"] = "x"; os.environ["ATLAS_TOKEN"] = "t"; os.environ["NO_PROXY"] = os.environ["no_proxy"] = "127.0.0.1"
        with open(os.path.join(self.d, "targets.csv"), "w") as f: f.write("name,kind,ra_deg,dec_deg,peak_mjd,mjd_min,mjd_max,T_peak\nC,positive,1,2,3,4,5,6\nE1,event,1,2,3,4,5,6\n")
    def tearDown(self): self.s.shutdown(); self.s.server_close(); os.environ.pop("ATLAS_TOKEN"); super().tearDown()
    def count(self, t): return sum(l.startswith(t) for l in self.W["log"])
    def test_whole_way_and_second_run(self):
        self.W.update(throttle=2, cut=1); self.quiet(qa.main); self.assertIn("All images are here", self.out.getvalue()); p = os.path.join(self.d, "E1", "job7"); self.assertEqual(sorted(os.listdir(p)), ["a_diff.fits", "b_diff.fits", "job7.txt"]); self.assertEqual(os.listdir(os.path.join(self.d, "E1")), ["job7"]); self.assertEqual([l for l in self.W["log"] if l[0] == "D"], ["DELETE /queue/8/"])
        n = len(self.W["log"]); self.quiet(qa.main); self.assertEqual(len(self.W["log"]), n)
    def test_locked_before_freeze(self):
        ev.P["frozen_on"] = None
        with self.assertRaises(SystemExit): qa.main()
        self.assertEqual(self.W["log"], [])
    def test_full_queue_stops_and_resumes(self):
        self.W["full"] = True
        with self.assertRaises(SystemExit): self.quiet(qa.main)
        self.W["full"] = False; self.quiet(qa.main); self.assertEqual(self.count("POST /queue/7/"), 2); self.assertEqual(sum(l == "POST /queue/" for l in self.W["log"]), 1)
    def test_existing_request_is_used_and_not_deleted(self): self.W["exists"] = True; self.quiet(qa.main); self.assertIn("All images", self.out.getvalue()); self.assertEqual(self.count("DELETE"), 0)
    def test_error_is_named(self): self.W["err"] = "no space"; self.quiet(qa.main); self.assertIn("Not finished: E1", self.out.getvalue())
    def test_no_exposures(self): self.W["rows"] = False; self.quiet(qa.main); self.assertIn("no exposures", self.out.getvalue()); self.assertEqual(self.count("POST /queue/7/"), 0)

class Freeze(Base):
    def setUp(self):
        super().setUp(); src = os.path.dirname(os.path.abspath(__file__))
        for n in fr.FILES: shutil.copy(os.path.join(src, n), self.d)
        p = os.path.join(self.d, "prereg.json")
        with open(p, encoding="utf-8") as f: q = json.load(f)
        q["frozen_on"] = None
        with open(p, "w", encoding="utf-8") as f: json.dump(q, f, indent=2)
        self.verdicts("confirmed")
    def verdicts(self, v):
        for n in fr.RESULT:
            with open(os.path.join(self.d, n), "w") as f: f.write("name,kind,verdict\nSN2018fpm,positive,confirmed\nSN2019xdf,positive,%s\n" % v)
    def date(self):
        with open(os.path.join(self.d, "prereg.json"), encoding="utf-8") as f: return json.load(f)["frozen_on"]
    def test_freezes_once(self):
        self.quiet(fr.main); self.assertTrue(self.date())
        with self.assertRaises(SystemExit): fr.main()
    def test_refuses_without_controls(self):
        self.verdicts("not testable")
        with self.assertRaises(SystemExit): fr.main()
        self.assertIsNone(self.date())
    def test_refuses_with_event_data(self):
        os.makedirs(os.path.join(self.d, "J1303-4222"))
        with self.assertRaises(SystemExit): fr.main()
        self.assertIsNone(self.date())
if __name__ == "__main__": unittest.main()
