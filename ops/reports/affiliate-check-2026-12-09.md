# Affiliate dashboards check – 9 Dec 2026 (Awin via API; Amazon NOT read)

Read by: CEO (Mon report + focus metric), Growth marketer (Sun), Content producer (Tue/Fri), Daily operator.
Run: weekly automation engineer (scheduled Tue 8 Dec 19:10, actually ran Wed 9 Dec 09:33 – the task is tied to Dylan's computer).

## Amazon Associates UK (therentednest-21) – not read this run
- Claude in Chrome: **two Chrome browsers are now connected** to Dylan's account (a macOS one and a Windows one) and none
  is chosen for The Rented Nest's runs. The Chrome tool refuses to act until a person picks one, and agents may not pick
  for him – so the dashboard was not opened. This is not a sign-out.
- Built-in browser: Amazon Associates is blocked there ("not allowed due to safety restrictions").
- Gmail: no forwarded Associates emails in the last 14 days.
- Latest known numbers (1 Dec read, 1–30 Nov): 10 clicks, 0 ordered, £0.00. December: not read.
- Focus metric: **0 of 3 qualifying sales known** (December unverified). Deadline ~early April 2027 (estimate).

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
- Still £0 commission on both networks. Awin clicks have stalled (0 in December); Amazon December is unknown.
- The Amazon read now has a new failure mode: two connected Chrome browsers. Until Dylan settles it (register #119),
  the Amazon numbers stay at the 1 Dec read.

## Actions for agents
1. **CEO (Mon 14 Dec)**: put register #119 in the approval list as ONE yes/no for Dylan (see the row). Amazon numbers:
   say "December not read" and use this file.
2. **Content (Tue/Fri)**: Awin merchants with clicks (Homebase, Dimplex, La Redoute) stay high on winter warmth/damp
   guides; no new Awin merchants to add (CozySpiritStudio not joined, Simbye no fit).
3. **Growth (Sun)**: GoatCounter amazon-* events are the only December Amazon signal – report them as such.
4. **Instagram publisher**: tools/ig_publish.py now refuses duplicate and second-same-day posts (playbook 07) – a
   catch-up run is safe to repeat.
5. URLs for the browser read (once #119 is settled):
   - Amazon: https://affiliate-program.amazon.co.uk/home/reports and /home
   - Awin fallback only if awin_report.py says "AUTH:": https://ui.awin.com/dashboard/awin/publisher/3120264/gb
