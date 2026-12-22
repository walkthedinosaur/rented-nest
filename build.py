#!/usr/bin/env python3
"""Build The Rented Nest static site.

Content lives in content/ as HTML fragments with a small header block:

    title: Page title
    description: One-line summary for search and Pinterest
    kind: guide | page | home
    card: sw-sage            (guides only: card colour)
    date: 2026-10-10         (guides only)
    ---
    <p>Body HTML...</p>

Run `python3 build.py`; output goes to docs/, which GitHub Pages serves.
"""
import html
import json
import re
import shutil
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
OUT = ROOT / "docs"
SITE = "https://therentednest.co.uk"
LOGO = (ROOT / "static" / "logo.svg").read_text()

DISCLOSURE = (
    '<p class="disclosure"><strong>Ad</strong> – this guide contains affiliate links. '
    'If you buy through them we may earn a small commission, at no extra cost to you. '
    '<a href="/disclosure.html">How we make money</a>.</p>'
)


AMAZON_TAG = "therentednest-21"
SHORTCODE = re.compile(r"\{\{amazon:([^|}]+)\|([^}]+)\}\}")
# {{awin:<advertiser id>|<destination url>|<label>}} -> Awin tracked deep link
AWIN_PUBLISHER = "3120264"
AWIN_SHORTCODE = re.compile(r"\{\{awin:(\d+)\|([^|}]+)\|([^}]+)\}\}")


def amazon_link(m, slug="site"):
    query = urllib.parse.quote_plus(m.group(1).strip())
    label = html.escape(m.group(2).strip())
    url = f"https://www.amazon.co.uk/s?k={query}&tag={AMAZON_TAG}"
    # GoatCounter click event (register #82) – count.js picks up data-goatcounter-click
    return (f'<a href="{url}" rel="sponsored nofollow noopener" target="_blank" '
            f'data-goatcounter-click="amazon-{slug}">{label} →</a>')


def awin_link(m, slug="site"):
    mid, dest, label = m.group(1), m.group(2).strip(), html.escape(m.group(3).strip())
    url = ("https://www.awin1.com/cread.php?awinmid=" + mid + "&amp;awinaffid=" + AWIN_PUBLISHER
           + "&amp;ued=" + urllib.parse.quote(dest, safe=""))
    return (f'<a href="{url}" rel="sponsored nofollow noopener" target="_blank" '
            f'data-goatcounter-click="awin-{mid}-{slug}">{label} →</a>')


def parse(path):
    slug = "home" if path.stem == "index" and path.parent == CONTENT else path.stem
    raw = SHORTCODE.sub(lambda m: amazon_link(m, slug), path.read_text())
    raw = AWIN_SHORTCODE.sub(lambda m: awin_link(m, slug), raw)
    head, body = raw.split("\n---\n", 1)
    meta = {}
    for line in head.strip().splitlines():
        key, _, val = line.partition(":")
        meta[key.strip()] = val.strip()
    meta["body"] = body
    rel = path.relative_to(CONTENT).with_suffix(".html")
    meta["url"] = "/" + str(rel).replace("index.html", "")
    meta["out"] = OUT / rel
    return meta


def page(meta, inner):
    title = meta["title"]
    full_title = title if meta.get("kind") == "home" else f"{title} | The Rented Nest"
    desc = html.escape(meta.get("description", ""))
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{desc}">
<meta name="p:domain_verify" content="9048703ba3079bac67a31789bf0f19ed"/>
<link rel="canonical" href="{SITE}{meta['url']}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{'article' if meta.get('kind') == 'guide' else 'website'}">
<meta property="og:url" content="{SITE}{meta['url']}">
<meta property="og:site_name" content="The Rented Nest">
{f'<meta property="og:image" content="{SITE}/photos/{meta["hero"]}">' if meta.get("hero") else f'<meta property="og:image" content="{SITE}/profile-picture.png">'}
{jsonld(meta)}
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="site-header"><div class="wrap">
  <a class="brand" href="/">{LOGO}<span>The Rented Nest</span></a>
  <nav class="nav" aria-label="Main">
    <a href="/#guides">Guides</a>
    <a href="/about.html">About</a>
    <a href="/disclosure.html">How we make money</a>
  </nav>
</div></header>
<main>
{inner}
</main>
<footer class="site-footer"><div class="wrap">
  <div>© 2026 The Rented Nest · Small-space ideas for UK renters<br>As an Amazon Associate we earn from qualifying purchases.</div>
  <nav aria-label="Footer">
    <a href="/about.html">About</a>
    <a href="/disclosure.html">Affiliate disclosure</a>
    <a href="/tools/drying-heating-cost-calculator.html">Running-cost calculator</a>
    <a href="/editorial-policy.html">Editorial policy</a>
    <a href="/privacy.html">Privacy</a>
    <a href="https://www.instagram.com/therentednestonline/" rel="me">Instagram</a>
    <a href="https://www.pinterest.com/therentednestuk/" rel="me">Pinterest</a>
  </nav>
</div></footer>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "20c59278defa48748115ad49217b7e0d"}}'></script><!-- End Cloudflare Web Analytics -->
<script data-goatcounter="https://therentednest.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
"""


GROUPS = [("rent-up", "deposit", "mould", "condensation", "notice", "landlord", "evict", "repairs"), ("dehumidifier", "airer", "warm"), ("christmas", "santa", "gift"), ("storage", "living-room")]


def group_of(url):
    for i, keys in enumerate(GROUPS):
        if any(k in url for k in keys):
            return i
    return -1


def jsonld(meta):
    org = {"@type": "Organization", "name": "The Rented Nest", "url": SITE + "/",
           "logo": SITE + "/profile-picture.png",
           "sameAs": ["https://www.instagram.com/therentednestonline/", "https://www.pinterest.com/therentednestuk/"]}
    if meta.get("kind") == "guide":
        data = [{
            "@context": "https://schema.org", "@type": "Article",
            "headline": meta["title"], "description": meta.get("description", ""),
            "datePublished": meta.get("date", ""), "dateModified": meta.get("updated", meta.get("date", "")),
            "image": [f"{SITE}/photos/{meta['hero']}"] if meta.get("hero") else [],
            "author": org, "publisher": org,
            "mainEntityOfPage": SITE + meta["url"],
        }, {
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": meta["title"], "item": SITE + meta["url"]},
            ],
        }]
    elif meta.get("kind") == "home":
        data = [dict(org, **{"@context": "https://schema.org"}),
                {"@context": "https://schema.org", "@type": "WebSite", "name": "The Rented Nest", "url": SITE + "/"}]
    else:
        return ""
    return "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in data)


def related_block(g, guides):
    mine = group_of(g["url"])
    others = [o for o in guides if o["url"] != g["url"]]
    others.sort(key=lambda o: (group_of(o["url"]) != mine, o.get("date", "")), reverse=False)
    same = [o for o in others if group_of(o["url"]) == mine]
    rest = [o for o in others if group_of(o["url"]) != mine]
    pick = (same + rest)[:3]
    def thumb(o):
        return (f'<img src="/photos/{o["hero"]}" alt="" loading="lazy" width="600" height="400">'
                if o.get("hero") else '<span class="rel-swatch"></span>')
    items = "\n".join(f'<li><a href="{o["url"]}">{thumb(o)}<span class="rel-text"><span class="rel-title">{html.escape(o["title"])}</span> <span class="rel-desc">{html.escape(o["description"])}</span></span></a></li>' for o in pick)
    follow = ('<p class="follow">New renter tips three times a week – follow us on '
              '<a href="https://www.instagram.com/therentednestonline/?utm_source=site&amp;utm_medium=guide">Instagram</a> and '
              '<a href="https://www.pinterest.com/therentednestuk/">Pinterest</a>.</p>')
    return f'<section class="related"><h2>More guides for renters</h2><ul class="related-list">{items}</ul>{follow}</section>'


def anchor_ids(body):
    def add(m):
        slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"^\d+\.\s*", "", m.group(1)).lower()).strip("-")
        return f'<h3 id="{slug}">{m.group(1)}</h3>'
    return re.sub(r"<h3>([^<]+)</h3>", add, body)


IDEA_IMG = re.compile(r'<img\b(?=[^>]*\bclass="idea-img")[^>]*>')
IDEA_OPEN = re.compile(r'<div class="idea(?: [^"]*)?"')
DIV_TAG = re.compile(r'<div\b|</div>')


def _div_end(body, start):
    """Index just after the </div> that closes the <div> opening at `start` (balanced)."""
    depth = 0
    for m in DIV_TAG.finditer(body, start):
        depth += 1 if m.group(0).startswith("<div") else -1
        if depth == 0:
            return m.end()
    return len(body)


def visual_blocks(body):
    """Visual standard (19 Nov 2026). Wraps .idea-img in a figure with an
    'Illustrative photo' note, tags image cards, gives every card a running
    accent colour, and groups consecutive .idea cards into <div class="ideas">
    so CSS can lay them out as a grid. h3 text and ids are left untouched."""
    body = IDEA_IMG.sub(lambda m: f'<figure class="idea-fig">{m.group(0)}'
                        '<figcaption class="idea-note">Illustrative photo</figcaption></figure>', body)
    out, pos, n = [], 0, 0
    while True:
        m = IDEA_OPEN.search(body, pos)
        if not m:
            out.append(body[pos:])
            break
        out.append(body[pos:m.start()])
        run, cur = [], m.start()
        while True:
            end = _div_end(body, cur)
            card = body[cur:end]
            extra = f" k{n % 5}" + (" has-img" if 'class="idea-fig"' in card else "")
            card = IDEA_OPEN.sub(lambda c: c.group(0)[:-1] + extra + '"', card, count=1)
            run.append(card)
            n += 1
            nxt = IDEA_OPEN.match(body, re.compile(r"\s*").match(body, end).end())
            if not nxt:
                pos = end
                break
            cur = nxt.start()
        kind = "ideas solo" if len(run) == 1 else "ideas"
        out.append(f'<div class="{kind}">' + "\n".join(run) + "</div>")
    return "".join(out)


def render_guide(g, guides=()):
    hero = (f'<img class="hero" src="/photos/{g["hero"]}" alt="{html.escape(g.get("hero_alt", g["title"]))}" width="1200" height="800" loading="eager">'
            if g.get("hero") else "")
    return f"""<article class="guide{' has-hero' if hero else ''}"><div class="guide-wrap">
<header class="guide-head"><div class="guide-intro">
<p class="eyebrow">Guide</p>
<h1>{html.escape(g['title'])}</h1>
<p class="standfirst">{html.escape(g['description'])}</p>
{'' if g.get('ads') == 'none' else DISCLOSURE}
</div>
{hero}
</header>
<div class="guide-body">
{visual_blocks(anchor_ids(g['body']))}
{related_block(g, guides)}
</div>
</div></article>"""


def render_page(p):
    return f"""<article><div class="narrow">
<h1>{html.escape(p['title'])}</h1>
{p['body']}
</div></article>"""


def render_links(p, guides):
    """Link-in-bio page for Instagram: featured links from the page body, then the 12 newest guides."""
    items = "\n".join(
        f'<li><a class="linkbtn" href="{g["url"]}?utm_source=instagram&amp;utm_medium=bio">{html.escape(g["title"])}</a></li>'
        for g in guides[:12])
    return f"""<article><div class="narrow linkspage">
<h1>{html.escape(p['title'])}</h1>
{p['body']}
<h2>Newest guides</h2>
<ul class="linklist">
{items}
</ul>
<p><a href="/?utm_source=instagram&amp;utm_medium=bio">All guides →</a></p>
</div></article>"""


POP = [("#efd3cc", "#2e3a3c"), ("#f2e2b8", "#2e3a3c"), ("#cfdde8", "#2e3a3c"), ("#d6e2cc", "#2e3a3c"),
       ("#ded6ea", "#2e3a3c"), ("#f3dcc9", "#2e3a3c"), ("#cfe4e0", "#2e3a3c")]  # calm pastels (7 Dec 2026)


def label_colour(label, order):
    """Stable pastel colour per topic label."""
    return POP[order.index(label) % len(POP)] if label in order else POP[0]


def render_home(home, guides):
    counts = {}
    for g in guides:
        counts[g.get("label", "Guide")] = counts.get(g.get("label", "Guide"), 0) + 1
    order = sorted(counts, key=lambda k: (-counts[k], k))
    chips = '<button class="chip on" data-f="">All guides</button>' + "".join(
        f'<button class="chip" data-f="{html.escape(l)}" style="--c:{label_colour(l, order)[0]};--t:{label_colour(l, order)[1]}">{html.escape(l)}</button>'
        for l in order[:7])
    cards = "\n".join(
        f"""<a class="card" href="{g['url']}" data-label="{html.escape(g.get('label', 'Guide'))}" style="--c:{label_colour(g.get('label', 'Guide'), order)[0]};--t:{label_colour(g.get('label', 'Guide'), order)[1]}">
  <div class="swatch {g.get('card', 'sw-sage')}"{f' style="background:url(/photos/{g["hero"]}) center/cover"' if g.get("hero") else ""}><span>{html.escape(g.get('label', 'Guide'))}</span></div>
  <div class="body"><h3>{html.escape(g['title'])}</h3><p>{html.escape(g['description'])}</p><span class="go">Read the guide →</span></div>
</a>"""
        for g in guides
    )
    return f"""{home['body']}
<section class="wrap" id="guides">
<h2 class="section-title">Latest guides</h2>
<div class="chips" role="group" aria-label="Filter guides by topic">{chips}</div>
<div class="grid">
{cards}
</div>
</section>
<script>
document.querySelectorAll('.chip').forEach(function(b){{b.addEventListener('click',function(){{
  var f=b.getAttribute('data-f');
  document.querySelectorAll('.chip').forEach(function(x){{x.classList.toggle('on',x===b)}});
  document.querySelectorAll('.grid .card').forEach(function(c){{c.style.display=(!f||c.getAttribute('data-label')===f)?'':'none'}});
}})}});
</script>"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "static", OUT, dirs_exist_ok=True)

    items = [parse(p) for p in sorted(CONTENT.rglob("*.html"))]
    guides = sorted((i for i in items if i.get("kind") == "guide"),
                    key=lambda g: g.get("date", ""), reverse=True)

    for item in items:
        kind = item.get("kind")
        if kind == "home":
            inner = render_home(item, guides)
        elif kind == "guide":
            inner = render_guide(item, guides)
        elif kind == "links":
            inner = render_links(item, guides)
        else:
            inner = render_page(item)
        item["out"].parent.mkdir(parents=True, exist_ok=True)
        item["out"].write_text(page(item, inner))

    (OUT / "CNAME").write_text("therentednest.co.uk\n")
    (OUT / ".nojekyll").write_text("")
    (OUT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /social/\n\n"
        "# Search and AI answer engines are welcome\n"
        "User-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: Bingbot\nAllow: /\n\n"
        f"Sitemap: {SITE}/sitemap.xml\n")
    urls = "\n".join(
        f"  <url><loc>{SITE}{i['url']}</loc>"
        + (f"<lastmod>{i.get('updated', i['date'])}</lastmod>" if i.get("date") else "")
        + "</url>" for i in items)
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n"
    )
    n_feed = write_feeds(guides)
    print(f"Built {len(items)} pages ({len(guides)} guides) into {OUT}; "
          f"{n_feed} released RSS pins in {len(FEEDS)} feeds")


# ---------------------------------------------------------------------------
# Pinterest RSS route (register #128, growth 20 Dec 2026). Free replacement for Tailwind after 12 Jan 2027.
# Pins live in tools/rss_pins.json (pins.json format + "release": "YYYY-MM-DD", "guid"). An item appears in its board's
# feed only once its release date (UK date at build time) has arrived, so a feed can be connected while still empty
# without publishing a backlog. Pinterest reads RSS 2.0 only. Never change a guid after its release date.
# Checks: tools/check_feeds.py. Daily rebuild: .github/workflows/feeds.yml.
FEEDS = {  # feed slug -> Pinterest board name (must match the "board" field of each RSS pin)
    "warm-dry": "Warm & Dry Flat Ideas UK",
    "condensation-damp": "Condensation & Damp Fixes UK",
    "small-living-room": "Small Living Room Ideas",
    "small-bedroom-storage": "Small Bedroom Storage Ideas",
}
RSS_PINS = ROOT / "tools" / "rss_pins.json"


def feed_today():
    """UK calendar date used for releases. FEED_DATE=YYYY-MM-DD overrides it (tests only)."""
    import datetime
    import os
    from zoneinfo import ZoneInfo
    if os.environ.get("FEED_DATE"):
        return os.environ["FEED_DATE"]
    return datetime.datetime.now(ZoneInfo("Europe/London")).date().isoformat()


def rss_link(guide_url, slug):
    path, _, anchor = guide_url.partition("#")
    q = urllib.parse.urlencode({"utm_source": "pinterest", "utm_medium": "rss", "utm_campaign": slug})
    return f"{SITE}{path}?{q}" + (f"#{anchor}" if anchor else "")


def write_feeds(guides):
    import datetime
    from email.utils import format_datetime
    pins = json.loads(RSS_PINS.read_text()) if RSS_PINS.exists() else []
    today = feed_today()
    (OUT / "feeds").mkdir(exist_ok=True)
    released = 0
    for fslug, board in FEEDS.items():
        mine = sorted((p for p in pins if p.get("board") == board and p.get("release", "9999") <= today),
                      key=lambda p: (p["release"], p["slug"]))
        items = []
        for p in mine:
            d = datetime.datetime.fromisoformat(p["release"] + "T07:00:00+00:00")
            png = OUT / "pins" / f"{p['slug']}.png"
            size = png.stat().st_size if png.exists() else 0
            img = f"{SITE}/pins/{p['slug']}.png"
            items.append(f"""    <item>
      <title>{html.escape(p['title'])}</title>
      <link>{html.escape(rss_link(p['guide'], p['slug']))}</link>
      <description>{html.escape(p['description'])}</description>
      <guid isPermaLink="false">{html.escape(p['guid'])}</guid>
      <pubDate>{format_datetime(d)}</pubDate>
      <enclosure url="{img}" length="{size}" type="image/png"/>
      <media:content url="{img}" medium="image" type="image/png"/>
    </item>""")
        released += len(items)
        last = (f"\n    <lastBuildDate>{format_datetime(datetime.datetime.fromisoformat(mine[-1]['release'] + 'T07:00:00+00:00'))}</lastBuildDate>"
                if mine else "")
        (OUT / "feeds" / f"pins-{fslug}.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>The Rented Nest – {html.escape(board)}</title>
    <link>{SITE}/</link>
    <description>Pins for the Pinterest board {html.escape(board)} from therentednest.co.uk</description>
    <language>en-gb</language>
    <atom:link href="{SITE}/feeds/pins-{fslug}.xml" rel="self" type="application/rss+xml"/>{last}
{chr(10).join(items)}
  </channel>
</rss>
""")
    return released


if __name__ == "__main__":
    main()
