# 07 – Instagram posts (part of the Friday content run)

Account: @therentednestonline (https://www.instagram.com/therentednestonline/), created by Dylan 30 Oct 2026.
Agents CANNOT post to Instagram (no connector; publishing on Dylan's behalf needs his yes each time). So agents MAKE the
posts and Dylan schedules them (Meta Business Suite or Instagram's own scheduler) – about 10 minutes a week.
Bio link: https://therentednest.co.uk/links?utm_source=instagram (page /links lists featured + 12 newest guides; the
featured list is content/links.html – max 5: the guides behind next week's 3 posts + the top 2 Amazon-click guides from the
latest growth review; nothing out of season. Updated every Friday run in step 5a – /links is the site's #1 landing page
(GoatCounter 28 Oct–15 Nov: 13 of 49 visits), and on 15 Nov it still led with Halloween).

## Volume (new account – same lesson as Pinterest, 30 Oct)
- 3 carousel posts a week, no more, until the Growth review shows Instagram visits growing (GoatCounter campaign
  utm_source=instagram). Never post the same guide twice in 14 days.
- PLUS (Dylan, 17 Dec 2026): 2 renter-question carousels a week from the Thursday run (playbook 06 step 11a), posted
  Thu + Sun. Total: Mon + Fri carousels (Friday run), Wed Reel, Thu + Sun renter-question carousels = 5 feed posts a
  week, still max 1 a day. The Friday run never uses Thu/Sun days.

## Schedule and reminders (set 30 Oct 2026)
- Dylan posts Mon, Wed and Fri. Each post in posts.json has "day" (YYYY-MM-DD, the Mon/Wed/Fri it goes out).
  /social/ lists the next post first, labelled "Post on <day>"; set "posted": true once a post is up (check the
  public profile https://www.instagram.com/therentednestonline/ – posts newer than the last run).
- Scheduled task "The Rented Nest – Instagram reminder" (Mon/Wed/Fri 11:47) pushes Dylan a one-line reminder with
  that day's post. Expected reminder wording from 19 Nov: "post the carousel, then share the Story with a Link sticker to
  <guide URL>" (the Story is the only clickable route to the site; update the scheduled task's prompt only when asked). If no post exists for the day it tells him so – then the next content run must fill the gap first.
- Visual style: theme "pop" (bright colour panel per slide) for everyday posts, "halloween" or another seasonal
  palette for events. Every tip gets a photo that actually shows it; leave it out rather than use a mismatch.
- Seasonal/timely posts (Halloween, Bonfire Night, Black Friday, Christmas, January sales) beat evergreen ones in
  their week – check the calendar when picking guides.

## Steps (Friday content run, after the pins)
1. Pick 3 guides for next week (Mon, Wed, Fri – one each): one gift/seasonal (Nov–Dec), one renter problem (damp, cold, deposit, rules), one
   home/decor idea. Skip any guide used on Instagram in the last 14 days (check ops/instagram/posts.json).
2. For advice guides (no prices) set "end_text" so the last slide doesn't mention prices. For each, add an entry to ops/instagram/posts.json: week = next Monday's date, day = its Mon/Wed/Fri date, slug, theme, cover photo already in
   static/photos (Unsplash free licence, already credited), label, headline ≤12 words, sub line, 4–6 tips taken ONLY
   from the guide's own content (no new claims, no prices), guide URL, caption. Give each tip a "photo" from
   static/photos that actually shows that item or idea (prefer the guide's own section photos; check the alt text) –
   if nothing fits, leave the photo out and the slide renders text-only. Never use a photo that implies we tested it.
3. Caption: hook line, 1–2 lines of value, a question to invite comments, "link in bio", then "#ad – our website guide
   contains affiliate links." if the guide has affiliate links, then 10–15 relevant hashtags (UK renter/home terms).
   No product prices, no testing claims, no invented stats.
4. `python3 tools/make_ig.py <slugs>` – renders slides + story.png into static/social/<week>/<slug>/ and rebuilds
   static/social/index.html (noindex, robots-disallowed). View slide 1, one tip slide and story.png; fix text that overflows.
4a. Story with a Link sticker (added 19 Nov 2026 – carousel slides and captions can't carry clickable links, so Dylan
   couldn't click through from the last slide). Every post gets story.png (1080x1920): the cover without the swipe chip
   in the top two-thirds, "Tap the link below ↓" + a one-line hook, and a dashed "place link sticker here" box. Set
   "story_hook" in posts.json (one line, ≤45 characters, e.g. "The full list of stocking fillers, with prices"; default
   "All N ideas + the details in our full guide"). Keep the top 120px and bottom 250px free of key text (Instagram UI).
   `python3 tools/make_ig.py --story [slugs]` re-renders only the Story images (posts with a hand-made "story" in
   posts.json are kept unless named). /social/ shows the Story under each carousel with: "Post the carousel, then share
   a Story with a Link sticker → <guide URL> (the only clickable link Instagram allows)". Dylan adds the Link sticker
   (sticker icon → Link → paste the guide URL with ?utm_source=instagram&utm_medium=story if he likes) over the dashed box.
4b. `python3 tools/make_reel.py <slugs>` – makes reel.mp4 (9:16, ~17 s, no audio) for each post; /social/ shows a download link. Dylan posts the Reel 1–2 days after the carousel with a trending sound from Instagram's library (never add music ourselves – licensing).
5a. Update the featured list in content/links.html for next week (rule above).
    Same step: refresh the "Black Friday & Christmas picks" block under it (added 19 Nov, register #89) – seasonal, max 6
    items, each = item name + `{{amazon:…|Shop on Amazon UK}}` copied exactly from a current guide + a "Why we picked it"
    link to that guide's h3 anchor; keep the "Ad" line at the top; price only if the guide gives "typically around
    £X–£Y at the time of writing – check current price". Out of season (from 25 Dec) swap to January-sales picks or remove
    the block. Clicks show in GoatCounter as amazon-links (home strip: amazon-home).
5. Build, commit, push with the site. Check https://therentednest.co.uk/social/ returns 200 and shows the new posts.
6. Log "IG: <slugs> for week of <date>" in the content-log entry. The Monday CEO message reminds Dylan the week's
   posts are ready at therentednest.co.uk/social/.

## Following (30 Oct 2026)
- Followed (all checked as real, active accounts): @stephkaluza, @emmajanepalin, @charlottejacklin, @londonrentersunion,
  @georgiewebart, @apartmenttherapy, @ikeauk, @ourcuratedabode, @dunelmuk, @habitatuk. The account follows 44 in total
  (Dylan also followed some himself).
- Limit: new account – at most 10 new follows a day, spaced out, and no mass unfollowing. Agents follow only
  when Dylan asks. Not found / wrong account: @shelter (Australian gym), @generationrent, @citizensadvice, @dunelm,
  @livingetc (Australian shop) – don't follow these.
- Growth comes from comments: a helpful, non-salesy comment on @stephkaluza / @emmajanepalin posts beats more follows.
- Comments: agents may DRAFT comments (1–2 sentences, helpful, on-topic, no links, no selling, no claims of personal
  experience the brand doesn't have) but post only after Dylan says yes to each one – posting is public. Max ~5 a day.
  30 Oct: posted 1 approved comment on @emmajanepalin's secondhand-shopping reel (p/DfAkb1FIICQ).

## Agent posting method (proven 29 Nov 2026) – RETIRED 21 Dec 2026
**Don't use this for feed posts.** The cloud Graph API route below is the only one: 7 of 7 API publishes worked between 30 Nov and
20 Dec, and the misses on 4, 7, 11 and 18 Dec were Claude usage limits, which stop browser runs too (17 Dec: cause not found). If a feed post was missed, leave it: the
publisher's catch-up or the queue re-plan picks it up. This applies to the Story task as well. Kept for reference only.
Standing permission from Dylan – post posts.json entries Mon/Wed/Fri, max 1 feed post a day, from @therentednestonline only.
1. Claude in Chrome. Check the profile shows therentednestonline (never dylanwhite9058). Never enter passwords – if logged out, stop and tell Dylan.
2. Open Create → Post. Keep that tab; open a second tab for slides.
3. For each slide in order: open the PNG URL, run JS to set html/body/img `cursor:none`, body `margin:0;overflow:hidden`, img `100vw x 100vh, object-fit:fill` (await img.decode()), hover at the top-right corner, take a full-scale screenshot (not scaled), then upload_image that screenshot ID into the Create dialog's file input (re-find the gallery input after the first add).
4. Crop 4:5 → Next → Next. Paste caption.txt exactly.
5. HARD RULE (Dylan, 29 Nov): never share to Dylan's personal Facebook. Auto-share was switched OFF in Accounts Centre on 29 Nov (posts and stories). Before Share, check "Share to → Dylan's personal Facebook profile" is OFF; if it shows on, switch it off ("Don't share this post"). If unsure, don't post – tell Dylan.
6. Share, wait for "Your post has been shared", confirm it tops the profile grid, then set `posted` + `url` in posts.json, commit and push.
Known limit: screenshot route gives ~500px-wide slides. If quality complaints arise, move to the Meta Content Publishing API.

## Story with a clickable link sticker (proven 29 Nov 2026) – do this for EVERY feed post and Reel
Why: Instagram only allows free clickable links in Stories. Each post gets a matching Story pointing at its guide.
Setup (done 29 Nov): Facebook Page "The Rented Nest" (id 61597237133331) created by Dylan's approval and connected to @therentednestonline in a "The Rented Nest" business portfolio. Meta Business Suite: business_id 2527886174287701, asset_id 1486599834540877.
1. Make the Story: `python3 tools/make_ig.py --story <slug>` → static/social/<week>/<slug>/story.png (1080x1920; centre band left clear for the sticker). Build, push, wait until the PNG is live.
2. Claude in Chrome → https://business.facebook.com/latest/home?asset_id=1486599834540877&business_id=2527886174287701 → **Create story**. Close any promo popups (never "Invite friends").
3. "Share to": untick **The Rented Nest** Facebook Page so only **therentednestonline** (Instagram) is ticked. Facebook Page posting isn't covered by Dylan's standing permission.
4. Attach the full-size file with the relay (Business Suite blocks fetching our site, and the screenshot route gives a landscape image):
   a. JS in the Business Suite tab: listen for `message` events with `data.kind==='rn-files'` and save `data.files` as File objects in `window.__rnfiles`; add a temporary fixed button whose onclick does `window.open('https://therentednest.co.uk/tools/relay.html?src=/social/<week>/<slug>/story.png?v='+Date.now(),'rnrelay','popup,width=400,height=300')`.
   b. Real-click that button (popups need a real click). Check `window.__rnfiles` holds the file, then remove the button.
   c. Patch `HTMLInputElement.prototype.click` and `.showPicker`: for file inputs, set `this.files` from `window.__rnfiles` (via DataTransfer), dispatch input and change, and return without opening the OS dialog.
   d. Real-click **Add photo/video**. One 1080 × 1920 item should appear (remove any duplicate).
5. Click **Edit** → **More stickers** → **Link**. Paste the guide URL with `?utm_source=instagram&utm_medium=story&utm_campaign=<slug>` and sticker text such as "See all the gifts" (25 chars max). Apply, then Apply. The sticker lands in the centre band under "Tap the link ↓" and can't be dragged, which is why the template leaves that band clear.
6. Check the preview, then press **Share** (Share now). Verify it on instagram.com ("Your story" ring), and check the Accounts Centre auto-share to Dylan's personal Facebook is still OFF.
7. Log it in posts.json (`story_posted` date) and in ops/reports/ops-daily.md.
Seen 8 Dec 2026: the Link sticker now lands around 40% down the story (over the photo, above "Tap the link below ↓"), not in the reserved band, so the dashed "place link sticker here" placeholder stays visible and the arrow points away from it. Next content run: change the --story template in tools/make_ig.py so the clear band sits where the sticker lands (or drop the placeholder and arrow), then re-render pending story.png files.
Reels (next to prove): Business Suite → Create reel accepts video. Try the same relay plus click-patch with reel.mp4. If it works, use it for Reels and a full-size carousel, and drop the low-res screenshot route.

## GitHub Action (approved by Dylan 21 Dec 2026) – posts without a Claude run
- `.github/workflows/instagram.yml` tries four times each evening (16:17, 17:47, 19:17, 20:47 UTC). It runs
  `ig_publish.py --auto --window 16-22`, which follows the weekday rules below and posts nothing outside 16:00–21:59 UTC,
  then `tools/ig_save.sh` commits posts.json and an ops-daily line. Why four tries and a window (22 Dec 2026): the first
  scheduled runs on 21 Dec started ~6 hours late (23:36 and 01:53 UTC); a run after midnight would have posted the next
  day's entry at 2am. A day with no run inside the window is caught up by the normal missed-post rules.
- IG_TOKEN secret: added by Dylan 21 Dec 2026; the "check" run passed at 12:47 UTC. Agents never handle that token.
- Reading results without the Actions page: `gh api "repos/walkthedinosaur/rented-nest/actions/runs?per_page=10"` and
  `.../actions/runs/<id>/jobs` (step "Publish what is due" success/skipped). Log text isn't readable from a cloud run;
  a real post shows as a "GitHub Action" line in ops-daily.md and a commit by the Action.
- Test: Actions → Instagram publisher → Run workflow → "check" (tests the token, posts nothing). A failed run shows red in Actions.
- Content still comes from the content and questions runs: slides, caption.txt, story.png and reel.mp4 must be built and pushed first.
- Preview what is due: `python3 tools/ig_publish.py --auto --dry-run`. To hold a post back, set "skipped" with a reason in posts.json.
- Off switch: Actions → Instagram publisher → "…" → Disable workflow.
- The Claude task "Instagram publisher (cloud)" stays on until the first Action post has worked, then Dylan has it switched off.
  The one-post-a-day guard covers the overlap unless both start at the same moment.
- Public repo: never add push or pull_request triggers to this workflow.

## Cloud publishing via the Instagram Graph API (live 29 Nov 2026) – the PRIMARY route
- `tools/ig_publish.py` publishes full-size carousels and Reels from the cloud; no Mac or browser is needed. The token (system user RentedNestPublisher, never expires) is held ONLY in the cloud scheduled task's prompt as IG_TOKEN. Never commit it, log it or put it in a report.
- Schedule (cloud task "Instagram publisher"): Mon + Fri = next due carousel (`--next`); Wed = a Reel of the most recent carousel with a reel.mp4 (`<slug> --reel`; build it with tools/make_reel.py if missing); Thu + Sun (from 17 Dec 2026) = the renter-question carousel whose day is today. Every carousel day posts the entry whose "day" is today first, then the oldest missed one. Max 1 feed post a day. The Mac Story-links task also runs Thu + Sun.
- Catch-up (Dylan, 8 Dec 2026): the same task also runs Tue + Sat at 18:40. It posts only if the Mon/Fri carousel was missed the day before (no posts.json entry posted yesterday, no publish line in ops-daily) and nothing went to the feed that day; otherwise it stops with no log line.
- The API never cross-posts to Facebook, so Dylan's personal profile is safe by design.
- The Mac task "Instagram Story links" runs 15 min later and only adds the Story with a link sticker through Business Suite (the API can't do stickers). If the Mac is off, only the Story is missed.
- If the API returns an auth error, the token was revoked: tell Dylan in one line and stop.
- The browser carousel method above is retired (21 Dec 2026). There is no browser fallback for feed posts.
- Missed posts (21 Dec 2026): after every publish `ig_publish.py` runs `tools/ig_queue.py`, which moves each missed entry to its next
  free slot (renter questions Thu/Sun, the rest Mon/Fri; 1 a day; 14 days between posts for one guide). Commit the posts.json change
  with the publish. Before this, a missed post was stranded once every Mon/Fri was filled.
  `python3 tools/ig_queue.py` shows the next 14 days, with gaps, missing files and missed posts; add `--fix` to re-plan by hand.
- Seasonal entries: add `"expires": "YYYY-MM-DD"` (last day the post makes sense) in posts.json, so a missed one is reported, not posted late.
- Chrome browser (Dylan, 9 Dec 2026): if several Chrome browsers are connected and none is selected, select the macOS
  one (select_browser); never the Windows one; no macOS browser or more than one → stop and say so. Rule in 00.
- Safety guards (9 Dec 2026): before every publish, `ig_publish.py` reads the account's last 15 posts. (1) If this entry
  is already live (same caption start, same kind – carousel or Reel), it posts nothing and records the live date and
  permalink in posts.json – commit that. (2) If anything was already posted to the feed today (UTC), it posts nothing and
  prints "already posted today". Both exit 0, so re-running a failed or caught-up slot can never double-post. `--force`
  overrides (2) only, and only when Dylan asks for a second post that day. Offline test: `python3 tools/ig_publish.py --selftest`.
