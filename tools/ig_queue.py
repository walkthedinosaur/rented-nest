#!/usr/bin/env python3
"""Keep the Instagram queue (ops/instagram/posts.json) free of stranded posts. No token, posts nothing.

Why (21 Dec 2026): the publisher picks the entry whose "day" is today, and only falls back to a missed one on a Mon/Fri
that has nothing of its own. Once every Mon/Fri is filled, a missed post is never picked again (Thu 17 Dec
new-tenancy-agreement-sign had no slot until 15 January). This moves each missed entry to its next free slot.

Usage:
  python3 tools/ig_queue.py              # show the next 14 days: slots, gaps, missing files, missed entries (writes nothing)
  python3 tools/ig_queue.py --fix        # also move missed entries to their next free slot in posts.json
  python3 tools/ig_queue.py --selftest   # offline test
ig_publish.py runs the --fix step itself after every publish, so the publisher needs no extra step.

Rules: renter questions use Thu/Sun, everything else Mon/Fri; one entry per day; never within 14 days of another entry
for the same guide; never past an entry's optional "expires" date (then it is reported, not moved). Today is never used.
"""
import datetime as dt, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "ops" / "instagram" / "posts.json"
SOCIAL = ROOT / "static" / "social"
FILES = ("01.png", "02.png", "caption.txt", "story.png")
D = dt.date.fromisoformat


def waiting(p):
    return not p.get("posted") and not p.get("skipped")


def slots(p):
    return (3, 6) if p.get("kind") == "renter-question" else (0, 4)  # Thu/Sun or Mon/Fri


def day(p):
    return D(p.get("day", p["week"]))


def busy_day(p):
    """The date this entry occupies in the feed, or None."""
    if p.get("skipped"):
        return None
    return D(p["posted"]) if isinstance(p.get("posted"), str) else day(p)


def replan(items, today):
    """Move missed entries (day < today) to their next free slot. Edits items; returns a list of messages."""
    out = []
    for p in sorted((p for p in items if waiting(p) and day(p) < today), key=day):
        others = [(busy_day(q), q.get("guide")) for q in items if q is not p and busy_day(q)]
        limit = D(p["expires"]) if p.get("expires") else today + dt.timedelta(days=60)
        d = today + dt.timedelta(days=1)
        while d <= limit:
            if (d.weekday() in slots(p) and all(b != d for b, _ in others)
                    and all(abs((b - d).days) >= 14 for b, g in others if g and g == p.get("guide"))):
                break
            d += dt.timedelta(days=1)
        if d > limit:
            out.append(f"NO SLOT {p['slug']} (missed {day(p)}) - expired or queue full; skip it or re-date by hand")
            continue
        out.append(f"moved {p['slug']}: {day(p)} -> {d}")
        p.setdefault("missed", str(day(p)))
        p["day"] = str(d)
    return out


def report(items, today):
    for i in range(14):
        d = today + dt.timedelta(days=i)
        if d.weekday() not in (0, 3, 4, 6):
            continue
        p = next((p for p in items if waiting(p) and day(p) == d), None)
        done = next((p for p in items if p.get("posted") == str(d)), None)
        if p:
            miss = [f for f in FILES if not (SOCIAL / p["week"] / p["slug"] / f).exists()]
            print(f"{d:%a %d %b}  {p['slug']}" + (f"  MISSING {', '.join(miss)}" if miss else "  ready"))
        else:
            print(f"{d:%a %d %b}  " + (f"{done['slug']}  posted" if done else "GAP"))
    for p in items:
        if waiting(p) and day(p) < today:
            print(f"MISSED  {p['slug']} (was {day(p)})")


def selftest():
    T = D("2026-12-21")  # a Monday
    def e(slug, d, **k):
        return {"slug": slug, "week": d, "day": d, "guide": slug, **k}
    q = e("q", "2026-12-17", kind="renter-question")
    c = e("c", "2026-12-18")
    items = [q, c, e("fri", "2026-12-25"), e("mon", "2026-12-28")]
    replan(items, T)
    assert q["day"] == "2026-12-24" and q["missed"] == "2026-12-17"  # next Thursday
    assert c["day"] == "2027-01-01"                                  # Fri 25 + Mon 28 taken
    assert replan(items, T) == []                                    # safe to repeat
    a, b = e("a", "2026-12-17", kind="renter-question"), e("b", "2026-12-20", kind="renter-question")
    replan([a, b], T)
    assert (a["day"], b["day"]) == ("2026-12-24", "2026-12-27")      # two missed never share a day
    x = e("x", "2026-12-18", expires="2026-12-24")
    assert replan([x], T)[0].startswith("NO SLOT") and x["day"] == "2026-12-18"
    s = e("s", "2026-12-18"); replan([s, e("t", "2026-12-14", guide="s", posted="2026-12-14")], T)
    assert s["day"] == "2026-12-28"                                  # 14 days after the same guide
    done = e("d", "2026-12-14", posted=True); skip = e("k", "2026-12-14", skipped="old")
    assert replan([done, skip, e("today", "2026-12-21")], T) == []   # posted, skipped and today's are left alone
    print("selftest OK (7 cases)")


def main(argv):
    if "--selftest" in argv:
        return selftest()
    items = json.loads(POSTS.read_text())
    today = dt.date.today()
    if "--fix" in argv:
        for m in replan(items, today):
            print(m)
        POSTS.write_text(json.dumps(items, indent=2, ensure_ascii=False))
    report(items, today)


if __name__ == "__main__":
    main(sys.argv[1:])
