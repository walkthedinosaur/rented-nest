# Automation backlog – The Rented Nest

Owner: weekly automation engineer (Tue evening). Ranked by how much of Dylan's input, or how many missed/broken runs, each
item removes. Do the top item end-to-end each week (build, prove, document); re-rank every run.

| Rank | Item | What it removes | Status |
|---|---|---|---|
| 1 | **Awin numbers via the API** (`tools/awin_report.py`) instead of the browser dashboard | Every "sign in to Awin again" ask (signed out again 1 Dec); Mac dependency for affiliate numbers; lets CEO/Growth read Awin in the cloud every week | WORKING 1 Dec – live read verified with Dylan's token; selftest passes, live API reachable (401 without token). Needs one token from Dylan (register #111); then add `AWIN_TOKEN` to the CEO + automation-engineer task prompts and run `--check` |
| 2 | Old "The Rented Nest – Instagram reminder" task (Mon/Wed/Fri 11:47) still emails Dylan to post by hand | 3 emails/pings a week + risk of a double post now the cloud publisher posts | ONE CLICK for Dylan (register #110): switch the task off. Agents don't turn tasks off without his say-so |
| 3 | Feed carousels fully on the Graph API; retire the browser fallback | Mac dependency for feed posts | WAITING – needs 2 weeks of clean cloud posts. 1st cloud post 30 Nov OK. Review Tue 15 Dec (cloud runs 30 Nov – 14 Dec) |
| 4 | Story link stickers still need the Mac (Business Suite in Chrome) | Missed Stories when the Mac is off | NO API ROUTE – the Graph API can't add link stickers (see tools/ig_publish.py). Keep on the Mac; operator notes misses |
| 5 | Usage-limit failures (Growth review 29 Nov, travel briefing 1 Dec failed "usage limit reached") | Missed runs | Dylan's call (plan/usage). Agents keep runs short; operator re-runs a failed Rented Nest review the same day if possible |
| 6 | Amazon Associates numbers need the Mac's Chrome | Mac dependency for the focus metric | NO API for new accounts (PA-API needs qualifying sales). Fallback: forwarded Associates emails |
| 7 | Other DYLAN rows (#34 Bing sign-in, #53 Pin Spacing, #68 indexing requests) | Small one-off asks | Low value; leave in the CEO list |

## Scheduled-task check – 1 Dec 2026 (list_triggers)
All Rented Nest tasks enabled, none suspended (no re-enable needed): Daily operator, CEO (cloud), Growth (cloud – last run
29 Nov FAILED: usage limit), SEO (cloud), content production, renter questions, Instagram publisher (cloud), Instagram Story
links (Mac), Instagram comment drafts, Instagram reminder (superseded – #110), Automation engineer. Old computer-bound CEO,
Growth and SEO copies off as intended. Nothing that runs on the Mac could move to the cloud: the Story-links task needs
Business Suite in Chrome (no API route) and the comment-drafts task needs the signed-in browser.

## Log
- 1 Dec 2026: built tools/awin_report.py (rank 1). Proof: `--selftest` OK (month chunking, merge, totals, markdown,
  missing-token path); live call to api.awin.com returns 401 without a token and the tool exits with the fallback message.
- 1 Dec 2026 (later): live run with Dylan's token OK – `--check` 7 joined programmes; report matched the Chrome dashboard (YTD 19 clicks, 0 sales; Nov 7 clicks). Remaining: Dylan pastes the token line into the 2 task prompts (#111); renewal by 22 Feb 2027 (#113).
