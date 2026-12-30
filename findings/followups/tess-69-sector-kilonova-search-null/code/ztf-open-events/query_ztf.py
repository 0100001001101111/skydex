"""Submits ZTF forced-photometry requests for the targets marked ztf=yes in targets.csv.
The service answers by e-mail; save each light-curve file as data/ztf/<name>.txt afterwards.
Needs: pip install requests.

Access (all from environment variables, nothing is stored):
  ZTF_EMAIL, ZTF_USERPASS     your registered e-mail and the password the service sent you
  ZTF_HTTP_USER, ZTF_HTTP_PASS the general access name and password given in the service's documentation

Run:  python query_ztf.py            (all)      python query_ztf.py positive   (one kind)

The service's answers are kept in data/ztf/answers/<name>.txt.  Targets with a kept answer are not
submitted again.  The wording of a refusal is not documented, so READ the printed answers after the
first run; delete an answer file to submit that target again.

NOTE: written from the service's published description and not yet tested against it."""
import csv, html, json, os, re, sys, time
from urllib.parse import quote, quote_plus
import requests
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "data", "ztf"); ANS = os.path.join(OUT, "answers")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prereg.json"), encoding="utf-8") as _f: P = json.load(_f)
URL = "https://ztfweb.ipac.caltech.edu/cgi-bin/requestForcedPhotometry.cgi"
NEED = ("ZTF_EMAIL", "ZTF_USERPASS", "ZTF_HTTP_USER", "ZTF_HTTP_PASS")
PAUSE_S = 5

def plain(text):
    """Page text without markup and without the access data, in case the service repeats them."""
    t = html.unescape(re.sub(r"<[^>]*>", " ", text))
    for k in NEED:
        for v in {os.environ[k], quote(os.environ[k], safe=""), quote_plus(os.environ[k])}: t = t.replace(v, "[%s]" % k)
    return " ".join(t.split())

def main():
    miss = [k for k in NEED if not os.environ.get(k)]
    if miss: sys.exit("Set these environment variables first: " + ", ".join(miss))
    only = sys.argv[1] if len(sys.argv) > 1 else None
    os.makedirs(ANS, exist_ok=True)
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["ztf"] == "yes" and (not only or r["kind"] == only)]
    if not P["frozen_on_points_and_atlas"] and any(r["kind"] != "positive" for r in rows):
        rows = [r for r in rows if r["kind"] == "positive"]; print("Events are locked until frozen_on_points_and_atlas is set in prereg.json. Only the controls are asked.")
    for r in rows:
        keep = os.path.join(ANS, r["name"] + ".txt")
        if os.path.exists(keep) or os.path.exists(os.path.join(OUT, r["name"] + ".txt")): print("have", r["name"]); continue
        try:
            q = requests.get(URL, auth=(os.environ["ZTF_HTTP_USER"], os.environ["ZTF_HTTP_PASS"]), timeout=120,
                             params={"ra": r["ra_deg"], "dec": r["dec_deg"], "jdstart": "%.3f" % (float(r["mjd_min"]) + 2400000.5),
                                     "jdend": "%.3f" % (float(r["mjd_max"]) + 2400000.5), "email": os.environ["ZTF_EMAIL"], "userpass": os.environ["ZTF_USERPASS"]})
        except requests.RequestException as e:
            sys.exit("%s: no connection (%s)" % (r["name"], type(e).__name__))      # the full message would contain the password
        text = plain(q.text)
        if q.status_code != 200: sys.exit("%s: HTTP %d %s" % (r["name"], q.status_code, text[:200]))
        with open(keep, "w", encoding="utf-8") as f: f.write(text)
        warn = "  <-- CHECK" if re.search(r"error|invalid|denied|fail|exceed|unknown|not ", text, re.I) or not text else ""
        print(r["name"], "answer:", text[:160] + warn, flush=True); time.sleep(PAUSE_S)
    print("Done. Save each light curve from the e-mails as data/ztf/<name>.txt")
if __name__ == "__main__": main()
