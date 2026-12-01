#!/usr/bin/env python3
"""Read Awin publisher numbers from the cloud via the Awin API – no browser, no sign-in, no Mac.

Replaces the Claude-in-Chrome read of ui.awin.com (which breaks whenever Awin signs the browser out).
Read-only: it only calls GET report/programme endpoints. It cannot join programmes, accept anything or change settings.

Token: env AWIN_TOKEN (Awin "API credentials" token, created by Dylan once in the Awin UI:
  Settings icon (top right) → User settings → API credentials → Classic Token "Show token" (doesn't expire)
  or Personal Access Token "Create token" (expires on the date chosen)).
The token lives ONLY in scheduled-task prompts – never commit it, log it or put it in a report.

Usage:
  AWIN_TOKEN=... python3 tools/awin_report.py              # markdown block: YTD by merchant, this month, last month, programmes
  AWIN_TOKEN=... python3 tools/awin_report.py --json       # same data as JSON
  AWIN_TOKEN=... python3 tools/awin_report.py --check      # token check only (prints joined-programme count)
  python3 tools/awin_report.py --selftest                  # offline test on built-in fixture data (no token needed)

API (docs checked 1 Dec 2026, help.awin.com/apidocs):
  GET https://api.awin.com/publishers/{id}/reports/advertiser?startDate&endDate&region=GB&timezone=Europe/London
      → per advertiser: advertiserId, advertiserName, clicks, impressions, pendingNo/Comm, confirmedNo/Comm,
        totalNo/Value/Comm, declinedNo/Comm, currency
  GET https://api.awin.com/publishers/{id}/programmes?relationship=joined|pending|rejected|notjoined|suspended
  Header: Authorization: Bearer <token>. The docs give no maximum report range, so reports are fetched one
  calendar month at a time and summed.
"""
import datetime as dt, json, os, sys, urllib.error, urllib.parse, urllib.request

PUBLISHER = 3120264
API = "https://api.awin.com"
NUM = ["clicks", "impressions", "pendingNo", "pendingComm", "confirmedNo", "confirmedComm",
       "totalNo", "totalValue", "totalComm", "declinedNo", "declinedComm", "bonusNo", "bonusComm"]


class AuthError(Exception):
    pass


def get(path, **params):
    tok = os.environ.get("AWIN_TOKEN", "").strip().strip("<>\"'").strip()  # tolerate a pasted <token> or quotes
    if not tok:
        raise AuthError("AWIN_TOKEN not set")
    url = f"{API}{path}?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {tok}", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")[:300]
        if e.code in (401, 403):
            raise AuthError(f"Awin API {e.code}: token rejected or expired") from None
        sys.exit(f"Awin API error {e.code} on {path}: {body}")


def month_ranges(start, end):
    """Split [start, end] into calendar-month chunks."""
    out, d = [], start
    while d <= end:
        nxt = (d.replace(day=28) + dt.timedelta(days=4)).replace(day=1)
        out.append((d, min(end, nxt - dt.timedelta(days=1))))
        d = nxt
    return out


def merge(rows_lists):
    """Sum per-advertiser rows from several report chunks."""
    acc = {}
    for rows in rows_lists:
        for r in rows or []:
            k = r.get("advertiserId")
            a = acc.setdefault(k, {"advertiserId": k, "advertiserName": r.get("advertiserName", str(k)),
                                   "currency": r.get("currency", "GBP"), **{n: 0 for n in NUM}})
            for n in NUM:
                a[n] += r.get(n) or 0
    return sorted(acc.values(), key=lambda a: (-a["clicks"], -a["totalNo"], a["advertiserName"]))


def report(start, end, fetch):
    return merge(fetch(s, e) for s, e in month_ranges(start, end))


def api_fetch(s, e):
    return get(f"/publishers/{PUBLISHER}/reports/advertiser", startDate=s.isoformat(), endDate=e.isoformat(),
               region="GB", timezone="Europe/London")


def api_programmes(rel):
    return get(f"/publishers/{PUBLISHER}/programmes", relationship=rel, countryCode="GB")


def totals(rows):
    return {n: round(sum(r[n] for r in rows), 2) for n in ("clicks", "totalNo", "totalComm", "pendingComm", "confirmedComm")}


def collect(today, fetch, programmes):
    month_start = today.replace(day=1)
    last_end = month_start - dt.timedelta(days=1)
    last_start = last_end.replace(day=1)
    data = {
        "date": today.isoformat(),
        "ytd": report(dt.date(today.year, 1, 1), today, fetch),
        "this_month": report(month_start, today, fetch),
        "last_month": report(last_start, last_end, fetch),
        "label_this": f"{month_start:%-d}–{today:%-d %b %Y}",
        "label_last": f"{last_start:%B %Y}",
        "programmes": {rel: sorted(p.get("name", str(p.get("id"))) for p in (programmes(rel) or []))
                       for rel in ("joined", "pending")},
    }
    for k in ("ytd", "this_month", "last_month"):
        data[k + "_totals"] = totals(data[k])
    return data


def markdown(d):
    t, m, l = d["ytd_totals"], d["this_month_totals"], d["last_month_totals"]
    lines = [f"## Awin (publisher {PUBLISHER}, GB) – read via API {d['date']}",
             f"- {d['label_last']}: {l['clicks']:g} clicks, {l['totalNo']:g} transactions, £{l['totalComm']:.2f} commission.",
             f"- This month ({d['label_this']}): {m['clicks']:g} clicks, {m['totalNo']:g} transactions, £{m['totalComm']:.2f} commission.",
             f"- Year to date: {t['clicks']:g} clicks, {t['totalNo']:g} transactions, £{t['totalComm']:.2f} commission "
             f"(pending £{t['pendingComm']:.2f}, confirmed £{t['confirmedComm']:.2f}).",
             "- Year to date by merchant: " + (", ".join(
                 f"{r['advertiserName']} {r['clicks']:g} clicks/{r['totalNo']:g} sales" for r in d["ytd"] if r["clicks"] or r["totalNo"])
                 or "no activity"),
             f"- Joined programmes ({len(d['programmes']['joined'])}): " + (", ".join(d["programmes"]["joined"]) or "none"),
             f"- Pending applications ({len(d['programmes']['pending'])}): " + (", ".join(d["programmes"]["pending"]) or "none"),
             "- Not available via the API: new invitations (dashboard only – Gmail shows them as Awin emails)."]
    return "\n".join(lines)


FIXTURE = {  # shape per the Awin docs; numbers invented for the offline test only
    "2026-10": [{"advertiserId": 115142, "advertiserName": "Homebase", "clicks": 4, "totalNo": 0, "totalComm": 0, "currency": "GBP"}],
    "2026-11": [{"advertiserId": 115142, "advertiserName": "Homebase", "clicks": 2, "totalNo": 1, "totalComm": 1.5,
                 "pendingComm": 1.5, "currency": "GBP"},
                {"advertiserId": 19716, "advertiserName": "Pro Breeze", "clicks": 3, "totalNo": 0, "totalComm": 0}],
    "2026-12": [{"advertiserId": 19716, "advertiserName": "Pro Breeze", "clicks": 1}],
}


def selftest():
    calls = []

    def fetch(s, e):
        assert s.day == 1 and (e.month == s.month), (s, e)  # never spans two months
        calls.append((s, e))
        return FIXTURE.get(f"{s:%Y-%m}", [])

    progs = {"joined": [{"id": 1, "name": "Homebase"}, {"id": 2, "name": "Pro Breeze"}], "pending": []}
    d = collect(dt.date(2026, 12, 1), fetch, lambda rel: progs[rel])
    assert len(month_ranges(dt.date(2026, 1, 1), dt.date(2026, 12, 1))) == 12
    assert d["ytd_totals"] == {"clicks": 10, "totalNo": 1, "totalComm": 1.5, "pendingComm": 1.5, "confirmedComm": 0}, d["ytd_totals"]
    assert d["last_month_totals"]["clicks"] == 5 and d["this_month_totals"]["clicks"] == 1
    assert [r["advertiserName"] for r in d["ytd"]] == ["Homebase", "Pro Breeze"]
    md = markdown(d)
    assert "November 2026: 5 clicks, 1 transactions" in md and "Joined programmes (2)" in md, md
    # missing token must surface as AuthError, not a crash
    os.environ.pop("AWIN_TOKEN", None)
    try:
        get("/x")
        raise AssertionError("expected AuthError")
    except AuthError:
        pass
    print(md)
    print("\nselftest OK")


def main(argv):
    if "--selftest" in argv:
        return selftest()
    try:
        if "--check" in argv:
            print(f"Awin API OK – {len(api_programmes('joined') or [])} joined programmes")
            return
        d = collect(dt.date.today(), api_fetch, api_programmes)
    except AuthError as e:
        sys.exit(f"AUTH: {e}. Fall back to the Claude-in-Chrome read (affiliate-check playbook) and tell Dylan in one line.")
    print(json.dumps(d, indent=2) if "--json" in argv else markdown(d))


if __name__ == "__main__":
    main(sys.argv[1:])
