#!/usr/bin/env python3
"""Build the country pages, sitemap.xml and robots.txt.

    python3 tools/build_pages.py

Content lives in tools/countries.py. The trip form and the footer are copied
from index.html each time, so edit them there and re-run this script.
Writes <slug>/index.html for every country (served as /greece/, /italy/, ...).
"""
import datetime
import hashlib
import html
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from countries import COUNTRIES, HOMEPAGE_DAY_PHOTOS, HOMEPAGE_HERO_PHOTOS, LICENSES  # noqa: E402

SITE = "https://travelpersonally.com"
BRAND = "Travel Personally"
esc = html.escape


def asset_version():
    """Short hash of css/site.css + js/site.js. Every page links them as
    site.css?v=<hash>, so browsers fetch the new files the moment they change
    instead of mixing new HTML with a cached old stylesheet."""
    h = hashlib.sha1()
    for f in ("css/site.css", "js/site.js"):
        h.update(open(os.path.join(ROOT, f), "rb").read())
    return h.hexdigest()[:8]


ASSET_V = asset_version()


def plain(s):
    """Strip tags/entities from a fragment for meta and JSON-LD."""
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def article(word):
    """'an' before a vowel or H (as Nik asked), otherwise 'a'."""
    return "an" if word[:1].lower() in "aeiouh" else "a"


def commons_page(f):
    return "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(f.replace(" ", "_"))


def img_src(im, width):
    if "src" in im:
        return "../" + im["src"]
    return ("https://commons.wikimedia.org/wiki/Special:FilePath/"
            + urllib.parse.quote(im["file"].replace(" ", "_")) + f"?width={width}")


def credit(im, short=False):
    if "file" not in im:
        return ""
    if "author" not in im:
        return (f'Photo: <a href="{commons_page(im["file"])}" rel="noopener" target="_blank">Wikimedia Commons</a>'
                + ("" if short else " (photographer and licence on the file page)"))
    lic = im["license"]
    url = LICENSES.get(lic, "")
    lic_html = f'<a href="{url}" rel="license noopener" target="_blank">{esc(lic)}</a>' if url else esc(lic)
    return (f'Photo: <a href="{commons_page(im["file"])}" rel="noopener" target="_blank">{esc(im["author"])}'
            f' / Wikimedia Commons</a>, {lic_html}')


def from_index():
    s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    start = re.search(r"<!-- START / CONTACT -->.*?</section>", s, re.S).group(0)
    footer = re.search(r"<!-- FOOTER -->.*?</footer>", s, re.S).group(0)
    # Homepage-relative links -> one level up
    footer = re.sub(r'href="#([a-z]+)"', lambda m: 'href="../"' if m.group(1) == "top" else f'href="../#{m.group(1)}"', footer)
    footer = re.sub(r'href="([a-z]+/)"', r'href="../\1"', footer)
    return start, footer


def dest_menu(prefix, current=None, all_href="#destinations"):
    """The "Destinations" dropdown in the nav: every country page, A to Z.
    Written into every generated page and into index.html (between <!--dest-menu--> markers)."""
    items = "\n".join(
        f'          <li><a href="{prefix}{c["slug"]}/"{" aria-current=\"page\"" if c["slug"] == current else ""}>{esc(c["name"])}</a></li>'
        for c in sorted(COUNTRIES, key=lambda c: c["name"]))
    return f'''<li class="nav-dd"><!--dest-menu-->
        <button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="destMenu">Destinations <span class="caret" aria-hidden="true">▾</span></button>
        <ul class="nav-dd-menu" id="destMenu">
{items}
          <li class="nav-dd-all"><a href="{all_href}">See all destinations →</a></li>
        </ul>
      <!--/dest-menu--></li>'''


def nav(current=None):
    return f'''<nav id="nav" class="on-photo">
  <div class="nav-inner">
    <a href="../" class="logo" aria-label="Travel Personally home">Travel <em>Personally</em></a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false"><span></span></button>
    <ul class="nav-links">
      <li><a href="../#how">How it works</a></li>
      <li><a href="#itinerary">Example trip</a></li>
      <li><a href="#planners">Your planner</a></li>
      {dest_menu("../", current, "../#destinations")}
      <li><a href="#start" class="btn">Start my trip <span class="arrow">→</span></a></li>
    </ul>
  </div>
</nav>'''


def face_of(p):
    """Square close-up for small round badges; falls back to the main photo."""
    return p.get("face") or p.get("photo")


def bio_html(bio, indent="          "):
    return "\n".join(f'{indent}<p class="planner-bio">{esc(t.strip())}</p>' for t in bio.split("\n\n"))


def planner_cards(c):
    """One big card per planner: photo, full bio and a "Plan with <name>" button."""
    out = []
    for p in c["experts"]:
        portrait = (f'<img src="../{esc(p["photo"])}" alt="{esc(p["name"])}, {esc(c["name"])} specialist" loading="lazy"/>'
                    if p.get("photo") else f'<span class="initials">{esc(p["initials"])}</span>')
        out.append(f'''      <article class="planner big solo reveal">
        <div class="portrait {p["color"]}">{portrait}</div>
        <div>
          <h3>{esc(p["name"])}</h3>
          <div class="planner-region">{esc(p["region"])}</div>
{bio_html(p["bio"])}
          <a href="#start" class="btn">Plan with {esc(p["name"])} <span class="arrow">→</span></a>
        </div>
      </article>''')
    if not out:
        out.append(f'''      <article class="planner big solo placeholder reveal">
        <div class="portrait"><span class="initials">?</span></div>
        <div>
          <h3>Your {esc(c["name"])} planner</h3>
          <div class="planner-region">Introduced personally</div>
          <p class="planner-bio">Tell us about your trip and a planner who knows {esc(c["name"])} inside out will reply to you personally.</p>
          <a href="#start" class="btn">Plan my {esc(c["name"])} trip <span class="arrow">→</span></a>
        </div>
      </article>''')
    return "\n".join(out)


def hero_planner(c):
    """Small planner badge in the corner of the hero photo (links to the planner card).
    Only for a planner with a photo. Frosted with a shadow so it reads on a video too."""
    p = next((e for e in c["experts"] if e.get("photo")), None)
    if not p:
        return ""
    return (f'\n    <a class="c-hero-planner" href="#planners"><img src="../{esc(face_of(p))}" alt=""/>'
            f'<span><small>Your {esc(c["name"])} specialist</small><b>{esc(p["name"])}</b></span></a>')


def story(c):
    """Long-form chapters (tools/countries.py STORIES): text and photo, alternating sides."""
    st = c.get("story")
    if not st:
        return ""
    chs = []
    for i, ch in enumerate(st["chapters"]):
        im = ch["photo"]
        paras = "\n".join(f"          <p>{esc(t)}</p>" for t in ch["paras"])
        chs.append(f'''      <article class="chapter{" flip" if i % 2 else ""} reveal">
        <div class="chapter-text">
          <span class="chapter-num">{i + 1:02d}</span>
          <h2>{esc(ch["title"])}</h2>
{paras}
        </div>
        <figure class="chapter-photo"><img src="{esc(photo_src(im, "../", 1000))}" alt="{esc(im["alt"])}" loading="lazy"/><figcaption>{esc(im["caption"])}</figcaption></figure>
      </article>''')
    n = st.get("open", len(chs))
    closing_html = "".join(f"<p>{esc(t)}</p>" for t in st["closing"])
    more = ""
    if n < len(chs):
        more = f'''
    <div class="story-more" id="storyMore">
{chr(10).join(chs[n:])}
      <blockquote class="story-close reveal">{closing_html}</blockquote>
    </div>
    <div class="story-toggle"><button type="button" aria-expanded="true" aria-controls="storyMore">Keep reading <span aria-hidden="true">↓</span></button></div>'''
        closing = ""
    else:
        closing = f'\n      <blockquote class="story-close reveal">{closing_html}</blockquote>'
    return f'''<section class="c-story" id="story">
  <div class="wrap">
{chr(10).join(chs[:n])}{closing}{more}
  </div>
</section>

'''


def itinerary(c):
    it = c["itinerary"]
    days = it["days"]
    first = c["experts"][0] if c["experts"] else None
    signer = (first.get("short") or first["name"]) if first else "Your planner"
    face = (f'<img src="../{esc(face_of(first))}" alt=""/>' if first and first.get("photo")
            else esc(first["initials"]) if first else "TP")
    photos = day_photos(c)
    tabs, panels = [], []
    for i, (title, place, stops, note, planb) in enumerate(days, 1):
        on = i == 1
        tabs.append(f'        <button class="tab" role="tab" aria-selected="{str(on).lower()}" aria-controls="d{i}" id="t{i}"{"" if on else " tabindex=\"-1\""}>Day {i}</button>')
        lis = "\n".join(f'          <li><span class="t-time">{t}</span><div><div class="t-what">{what}</div><div class="t-why">{why}</div></div></li>' for t, what, why in stops)
        extra = ""
        if planb:
            extra += f'\n        <div class="planb"><b>Plan B</b><span>{planb}</span></div>'
        if note:
            extra += f'\n        <div class="margin-note"><p>{note}</p><span>— {esc(signer)}</span></div>'
        panels.append(f'''      <div class="day{" active" if on else ""}" role="tabpanel" id="d{i}" aria-labelledby="t{i}"{photo_attrs(photos[i - 1], "../")}{"" if on else " hidden"}>
        <div class="day-head"><h3>{title}</h3><span class="day-place">{place}</span></div>
        <ol class="timeline">
{lis}
        </ol>{extra}
      </div>''')
    return f'''<section class="sample" id="itinerary">
  <div class="wrap sample-grid">
    <div class="sample-copy reveal">
      <h2 class="h2">This is what <br/><em>“personally planned”</em> <br/>actually looks like</h2>
      <p class="lede">This is your final itinerary. <br/>A complete and detailed plan, <br/>annotated by your travel specialist who created it <br/><strong>for you.</strong> <br/>Everything you need to make <br/>your dream trip come true.</p>
      <a href="#start" class="btn sample-cta-wide">Plan my {esc(c["name"])} trip <span class="arrow">→</span></a>
    </div>
    <div class="doc reveal">
{doc_cover(photos[0], "../")}
      <div class="doc-top">
        <div>
          <div class="doc-title">{it["title"]}</div>
          <div class="doc-meta">{it["meta"]}</div>
        </div>
        <div class="doc-planner"><span class="face f1">{face}</span>Planned by {esc(signer)}</div>
      </div>
      <div class="tabs" role="tablist" aria-label="Itinerary days">
{chr(10).join(tabs)}
      </div>
{chr(10).join(panels)}
    </div>
    <a href="#start" class="btn sample-cta-narrow">Plan my {esc(c["name"])} trip <span class="arrow">→</span></a>
  </div>
</section>'''


def day_photos(c):
    """One photo per itinerary day: a number picks from the country's images."""
    return [c["images"][p] if isinstance(p, int) else p for p in c["itinerary"].get("day_photos", [])] \
        or [c["images"][0]] * len(c["itinerary"]["days"])


def photo_src(im, prefix, width=1200):
    return img_src(im, width) if "file" in im else prefix + im["src"]


def photo_attrs(im, prefix):
    """data-photo on a day panel: site.js swaps the cover photo to it when the day is picked."""
    if not im:
        return ""
    return f' data-photo="{esc(photo_src(im, prefix))}" data-alt="{esc(im["alt"])}"'


def doc_cover(im, prefix):
    # Credits for these photos are on the credits page (credits_page), not on the photo.
    return f'      <div class="doc-cover"><img src="{esc(photo_src(im, prefix))}" alt="{esc(im["alt"])}" loading="lazy"/></div>'


def jsonld(c, url, hero):
    days = c["itinerary"]["days"]
    data = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Destinations", "item": SITE + "/#destinations"},
                {"@type": "ListItem", "position": 3, "name": c["name"], "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "TouristDestination",
            "name": c["name"],
            "description": plain(" ".join(c["intro"][:2])),
            "url": url,
            "image": hero,
            "includesAttraction": [{"@type": "TouristAttraction", "name": n, "description": d} for n, d in c["regions"]],
        },
        {
            "@context": "https://schema.org",
            "@type": "TouristTrip",
            "name": plain(c["itinerary"]["title"]),
            "description": plain(c["itinerary"]["meta"]) + ". An example private itinerary; every trip is planned from scratch.",
            "touristType": [s.strip() for s in c["glance"][3][1].rstrip(".").replace(" and ", ", ").split(",")],
            "provider": {"@type": "TravelAgency", "@id": SITE + "/#org", "name": BRAND, "url": SITE + "/"},
            "itinerary": {
                "@type": "ItemList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i, "name": f"Day {i}: " + plain(t), "description": plain(p)}
                    for i, (t, p, *_rest) in enumerate(days, 1)
                ],
            },
        },
    ]
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(d, ensure_ascii=False, indent=1)}\n</script>' for d in data)


def hero_media(c, hero):
    """The hero background: a photo, or for a country with "hero_video" a muted looping
    video. Video files (made with ffmpeg, no audio track):
      videos/<slug>.mp4           1920x1080, for wide screens
      videos/<slug>-portrait.mp4  608x1080 centre crop, for portrait phones/tablets
      videos/<slug>.jpg, videos/<slug>-portrait.jpg  first frames, shown until the video
        plays and instead of it with JS off or prefers-reduced-motion (site.js)."""
    if not c.get("hero_video"):
        return f'<img class="c-hero-img" src="{img_src(hero, 2000)}" alt="{esc(hero["alt"])}" fetchpriority="high"/>'
    v = f"../videos/{c['slug']}"
    return (f'<picture><source media="(max-aspect-ratio: 1/1)" srcset="{v}-portrait.jpg"/>'
            f'<img class="c-hero-img" src="{v}.jpg" alt="" fetchpriority="high"/></picture>\n'
            f'  <video class="c-hero-video" muted loop playsinline preload="none" aria-hidden="true"'
            f' data-src="{v}.mp4" data-src-portrait="{v}-portrait.mp4"></video>\n'
            f'  <button class="c-hero-pause" type="button" aria-label="Pause background video" hidden>'
            f'<span aria-hidden="true"></span></button>')


def hero_title(c):
    """Country name on its own line above the rest of the hero title."""
    h, n = c["h1"], c["name"]
    for sep in (", ", ": "):
        if h.startswith(n + sep):
            return f'<span class="c-name">{esc(n)}</span><br>{h[len(n) + len(sep):]}'
    return h


def page(c, start, footer):
    url = f"{SITE}/{c['slug']}/"
    hero = c["images"][0]
    hero_abs = img_src(hero, 2000) if "file" in hero else f"{SITE}/{hero['src']}"
    others = [o for o in COUNTRIES if o["slug"] != c["slug"]]
    more = "\n".join(f'      <a href="../{o["slug"]}/">{esc(o["name"])}<span>Explore →</span></a>' for o in others)
    glance = "\n".join(f"        <div><dt>{esc(k)}</dt><dd>{esc(v).replace(chr(10), "<br>")}</dd></div>" for k, v in c["glance"])
    intro = "\n".join(f"        <p>{esc(p)}</p>" for p in c["intro"])
    multi = len(c["experts"]) > 1

    start_c = start.replace(
        '<div class="wrap start-stack">',
        '<div class="wrap start-stack">\n    <div class="start-copy reveal">\n'
        f'      <h2 class="h2">Ready for <em>{esc(c["name"])}</em>?</h2>\n    </div>\n',
        1,
    )

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{esc(c["title"])}</title>
<meta name="description" content="{esc(c["description"])}"/>
<link rel="canonical" href="{url}"/>
<meta property="og:type" content="website"/>
<meta property="og:site_name" content="{BRAND}"/>
<meta property="og:title" content="{esc(c["title"])}"/>
<meta property="og:description" content="{esc(c["description"])}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:image" content="{esc(hero_abs)}"/>
<meta name="twitter:card" content="summary_large_image"/>
<link rel="icon" href="../images/favicon.png"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700&family=DM+Sans:opsz,wght@9..40,300..700&family=Caveat:wght@500;600&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="../css/site.css?v={ASSET_V}"/>
{jsonld(c, url, hero_abs)}
</head>
<body data-country="{esc(c["name"])}">
<!-- Generated by tools/build_pages.py from tools/countries.py. Edit those, not this file. -->

{nav(c['slug'])}

<header class="c-hero{' has-video' if c.get("hero_video") else ''}" id="top">
  {hero_media(c, hero)}
  <div class="wrap">
    <h1{' class="long"' if c.get("h1_long") else ""}>{hero_title(c)}</h1>
    <div class="hero-actions">
      <a href="#start" class="btn">Plan my {esc(c["name"])} trip <span class="arrow">→</span></a>
      <a href="#itinerary" class="link-arrow">See an example itinerary <span>↓</span></a>
    </div>{hero_planner(c)}
  </div>
{'' if c.get("hero_video") else f'  <p class="photo-credit">{esc(hero["caption"])}. {credit(hero)}</p>{chr(10)}'}</header>

<section class="c-intro">
  <div class="wrap c-intro-grid">
    <div class="reveal">
      <h2 class="h2">{esc(c["name"])}, <em>personally planned</em></h2>
      <div class="c-prose">
{intro}
      </div>
    </div>
    <aside class="glance reveal" aria-label="{esc(c["name"])} at a glance">
      <h2>{esc(c["name"])} at a glance</h2>
      <dl>
{glance}
      </dl>
      <a href="#start" class="btn">Ask {article(c["name"])} {esc(c["name"])} planner <span class="arrow">→</span></a>
    </aside>
  </div>
</section>

{story(c)}<section class="planners c-planners" id="planners">
  <div class="wrap">
    <div class="planners-head reveal">
      <h2 class="h2">Meet <em>your</em> {esc(c["name"])} specialist{"s" if multi else ""}</h2>
    </div>
    <div class="planner-grid{" bigs" if multi else ""}">
{planner_cards(c)}
    </div>
  </div>
</section>

{itinerary(c)}

<section class="c-more">
  <div class="wrap">
    <h2 class="h2">Or combine {esc(c["name"])} <em>with…</em></h2>
    <div class="more-grid">
{more}
    </div>
  </div>
</section>

{start_c}

{footer}

<script src="../js/site.js?v={ASSET_V}"></script>
</body>
</html>
'''


def credits_page(footer):
    """credits/index.html: every Wikimedia Commons photo on the site, by country."""
    sections = []
    for c in COUNTRIES:
        rows = "\n".join(
            f'        <li><strong>{esc(im["caption"])}</strong>'
            f'{" (on the homepage card)" if i == 0 and c["slug"] != "greece" else ""}. {credit(im)}</li>'
            for i, im in enumerate(c["images"]) if "file" in im)
        seen = list(c["images"])
        for where, ims in (("example itinerary", day_photos(c)),
                           ("story", [ch["photo"] for ch in (c.get("story") or {}).get("chapters", [])])):
            extra = []
            for im in ims:
                if "file" in im and im not in seen:
                    seen.append(im)
                    extra.append(im)
            if extra:
                rows += "\n" + "\n".join(
                    f'        <li><strong>{esc(im["caption"])}</strong> ({where}). {credit(im)}</li>' for im in extra)
        if rows:
            sections.append(f'''    <section class="credits-country">
      <h2><a href="../{c["slug"]}/">{esc(c["name"])}</a></h2>
      <ul>
{rows}
      </ul>
    </section>''')
    home = [im for im in HOMEPAGE_DAY_PHOTOS if im and "file" in im]
    if home:
        rows = "\n".join(f'        <li><strong>{esc(im["caption"])}</strong>. {credit(im)}</li>' for im in home)
        sections.insert(0, f'''    <section class="credits-country">
      <h2><a href="../#sample">Homepage sample trip</a></h2>
      <ul>
{rows}
      </ul>
    </section>''')
    hero = [im for im in HOMEPAGE_HERO_PHOTOS if "file" in im]
    if hero:
        rows = "\n".join(f'        <li><strong>{esc(im["caption"])}</strong>. {credit(im)}</li>' for im in hero)
        sections.insert(0, f'''    <section class="credits-country">
      <h2><a href="../#top">Homepage photos</a></h2>
      <ul>
{rows}
      </ul>
    </section>''')
    body = "\n".join(sections)
    nav_html = (nav().replace('<nav id="nav" class="on-photo">', '<nav id="nav">')
                .replace('href="#itinerary"', 'href="../#sample"').replace('Example trip', 'Sample trip')
                .replace('href="#planners">Your planner', 'href="../#planners">Our planners')
                .replace('href="#start" class="btn"', 'href="../#start" class="btn"'))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Photo credits | {BRAND}</title>
<meta name="description" content="Photographers and licences for the photos used on {BRAND}."/>
<meta name="robots" content="noindex, follow"/>
<link rel="canonical" href="{SITE}/credits/"/>
<link rel="icon" href="../images/favicon.png"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700&family=DM+Sans:opsz,wght@9..40,300..700&family=Caveat:wght@500;600&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="../css/site.css?v={ASSET_V}"/>
</head>
<body>
<!-- Generated by tools/build_pages.py from tools/countries.py. Edit those, not this file. -->

{nav_html}

<main class="credits">
  <div class="wrap">
    <h1 class="h2">The photographers <em>behind the photos</em></h1>
    <p class="lede">Many of the photos on this site come from Wikimedia Commons, shared under the licences below. Thank you to every photographer.</p>
{body}
  </div>
</main>

{footer}

<script src="../js/site.js?v={ASSET_V}"></script>
</body>
</html>
'''


def card_photos():
    """Put each country's hero photo on its homepage destination card.

    Greece is skipped: its card uses the homepage hero photo (see index.html)."""
    path = os.path.join(ROOT, "index.html")
    s = open(path, encoding="utf-8").read()
    for c in COUNTRIES:
        if c["slug"] == "greece":
            continue
        im = c["images"][0]
        src = img_src(im, 900) if "file" in im else im["src"]
        pat = re.compile(r'(<a href="' + c["slug"] + r'/" class="poster [^"]*?)( has-img)?( reveal")(?: style="[^"]*")?')
        s, n = pat.subn(lambda m: f'{m.group(1)} has-img{m.group(3)} style="--card-img:url(&quot;{src}&quot;)"', s)
        if not n:
            print("no homepage card for", c["slug"])
    s = card_planners(s)
    s, n = re.subn(r'<li(?: class="nav-dd")?>(?:<!--dest-menu-->.*?<!--/dest-menu-->|<a href="#destinations">Destinations</a>)</li>',
                   lambda m: dest_menu(""), s, count=1, flags=re.S)
    if not n:
        print("no homepage nav Destinations")
    s = homepage_day_photos(s)
    open(path, "w", encoding="utf-8").write(s)
    print("updated homepage card photos")


def homepage_day_photos(s):
    """The homepage sample trip: cover photo = day 1, and day panels d1..dN get
    data-photo so the cover follows the selected day (see HOMEPAGE_DAY_PHOTOS)."""
    s, n = re.subn(r'      <div class="doc-cover">.*?</div>\n', lambda m: doc_cover(HOMEPAGE_DAY_PHOTOS[0], "") + "\n", s, count=1)
    if not n:
        print("no homepage sample cover")
    for i, im in enumerate(HOMEPAGE_DAY_PHOTOS, 1):
        pat = re.compile(r'(<div class="day[^"]*" role="tabpanel" id="d' + str(i) + r'" aria-labelledby="t' + str(i) + r'")'
                         r'(?: data-photo="[^"]*" data-alt="[^"]*"(?: data-credit="[^"]*")?)?')
        s, n = pat.subn(lambda m: m.group(1) + photo_attrs(im, ""), s)
        if not n:
            print("no homepage sample day", i)
    return s


def card_planners(s):
    """Strip the old planner pill/hover from the homepage country cards (removed Dec 2026,
    Nik: planners already show on the hero photos, country pages and Our planners)."""
    for c in COUNTRIES:
        pat = re.compile(r'(<a href="' + c["slug"] + r'/" class="poster [^"]*?)( has-planner)?( (?:has-img )?reveal".*?)'
                         r'(?:\n        <!--planner-->.*?<!--/planner-->)?(\n      </a>)', re.S)
        s, n = pat.subn(lambda m: m.group(1) + m.group(3) + m.group(4), s)
        if not n:
            print("no homepage card for", c["slug"])
    return s


def stamp_assets(path):
    """Point a hand-written page (index.html, 404.html) at the current asset version."""
    s = open(path, encoding="utf-8").read()
    s2 = re.sub(r'((?:\.\./)?(?:css/site\.css|js/site\.js))(?:\?v=[0-9a-f]+)?"', lambda m: f'{m.group(1)}?v={ASSET_V}"', s)
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)


def main():
    stamp_assets(os.path.join(ROOT, "index.html"))
    card_photos()
    start, footer = from_index()
    today = datetime.date.today().isoformat()
    for c in COUNTRIES:
        d = os.path.join(ROOT, c["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(page(c, start, footer))
        print("wrote", c["slug"] + "/index.html")
    os.makedirs(os.path.join(ROOT, "credits"), exist_ok=True)
    with open(os.path.join(ROOT, "credits", "index.html"), "w", encoding="utf-8") as f:
        f.write(credits_page(footer))
    print("wrote credits/index.html")
    urls = [SITE + "/"] + [f"{SITE}/{c['slug']}/" for c in COUNTRIES]
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in urls:
            f.write(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\n"
                "# Template leftovers and drafts: keep them out of search results\n"
                "Disallow: /demo-\nDisallow: /Draft\nDisallow: /palette-\n"
                "Disallow: /animations.html\nDisallow: /destinations.html\nDisallow: /404.html\n"
                f"\nSitemap: {SITE}/sitemap.xml\n")
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
