#!/usr/bin/env python3
"""Daily live health check for the Calaverite sites (approvals/tech-20261208-monitor-actions).

Read-only: HTTP requests and DNS lookups only, no secrets. Writes one JSON report to the
path given as the first argument. Exit code is always 0 so the report is still published;
the result is in report["status"] ("ok" | "warn" | "critical-revenue").

Checks:
 1) every page listed in the three sitemaps (calaverite.sa, consulting, retail) + verite-sa.com
    -> HTTP status, HTTPS, security headers
 2) the four sector sub-domains -> 301 to the matching calaverite.sa/sectors/<slug> page
 3) revenue paths (booking page, Zoho booking form, VÉRITÉ store and cart) -> status code only;
    any failure is flagged "حرج — إيراد"
 4) MX first (mail must reach calaverite.sa), then SPF, DKIM (zmail), DMARC and CAA records
 5) moved paths on calaverite.sa (/advisory, /terms, /en/terms) -> 301 to the consulting site
 (4 and 5 added by agent_tasks/committee-20261218-0419-health-check, tech-20261217-health-redirects)
"""
import json, re, subprocess, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone

UA = "calaverite-health-check/1.0 (+https://calaverite.sa)"
TIMEOUT = 20
SITEMAPS = ["https://calaverite.sa/sitemap.xml",
            "https://consulting.calaverite.sa/sitemap.xml",
            "https://retail.calaverite.sa/sitemap.xml"]
EXTRA_PAGES = ["https://verite-sa.com/"]
REDIRECTS = {  # sub-domain -> expected Location (AR root)
    "https://realestate.calaverite.sa/": "https://calaverite.sa/sectors/real-estate",
    "https://construction.calaverite.sa/": "https://calaverite.sa/sectors/construction",
    "https://events.calaverite.sa/": "https://calaverite.sa/sectors/events",
    "https://culture.calaverite.sa/": "https://calaverite.sa/sectors/culture",
}
MOVED = {  # calaverite.sa path -> expected 301 Location on the consulting site
    "https://calaverite.sa/advisory": "https://consulting.calaverite.sa/advisory",
    "https://calaverite.sa/terms": "https://consulting.calaverite.sa/terms",
    "https://calaverite.sa/en/terms": "https://consulting.calaverite.sa/en/terms",
}
REVENUE = {
    "consulting_booking_page": "https://consulting.calaverite.sa/advisory",
    "zoho_booking_form": "https://forms.zoho.com/sultancalav1/form/Untitled/formperma/wwh3JuNwXO-XubRnVViKw6kSsGOtlzAgW2nFTNuw7OY",
    "verite_store": "https://verite-sa.com/",
    "verite_cart": "https://verite-sa.com/cart",
}
SEC_HEADERS = ["strict-transport-security", "x-content-type-options", "referrer-policy",
               "content-security-policy", "x-frame-options", "permissions-policy"]
DNS = {  # order matters: MX is checked first
    "mx": ("calaverite.sa", "MX", lambda v: len(v) > 0 and all(len(x.split()) == 2 and not x.startswith("ERROR") for x in v)),
    "spf": ("calaverite.sa", "TXT", lambda v: any("v=spf1" in x for x in v)),
    "dkim_zmail": ("zmail._domainkey.calaverite.sa", "TXT", lambda v: any("v=DKIM1" in x or "k=rsa" in x for x in v)),
    "dmarc": ("_dmarc.calaverite.sa", "TXT", lambda v: any("v=DMARC1" in x for x in v)),
    "caa": ("calaverite.sa", "CAA", lambda v: len(v) > 0),
}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url, follow=True, method="GET"):
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
    t0 = time.time()
    try:
        r = opener.open(req, timeout=TIMEOUT)
        body = r.read(2_000_000) if method == "GET" else b""
        return {"status": r.status, "final_url": r.geturl(), "headers": {k.lower(): v for k, v in r.headers.items()},
                "ms": int((time.time() - t0) * 1000), "body": body}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "final_url": url, "headers": {k.lower(): v for k, v in (e.headers or {}).items()},
                "ms": int((time.time() - t0) * 1000), "body": b""}
    except Exception as e:  # DNS, TLS, timeout
        return {"status": None, "error": f"{type(e).__name__}: {e}"[:300], "final_url": url, "headers": {},
                "ms": int((time.time() - t0) * 1000), "body": b""}


def page_check(url):
    r = fetch(url)
    hdr = r["headers"]
    ok = r["status"] == 200 and r["final_url"].startswith("https://")
    return {"url": url, "status": r["status"], "final_url": r["final_url"], "https": r["final_url"].startswith("https://"),
            "ms": r["ms"], "ok": ok, "error": r.get("error"),
            "security_headers_missing": [h for h in SEC_HEADERS if h not in hdr]}


def sitemap_urls(sm):
    r = fetch(sm)
    if r["status"] != 200:
        return None, r
    return re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", r["body"].decode("utf-8", "replace")), r


def dig(name, rtype):
    try:
        out = subprocess.run(["dig", "+short", "+time=5", "+tries=2", name, rtype],
                             capture_output=True, text=True, timeout=30).stdout
        return [l.strip().strip('"') if rtype != "TXT" else l.replace('" "', "").strip().strip('"')
                for l in out.splitlines() if l.strip()]
    except Exception as e:
        return [f"ERROR {e}"]


def main(out_path):
    rep = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "approval_ref": "approvals/tech-20261208-monitor-actions", "pages": [], "sitemaps": [],
           "redirects": [], "revenue": [], "dns": {}, "problems": [], "critical_revenue": []}

    # DNS first, MX at the head (agent_tasks/committee-20261218-0419-health-check)
    for key, (name, rtype, test) in DNS.items():
        vals = dig(name, rtype)
        ok = test(vals)
        rep["dns"][key] = {"name": name, "type": rtype, "values": vals, "ok": ok}
        if not ok:
            rep["problems"].append(f"dns {key} ({name} {rtype}) missing or invalid")

    seen = set()
    for sm in SITEMAPS:
        urls, r = sitemap_urls(sm)
        rep["sitemaps"].append({"sitemap": sm, "status": r["status"], "count": len(urls or []), "error": r.get("error")})
        if urls is None:
            rep["problems"].append(f"sitemap unavailable: {sm} ({r['status'] or r.get('error')})")
            continue
        for u in urls:
            if u not in seen:
                seen.add(u)
                rep["pages"].append(page_check(u))
    for u in EXTRA_PAGES:
        if u not in seen:
            rep["pages"].append(page_check(u))
    for p in rep["pages"]:
        if not p["ok"]:
            rep["problems"].append(f"page {p['url']} -> {p['status'] or p['error']}")

    for src, want in REDIRECTS.items():
        for suffix, target in (("", want), ("en", want.replace("calaverite.sa/", "calaverite.sa/en/"))):
            u = src + suffix
            r = fetch(u, follow=False)
            loc = r["headers"].get("location", "")
            ok = r["status"] == 301 and loc.rstrip("/") == target.rstrip("/")
            rep["redirects"].append({"url": u, "status": r["status"], "location": loc, "expected": target, "ok": ok,
                                     "error": r.get("error")})
            if not ok:
                rep["problems"].append(f"redirect {u} -> {r['status']} {loc or r.get('error')} (expected 301 {target})")

    for u, want in MOVED.items():
        r = fetch(u, follow=False)
        loc = r["headers"].get("location", "")
        ok = r["status"] == 301 and loc.rstrip("/") == want.rstrip("/")
        rep["redirects"].append({"url": u, "status": r["status"], "location": loc, "expected": want, "ok": ok,
                                 "error": r.get("error"), "kind": "moved_path"})
        if not ok:
            rep["problems"].append(f"redirect {u} -> {r['status']} {loc or r.get('error')} (expected 301 {want})")

    for name, u in REVENUE.items():
        r = fetch(u)
        ok = r["status"] == 200
        rep["revenue"].append({"name": name, "url": u, "status": r["status"], "ms": r["ms"], "ok": ok, "error": r.get("error")})
        if not ok:
            rep["critical_revenue"].append(f"حرج — إيراد: {name} {u} -> {r['status'] or r.get('error')}")

    rep["status"] = "critical-revenue" if rep["critical_revenue"] else ("warn" if rep["problems"] else "ok")
    rep["summary"] = {"pages_checked": len(rep["pages"]), "pages_ok": sum(p["ok"] for p in rep["pages"]),
                      "redirects_ok": f"{sum(r['ok'] for r in rep['redirects'])}/{len(rep['redirects'])}",
                      "revenue_ok": f"{sum(r['ok'] for r in rep['revenue'])}/{len(rep['revenue'])}",
                      "dns_ok": f"{sum(v['ok'] for v in rep['dns'].values())}/{len(rep['dns'])}",
                      "problems": len(rep["problems"]), "critical_revenue": len(rep["critical_revenue"])}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    print(json.dumps(rep["summary"], ensure_ascii=False))
    print("status:", rep["status"])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "health.json")
