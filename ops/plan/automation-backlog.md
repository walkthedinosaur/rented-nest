# Automation backlog – The Rented Nest

Owner: weekly automation engineer (Tue evening). Ranked by how much of Dylan's input, or how many missed/broken runs, each
item removes. Do the top item end-to-end each week (build, prove, document); re-rank every run.

| Rank | Item | What it removes | Status |
|---|---|---|---|
| 1 | **Chrome browser choice for unattended runs** – two Chrome browsers connected (macOS + Windows), none selected; the Chrome tool won't act until a person picks | Failed Amazon reads (9 Dec), possible missed Story stickers / comment drafts | ONE yes/no for Dylan (register #119). On yes: add the "select the macOS browser, never Windows" rule to 00 + 07 (as Saddle & Sundry already has) |
| 2 | Instagram publisher misses slots on "usage limit reached" (Fri 4 + Mon 7 Dec) and catch-ups are manual | Missed posts; risk of double posts during catch-up | PART DONE 9 Dec – duplicate + 1-a-day guards in ig_publish.py (#120), so any catch-up is safe. Still open: an automatic same-day retry. Needs a task change (extra catch-up slot) = Dylan's call; raise only if another slot is missed |
| 3 | Feed carousels fully on the Graph API; retire the browser fallback | Mac dependency for feed posts | WAITING – review Tue 15 Dec (cloud runs 30 Nov – 14 Dec). So far: 30 Nov OK, 2 Dec Reel OK, 4 + 7 Dec failed on usage limit (not API faults) |
| 4 | This weekly task is tied to Dylan's computer (bound device) – the Tue 8 Dec 19:10 run only started Wed 09:33 | Late affiliate numbers | Only the Amazon read needs the computer, and it is blocked anyway (#119). Moving it to the cloud = task change, Dylan's call – propose in the CEO list only if it slips again |
| 5 | Story link stickers still need the Mac (Business Suite in Chrome) | Missed Stories when the Mac is off | NO API ROUTE – the Graph API can't add link stickers |
| 6 | Amazon Associates numbers need a browser | Mac dependency for the focus metric | NO API for new accounts (PA-API needs qualifying sales); Amazon is blocked in the built-in browser. Fallback: forwarded Associates emails (none in the last 14 days) |
| 7 | Other DYLAN rows (#34 Bing sign-in, #53 Pin Spacing, #68 indexing requests) | Small one-off asks | Low value; leave in the CEO list |
| – | ~~Awin numbers via the API~~ | | DONE – token in both prompts; 9 Dec read OK from the cloud with no browser. Renewal #113 (by 22 Feb 2027) |
| – | ~~Old Instagram reminder task~~ | | DONE 2 Dec (#110) |

## Scheduled-task check – 1 Dec 2026 (list_triggers)
All Rented Nest tasks enabled, none suspended (no re-enable needed): Daily operator, CEO (cloud), Growth (cloud – last run
29 Nov FAILED: usage limit), SEO (cloud), content production, renter questions, Instagram publisher (cloud), Instagram Story
links (Mac), Instagram comment drafts, Instagram reminder (superseded – #110), Automation engineer. Old computer-bound CEO,
Growth and SEO copies off as intended. Nothing that runs on the Mac could move to the cloud: the Story-links task needs
Business Suite in Chrome (no API route) and the comment-drafts task needs the signed-in browser.

## Scheduled-task check – 9 Dec 2026 (list_triggers)
All Rented Nest tasks seen are enabled and none suspended – nothing re-enabled. Instagram publisher's last run (Mon 7 Dec)
FAILED: usage limit (the post went out by hand on 8 Dec). Automation engineer is computer-bound (ran 14 h late). Nothing
moved to the cloud this run: every move is a task change that needs Dylan's yes (backlog 2 and 4).

## Log
- 1 Dec 2026: built tools/awin_report.py (rank 1). Proof: `--selftest` OK (month chunking, merge, totals, markdown,
  missing-token path); live call to api.awin.com returns 401 without a token and the tool exits with the fallback message.
- 1 Dec 2026 (later): live run with Dylan's token OK – `--check` 7 joined programmes; report matched the Chrome dashboard (YTD 19 clicks, 0 sales; Nov 7 clicks). Remaining: Dylan pastes the token line into the 2 task prompts (#111); renewal by 22 Feb 2027 (#113).
- 9 Dec 2026: Awin read from the cloud with the prompt token – first fully unattended Awin read (no browser). Amazon not
  read: two Chrome browsers connected (#119). Built ig_publish.py guards (#120): selftest 6/6, live 401 path checked.
