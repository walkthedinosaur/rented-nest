# Automation backlog – The Rented Nest

Owner: weekly automation engineer (Tue evening). Ranked by how much of Dylan's input, or how many missed/broken runs, each
item removes. Do the top item end-to-end each week (build, prove, document); re-rank every run.

**Already ran today?** If ops/reports/affiliate-check-<today>.md exists and the Log below has an entry dated today, the
run has been done (e.g. it was started by hand earlier). Stop and reply "Automation engineer: already ran today" – don't
repeat the reads. (22 Dec 2026: started by hand at 14:02 UTC with its scheduled slot still due at 19:10.)
A late firing counts as its scheduled date: the 22 Dec 19:10 slot fired 23 Dec 09:33 UTC and stopped here, because 22 Dec
was already done.

| Rank | Item | What it removes | Status |
|---|---|---|---|
| 1 | Instagram via the GitHub Action: prove one real post, then switch the Claude publisher off (#137) | About 7 Claude runs a week, and the usage-limit misses (4, 7, 11, 18 Dec) | IG_TOKEN added by Dylan 21 Dec, "check" passed. 22 Dec: posting window + 4 evening tries added (#138), because the first scheduled runs started ~6 h late. First real post due Wed 23 Dec (stay-warm-cold-flat Reel). Then Dylan switches off "Instagram publisher (cloud)" |
| 2 | This task and the Story task are tied to Dylan's computer | Late runs; the Story task switches itself off when the Mac sleeps | Only the Amazon read and the Story stickers need it. Moving the rest is a task change = Dylan's call |
| 3 | Amazon numbers need a browser, and can't be split by site | Mac dependency for the focus metric | No API route for new accounts, as far as we know. Split by tracking ID shows "Other" until volumes rise |
| 4 | Pinterest RSS feeds connected to boards (#129) | Pinterest posting stops 12 Jan without it | Dylan's (Pinterest settings, his account) – the CEO list on 28 Dec gives him the 4 feed URLs |
| 5 | Other DYLAN rows (#12 Kit form, #34 Bing, #68 indexing, #135 Ad labels) | Small one-off asks | No agent route (account settings / editing published pins); leave in the CEO list |
| – | ~~Repo push access for this task (#122)~~ | | DONE 22 Dec – pushed directly (0217b3a) |
| – | ~~Duplicate run when this task is started by hand~~ | | DONE 22 Dec – "Already ran today?" rule above |
| – | ~~Feed carousels fully on the Graph API; browser fallback retired~~ | | DONE 21 Dec (#136) – 7 of 7 API publishes OK |
| – | ~~Missed posts stranded in the queue~~ | | DONE 21 Dec (#136) – tools/ig_queue.py |
| – | ~~Story link stickers via the API~~ | | NO ROUTE – the Graph API can't add link stickers |
| – | ~~Chrome browser choice for unattended runs~~ | | DONE 9 Dec (#120) |
| – | ~~Awin numbers via the API~~ | | DONE. Token renewal #113 (by 22 Feb 2027) |
| – | ~~Old Instagram reminder task~~ | | DONE 2 Dec (#110) |

## Scheduled-task check – 22 Dec 2026 (list_triggers, enabled=false filter, all pages)
No Rented Nest task is disabled or suspended, so nothing was re-enabled (the disabled list holds only old Loop & Fader /
Saddle & Sundry copies and a Friday principles check – not ours). "Automation engineer (weekly)" still runs on the 8th and
22nd at 19:10 UK and is computer-bound; this hand run will be followed by tonight's slot (see "Already ran today?").

## Scheduled-task check – 21 Dec 2026 (list_triggers, all pages)
All Rented Nest tasks that should be on are enabled and none is suspended, so nothing was re-enabled. "Instagram Story links (Mac)" was off
this morning and is on again (changed 10:58 UTC, ran 10:59). Last run failed on the usage limit: content production (Fri 18 Dec); next run Tue 22 Dec.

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
  read: two Chrome browsers connected (#120). Built ig_publish.py guards (#121): selftest 6/6, live 401 path checked.
- 9 Dec 2026 (later): Dylan chose the Mac Chrome (#120); Amazon read OK – first order (1 item, £5.82, Dec). Push still refused (#122).
- 21 Dec 2026: retired the browser fallback for feed posts and built tools/ig_queue.py (#136). Trigger: the Thu 17 Dec renter question had
  been missed and the publisher's rules would not have reached it until Fri 15 Jan. Awin read OK; Amazon read OK (2 orders, none shipped).
- 22 Dec 2026: Instagram Action hardened (#138). Found: IG_TOKEN is in and the 21 Dec "check" passed, but the two first
  scheduled runs started ~6 h late (23:36 and 01:53 UTC) – a retry after midnight would post the next day's entry at 2am.
  Built: `ig_publish.py --window START-END` (posts nothing outside it) and four evening tries (16:17–20:47 UTC, window 16-22).
  Proof: selftest 8/8; on a repo copy with a post due today, `--window 20-22` at 14:06 → "outside the posting window", exit 0,
  no API call; `--window 0-24` → went on to the API (no token → stopped there); bad spec → error. Next 3 picks: Wed 23
  stay-warm-cold-flat Reel, Thu 24 new-tenancy-agreement-sign, Fri 25 heating-broken-christmas. Awin read OK; Amazon read OK (unchanged).
- 23 Dec 2026: the 22 Dec 19:10 slot fired 14 h late (09:33 UTC 23 Dec) and stopped under "Already ran today?" – no
  repeat reads. More evidence for rank 2 (computer-bound task runs late).
