# Affiliate dashboards check – 9 Dec 2026 (Awin via API; Amazon via Claude in Chrome on the Mac, read later the same morning)

Read by: CEO (Mon report + focus metric), Growth marketer (Sun), Content producer (Tue/Fri), Daily operator.
Run: weekly automation engineer (scheduled Tue 8 Dec 19:10, actually ran Wed 9 Dec 09:33 – the task is tied to Dylan's computer).

## Amazon Associates UK (therentednest-21) – read 9 Dec (report updated 9 Dec 01:43 GMT)
- First attempt failed: two Chrome browsers connected (macOS + Windows), none chosen. Dylan then said (9 Dec, in chat):
  "Rented Nest tasks should always use the Chrome on my Mac" – the macOS browser was selected and the read repeated.
- Last 30 days (9 Nov – 8 Dec): Clicks **17** · **Ordered items 1** · Conversion 5.88% · Ordered revenue **£5.82** ·
  Shipped 0 · Returned 0 · Earnings £0.00 · Bounties 0. Product-level report: "No data found" (low volume – Amazon hides it).
- This month (1–8 Dec, home page): Clicks 8 · Ordered items 1 · Conversion 12.50% · Dispatched 0 · Earnings £0.00.
  So the order was placed in December. Which product: not shown.
- Home page: no warnings, notices or deadline banner. Onboarding checklist still shows as incomplete (informational only).
- **Focus metric: 0 of 3 qualifying sales confirmed – 1 order placed, not yet dispatched.** It counts only once it
  ships and isn't returned (not verified how Amazon counts it toward the 3 – check the Operating Agreement wording before
  reporting it as 1 of 3). Deadline ~early April 2027 (estimate).

## Awin (publisher 3120264, GB) – read via API (tools/awin_report.py), 9 Dec
- November 2026: 7 clicks, 0 transactions, £0.00.
- December so far (1–9 Dec): 0 clicks, 0 transactions, £0.00.
- Year to date: **19 clicks, 0 transactions, £0.00** (pending £0, confirmed £0). By merchant: Homebase 6, Dimplex 4,
  La Redoute 4, Beldray 3, Meaco 1, Pro Breeze 1. Unchanged since 1 Dec.
- Joined (9): Beldray, Dimplex, Homebase, La Redoute, Lush Lobster (UK), Meaco, Oh Sheet!, Pro Breeze, Rit Concept.
  **Simbye is not in the API's joined list** although Awin emailed "Welcome to Simbye" (7 Dec) and a commission-rate
  change for Simbye (7 Dec) – not verified why (it may be a non-GB programme the API filters out). No action: Simbye has no
  place on the site anyway.
- Pending (8): Ebac, GS Equestrian, Le Mieux UK, Swyft Home, The Range, VonHaus, Wayfair UK, anyvan.
- Token: valid (no "AUTH:"); expires 1 Mar 2027 (register #113).

## Gmail (Awin, since 1 Dec)
- **New invitation 8 Dec: CozySpiritStudio INTL** (US-printed posters, 20%, 30-day cookie, aimed at US/Canada buyers).
  Poor fit for UK renters (US shipping). Agents don't join; nothing for Dylan unless he wants it.
- Naylors UK rejected the application on 3 Dec (equestrian – Saddle & Sundry's business, not The Rented Nest's).
- La Redoute promo emails: codes EXTRA (8 Dec), HOME, XMAS – terms and expiry not read; open the email before using one.
- Oh Sheet! welcome and Lush Lobster "membership active" (7 Dec) – match the API.

## What it means
- **First Amazon order** (1 item, £5.82 ordered revenue, December) – the first sign of buyer intent converting. Amazon clicks
  are up (17 in 30 days v 10 in November). Awin has stalled (0 clicks in December).
- Browser choice settled by Dylan (#120): Rented Nest Chrome runs always use the macOS browser.

## Actions for agents
1. **CEO (Mon 14 Dec)**: report the first Amazon order (1 ordered, £5.82, not yet dispatched) – "0 of 3 confirmed, 1
   pending dispatch". #120 is done, nothing to ask.
2. **Content (Tue/Fri)**: Awin merchants with clicks (Homebase, Dimplex, La Redoute) stay high on winter warmth/damp
   guides; no new Awin merchants to add (CozySpiritStudio not joined, Simbye no fit). Amazon is converting – keep Amazon
   buttons above the fold on the December gift pages.
3. **Growth (Sun)**: GoatCounter amazon-* events are the only December Amazon signal – report them as such.
4. **Instagram publisher**: tools/ig_publish.py now refuses duplicate and second-same-day posts (playbook 07) – a
   catch-up run is safe to repeat.
5. URLs for the browser read (Claude in Chrome, macOS browser – see 00):
   - Amazon: https://affiliate-program.amazon.co.uk/home/reports and /home
   - Awin fallback only if awin_report.py says "AUTH:": https://ui.awin.com/dashboard/awin/publisher/3120264/gb
