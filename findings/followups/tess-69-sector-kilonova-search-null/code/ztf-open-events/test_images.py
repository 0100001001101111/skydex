"""Tests of the image search with artificial ZTF images and imitated archive answers.  Sends nothing to any service.
Needs: numpy, astropy, requests.   Run:  python test_images.py"""
import collections, contextlib, csv, email.utils, http.server, io, math, os, shutil, tempfile, threading, time, types, unittest
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import evaluate as ev, query_ztf_images as qi, search_images as si
RA, DEC, T0, ZP = 180.0, 40.0, 59200.0, 26.3
PIX, N = 1.01, 297; y, x = np.mgrid[-12:13, -12:13]; PSF = np.exp(-(x ** 2 + y ** 2) / (2 * 0.9 ** 2)); PSF /= PSF.sum()

def header(ra=RA, dec=DEC):
    w = WCS(naxis=2); w.wcs.ctype = ["RA---TAN", "DEC--TAN"]; w.wcs.crval = [ra, dec]; w.wcs.crpix = [N / 2, N / 2]; w.wcs.cdelt = [-PIX / 3600, PIX / 3600]; h = w.to_header(); h["MAGZP"] = ZP; return h

def image(R, sources, limit, ra=RA, dec=DEC, level=0.0):
    """sources: (east, north, flux in microjansky).  limit: 5-sigma magnitude of a point source."""
    k = 10 ** (0.4 * (ZP - ev.ZP)); s = ev.flux(limit) * k / 5 * math.sqrt((PSF ** 2).sum()); d = R.normal(level, s, (N, N)); w = WCS(header(ra, dec)); jj, ii = np.mgrid[0:N, 0:N]
    for e, n, f in sources:
        if f: px, py = w.all_world2pix(*si.sky(ra, dec, e, n), 0); d += f * k * np.exp(-((ii - px) ** 2 + (jj - py) ** 2) / (2 * 0.9 ** 2)) / (2 * math.pi * 0.9 ** 2)
    return d

def fill(folder, src, limit=20.6, ra=RA, dec=DEC, t0=T0, seed=1, change=None, per_night=2):
    R = np.random.default_rng(seed); os.makedirs(folder); rows = []
    for d in range(-60, 61, 3):
        for q in range(per_night):
            dt = d + 0.4 + 0.05 * q; im = image(R, src(dt), limit, ra, dec, level=3.0)
            if change: im = change(im, dt)
            name = "e%d_%d" % (d + 60, q); fits.PrimaryHDU(im.astype("float32"), header(ra, dec)).writeto(os.path.join(folder, name + "_diff.fits")); fits.PrimaryHDU(PSF).writeto(os.path.join(folder, name + "_psf.fits"))
            rows.append(dict(field=500, ccdid=1, qid=1, filtercode="zr", imgtypecode="o", obsjd="%.5f" % (t0 + dt + 2400000.5), filefracday="1", infobits="0", file=name, state="ok"))
    with open(os.path.join(folder, "index.csv"), "w", newline="") as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def flash(e, n, mag, tau=1.09): return lambda dt: [(e, n, ev.flux(mag) * math.exp(-dt / tau) if dt >= 0 else 0.0)]

class Search(unittest.TestCase):
    def run_one(self, src, T=17.5, quiet=None, **k):
        d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, d); old = qi.OUT; qi.OUT = d
        try: fill(os.path.join(d, "A"), src, **k); X, D = si.read("A", RA, DEC, {"": (0, 0)}); return si.judge(X, *D[""], T0, T, quiet)
        finally: qi.OUT = old
    def test_flux_scale(self):
        d = image(np.random.default_rng(3), [(5, -7, 100.0)], 22.0, level=50.0); f, e = si.flux_map(d, PSF); x, y = WCS(header()).all_world2pix(*si.sky(RA, DEC, 5, -7), 0)
        c = 10 ** (-0.4 * (ZP - ev.ZP)); g = np.linspace(-1, 1, 21); v = max(float(si.sample(f, np.array([x + a]), np.array([y + b]))[0]) for a in g for b in g) * c
        self.assertAlmostEqual(v / 100.0, 1.0, delta=0.12); self.assertAlmostEqual(5 * np.nanmedian(e) * c / ev.flux(22.0), 1.0, delta=0.15)
    def test_empty(self): J = self.run_one(lambda dt: []); self.assertEqual(J["verdict"], "refuted"); self.assertLess(J["false"], 0.02)
    def test_empty_but_shallow(self): self.assertEqual(self.run_one(lambda dt: [], T=19.0)["verdict"], "not testable")
    def test_flash_far_from_the_listed_place(self):
        J = self.run_one(flash(-14, 25, 18.0)); self.assertEqual(J["verdict"], "confirmed"); s = J["sources"][0]; self.assertLess(math.hypot(s["dx"] + 14, s["dy"] - 25), 1.0)
    def test_faintest_expected_flash_is_never_refuted(self):
        for k in range(6): self.assertNotEqual(self.run_one(flash(10, 10 + k, 18.0), T=17.5, seed=k)["verdict"], "refuted")
    def test_flash_with_one_exposure_per_night(self): self.assertNotEqual(self.run_one(flash(9, 9, 18.0), per_night=1)["verdict"], "refuted")
    def test_variable_star(self): self.assertEqual(self.run_one(lambda dt: [(20, 5, 150.0 if abs(dt) % 20 < 4 else 0.0)])["verdict"], "variable source in the area")
    def test_flash_beside_a_variable_star(self): self.assertEqual(self.run_one(lambda dt: [(20, 5, 150.0 if abs(dt) % 20 < 4 else 0.0)] + flash(-15, -5, 18.0)(dt))["verdict"], "confirmed")
    def test_constant_residual_of_a_galaxy(self): self.assertEqual(self.run_one(lambda dt: [(0, 0, 200.0)])["verdict"], "refuted")
    def test_moving_object(self): self.assertNotIn(self.run_one(lambda dt: [(-20 + (dt - 0.4) * 600, 0, 200.0)] if 0 < dt < 1 else [])["verdict"], ("confirmed", "refuted"))
    def test_half_the_area_missing(self):
        def cut(im, dt): im = im.copy(); im[:, :150] = np.nan; return im
        J = self.run_one(lambda dt: [], change=cut); self.assertEqual(J["verdict"], "not testable"); self.assertLess(J["area"], 0.6)
    def test_supernova_as_control(self): self.assertEqual(self.run_one(lambda dt: [(4, -6, ev.flux(18.0) if dt > -12 else 0.0)], T=18.0, quiet=-20)["verdict"], "confirmed")

class Answer:
    def __init__(s, code=200, text="", content=b"", headers=None): s.status_code, s.text, s.content, s.headers = code, text, content, headers or {}
def packed(d, h, compress=False):
    b = io.BytesIO(); (fits.HDUList([fits.PrimaryHDU(), fits.CompImageHDU(d, h)]) if compress else fits.HDUList([fits.PrimaryHDU(d, h)])).writeto(b); return b.getvalue()

class Fill(unittest.TestCase):
    """Parts without data in real ZTF difference images: a nearly constant number, often thousands below zero."""
    def make(self, seed, rows, level=-8000.0):
        r = np.random.default_rng(seed); d = image(r, [(0, -20, 900.0)], 21); d[rows:] = level + r.normal(0, 0.3, d[rows:].shape); return d
    def test_filled_part_is_removed_and_the_rest_unchanged(self):
        for rows in (60, 150, 250):                                    # also when most of the image is filled
            d = self.make(rows, rows); q = si.without_fill(d, fits.Header()); ok = np.isfinite(q)
            self.assertFalse(ok[rows - 1:].any()); self.assertGreater(ok[:rows - 8].mean(), 0.99); np.testing.assert_array_equal(q[ok], d[ok])
        d = self.make(1, 10 ** 6); self.assertGreater(np.isfinite(si.without_fill(d, fits.Header())).mean(), 0.99)
        d[80:95, :2] = -8000; self.assertFalse((np.nan_to_num(si.without_fill(d, fits.Header())) < -5000).any())      # narrow strip at the border
    def test_noise_comes_from_the_real_part(self):
        whole = self.make(3, 10 ** 6); part = whole.copy(); part[100:] = -8000 + np.random.default_rng(1).normal(0, 0.3, part[100:].shape)
        f, e = si.flux_map(si.without_fill(whole, fits.Header()), PSF); g, h = si.flux_map(si.without_fill(part, fits.Header()), PSF); ok = np.isfinite(g)
        self.assertFalse(ok[100:].any()); self.assertGreater(ok[:90].mean(), 0.8); self.assertAlmostEqual(np.nanmedian(h) / np.nanmedian(e), 1, delta=0.15); self.assertLess(np.nanmax(np.abs((g - f)[20:80, 20:-20])), 0.5 * np.nanmedian(e))

class Archive(unittest.TestCase):
    M = dict(field="535", ccdid="11", qid="3", filtercode="zr", imgtypecode="o", obsjd="2458220", filefracday="20180411467847", infobits="0")
    def setUp(self): self.d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.d); self.old = qi.get; self.addCleanup(lambda: setattr(qi, "get", self.old)); qi.HOW.update(cutout=0, part=0); self.slept = []; nap = qi.sleep; qi.sleep = self.slept.append; self.addCleanup(lambda: setattr(qi, "sleep", nap))
    def test_address(self): self.assertEqual(qi.address(self.M), qi.DATA + "/2018/0411/467847/ztf_20180411467847_000535_zr_c11_o_q3")
    def test_all_ways_of_loading_agree(self):
        d = image(np.random.default_rng(1), [(6, 8, 400.0)], 21).astype("float32"); h = header(); m = 1200; big = np.random.default_rng(2).normal(0, 9, (N + 2 * m, N + 2 * m)).astype("float32"); big[m:-m, m:-m] = d
        H2 = h.copy(); H2["CRPIX1"] += m; H2["CRPIX2"] += m; whole = packed(big, H2, True); small = packed(d, h, True); got = []
        for mode in ("cutout", "whole image instead of a cutout", "part", "range ignored", "whole"):
            qi.HOW.update(cutout=0, part=0); sent = []
            def get(url, params=None, headers=None, **k):
                if "psf" in url: return Answer(content=packed(PSF, None))
                if params: a = Answer(content=small) if mode == "cutout" else Answer(content=whole) if mode.startswith("whole image") else Answer(500, "no")
                elif headers and mode == "part": i, j = map(int, headers["Range"][6:].split("-")); a = Answer(206, content=whole[i:j + 1], headers={"Content-Range": "bytes %d-%d/%d" % (i, j, len(whole))})
                elif headers and mode == "whole": a = Answer(416)
                else: a = Answer(content=whole)
                sent.append(len(a.content)); return a
            qi.get = get; f = os.path.join(self.d, mode); os.makedirs(f); self.assertEqual(qi.load(self.M, RA, DEC, f), "ok", mode)
            if mode == "part": self.assertLess(sum(sent), len(whole) / 2)
            with fits.open(os.path.join(f, [n for n in os.listdir(f) if "diff" in n][0])) as a: self.assertLess(max(a[0].shape), 310); fm, _ = si.flux_map(np.array(a[0].data, float), PSF); px, py = WCS(a[0].header).all_world2pix(*si.sky(RA, DEC, 6, 8), 0); got.append(float(si.sample(fm, np.array([px]), np.array([py]))[0]))
        for v in got: self.assertAlmostEqual(v / got[0], 1, delta=0.03)
    def test_place_outside(self):
        qi.get = lambda *a, **k: Answer(content=packed(np.zeros((900, 900), "float32"), header(RA + 1), True)); self.assertEqual(qi.load(self.M, RA, DEC, self.d), "place not on the image")
    def place(self, n):
        """A place with n exposures and an artificial archive in front of it."""
        old = qi.OUT, qi.exposures; self.addCleanup(lambda: (setattr(qi, "OUT", old[0]), setattr(qi, "exposures", old[1]))); qi.OUT = self.d; ms = [dict(self.M, field=str(500 + i)) for i in range(n)]; qi.exposures = lambda *a: ms
        return packed(np.zeros((60, 60), "float32"), header())
    def log(self, name="A"):
        with open(os.path.join(self.d, name, "attempts.csv"), encoding="utf-8") as f: return collections.Counter(r["kind"] for r in csv.DictReader(f))
    def test_many_hanging_images_in_a_working_archive(self):
        """Half of the images never come: all others are loaded, each hanging one is asked twice and noted as hanging."""
        d = self.place(120); seen = collections.Counter()
        def get(url, **k):
            f = int(url.split("_")[2]); seen[f] += 1
            if f >= 560 or f == 503: raise qi.Unavailable()                                        # 60 in a row at the end, one early
            return Answer(content=packed(PSF, None) if "psf" in url else d)
        qi.get = get
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(qi.fetch("A", RA, DEC, 0, 1), 61)
        self.assertEqual({seen[f] for f in range(560, 620)}, {2}); self.assertAlmostEqual(si.missing("A"), 61 / 120); self.assertEqual(self.log(), {"hang": 122}); order = []
        qi.get = lambda url, **k: (order.append(url), Answer(content=packed(PSF, None) if "psf" in url else d))[1]
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(qi.fetch("A", RA, DEC, 0, 1), 0)
        self.assertEqual(len(order), 122); self.assertEqual(si.missing("A"), 0)                    # the second run asks only for the rest
    def test_archive_goes_down(self):
        """Timeouts while not even a known image comes say nothing about the images and must not count."""
        d = self.place(60); n = []
        def get(url, **k):
            n.append(1)
            if len(n) > 20: raise qi.Unavailable()
            return Answer(content=packed(PSF, None) if "psf" in url else d)
        qi.get = get
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(qi.Hangs): qi.fetch("A", RA, DEC, 0, 1)
        self.assertEqual(self.log(), {"outage": 6}); self.assertEqual(len(n), 20 + 6 + 3); self.assertGreaterEqual(sum(self.slept), 420)
    def test_nothing_ever_came(self):
        self.place(60); n = []; qi.get = lambda *a, **k: (n.append(1), (_ for _ in ()).throw(qi.Unavailable()))[1]
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(qi.Hangs): qi.fetch("A", RA, DEC, 0, 1)
        self.assertEqual(len(n), 18); self.assertEqual(self.log(), {"outage": 18}); self.assertEqual(si.missing("A"), 1.0)
    def test_stopped_by_hand(self):
        d = self.place(10); n = []
        def get(url, **k):
            n.append(1)
            if len(n) > 6: raise KeyboardInterrupt
            if len(n) > 4: raise qi.Unavailable()
            return Answer(content=packed(PSF, None) if "psf" in url else d)
        qi.get = get
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(KeyboardInterrupt): qi.fetch("A", RA, DEC, 0, 1)
        self.assertEqual(self.log(), {"unproven": 2})
    def test_one_hanging_place_does_not_stop_the_next(self):
        old = qi.centres, qi.fetch, qi.sys.argv; self.addCleanup(lambda: (setattr(qi, "centres", old[0]), setattr(qi, "fetch", old[1]), setattr(qi.sys, "argv", old[2]))); qi.sys.argv = ["q"]; seen = []
        qi.centres = lambda: [(n, "positive", 1, 2, 0, 120) for n in "abcde"]
        def fetch(name, *a):
            seen.append(name)
            if name in hang: raise qi.Hangs("18 images in a row did not come.")
            return 0
        qi.fetch = fetch; o = io.StringIO(); hang = "ac"
        with contextlib.redirect_stdout(o): qi.main()
        self.assertEqual("".join(seen), "abcde"); self.assertIn("Not finished: a, c", o.getvalue()); hang = "bc"; seen.clear()
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit): qi.main()
        self.assertEqual("".join(seen), "abc")
    def test_server_that_refuses(self):
        """A real local server that answers 503 to parallel or too fast requests, cuts some connections and lets some images hang."""
        d = self.place(24); psf = packed(PSF, None); T = {"now": 0.0, "ok_at": 0.0}; L = threading.Lock(); C = collections.Counter(); hung = threading.Event(); need = [3.0]
        class H(http.server.BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"
            def log_message(self, *a): pass
            def do_GET(self):
                if not L.acquire(blocking=False): C["parallel"] += 1; self.send_error(503); return
                stuck = False
                try:
                    f = int(self.path.split("_")[2])
                    if T["now"] < T["ok_at"] or need[0] > 1e8:                                     # too early: refused at once, and the ban starts again
                        C["refused"] += 1; T["ok_at"] = T["now"] + 90; self.send_response(503); self.send_header("Retry-After", "90"); self.send_header("Content-Length", "0"); self.end_headers(); return
                    if f == 510 and C["cut"] < 1: C["cut"] += 1; self.close_connection = True; return
                    if f == 505: C["hang"] += 1; stuck = True
                    if stuck: return
                    T["ok_at"] = T["now"] + (need[0] if C["ok"] == 20 else 0); C["ok"] += 1; b = psf if "psf" in self.path else d
                    self.send_response(200); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
                finally:
                    L.release()
                    if stuck: hung.wait(1.5); self.close_connection = True
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start(); old = qi.DATA, qi.PATIENCE; qi.DATA = "http://127.0.0.1:%d" % srv.server_port; qi.PATIENCE = (0.4, 0.4); qi.SESSION.clear(); env = os.environ.get("NO_PROXY"); os.environ["NO_PROXY"] = "127.0.0.1"
        def nap(s): T["now"] += s; self.slept.append(s)
        qi.sleep = nap
        try:
            o = io.StringIO()
            with contextlib.redirect_stdout(o): left = qi.fetch("A", RA, DEC, 0, 1)
            o = o.getvalue(); self.assertEqual(left, 1); self.assertEqual(C["parallel"], 0); self.assertEqual(C["refused"], 1); self.assertGreaterEqual(C["hang"], 2); self.assertIn(90, self.slept)      # waited as long as asked
            self.assertIn("HTTP 503, Retry-After 90: 1", o); self.assertIn("timeout: 2", o); self.assertIn("ConnectionError", o)
            need[0] = 1e9; C["ok"] = 20; T["ok_at"] = 1e12; shutil.rmtree(os.path.join(self.d, "A")); C["refused"] = 0; self.slept.clear()                                                       # now it refuses everything
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(qi.Stop): qi.fetch("A", RA, DEC, 0, 1)
            self.assertEqual(C["refused"], len(qi.REFUSED_WAIT) + 1); self.assertGreaterEqual(sum(self.slept), sum(qi.REFUSED_WAIT)); self.assertEqual(si.missing("A"), 1.0)
        finally:
            hung.set(); srv.shutdown(); srv.server_close(); qi.DATA, qi.PATIENCE = old; qi.SESSION.clear()
            if env is None: del os.environ["NO_PROXY"]
            else: os.environ["NO_PROXY"] = env
    def test_retry_after(self):
        self.assertEqual(qi.retry_after("120"), 120); self.assertEqual(qi.retry_after(None), 0); self.assertEqual(qi.retry_after("soon"), 0); self.assertAlmostEqual(qi.retry_after(email.utils.formatdate(time.time() + 300, usegmt=True)), 300, delta=3)
    def test_older_exposures_for_the_baseline(self):
        t0 = 58846.0; m = lambda d, f="zr", field="841", bits="0": dict(self.M, obsjd=str(t0 + d + 2400000.5), filtercode=f, field=field, infobits=bits); old = [m(-61 - 3 * k) for k in range(60)] + [m(-61.5, bits="33554432")]
        few = [m(d) for d in (-50, -40, -30, -10, 0.5, 3, 30, 40)]; other = [m(-30, "zg"), m(-70, "zg"), m(30, "zr", "900"), m(-80, "zr", "900")]
        with contextlib.redirect_stdout(io.StringIO()): R = qi.with_earlier(few + other + old, t0 - 60, t0, -20)
        day = [float(x["obsjd"]) - 2400000.5 - t0 for x in R]; extra = [d for d in day if d < -60]
        self.assertEqual(len(R), len(few) + 2 + 17); self.assertAlmostEqual(min(extra), -61 - 48); self.assertNotIn(-61.5, extra)     # only the reference with exposures in the window, latest ones first
        enough = [m(-50 + k) for k in range(12)] + [m(1)]
        self.assertEqual(len(qi.with_earlier(enough + old, t0 - 60, t0, -20)), 13)
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(len(qi.with_earlier([m(d) for d in (1, *range(21, 31))] + old, t0 - 60, t0, None)), 11)     # events: also quiet after day 20
    def test_states(self):
        for code, s in ((401, "not public"), (404, "no difference image")): qi.get = lambda *a, code=code, **k: Answer(code); self.assertEqual(qi.load(self.M, RA, DEC, self.d), s)
        qi.get = lambda *a, **k: Answer(200, "<html>error</html>")
        with self.assertRaises(SystemExit): qi.exposures(1, 2, 3, 4)

class Run(unittest.TestCase):
    """Whole run: all ZTF controls (at their real distance from the listed place) and one empty event."""
    def test_run(self):
        d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, d); old = qi.OUT, si.H, ev.H; qi.OUT = d; ev.H = d; ctl = {c["name"]: c for c in ev.P["positive_controls"]}
        try:
            for i, (name, kind, ra, dec, a, b) in enumerate(qi.centres()):
                if kind == "event" and name != "J1919+4131": continue
                t0 = (a + b) / 2; src = lambda dt: []
                if kind == "positive":
                    c = ctl[name]; e, n = (c["ra_published"] - ra) * 3600 * math.cos(math.radians(dec)), (c["dec_published"] - dec) * 3600; q = c["quiet_until_days"]; src = lambda dt, e=e, n=n, q=q: [(e, n, ev.flux(18.0) if dt > q + 1 else 0.0)]
                fill(os.path.join(d, name), src, ra=ra, dec=dec, t0=t0, seed=10 + i)
            o = io.StringIO()
            with contextlib.redirect_stdout(o): si.main()
            o = o.getvalue(); self.assertIn("positive controls confirmed: 3 of 3", o); self.assertIn("offset fields confirmed: 0 of 16", o); self.assertNotIn("STOP", o); self.assertIn("WARNING", o)
            with open(os.path.join(d, "area_verdicts.csv"), encoding="utf-8") as f: V = {r["name"]: r for r in csv.DictReader(f)}
            self.assertEqual(V["J1919+4131"]["verdict"], "refuted"); self.assertEqual(V["J1919+4131"]["controls"], "ok")
        finally: qi.OUT, si.H, ev.H = old
class Shape(unittest.TestCase):
    """Real light has the shape of the point-spread function, the remains of a badly subtracted star have not."""
    def test_likeness(self):
        d0 = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, d0); old = qi.OUT; self.addCleanup(lambda: setattr(qi, "OUT", old)); qi.OUT = d0; os.makedirs(os.path.join(d0, "A")); r = np.random.default_rng(5); h = header()
        x, y = (float(v) for v in WCS(h).all_world2pix(*si.sky(RA, DEC, 4, 6), 0)); s1 = np.nanmedian(si.flux_map(image(r, [], 21).astype(float), PSF)[1]) / (10 ** (-0.4 * (h["MAGZP"] - ev.ZP))) ** 0
        def put(n, a): fits.writeto(os.path.join(d0, "A", n + "_diff.fits"), a.astype("float32"), h); fits.writeto(os.path.join(d0, "A", n + "_psf.fits"), PSF.astype("float32"))
        z = 10 ** (-0.4 * (h["MAGZP"] - ev.ZP)); weak = [];
        for k in range(60): put("w%d" % k, image(r, [(4, 6, 6 * s1 * z)], 21)); weak.append(si.likeness("A", ["w%d" % k], *si.sky(RA, DEC, 4, 6)))
        self.assertGreater(np.mean(np.array(weak) >= ev.P["area_search"]["shape_min"]), 0.9)                                                       # faint real light, 6 sigma
        put("s", image(r, [(4, 6, 60 * s1 * z)], 21)); self.assertGreater(si.likeness("A", ["s"], *si.sky(RA, DEC, 4, 6)), 0.95)
        a = image(r, [(4, 6, 60 * s1 * z), (2, 6, -60 * s1 * z)], 21); put("d", a); self.assertLess(si.likeness("A", ["d"], *si.sky(RA, DEC, 5, 6)), 0.75); a = image(r, [(4, 6, 40 * s1 * z), (1, 6, -90 * s1 * z)], 21); put("e", a); self.assertLess(si.likeness("A", ["e"], *si.sky(RA, DEC, 4, 6)), ev.P["area_search"]["shape_min"])

class Gaps(unittest.TestCase):
    """Exposures that never arrive."""
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.d); old = qi.OUT; self.addCleanup(lambda: setattr(qi, "OUT", old)); qi.OUT = self.d
    def write(self, name, t0, tries, day=0.5, more=()):
        f = os.path.join(self.d, name); os.makedirs(f, exist_ok=True); p = os.path.join(f, "index.csv"); rows = []
        if os.path.exists(p):
            with open(p, encoding="utf-8") as h: rows = list(csv.DictReader(h))
        rows.append(dict(field="1", ccdid="1", qid="1", filtercode="zr", imgtypecode="o", obsjd="%.5f" % (t0 + day + 2400000.5), filefracday="1", infobits="0", file="lost", state="not loaded"))
        with open(p, "w", newline="", encoding="utf-8") as h: w = csv.DictWriter(h, list(rows[0])); w.writeheader(); w.writerows(rows)
        with open(os.path.join(f, "attempts.csv"), "w", encoding="utf-8") as h: h.write("file,time_utc,kind,reason\n" + "".join("lost,%s,%s,x\n" % (t, k) for t, k in tries))
    def test_when_an_exposure_is_unavailable(self):
        a, b, c, e = "2026-12-29T17:00:00Z", "2026-12-29T18:00:00Z", "2026-12-30T08:00:00Z", "2026-12-30T01:00:00Z"
        for i, (tries, want) in enumerate((([(a, "hang"), (b, "hang"), (c, "hang")], "unavailable"), ([(a, "hang"), (c, "hang")], "missing"), ([(a, "hang")] * 5, "missing"),
                                           ([(a, "hang"), (b, "hang"), (e, "hang")], "missing"), ([(a, "refused"), (b, "hang"), (c, "hang")], "missing"), ([], "missing"))):
            n = "g%d" % i; self.write(n, 59000.0, tries); G, k = si.gaps(n, 59000.0); self.assertEqual((G[0]["counts_as"], G[0]["in_detection_window"], k), (want, "yes", 1), i); self.assertEqual(si.missing(n), 0.0 if want == "unavailable" else 1.0)
    def test_verdict(self):
        """An empty event is refuted; with an exposure in the window that never came it is not."""
        old = ev.H, qi.centres; self.addCleanup(lambda: (setattr(ev, "H", old[0]), setattr(qi, "centres", old[1]))); ev.H = self.d; c = [x for x in qi.centres() if x[0] == "J1919+4131"]; qi.centres = lambda: c; name, _, ra, dec, a, b = c[0]; t0 = (a + b) / 2
        fill(os.path.join(self.d, name), lambda dt: [], ra=ra, dec=dec, t0=t0, seed=3); never = [("2026-12-29T17:00:00Z", "hang"), ("2026-12-29T18:00:00Z", "hang"), ("2026-12-30T08:00:00Z", "hang")]; got = []
        with open(os.path.join(self.d, name, "index.csv"), encoding="utf-8") as f: clean = f.read()
        for tries, day in ((None, 0), (never, 30), (never, 5), (never[:1], 5)):
            with open(os.path.join(self.d, name, "index.csv"), "w", encoding="utf-8") as f: f.write(clean)
            if tries: self.write(name, t0, tries, day)
            with contextlib.redirect_stdout(io.StringIO()): si.main()
            with open(os.path.join(self.d, "area_verdicts.csv"), encoding="utf-8") as f: got.append(next(r["verdict"] for r in csv.DictReader(f) if r["name"] == name))
        self.assertEqual(got, ["refuted", "refuted", "not testable", "incomplete, load again"])
if __name__ == "__main__": unittest.main()
