#!/usr/bin/env python3
"""Publish a posts.json entry to @therentednestonline via the Instagram Graph API (runs in the cloud).

Token: env IG_TOKEN (system-user token; lives ONLY in scheduled-task prompts – never commit it).
Usage:
  IG_TOKEN=... python3 tools/ig_publish.py --next            # publish the next due, unposted entry as a carousel
  IG_TOKEN=... python3 tools/ig_publish.py <slug>            # publish that entry as a carousel
  IG_TOKEN=... python3 tools/ig_publish.py <slug> --reel     # publish its reel.mp4 as a Reel (shares to feed)
  IG_TOKEN=... python3 tools/ig_publish.py --auto            # pick what is due today by the weekday rules, then publish it
  python3 tools/ig_publish.py --auto --dry-run               # show what --auto would do; no token, posts nothing
  IG_TOKEN=... python3 tools/ig_publish.py --auto --window 16-22   # as --auto, but only between 16:00 and 21:59 UTC
  IG_TOKEN=... python3 tools/ig_publish.py --check           # token/account/quota check, posts nothing
  python3 tools/ig_publish.py --selftest                     # offline test of the guards below (no token)
Guards (added 9 Dec 2026, automation engineer) – they run before every publish, whatever the prompt says:
  1. Already live: if the account's recent media already has this entry (same caption start, same kind –
     carousel vs Reel), nothing is posted; posts.json is healed with the live date + permalink. This stops a
     duplicate when a run published but died before its posts.json commit, or a post was made by hand.
  2. One feed post a day: if anything was published to the feed today (UTC), nothing is posted ("already
     posted today"). Exit code 0 in both cases, so a catch-up run is always safe to repeat.
  --force skips guard 2 only (never guard 1). Use it only when Dylan asks for a second post that day.
  3. Posting window (--window START-END, UTC hours, added 22 Dec 2026): outside it nothing is posted ("outside the
     posting window"), exit 0. The GitHub Action uses it because scheduled Actions can start hours late (21 Dec: 6 h),
     and a run after midnight would post the next day's entry in the small hours.
Media must already be live on https://therentednest.co.uk/social/<week>/<slug>/ (build + push first).
Updates posts.json (posted, url / reel_posted, reel_url), then moves missed entries to their next free slot (ig_queue.py). Commit + push afterwards.
API limits: no link stickers, no Facebook cross-post (good – never share to Dylan's personal FB).
"""
import datetime as dt, json, os, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "ops" / "instagram" / "posts.json"
SOCIAL = ROOT / "static" / "social"
SITE = "https://therentednest.co.uk/social"
IG_ID = "17841472175338600"  # @therentednestonline
API = "https://graph.facebook.com/v21.0"


def call(method, path, **params):
    tok = os.environ["IG_TOKEN"].strip()
    data = urllib.parse.urlencode(params).encode() if method == "POST" else None
    url = f"{API}/{path}" + ("" if method == "POST" else "?" + urllib.parse.urlencode(params))
    req = urllib.request.Request(url, data=data, method=method, headers={"Authorization": f"Bearer {tok}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"API error {e.code} on {path}: {e.read().decode()[:400]}")


def wait_ready(cid, tries=60, delay=5):
    for _ in range(tries):
        s = call("GET", cid, fields="status_code,status").get("status_code")
        if s == "FINISHED":
            return
        if s in ("ERROR", "EXPIRED"):
            sys.exit(f"container {cid} {s}")
        time.sleep(delay)
    sys.exit(f"container {cid} not ready in time")


def load():
    d = json.loads(POSTS.read_text())
    return d, (d if isinstance(d, list) else d.get("posts", d))


def media_url(p, name):
    f = SOCIAL / p["week"] / p["slug"] / name
    if not f.exists():
        sys.exit(f"missing {f} – run tools/make_ig.py / make_reel.py, build and push first")
    return f"{SITE}/{p['week']}/{p['slug']}/{name}?v={int(f.stat().st_mtime)}"


def caption(p):
    f = SOCIAL / p["week"] / p["slug"] / "caption.txt"
    return f.read_text().strip() if f.exists() else p.get("caption", "")


def permalink(mid):
    return call("GET", mid, fields="permalink").get("permalink", "")


def norm(text):
    return " ".join((text or "").split()).lower()[:80]


def recent_media(limit=15):
    return call("GET", f"{IG_ID}/media", fields="id,caption,timestamp,permalink,media_type,media_product_type",
                limit=limit).get("data", [])


def is_reel(m):
    return m.get("media_product_type") == "REELS" or m.get("media_type") == "VIDEO"


def find_live(p, media, reel):
    """The live media that already carries this entry (same caption start, same kind), or None."""
    cap = norm(caption(p))
    if not cap:
        return None
    for m in media:
        if norm(m.get("caption")) == cap and is_reel(m) == reel:
            return m
    return None


def guard(p, reel, force, today):
    """Return (stop, message). Records an already-live post in p so posts.json heals itself."""
    media = recent_media()
    live = find_live(p, media, reel)
    if live:
        day = (live.get("timestamp") or today)[:10]
        if reel:
            p["reel_posted"] = p.get("reel_posted") or day; p["reel_url"] = live.get("permalink", "")
        else:
            p["posted"] = p.get("posted") if isinstance(p.get("posted"), str) else day; p["url"] = live.get("permalink", "")
        return True, f"already live – recorded {p['slug']} {'reel' if reel else 'carousel'} {live.get('permalink', '')}"
    today_posts = [m for m in media if (m.get("timestamp") or "")[:10] == today]
    if today_posts and not force:
        return True, f"already posted today ({today_posts[0].get('permalink', '')}) – max 1 feed post a day, nothing published"
    return False, ""


def publish_carousel(p):
    slides = sorted(x.name for x in (SOCIAL / p["week"] / p["slug"]).glob("[0-9][0-9].png"))[:10]
    if len(slides) < 2:
        sys.exit("need 2+ slides for a carousel")
    kids = []
    for s in slides:
        c = call("POST", f"{IG_ID}/media", image_url=media_url(p, s), is_carousel_item="true")["id"]
        wait_ready(c, tries=24)
        kids.append(c)
    parent = call("POST", f"{IG_ID}/media", media_type="CAROUSEL", children=",".join(kids), caption=caption(p))["id"]
    wait_ready(parent, tries=24)
    mid = call("POST", f"{IG_ID}/media_publish", creation_id=parent)["id"]
    return permalink(mid)


def publish_reel(p):
    c = call("POST", f"{IG_ID}/media", media_type="REELS", video_url=media_url(p, "reel.mp4"),
             caption=caption(p), share_to_feed="true")["id"]
    wait_ready(c)
    mid = call("POST", f"{IG_ID}/media_publish", creation_id=c)["id"]
    return permalink(mid)


def choose(items, day):
    """What is due on this date: (entry, is_reel) or (None, False).

    Mon/Fri: today's entry, else the oldest missed one. Thu/Sun: today's entry only (renter questions).
    Wed: a Reel of the newest carousel (last 14 days) without one, else a carousel as on Mon/Fri.
    Tue/Sat: only an entry missed yesterday. Entries past "expires" are never chosen."""
    day_of = lambda p: p.get("day", p["week"])
    t, wd = day.isoformat(), day.weekday()
    wait = sorted((p for p in items if not p.get("posted") and not p.get("skipped") and p.get("expires", t) >= t), key=day_of)
    if wd == 2:
        since = (day - dt.timedelta(days=14)).isoformat()
        done = [p for p in items if isinstance(p.get("posted"), str) and since <= p["posted"] <= t
                and p.get("expires", t) >= t and (SOCIAL / p["week"] / p["slug"] / "reel.mp4").exists()]
        newest = max(done, key=lambda p: p["posted"], default=None)
        # only the newest one: if its Reel is out, don't go back to older posts
        if newest and not newest.get("reel_posted"):
            return newest, True
    for p in wait:
        if day_of(p) == t:
            return p, False
    if wd in (0, 2, 4):
        old = [p for p in wait if day_of(p) < t]
    elif wd in (1, 5):
        old = [p for p in wait if day_of(p) == (day - dt.timedelta(days=1)).isoformat()]
    else:
        old = []
    return (old[0], False) if old else (None, False)


def in_window(spec, hour):
    """'16-22' -> True for 16:00-21:59. Bad spec -> ValueError (better to fail loudly than post at 3am)."""
    a, b = (int(x) for x in spec.split("-"))
    if not (0 <= a < b <= 24):
        raise ValueError(f"bad --window {spec!r}, use START-END like 16-22")
    return a <= hour < b


def requeue(d, items):
    """After a publish, give any missed entry its next free slot. A problem here must never look like a failed publish."""
    try:
        import ig_queue
        moves = ig_queue.replan(items, dt.date.today())
        POSTS.write_text(json.dumps(d, indent=2, ensure_ascii=False))
        for m in moves:
            print("queue:", m)
    except Exception as e:
        print(f"queue: not re-planned ({e}) - run python3 tools/ig_queue.py")


def selftest():
    """Offline test of the guards with a fake API – no token, posts nothing."""
    global call, caption
    fake = {"media": []}
    def fake_call(method, path, **params):
        if method == "GET" and path.endswith("/media"):
            return {"data": fake["media"]}
        raise AssertionError(f"selftest must not call {method} {path}")
    call, caption = fake_call, (lambda p: p.get("caption", ""))
    t = "2026-12-09"
    p = {"slug": "x", "caption": "Stocking fillers under £5\nfor renters  #ad"}
    # 1 nothing live, nothing today -> go ahead
    assert guard(dict(p), False, False, t) == (False, "")
    # 2 same carousel already live (posted yesterday, log lost) -> stop + heal posts.json
    fake["media"] = [{"caption": "Stocking  fillers under £5 for renters #ad", "timestamp": "2026-12-08T10:00:00+0000",
                      "permalink": "https://www.instagram.com/p/AAA/", "media_type": "CAROUSEL_ALBUM", "media_product_type": "FEED"}]
    q = dict(p); stop, msg = guard(q, False, False, t)
    assert stop and q["posted"] == "2026-12-08" and q["url"].endswith("/AAA/"), (stop, q)
    # 3 a Reel of the same entry is a different kind -> not "already live"; not today -> go ahead
    assert guard(dict(p), True, False, t) == (False, "")
    # 4 something else posted today -> stop; --force lets it through
    fake["media"] = [{"caption": "Other post", "timestamp": "2026-12-09T08:00:00+0000", "permalink": "P",
                      "media_type": "CAROUSEL_ALBUM", "media_product_type": "FEED"}]
    assert guard(dict(p), False, False, t)[0] is True
    assert guard(dict(p), False, True, t) == (False, "")
    # 5 Reel already live today -> healed as reel, never re-posted even with --force
    fake["media"] = [{"caption": p["caption"], "timestamp": "2026-12-09T18:41:00+0000", "permalink": "R",
                      "media_type": "VIDEO", "media_product_type": "REELS"}]
    q = dict(p); stop, _ = guard(q, True, True, t)
    assert stop and q["reel_posted"] == "2026-12-09" and q["reel_url"] == "R"
    # 6 empty caption never matches
    assert find_live({"caption": ""}, fake["media"], True) is None
    # 7 --auto weekday rules
    global SOCIAL
    import tempfile
    D = dt.date.fromisoformat
    with tempfile.TemporaryDirectory() as tmp:
        SOCIAL = Path(tmp)
        def e(slug, day, **k):
            (SOCIAL / day / slug).mkdir(parents=True, exist_ok=True); (SOCIAL / day / slug / "reel.mp4").touch()
            return {"slug": slug, "week": day, "day": day, **k}
        pick = lambda items, day: (lambda r: (r[0] and r[0]["slug"], r[1]))(choose(items, D(day)))
        mon, old = e("mon", "2026-12-21"), e("old", "2026-12-17")
        assert pick([old, mon], "2026-12-21") == ("mon", False)      # today's entry beats a missed one
        assert pick([old], "2026-12-21") == ("old", False)           # Mon with nothing of its own: oldest missed
        assert pick([old], "2026-12-24") == (None, False)            # Thu/Sun never use a missed one
        assert pick([mon], "2026-12-22") == ("mon", False)           # Tue: Monday was missed
        assert pick([old], "2026-12-22") == (None, False)            # Tue: Monday was not
        assert pick([dict(mon, posted="2026-12-21")], "2026-12-22") == (None, False)
        a1, b1 = e("a", "2026-12-19", posted="2026-12-19"), e("b", "2026-12-20", posted="2026-12-20")
        assert pick([a1, b1], "2026-12-23") == ("b", True)           # Wed: Reel of the newest carousel
        assert pick([a1, dict(b1, reel_posted="2026-12-23")], "2026-12-23") == (None, False)  # second run: no second Reel
        assert pick([e("x", "2026-12-18", expires="2026-12-20")], "2026-12-21") == (None, False)
        assert pick([dict(mon, skipped="no")], "2026-12-21") == (None, False)
    # 8 posting window
    assert in_window("16-22", 16) and in_window("16-22", 21)
    assert not in_window("16-22", 22) and not in_window("16-22", 1) and not in_window("16-22", 15)
    for bad in ("22-16", "x", "16-25"):
        try:
            in_window(bad, 17); raise AssertionError(bad)
        except ValueError:
            pass
    print("selftest OK (8 groups)")


def main():
    a = sys.argv[1:]
    if "--selftest" in a:
        selftest(); return
    if "--check" in a:
        print(call("GET", IG_ID, fields="username,followers_count,media_count"))
        print(call("GET", f"{IG_ID}/content_publishing_limit", fields="quota_usage,config"))
        return
    d, items = load()
    today = dt.date.today().isoformat()
    reel = "--reel" in a
    if "--auto" in a:
        p, reel = choose(items, dt.date.today())
        if not p:
            print("nothing due today"); return
        print("due today:", p["slug"], "(Reel)" if reel else "(carousel)")
        if "--dry-run" in a:
            return
        if "--window" in a:
            spec = a[a.index("--window") + 1]
            now = dt.datetime.now(dt.timezone.utc)
            if not in_window(spec, now.hour):
                print(f"outside the posting window ({spec} UTC, now {now:%H:%M}) - nothing published"); return
    elif "--next" in a:
        due = [p for p in items if not p.get("posted") and not p.get("skipped") and p.get("day", p["week"]) <= today]
        due.sort(key=lambda p: p.get("day", p["week"]))
        if not due:
            print("nothing due"); return
        p = due[0]
    else:
        slug = next(x for x in a if not x.startswith("--"))
        p = next(x for x in items if x["slug"] == slug)
    stop, msg = guard(p, reel, "--force" in a, today)
    if stop:
        POSTS.write_text(json.dumps(d, indent=2, ensure_ascii=False))
        print(msg); return
    if reel:
        url = publish_reel(p); p["reel_posted"] = today; p["reel_url"] = url
    else:
        url = publish_carousel(p); p["posted"] = today; p["url"] = url
    POSTS.write_text(json.dumps(d, indent=2, ensure_ascii=False))
    print("published", p["slug"], url)
    requeue(d, items)


if __name__ == "__main__":
    main()
