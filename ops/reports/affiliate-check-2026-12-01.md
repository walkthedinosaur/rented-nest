# Affiliate dashboards check – 1 Dec 2026 (Claude in Chrome: Amazon signed in, **Awin signed out**)

Read by: CEO (Mon report + focus metric), Growth marketer (Sun), Content producer (Tue/Fri), Daily operator.
Run: weekly automation engineer (Tue evening).

## Amazon Associates UK (therentednest-21) – 1–30 Nov 2026 (report updated 1 Dec 01:50 GMT)
- Clicks **10** · Ordered items 0 · Dispatched 0 · Conversion 0.00% · Earnings £0.00 · Bounties 0.
- (30 Nov check, 31 Oct–29 Nov: 8 clicks – so 2 more clicks landed at the end of November, still no order.)
- Home page: no warnings, deadline banner or account notices. Onboarding checklist still shows as incomplete (informational only).
- Focus metric: **0 of 3 qualifying sales**. Deadline ~early April 2027 (estimate – not shown in the dashboard).

## Awin (publisher 3120264, GB) – NOT READ: signed out
- ui.awin.com redirected to the Awin sign-in page (id.awin.com). Agents never enter passwords, so no numbers this week.
  Last known (30 Nov): November 1–29 7 clicks, 0 transactions, £0; YTD 19 clicks, 0 sales.
- From Gmail (read-only, last 3 days):
  - **1 Dec 15:31 – "Welcome to the Rit Concept Affiliate Programme"**: the account has *joined* Rit Concept (UK furniture and
    homeware – sofas, sofa beds, storage, décor). No agent joined it (agents never join programmes). It was one of the 3
    invitations on 30 Nov. Not in ops/awin-applications.xlsx and **not to be used in content until Dylan confirms he joined
    it** (register #112).
  - La Redoute UK: festive savings code "XMAS" email (terms/expiry not read – check the email before using it).
- New invitations: not readable while signed out.

## What it means
- Amazon clicks are creeping up (10 in November) but conversion is still 0. Reach and buyer intent remain the bottleneck.
- The Awin read breaks whenever Awin signs the browser out (it did between 30 Nov and 1 Dec). Fix built this run:
  `tools/awin_report.py` reads Awin from the cloud through the Awin API with a one-off token – see register #111.

## Actions for agents
1. **CEO (Mon 7 Dec)**: put register #111 in the approval list as ONE step for Dylan (create the Awin API token and paste it
   in chat – this replaces every future "sign in to Awin again" ask), and #112 (did he join Rit Concept?). Read Amazon from
   this file; Awin numbers are last week's.
2. **Content (Tue/Fri)**: unchanged from 30 Nov – one buyer-intent winter warmth/damp guide a week with Awin merchants high on
   the page; December focus Amazon gift guides with last-order dates. Do not add Rit Concept links until #112 is closed.
3. **Growth (Sun)**: compare GoatCounter amazon-* events for November with Amazon's 10 clicks.
4. **Daily operator**: an Amazon button above the fold on the best-traffic page each day (unchanged).
5. URLs for the browser read (fallback until #111 is done):
   - Amazon: https://affiliate-program.amazon.co.uk/home/reports (summary) and /home
   - Awin: https://ui.awin.com/dashboard/awin/publisher/3120264/gb and https://ui.awin.com/affiliate/3120264/report/merchant-performance/index/network/awin/dateRange/yearToDate
