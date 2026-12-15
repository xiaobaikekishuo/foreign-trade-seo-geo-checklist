#!/usr/bin/env python3
"""
Launch Gate Baseline Checker for Foreign Trade B2B Technical SEO & GEO.
Zero external dependencies (Python 3.9+ standard library only).

Maintained by A-Border (https://nxitek.cn/)
Usage:
    python scripts/launch_gate_check.py https://example.com /product/sample/
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser


class PageAuditor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.h1_count = 0
        self.table_count = 0
        self.canonical: str | None = None
        self.hreflangs: list[tuple[str, str]] = []
        self.ld_blocks: list[str] = []
        self._in_ld = False
        self._ld_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        if t == "h1":
            self.h1_count += 1
        elif t == "table":
            self.table_count += 1
        elif t == "link":
            rel = attr_map.get("rel", "").lower().split()
            href = attr_map.get("href", "")
            if "canonical" in rel and href:
                self.canonical = href
            if "alternate" in rel and attr_map.get("hreflang") and href:
                self.hreflangs.append((attr_map["hreflang"], href))
        elif t == "script" and attr_map.get("type", "").lower() == "application/ld+json":
            self._in_ld = True
            self._ld_buf = []

    def handle_data(self, data: str) -> None:
        if self._in_ld:
            self._ld_buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "script" and self._in_ld:
            self._in_ld = False
            self.ld_blocks.append("".join(self._ld_buf).strip())


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch(url: str, follow_redirects: bool = True, timeout: int = 12) -> tuple[int, dict, str, float]:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; A-Border-LaunchGate/1.0; +https://nxitek.cn/)"}
    req = urllib.request.Request(url, headers=headers)
    opener = urllib.request.build_opener() if follow_redirects else urllib.request.build_opener(NoRedirect)
    t0 = time.perf_counter()
    try:
        with opener.open(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            elapsed = (time.perf_counter() - t0) * 1000
            return resp.status, dict(resp.headers), body, elapsed
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace") if exc.fp else ""
        elapsed = (time.perf_counter() - t0) * 1000
        return exc.code, dict(exc.headers), body, elapsed


def collect_schema_types(obj: object, out: set[str]) -> None:
    if isinstance(obj, dict):
        t = obj.get("@type")
        if isinstance(t, str):
            out.add(t)
        elif isinstance(t, list):
            out.update(str(x) for x in t)
        for v in obj.values():
            collect_schema_types(v, out)
    elif isinstance(obj, list):
        for item in obj:
            collect_schema_types(item, out)


def run_check(base_url: str, page_path: str) -> None:
    base = base_url.rstrip("/")
    target = f"{base}/{page_path.lstrip('/')}" if page_path != "/" else f"{base}/"

    print("=== A-Border Technical SEO & GEO Launch Gate Check ===")
    print(f"Target: {target}\n")

    # 1. robots.txt & llms.txt
    r_code, _, r_body, _ = fetch(f"{base}/robots.txt")
    l_code, _, l_body, _ = fetch(f"{base}/llms.txt")
    has_sitemap = "sitemap:" in r_body.lower()
    llms_h1 = l_body.lstrip().startswith("# ")
    print(f"[Protocol] robots.txt={r_code} (Sitemap declared={has_sitemap})")
    print(f"[Protocol] llms.txt={l_code} (Valid Markdown H1={llms_h1}, bytes={len(l_body.encode('utf-8'))})")

    # 2. Target page (no-redirect first to catch redirect chains)
    code, hdrs, html, ttfb_ms = fetch(target, follow_redirects=False)
    print(f"[HTTP]     status={code} | TTFB={ttfb_ms:.0f}ms | location={hdrs.get('Location', '-')}")
    if code in (301, 302, 307, 308):
        print("           WARN: Target URL redirects; test the final canonical URL directly.")
        return

    auditor = PageAuditor()
    auditor.feed(html)

    schema_types: set[str] = set()
    valid_ld = 0
    invalid_ld = 0
    for block in auditor.ld_blocks:
        try:
            parsed = json.loads(block)
            collect_schema_types(parsed, schema_types)
            valid_ld += 1
        except json.JSONDecodeError:
            invalid_ld += 1

    canon_ok = auditor.canonical == target
    print(f"[DOM/GEO]  H1 count={auditor.h1_count} (ideal=1) | Semantic <table> count={auditor.table_count}")
    print(f"[SEO]      Canonical={auditor.canonical or 'MISSING'} (self-referencing={canon_ok})")
    print(f"[SEO]      hreflang entries={len(auditor.hreflangs)}")
    print(f"[Schema]   JSON-LD blocks={len(auditor.ld_blocks)} (valid={valid_ld}, invalid={invalid_ld})")
    print(f"[Schema]   @types={sorted(schema_types)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Technical SEO & GEO launch gate baseline auditor.")
    parser.add_argument("base_url", help="Canonical site origin, e.g. https://example.com")
    parser.add_argument("page_path", nargs="?", default="/", help="Path to inspect, e.g. /product/sample/")
    args = parser.parse_args()
    run_check(args.base_url, args.page_path)


if __name__ == "__main__":
    main()
