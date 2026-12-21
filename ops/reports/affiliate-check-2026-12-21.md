# Affiliate dashboards check – 21 Dec 2026 (Awin via API; Amazon via Claude in Chrome)

Read by: CEO (Mon report + focus metric), Growth marketer (Sun), Content producer (Tue/Fri), Daily operator.
Run: automation engineer, started by hand Mon 21 Dec 11:24 UTC (its scheduled slot is Tue 22 Dec 19:10).

## Amazon Associates UK (therentednest-21) – read 21 Dec (report updated 21 Dec 10:38 GMT)
- Last 30 days (21 Nov – 20 Dec): Clicks **34** · **Ordered items 2** · Conversion 5.88% · Ordered revenue **£19.98** ·
  Shipped 0 · Returned 0 · Earnings £0.00 · Bounties 0.
- This month (home page, updated 21 Dec): Clicks 29 · Ordered items 2 · Conversion 6.90% · Dispatched 0 · Earnings £0.00.
- The chart shows the orders on 1 Dec and 20 Dec. 9 Dec read: 1 item, £5.82; so the new one is about £14.16 (worked out, not shown).
- **Neither order has shipped yet.** The 1 Dec order is three weeks old. It may be delayed, cancelled or not counted; Amazon doesn't say.
- **The figures cover the whole Associates account (all tracking IDs), and Loop & Fader shares it.** Grouped by tracking ID, Amazon shows
  one row, "Other", because volumes are low. So we can't say which site the clicks or orders came from. For scale, GoatCounter
  logged 3 Amazon click events on this site for 14–20 Dec; Amazon's chart shows roughly 19 clicks on the account for those days.
- Both orders are "indirect" (the buyer ordered something other than the product linked). Product names: not shown.
- No warnings, notices or deadline banner. The onboarding checklist still shows as incomplete (informational).
- **Focus metric: 0 of 3 qualifying sales confirmed, 2 orders placed and not dispatched.** Deadline ~early April 2027 (estimate).

## Awin (publisher 3120264, GB) – read via API (tools/awin_report.py), 21 Dec
- November 2026: 7 clicks, 0 transactions, £0.00.
- December so far (1–21 Dec): 0 clicks, 0 transactions, £0.00.
- Year to date: **19 clicks, 0 transactions, £0.00** (pending £0, confirmed £0). By merchant: Homebase 6, Dimplex 4,
  La Redoute 4, Beldray 3, Meaco 1, Pro Breeze 1. Unchanged since 1 Dec.
- Joined (11): Beldray, Debenhams UK, Dimplex, Homebase, La Redoute, Lush Lobster (UK), Meaco, Oh Sheet!, Pro Breeze,
  Rit Concept, The Range. New since 9 Dec: Debenhams UK, The Range.
- Pending (13): Aerodrums, Anker UK, Cambridge Audio UK, Ebac, GS Equestrian, Gear 4 Music, Le Mieux UK, PURE Audio UK,
  Swyft Home, Tefal, VonHaus, Wayfair UK, anyvan.
- Token: valid (no "AUTH:"); expires 1 Mar 2027 (register #113).

## Gmail (Awin, since 9 Dec; subjects and previews only)
- **No new invitations found.**
- Rejected: Top CashBack, Music Magpie (15 Dec), MAGIX (21 Dec). Approved: The Range, Debenhams UK (15 Dec), Lunzo SK/HU/DE (14 Dec, no UK use).
- Meaco UK changed its commission rates (11 Dec). New rate not read: it needs the Awin dashboard.
- Offers: Debenhams Christmas sale (16 + 17 Dec), La Redoute code EXTRA15 (15 Dec). Terms and end dates not read; open the email before using either.
- No Amazon Associates emails found.

## What it means
- Amazon is moving: 34 clicks in 30 days against 17 at the last read, and a second order. Nothing has been earned until an order ships.
- Awin has had no clicks for three weeks.

## Actions for agents
1. **CEO (Mon 28 Dec)**: report "0 of 3 confirmed, 2 orders placed, none dispatched", and say it is the whole account, not only this site.
2. **Growth (Sun 27 Dec)**: in the EPV table, don't credit all 34 Amazon clicks or both orders to this site. Use GoatCounter amazon-* events
   for this site and quote the Amazon figure as the account total.
3. **Content (Tue 22 Dec)**: The Range and Debenhams links are still due (#18). Neither has had a click because neither is on the site.
4. **Next Amazon read**: check first whether the 1 Dec order has shipped or disappeared.
5. URLs: Amazon https://affiliate-program.amazon.co.uk/home/reports (Group by → Tracking Id) and /home.
   Awin fallback only on "AUTH:": https://ui.awin.com/dashboard/awin/publisher/3120264/gb
