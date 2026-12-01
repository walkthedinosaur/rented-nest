# Affiliate dashboards check – 1 Dec 2026 (Claude in Chrome: both read – Awin after Dylan signed back in, ~20:00)

Read by: CEO (Mon report + focus metric), Growth marketer (Sun), Content producer (Tue/Fri), Daily operator.
Run: weekly automation engineer (Tue evening).

## Amazon Associates UK (therentednest-21) – 1–30 Nov 2026 (report updated 1 Dec 01:50 GMT)
- Clicks **10** · Ordered items 0 · Dispatched 0 · Conversion 0.00% · Earnings £0.00 · Bounties 0.
- (30 Nov check, 31 Oct–29 Nov: 8 clicks – so 2 more clicks landed at the end of November, still no order.)
- Home page: no warnings, deadline banner or account notices. Onboarding checklist still shows as incomplete (informational only).
- Focus metric: **0 of 3 qualifying sales**. Deadline ~early April 2027 (estimate – not shown in the dashboard).

## Awin (publisher 3120264, GB) – read 1 Dec after Dylan signed back in
- First attempt (~19:15) hit the Awin sign-in page; Dylan signed in again in Chrome and the read was repeated.
- Year to date by merchant: Homebase 6 clicks, La Redoute 4, Dimplex 4, Beldray 3, Pro Breeze 1, Meaco 1, Rit Concept 0 –
  **total 19 clicks, 0 transactions, £0 commission** (pending/approved/bonus/declined all £0). Unchanged since 30 Nov.
- December so far: no activity on the dashboard.
- **Rit Concept (131305) now appears among the programmes** – Awin's welcome email came 1 Dec 15:31. No agent joined it.
  Dylan confirmed 1 Dec that he joined it – now Approved (7%, 30-day cookie; #112 closed).
- New advertisers on the dashboard (GB, 27 Nov–1 Dec): Vivid Koncepts, Blugiallo, ARTIFACT, best4hedging, Care Skills
  Training, Little Folks Furniture, Hair Beauty Shop, Robert Andrew Bakery, The Telegraph, Lamberts. None fits a UK renter
  home audience closely (Little Folks Furniture is children's furniture – borderline). Agents don't join; nothing to do.
- Gmail: La Redoute UK festive "XMAS" code email (terms/expiry not read – check the email before using it).

## What it means
- Amazon clicks are creeping up (10 in November) but conversion is still 0. Reach and buyer intent remain the bottleneck.
- The Awin read breaks whenever Awin signs the browser out (it did between 30 Nov and 1 Dec, until Dylan signed in again). Fix built this run:
  `tools/awin_report.py` reads Awin from the cloud through the Awin API with a one-off token – see register #111.

## Actions for agents
1. **CEO (Mon 7 Dec)**: put register #111 in the approval list as ONE step for Dylan (create the Awin API token and paste it
   in chat – this replaces every future "sign in to Awin again" ask). Read Amazon and Awin from
   this file.
2. **Content (Tue/Fri)**: unchanged from 30 Nov – one buyer-intent winter warmth/damp guide a week with Awin merchants high on
   the page; December focus Amazon gift guides with last-order dates. Rit Concept (131305, 7%) is approved: add links on the small living room / sofa-bed / storage guides where a product genuinely fits; test one link first.
3. **Growth (Sun)**: compare GoatCounter amazon-* events for November with Amazon's 10 clicks.
4. **Daily operator**: an Amazon button above the fold on the best-traffic page each day (unchanged).
5. URLs for the browser read (fallback until #111 is done):
   - Amazon: https://affiliate-program.amazon.co.uk/home/reports (summary) and /home
   - Awin: https://ui.awin.com/dashboard/awin/publisher/3120264/gb and https://ui.awin.com/affiliate/3120264/report/merchant-performance/index/network/awin/dateRange/yearToDate
