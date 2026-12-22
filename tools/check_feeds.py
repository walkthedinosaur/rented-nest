#!/usr/bin/env python3
"""Check the Pinterest RSS route (register #128). Run after `python3 build.py`.

Checks the whole schedule in tools/rss_pins.json (released and future) and the built docs/feeds/*.xml.
Fails (exit 1) on: a feed that is Atom or not RSS 2.0, a missing image (PNG not in static/pins), an off-domain link,
a missing "Ad – " on a page with affiliate links, a reused image (photo or PNG used by another RSS pin or by any
Tailwind pin in tools/pins.json / carousel files), a spacing break (more than 1 release a day across all feeds, or
two pins to the same page less than 7 days apart), a missing/duplicate guid, an unknown board, or over-long copy.

Run: python3 tools/check_feeds.py            (add --live to also check every released item's image returns HTTP 200)
"""
import datetime
import json
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT))
import build  # noqa: E402  (FEEDS, SITE, parse, feed_today)

SITE = build.SITE
errors = []


def err(msg):
    errors.append(msg)


def page_has_ads(guide_url):
    path = guide_url.split("#")[0]
    src = ROOT / "content" / path.lstrip("/")
    if not src.exists():
        err(f"guide not found for {guide_url}")
        return True
    head = src.read_text().split("\n---\n", 1)[0]
    return not any(l.strip().replace(" ", "") == "ads:none" for l in head.splitlines())


def main():
    live = "--live" in sys.argv
    pins = json.loads((ROOT / "tools" / "rss_pins.json").read_text())
    boards = set(build.FEEDS.values())

    # images already used by Tailwind pins (pins.json + carousel slide files)
    used_photos, used_slugs = set(), set()
    for f in [ROOT / "tools" / "pins.json", *sorted((ROOT / "tools").glob("carousel-*.json"))]:
        for p in json.loads(f.read_text()):
            used_slugs.add(p.get("slug"))
            for k in ("photo", "photo_b"):
                if p.get(k):
                    used_photos.add(p[k])

    seen_guid, seen_slug, seen_photo, days, last_by_page = set(), set(), set(), {}, {}
    for p in sorted(pins, key=lambda p: p.get("release", "")):
        s = p.get("slug", "?")
        for k in ("slug", "guid", "release", "board", "guide", "title", "description", "alt", "photo"):
            if not p.get(k):
                err(f"{s}: missing {k}")
        if p.get("board") not in boards:
            err(f"{s}: board '{p.get('board')}' has no feed in build.FEEDS")
        if p.get("guid") in seen_guid:
            err(f"{s}: duplicate guid")
        seen_guid.add(p.get("guid"))
        if s in seen_slug or s in used_slugs:
            err(f"{s}: slug already used (would overwrite another pin's PNG)")
        seen_slug.add(s)
        for k in ("photo", "photo_b"):
            ph = p.get(k)
            if ph and (ph in seen_photo or ph in used_photos):
                err(f"{s}: reused image {ph}")
            if ph:
                seen_photo.add(ph)
                if not (ROOT / "static" / "photos" / ph).exists():
                    err(f"{s}: photo {ph} not in static/photos")
        if not (ROOT / "static" / "pins" / f"{s}.png").exists():
            err(f"{s}: missing image static/pins/{s}.png (render with make_pins.py --file tools/rss_pins.json)")
        if not str(p.get("guide", "")).startswith("/"):
            err(f"{s}: guide must be a site path like /guides/x.html#anchor")
        if page_has_ads(p.get("guide", "")) and not p.get("description", "").startswith("Ad – "):
            err(f'{s}: page has affiliate links but description does not start "Ad – "')
        if len(p.get("title", "")) > 100:
            err(f"{s}: title over 100 characters")
        if len(p.get("description", "")) > 500:
            err(f"{s}: description over 500 characters")
        try:
            d = datetime.date.fromisoformat(p.get("release", ""))
        except ValueError:
            err(f"{s}: bad release date"); continue
        if d in days:
            err(f"{s}: second release on {d} (with {days[d]}) – max 1 pin a day across all feeds")
        days[d] = s
        pg = p.get("guide", "").split("#")[0]
        if pg in last_by_page and (d - last_by_page[pg][0]).days < 7:
            err(f"{s}: only {(d - last_by_page[pg][0]).days} days after {last_by_page[pg][1]} to {pg} (need 7)")
        last_by_page[pg] = (d, s)

    # built feeds
    feed_dir = ROOT / "docs" / "feeds"
    for fslug in build.FEEDS:
        f = feed_dir / f"pins-{fslug}.xml"
        if not f.exists():
            err(f"{f.name}: not built (run python3 build.py)"); continue
        root = ET.parse(f).getroot()
        if root.tag != "rss" or root.get("version") != "2.0":
            err(f"{f.name}: not RSS 2.0 (root <{root.tag}>) – Pinterest rejects Atom")
            continue
        for it in root.iter("item"):
            link = it.findtext("link", "")
            host = urllib.parse.urlparse(link).netloc
            if host != "therentednest.co.uk":
                err(f"{f.name}: off-domain link {link}")
            enc = it.find("enclosure")
            img = enc.get("url") if enc is not None else ""
            if not img.startswith(f"{SITE}/pins/") or enc.get("length") in (None, "0"):
                err(f"{f.name}: item '{it.findtext('title')}' has no built image")
            if live and img:
                try:
                    code = urllib.request.urlopen(urllib.request.Request(img, method="HEAD"), timeout=20).status
                except Exception as e:  # noqa: BLE001
                    code = getattr(e, "code", str(e))
                if code != 200:
                    err(f"{f.name}: image {img} returned {code}")

    today = build.feed_today()
    released = sum(1 for p in pins if p.get("release", "9999") <= today)
    future = sorted(p["release"] for p in pins if p.get("release", "0") > today)
    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print(f"OK – {len(pins)} RSS pins ({released} released, {len(future)} queued"
          + (f", last {future[-1]}" if future else "") + f"), {len(build.FEEDS)} feeds")


if __name__ == "__main__":
    main()
