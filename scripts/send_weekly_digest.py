#!/usr/bin/env python3
"""
Send personalized weekly Skydex astronomer digest emails (top 3 submissions/week).

100% GitHub-native + Resend free tier:
  - Reads findings posted in the last N days from `findings/_timestamps.json` + `findings/*.md`.
  - Resolves each finding's Unified Astronomy Thesaurus (UAT) concepts (author `uat:` or inferred)
    and expands UAT parent-child hierarchy via `scripts/uat_vocab.json`.
  - Reads private subscriber list (`subscribers.json`) from `SKYDEX_SUBSCRIBERS_REPO` using
    `SKYDEX_SUBSCRIBERS_TOKEN` (never stored in the public repo).
  - Ranks the top 3 matching submissions per subscriber and sends clean HTML + text emails via Resend
    (`RESEND_API_KEY`) with signed one-click unsubscribe links (`SKYDEX_DIGEST_SECRET`).

Usage:
  python3 scripts/send_weekly_digest.py --dry-run --days 7
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import hmac
import html
import json
import os
import pathlib
import re
import ssl
import sys
import urllib.parse
import urllib.request
from typing import Any

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required (`pip install pyyaml`).", file=sys.stderr)
    sys.exit(2)

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
FINDINGS_DIR = REPO_ROOT / "findings"
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import uat as _uat  # type: ignore[import-not-found]


def build_ancestor_map() -> dict[int, set[int]]:
    vocab = _uat.load_vocab()["by_id"]
    cache: dict[int, set[int]] = {}

    def ancestors(cid: int) -> set[int]:
        if cid in cache:
            return cache[cid]
        seen: set[int] = set()
        stack = list(vocab.get(cid, {}).get("broader") or [])
        while stack:
            cur = stack.pop()
            if cur == cid or cur in seen:
                continue
            seen.add(cur)
            for p in vocab.get(cur, {}).get("broader") or []:
                if p not in seen:
                    stack.append(p)
        cache[cid] = seen
        return seen

    for cid in vocab:
        ancestors(cid)
    return cache


INFER_RULES: list[tuple[int, re.Pattern[str]]] = [
    (1705, re.compile(r"\b(trans[- ]neptunian|tno|tnos|kbo|kbos|kuiper[- ]belt|etno)\b", re.I)),
    (419, re.compile(r"\b(dwarf[- ]planet)\b", re.I)),
    (215, re.compile(r"\b(centaur|centaurs)\b", re.I)),
    (72, re.compile(r"\b(asteroid|asteroids|minor[- ]planet|tracklet|itf)\b", re.I)),
    (162, re.compile(r"\b(black[- ]hole|mass[- ]gap|dark[- ]remnant|dark[- ]companion)\b", re.I)),
    (1108, re.compile(r"\b(neutron[- ]star)\b", re.I)),
    (1799, re.compile(r"\b(white[- ]dwarf|wdj\d+)\b", re.I)),
    (1306, re.compile(r"\b(pulsar|psr\s+j)\b", re.I)),
    (498, re.compile(r"\b(exoplanet|toi[- ]\d|trappist[- ]1|hot[- ]jupiter|planet[- ]candidate)\b", re.I)),
    (27, re.compile(r"\b(roap|przybylski|rapidly[- ]oscillating[- ]ap)\b", re.I)),
    (226, re.compile(r"\b(chemically[- ]peculiar|ap[- ]star|r[- ]?ii|cemp)\b", re.I)),
    (444, re.compile(r"\b(eclipsing[- ]binar|eclipsing[- ]companion|ellipsoidal)\b", re.I)),
    (1557, re.compile(r"\b(spectroscopic[- ]binar|sb2|sb1)\b", re.I)),
    (79, re.compile(r"\b(astrometric[- ]binar|astrometric[- ]orbit)\b", re.I)),
    (185, re.compile(r"\b(brown[- ]dwarf|ultracool|substellar)\b", re.I)),
    (776, re.compile(r"\b(hypervelocity[- ]star)\b", re.I)),
    (1668, re.compile(r"\b(supernova|supernovae|sn[- ]?\d{4}[a-z]+)\b", re.I)),
    (629, re.compile(r"\b(gamma[- ]ray[- ]burst|grb[- ]\d+)\b", re.I)),
    (2008, re.compile(r"\b(fast[- ]radio[- ]burst|frb|radio[- ]transient|radio[- ]brightening)\b", re.I)),
    (1696, re.compile(r"\b(tidal[- ]disruption|tde)\b", re.I)),
    (1643, re.compile(r"\b(strong[- ]lens|strong[- ]gravitational[- ]lens|dspl|einstein[- ]ring|lensed[- ]quasar|lensed[- ]gamma[- ]ray)\b", re.I)),
    (1319, re.compile(r"\b(quasar|qso)\b", re.I)),
    (16, re.compile(r"\b(agn|cl[- ]agn|little[- ]red[- ]dot|lrd|seyfert|nuclear[- ]transient)\b", re.I)),
    (1343, re.compile(r"\b(radio[- ]galax|grg|odd[- ]radio[- ]circle|orc)\b", re.I)),
    (734, re.compile(r"\b(high[- ]redshift|z7[- ]quasar|dropout)\b", re.I)),
    (416, re.compile(r"\b(dwarf[- ]galax|ultrafaint)\b", re.I)),
    (940, re.compile(r"\b(low[- ]surface[- ]brightness|lsb|udg|ultra[- ]diffuse)\b", re.I)),
    (1701, re.compile(r"\b(tidal[- ]shell|tidal[- ]feature|tidal[- ]tail)\b", re.I)),
    (758, re.compile(r"\b(hubble[- ]constant|h0|shoes[- ]cepheid)\b", re.I)),
    (2128, re.compile(r"\b(technosignature|dyson|seti|laser[- ]limit)\b", re.I)),
]


def classify_topic(meta: dict[str, Any]) -> str:
    blob = " | ".join(
        str(meta.get(k) or "") for k in ("kind", "name", "short_description", "subtitle")
    ).lower()
    if meta.get("moving") is True or meta.get("viewer") == "solar-orbit" or re.search(
        r"\b(tno|kbo|kuiper|centaur|asteroid|dwarf[- ]planet|trans[- ]neptunian|comet|minor[- ]planet|tracklet)\b",
        blob,
    ):
        return "solar-system"
    if re.search(r"\b(black[- ]hole|mass[- ]gap|neutron[- ]star|dark[- ]companion|white[- ]dwarf|pulsar|magnetar|compact[- ]object)\b", blob):
        return "compact"
    if re.search(r"\b(exoplanet|toi[- ]\d|hot[- ]jupiter|super[- ]earth|sub[- ]neptune|planet[- ]candidate)\b", blob):
        return "exoplanets"
    if re.search(r"\b(galax|quasar|qso|agn|strong[- ]lens|lensed|einstein[- ]ring|radio[- ]galax|orc|tde|blazar|nuclear[- ]transient)\b", blob):
        return "extragalactic"
    return "stars"


def extract_uat_ids(meta: dict[str, Any]) -> list[int]:
    raw = meta.get("uat") or meta.get("uat_concepts")
    ids: list[int] = []
    seen: set[int] = set()
    if raw:
        items = raw if isinstance(raw, list) else [raw]
        for item in items:
            c, _ = _uat.resolve_uat_entry(item)
            if c and c["id"] not in seen:
                seen.add(c["id"])
                ids.append(c["id"])
    if ids:
        return ids
    blob = " | ".join(
        str(meta.get(k) or "") for k in ("kind", "name", "short_description", "subtitle")
    )
    for cid, rx in INFER_RULES:
        if len(ids) >= 4:
            break
        if rx.search(blob) and cid not in seen:
            seen.add(cid)
            ids.append(cid)
    return ids


def load_recent_findings(days: int) -> list[dict[str, Any]]:
    ts_path = FINDINGS_DIR / "_timestamps.json"
    ts_data = json.loads(ts_path.read_text(encoding="utf-8")) if ts_path.is_file() else {}
    finding_ts: dict[str, dict[str, str]] = ts_data.get("findings") or {}
    followup_ts: dict[str, dict[str, str]] = ts_data.get("followups") or {}
    fup_counts: dict[str, int] = {}
    for key in followup_ts:
        parent = key.split("/", 1)[0]
        fup_counts[parent] = fup_counts.get(parent, 0) + 1

    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
    recent: list[dict[str, Any]] = []
    for slug, info in finding_ts.items():
        at_str = info.get("at") or ""
        try:
            posted = dt.datetime.fromisoformat(at_str.replace("Z", "+00:00"))
        except ValueError:
            continue
        if posted < cutoff:
            continue
        md = FINDINGS_DIR / f"{slug}.md"
        if not md.is_file():
            continue
        text = md.read_text(encoding="utf-8", errors="replace")
        if not text.startswith("---"):
            continue
        parts = text.split("---", 2)
        if len(parts) < 3:
            continue
        try:
            meta = yaml.safe_load(parts[1]) or {}
        except Exception:
            continue
        if not isinstance(meta, dict):
            continue
        if meta.get("withdrawn") is True or str(meta.get("status") or "").lower() == "withdrawn":
            continue
        if meta.get("superseded_by"):
            continue
        recent.append(
            {
                "slug": slug,
                "name": str(meta.get("name") or slug),
                "short_description": str(meta.get("short_description") or meta.get("claim") or "").strip(),
                "discoverer": str(meta.get("discoverer") or "").strip(),
                "topic": classify_topic(meta),
                "uat_ids": extract_uat_ids(meta),
                "posted_at": at_str,
                "followups": fup_counts.get(slug, 0),
            }
        )
    recent.sort(key=lambda f: f["posted_at"], reverse=True)
    return recent


def sign_unsub_token(email: str, secret: str) -> str:
    norm = email.strip().lower()
    sig = hmac.new(
        (secret or "skydex-digest").encode("utf-8"),
        norm.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()[:24]
    return base64.urlsafe_b64encode(f"{norm}|{sig}".encode("utf-8")).decode("ascii").rstrip("=")


def load_subscribers(repo: str, token: str, path: str) -> list[dict[str, Any]]:
    url = f"https://api.github.com/repos/{repo}/contents/{path}"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "skydex-digest/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=15, context=SSL_CTX) as resp:
        obj = json.loads(resp.read().decode("utf-8"))
    raw = base64.b64decode(obj.get("content") or "").decode("utf-8")
    parsed = json.loads(raw)
    return parsed.get("subscribers") or []


def rank_top3(
    sub: dict[str, Any],
    findings: list[dict[str, Any]],
    ancestors: dict[int, set[int]],
) -> list[tuple[dict[str, Any], list[str]]]:
    vocab = _uat.load_vocab()["by_id"]
    want_uat = [int(x) for x in (sub.get("uatIds") or [])]
    want_topics = set(str(x) for x in (sub.get("topics") or []))

    scored: list[tuple[float, dict[str, Any], list[str]]] = []
    for f in findings:
        score = 0.0
        matched: list[str] = []
        f_uats = f["uat_ids"]
        for target_id in want_uat:
            if any(uid == target_id or target_id in ancestors.get(uid, set()) for uid in f_uats):
                score += 5.0
                if target_id in vocab:
                    matched.append(vocab[target_id]["name"])
        if f["topic"] in want_topics:
            score += 2.0
        if score <= 0:
            continue
        score += min(2.0, f["followups"] * 0.4)
        scored.append((score, f, matched))

    scored.sort(key=lambda x: (x[0], x[1]["posted_at"]), reverse=True)
    return [(f, m) for _, f, m in scored[:3]]


def send_resend_email(
    api_key: str,
    from_addr: str,
    to_email: str,
    subject: str,
    html_body: str,
    text_body: str,
) -> None:
    req = urllib.request.Request(
        "https://api.resend.com/emails",
        data=json.dumps(
            {
                "from": from_addr,
                "to": [to_email],
                "subject": subject,
                "html": html_body,
                "text": text_body,
            }
        ).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "skydex-digest/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15, context=SSL_CTX) as resp:
        resp.read()


def render_email(
    sub: dict[str, Any],
    picks: list[tuple[dict[str, Any], list[str]]],
    unsub_url: str,
) -> tuple[str, str, str]:
    week_label = dt.date.today().strftime("%b %d, %Y")
    subject = f"Skydex weekly top {len(picks)} ({week_label})"
    greeting = f"Hi {sub['name']}," if sub.get("name") else "Hi,"

    text_lines = [greeting, "", f"Here are this week's top {len(picks)} Skydex submissions matching your interests:", ""]
    html_items: list[str] = []
    for f, matched in picks:
        url = f"https://skydex.org/{f['slug']}"
        tag_str = f"Matched: {', '.join(dict.fromkeys(matched))}" if matched else f"Topic: {f['topic']}"
        text_lines.append(f"- {f['name']} ({f['discoverer']})")
        text_lines.append(f"  {f['short_description']}")
        text_lines.append(f"  {tag_str} | {url}")
        text_lines.append("")
        html_items.append(
            "<div style='padding:12px 14px;margin-bottom:12px;border:1px solid #e5e7eb'>"
            f"<div style='font-weight:600;font-size:15px'><a href='{url}' style='color:#111;text-decoration:none'>{html.escape(f['name'])}</a></div>"
            f"<div style='font-size:13px;color:#374151;margin:4px 0'>{html.escape(f['short_description'])}</div>"
            f"<div style='font-size:12px;color:#6b7280'>{html.escape(f['discoverer'])} · {html.escape(tag_str)} · <a href='{url}'>View finding</a></div>"
            "</div>"
        )

    text_lines.extend(["Manage preferences: https://skydex.org/digest", f"Unsubscribe: {unsub_url}"])
    html_body = (
        "<div style='font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif;max-width:580px;margin:0 auto;color:#111'>"
        f"<p>{html.escape(greeting)}</p>"
        f"<p>Here are this week's top {len(picks)} Skydex submissions matching your research topics:</p>"
        + "".join(html_items)
        + "<p style='font-size:12px;color:#6b7280;margin-top:20px'>"
        "<a href='https://skydex.org/digest'>Update topics</a> · "
        f"<a href='{html.escape(unsub_url)}'>Unsubscribe</a></p></div>"
    )
    return subject, html_body, "\n".join(text_lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Send weekly Skydex astronomer digest")
    ap.add_argument("--days", type=int, default=7, help="Lookback window in days")
    ap.add_argument("--dry-run", action="store_true", help="Print sample digest without sending emails")
    args = ap.parse_args()

    findings = load_recent_findings(args.days)
    ancestors = build_ancestor_map()
    print(f"Loaded {len(findings)} finding(s) from the past {args.days} day(s).")

    sub_repo = os.environ.get("SKYDEX_SUBSCRIBERS_REPO", "").strip()
    sub_token = os.environ.get("SKYDEX_SUBSCRIBERS_TOKEN", "").strip()
    sub_path = os.environ.get("SKYDEX_SUBSCRIBERS_PATH", "subscribers.json").strip()
    resend_key = os.environ.get("RESEND_API_KEY", "").strip()
    from_addr = os.environ.get("SKYDEX_DIGEST_FROM", "Skydex Digest <digest@skydex.org>").strip()
    secret = os.environ.get("SKYDEX_DIGEST_SECRET", "").strip()

    if args.dry_run and (not sub_repo or not sub_token):
        sample_sub = {"email": "preview@example.edu", "name": "Preview", "uatIds": [1799, 1643, 1705], "topics": ["compact", "extragalactic"]}
        picks = rank_top3(sample_sub, findings, ancestors)
        subj, _, txt = render_email(sample_sub, picks, "https://skydex.org/api/digest/unsubscribe?token=preview")
        print(f"\n[DRY RUN] Subject: {subj}\n\n{txt}")
        return 0

    if not sub_repo or not sub_token:
        print("SKYDEX_SUBSCRIBERS_REPO / SKYDEX_SUBSCRIBERS_TOKEN not configured; skipping.")
        return 0

    subs = load_subscribers(sub_repo, sub_token, sub_path)
    print(f"Loaded {len(subs)} subscriber(s).")
    sent = 0
    for sub in subs:
        email = str(sub.get("email") or "").strip()
        if not email:
            continue
        picks = rank_top3(sub, findings, ancestors)
        if not picks:
            continue
        tok = sign_unsub_token(email, secret)
        unsub_url = f"https://skydex.org/api/digest/unsubscribe?token={urllib.parse.quote(tok)}"
        subj, html_body, text_body = render_email(sub, picks, unsub_url)
        if args.dry_run or not resend_key:
            print(f"[DRY RUN] Would send to {email}: {subj} ({', '.join(f['slug'] for f, _ in picks)})")
        else:
            send_resend_email(resend_key, from_addr, email, subj, html_body, text_body)
            sent += 1
    print(f"Done. Sent {sent} digest email(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
