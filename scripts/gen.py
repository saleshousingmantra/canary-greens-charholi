#!/usr/bin/env python3
"""gen.py: writes the Canary Greens Charholi pages that retrofit.py later completes.
Usage: python3 scripts/gen.py   (run from the repo root)  then   python3 scripts/retrofit.py .
Everything stated on the pages comes from the sales message and the developer's brochure.
Unknowns (possession date, site address, coordinates, what the starred prices include) are shown as "to be updated / on request", never invented."""
import os, re, json, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *   # noqa

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = DOMAIN


def w(path, s):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf8").write(s)


def e(s):
    return html.escape(s, quote=True)


def ea(s):  # attribute-safe but keep & readable
    return e(s)


# ------------------------------------------------------------------ shared parts
INTEREST = "".join(f'<option value="{e(v)}" data-sub="{e(s)}">{e(v)}</option>' for v, s in INTEREST_OPTIONS)


def form(pid, pf, btn="Request callback", extra=""):
    return f"""<form{extra} novalidate>
<div class="fld-row">
<div class="fld"><label for="{pid}-project">Project</label><input id="{pid}-project" name="project" value="{PROJECT}" readonly tabindex="-1" aria-readonly="true"></div>
<div class="fld"><label for="{pid}-rm">Relationship manager</label><input id="{pid}-rm" name="manager_name" value="{RM}" readonly tabindex="-1" aria-readonly="true"></div>
</div>
<div class="fld"><label for="{pid}-name">Full name</label><input id="{pid}-name" name="name" autocomplete="name" placeholder="Your name"><div class="field-error" id="{pid}-name-error"></div></div>
<div class="fld"><label for="{pid}-phone">Mobile number</label><input id="{pid}-phone" name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" placeholder="10-digit mobile number"><div class="field-error" id="{pid}-phone-error"></div></div>
<div class="fld"><label for="{pid}-email">Email</label><input id="{pid}-email" name="email" type="email" autocomplete="email" placeholder="name@example.com"><div class="field-error" id="{pid}-email-error"></div></div>
<div class="fld"><label for="{pid}-interest">I'm interested in</label><select id="{pid}-interest" name="interest"><option value="">Select home type</option>{INTEREST}</select><div class="field-error" id="{pid}-interest-error"></div></div>
<input type="hidden" name="developer"><input type="hidden" name="manager_email"><input type="hidden" name="source"><input type="hidden" name="source_link">
<button class="btn btn-cu" type="submit">{btn}</button>
<p class="note">By submitting you agree to be contacted about {SHORT}. We never share your details.</p>
<p class="consent" style="font-size:12px;margin:8px 0 0">By submitting you agree to be contacted. See our <a href="{pf}privacy-policy/">Privacy Policy</a>.</p><noscript><p class="consent">This form needs JavaScript. Please call or WhatsApp the sales team, or enable JavaScript.</p></noscript></form>
<div class="success-message" role="status"><b>Thank you!</b>{RM} will contact you shortly.</div>"""


def modal(pf):
    return f"""<div id="modalOverlay" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
<div class="card modal">
<button type="button" id="modalClose" aria-label="Close">&times;</button>
<p class="ct" id="modalTitle">Get Price &amp; Brochure</p>
<small id="modalSub">Our relationship manager will call you back.</small>
{form("modal", pf, extra=f' id="modalForm" data-thanks="{pf}thank-you/"')}
</div>
</div>
<div id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer"><img id="lbImg" alt=""><div id="lbCap"></div></div>"""


def header(pf, current=""):
    def a(href, label, cur=False):
        return f'<li><a href="{href}"{" aria-current=\"page\"" if cur else ""}>{label}</a></li>'
    items = "".join([a(pf + "#residences", "Residences"), a(pf + "#plans", "Floor plans"), a(pf + "#amenities", "Amenities"),
                     a(pf + "#location", "Location"), a(pf + "blog/", "Guides", current == "guides")])
    return f"""<header class="nav-bar">
<div class="wrap nav">
<a class="logo" href="{pf or './'}"><img src="{pf}images/logo/canary-greens-logo-sm.webp" width="321" height="43" alt="{PROJECT} logo"></a>
<ul id="mainNav">{items}<li class="call-btn"><a class="btn" href="{pf}#enquire">Enquire</a></li></ul>
<button id="navToggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="mainNav">&#9776;</button>
</div>
</header>"""


def footer(pf):
    return f"""<footer>
<div class="wrap">
<div class="cols">
<div>
<div class="flogo"><img src="{pf}images/logo/canary-greens-logo-sm.webp" width="321" height="43" loading="lazy" alt="{PROJECT} logo"></div>
<p>Developed by {DEV}<br>{ADDR_SHORT}<br><a href="tel:+{PHONE}">Call us</a> · canarygreenscharholi.com</p>
</div>
<div>
<h3 class="fh">Explore</h3>
<p><a href="{pf}">Canary Greens home</a><br><a href="{pf}#plans">Floor plans</a><br><a href="{pf}blog/canary-greens/canary-greens-charholi-price-list/">Price list</a><br><a href="{pf}#amenities">Amenities</a><br><a href="{pf}blog/">Guides</a><br><a href="{pf}home-loan-emi-calculator/">EMI calculator</a><br><a href="{pf}total-flat-cost-calculator/">Total cost calculator</a><br><a href="{pf}flats-under-1-crore-in-charholi/">Flats under ₹1 crore</a><br><a href="{pf}sitemap/">Site map</a><br><a href="{pf}about/">About</a><br><a href="{pf}privacy-policy/">Privacy</a><br><a href="{pf}cookie-policy/">Cookies</a></p>
</div>
<div>
<h3 class="fh">Compliance</h3>
<p>MahaRERA No. <b>{RERA_NO}</b><br><a href="https://maharera.maharashtra.gov.in" target="_blank" rel="noopener">Verify on MahaRERA</a><br>© <span id="year">2026</span> {PROJECT}</p>
</div>
</div>
<p class="disc">Disclaimer: Images are artistic impressions and for illustration only. Prices, areas and specifications are indicative and subject to change without notice. The MahaRERA registration number shown is as provided to us; please verify it, and the towers it covers, on the MahaRERA website before booking. Starred prices are the developer's starting prices and their inclusions are to be confirmed.</p>
</div>
</footer>"""


def scripts(pf, blog=False):
    last = "blog.js" if blog else "app.js"
    more = "" if blog else f'\n<script defer src="{pf}js/extras.js"></script>'
    return f"""<script defer src="{pf}js/config.js"></script>
<script defer src="{pf}js/form.js"></script>
<script defer src="{pf}js/dropdown.js"></script>
<script defer src="{pf}js/{last}"></script>{more}"""


def clean(o):
    if isinstance(o, str):
        return html.unescape(o)
    if isinstance(o, list):
        return [clean(x) for x in o]
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    return o


def head(title, desc, url, pf, ldjson, og="website", preload="", css_blog=False, og_img="images/og-image.jpg", robots="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"):
    canon = D + url
    blog = f'\n<link rel="stylesheet" href="{pf}css/blog.css">' if css_blog else ""
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{ea(desc)}">
<link rel="alternate" hreflang="en-IN" href="{canon}">
<link rel="alternate" hreflang="x-default" href="{canon}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0f2a1d">
<meta property="og:type" content="{og}">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{PROJECT}">
<meta property="og:title" content="{ea(title)}">
<meta property="og:description" content="{ea(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{D}/{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{OG_ALT}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{ea(title)}">
<meta name="twitter:description" content="{ea(desc)}">
<meta name="twitter:image" content="{D}/{og_img}">
<link rel="icon" href="{pf}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{pf}favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{pf}favicon-16x16.png">
<link rel="apple-touch-icon" href="{pf}apple-touch-icon.png">
<link rel="manifest" href="{pf}site.webmanifest">{preload}
<link rel="preload" as="font" type="font/woff2" crossorigin href="{pf}fonts/jost-variable.woff2">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="{pf}css/site.css">{blog}
<link rel="stylesheet" href="{pf}css/skyline.css">
<script type="application/ld+json">{json.dumps(clean(ldjson), ensure_ascii=False, separators=(",", ":"))}</script>
</head>"""


def org_ld():
    return {"@type": ["Organization", "RealEstateAgent"], "@id": D + "/#org", "name": PROJECT, "url": D + "/", "logo": D + "/images/logo/canary-greens-logo.webp",
            "address": {"@type": "PostalAddress", "addressLocality": "Charholi, Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"},
            "areaServed": "Pune, Maharashtra, India", "description": f"{PROJECT}: 2 BHK and 3 BHK flats in Charholi, Pune by {DEV}.",
            "brand": {"@type": "Brand", "name": "Canary Greens"},
            "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "areaServed": "IN", "availableLanguage": ["en", "hi", "mr"], "url": D + "/#enquire", "telephone": "+" + PHONE}}


# ------------------------------------------------------------------ home
def faq_ld():
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}


def picture(name, sizes, alt, w_, h_, cls="", lazy=True, sz="100vw"):
    ss = ", ".join(f"images/{name}-{s}.webp {s}w" for s in sizes)
    big = sizes[-1]
    return f'<img src="images/{name}-{big}.webp" srcset="{ss}" sizes="{sz}" width="{w_}" height="{h_}" {"loading=\"lazy\" " if lazy else ""}decoding="async" alt="{ea(alt)}"{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>'


def home():
    pf = ""
    title, desc = HOME_TITLE, HOME_DESC
    GAL = [("entrance", IMG_ENT, 1360, 765), ("tower", IMG_TOWER, 1360, 1020), ("frontage", IMG_FRONT, 1360, 757), ("wide", IMG_WIDE, 1360, 765), ("podium", IMG_PODIUM, 1360, 765), ("garden", IMG_GARDEN, 1360, 765)]
    gallery = "".join(f'<button class="sk-gb" type="button" data-zoom="images/gal-{k}-{N}-1360.webp" data-alt="{ea(a)}"><img src="images/gal-{k}-{N}-960.webp" srcset="images/gal-{k}-{N}-480.webp 480w, images/gal-{k}-{N}-640.webp 640w, images/gal-{k}-{N}-960.webp 960w" sizes="(min-width:961px) 33vw, 92vw" width="960" height="{round(960 * h_ / w_)}" loading="lazy" decoding="async" alt="{ea(a)}"></button>' for k, a, w_, h_ in GAL)
    ld = {"@context": "https://schema.org", "@graph": [
        org_ld(),
        {"@type": "WebSite", "@id": D + "/#website", "url": D + "/", "name": PROJECT, "publisher": {"@id": D + "/#org"}, "inLanguage": "en-IN"},
        {"@type": "ApartmentComplex", "@id": D + "/#complex", "name": f"{PROJECT} by {DEV}", "url": D + "/",
         "image": [{"@id": D + "/#primaryimage"}], "description": "2 BHK and 3 BHK residences on 6 acres with 5 towers at Charholi (Chovisawadi), Pune.",
         "address": {"@type": "PostalAddress", "addressLocality": "Charholi, Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"},
         "numberOfBuildings": 5, "identifier": {"@type": "PropertyValue", "propertyID": "MahaRERA registration number", "value": RERA_NO},
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in AMEN_ALL], "inLanguage": "en-IN",
         "containedInPlace": {"@type": "Place", "name": "Charholi, Pune", "hasMap": MAP_LINK}},
        *[{"@type": "Apartment", "name": f"{PROJECT} {r['name']} {r['carpet']} sq ft", "floorSize": {"@type": "QuantitativeValue", "description": f"{r['carpet']} sq ft carpet"}, "containedInPlace": {"@id": D + "/#complex"}} for r in RESIDENCES],
        *[{"@type": "Product", "name": f"{PROJECT} {r['name']} {r['carpet']} sq ft carpet", "brand": {"@type": "Brand", "name": DEV}, "image": D + "/images/og-image.jpg", "url": D + "/",
           "description": f"{r['name']} home of {r['carpet']} sq ft carpet area at {PROJECT}. Price shown is the developer's starting price; inclusions to be confirmed.",
           "offers": {"@type": "AggregateOffer", "lowPrice": str(pr), "priceCurrency": "INR", "offerCount": 1, "availability": "https://schema.org/InStock", "url": D + "/"}}
          for r, (_t, _c, pr) in zip(RESIDENCES, RES)],
        faq_ld(),
        {"@type": "WebPage", "@id": D + "/#webpage", "url": D + "/", "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": D + "/#website"}, "about": {"@id": D + "/#complex"},
         "primaryImageOfPage": {"@id": D + "/#primaryimage"}, "breadcrumb": {"@id": D + "/#breadcrumb"}},
        {"@type": "ImageObject", "@id": D + "/#primaryimage", "url": D + "/images/og-image.jpg", "contentUrl": D + "/images/og-image.jpg", "width": 1200, "height": 630, "caption": OG_ALT, "inLanguage": "en-IN"},
        {"@type": "BreadcrumbList", "@id": D + "/#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": PROJECT, "item": D + "/"}]},
        {"@type": "ItemList", "@id": D + "/#projectpages", "name": f"{PROJECT} project pages",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["h1"], "url": f"{D}/blog/canary-greens/{g['slug']}/"} for i, g in enumerate([x for x in GUIDES if x["cat"] == "canary-greens"][:5])]},
    ]}
    pre = f"""
<link rel="preload" as="image" href="images/hero-slide-1-{N}-1400.webp" imagesrcset="images/hero-slide-1-{N}-800.webp 800w, images/hero-slide-1-{N}-1400.webp 1400w" imagesizes="100vw" fetchpriority="high">"""
    out = head(title, desc, "/", pf, ld, preload=pre)
    cards = ""
    for r in RESIDENCES:
        cards += f"""<article class="sk-r rv">
<small>{r['tag']}</small>
<h3>{r['name']}</h3>
<p class="sz">{r['carpet']} sq ft<i>Carpet area</i></p>
<div class="pr"><span>Starting price</span><b>{r['price']}</b><em>{r['note']}</em>
<button class="btn btn-cu" type="button" data-open-modal data-plan="{r['interest']}">Get details</button></div>
</article>"""
    tabs = "".join(f'<button role="tab" id="tab-{p["id"]}" aria-controls="panel-{p["id"]}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" type="button">{p["tab"]}</button>' for i, p in enumerate(PLANS))
    panels = ""
    for i, p in enumerate(PLANS):
        rows = "".join(f"<tr><th scope='row'>{k}</th><td>{v}</td></tr>" for k, v in p["rows"])
        panels += f"""<div class="sk-panel" role="tabpanel" id="panel-{p['id']}" aria-labelledby="tab-{p['id']}"{"" if i == 0 else " hidden"}>
<button class="sk-plan" type="button" data-zoom="images/{p['img']}-2000.webp" data-alt="{ea(p['alt'])}"><img src="images/{p['img']}-1400.webp" srcset="images/{p['img']}-800.webp 800w, images/{p['img']}-1400.webp 1400w" sizes="(max-width:960px) 92vw, 640px" width="1400" height="1397" loading="lazy" decoding="async" alt="{ea(p['alt'])}"></button>
<div><h3>{p['title']}</h3><table><tbody>{rows}</tbody></table><p>{p['note']}</p>{p['cta']}</div>
</div>"""
    am = "".join(f'<div class="sk-amg rv"><h3>{h}</h3><ul>' + "".join(f"<li>{a}</li>" for a in xs) + "</ul></div>" for h, xs in AMEN)
    def tl(h, rows, cls):
        return f'<div class="sk-tl {cls}"><h3>{h}</h3><ul>{tt_li(rows)}</ul></div>'
    loc = tl("Schools &amp; university", SCHOOLS, "a") + tl("Hospitals", HOSPITALS, "b") + tl("Malls &amp; essentials", MALLS, "c") + tl("Hotels &amp; restaurants", HOTELS, "a") + tl("Highways, hubs &amp; airport", CONN, "b") + f'<div class="sk-tl c"><h3>Upcoming</h3><ul>' + "".join(f"<li><span>{u}</span><b>Planned</b></li>" for u in UPCOMING) + "</ul></div>"
    def faq_html(q, a):
        t = e(a)
        if q in FAQ_LINKS:
            ph, href = FAQ_LINKS[q]
            assert e(ph) in t, (q, ph)
            t = t.replace(e(ph), f'<a href="{href}">{e(ph)}</a>', 1)
        return f"<details><summary>{e(q)}</summary><p>{t}</p></details>"
    faqs = "".join(faq_html(q, a) for q, a in FAQ)
    SL = [(1, 1400, IMG_ENT, "Entrance pergola"), (2, 1400, IMG_WIDE, "Five towers on a landscaped podium"), (3, 1400, IMG_PODIUM, "Podium play areas and courts")]
    slides = "".join(f'<figure class="sk-slide{" is-on" if n == 1 else ""}"><img src="images/hero-slide-{n}-{N}-{w}.webp" srcset="images/hero-slide-{n}-{N}-800.webp 800w, images/hero-slide-{n}-{N}-{w}.webp {w}w" sizes="100vw" width="{w}" height="{round(w*3/7)}" {"fetchpriority=\'high\' decoding=\'async\'" if n == 1 else "loading=\'lazy\' decoding=\'async\'"} alt="{ea(alt)}"><figcaption>{cap}</figcaption></figure>' for n, w, alt, cap in SL)
    dots = "".join(f'<button type="button" aria-label="Show photo {n}"{" aria-current=\'true\'" if n == 1 else ""}></button>' for n, _, _, _ in SL)
    why = "".join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in WHY)
    stats = "".join(f'<div><b data-count>{n}</b><span>{l}</span></div>' for n, l in LEGACY)
    def _gc(g):
        href = f'blog/{g["cat"]}/{g["slug"]}/' if g["cat"] else g["slug"] + "/"
        return f'<a class="g gs" href="{href}"><img src="images/blog/{g["slug"]}-og.jpg" width="1200" height="630" loading="lazy" decoding="async" alt="{ea(PROJECT + ": " + re.sub("<[^>]+>", "", g["h1"]))}"><div class="gt"><small>{g["tag"]}</small><h3>{g["card"]}</h3><p>{g["blurb"]}</p><em>Read guide →</em></div></a>'
    _kw = lambda g: any(k in g["slug"] for k in ("calculator", "-under-", "flats-under"))
    _order = [g for g in GUIDES if g["cat"] == "canary-greens"] + [g for g in KW_PAGES if _kw(g)] + [g for g in GUIDES if g["cat"] == "buying-guides"] + [g for g in GUIDES if g["cat"] == "locality"] + [g for g in KW_PAGES if not _kw(g)]
    guides = "".join(_gc(g) for g in _order)
    deliv = ", ".join(DELIVERED)
    ongo = " and ".join(ONGOING)
    out += f"""
<body class="home">
<a class="skip" href="#main">Skip to content</a>
<div id="progress" aria-hidden="true"></div>
{header(pf)}
<main id="main">
<section class="sk-hero" aria-label="{PROJECT}">
<div class="wrap">
<p class="sk-kick">New launch · Charholi, Pune</p>
<h1>Canary Greens, Charholi</h1>
<p class="sk-by">By {DEV}</p>
<p class="sub">2 &amp; 3 BHK homes for the little joys of life: 6 acres, 5 towers and 30+ amenities near Chovisawadi, Pune.</p>
<div class="sk-prices"><div><span>2 BHK from</span><b>₹59.66 Lakh*</b></div><div><span>3 BHK from</span><b>₹77.86 Lakh*</b></div><div><span>4 BHK</span><b>On request</b></div></div>
<p class="sk-fine">*Starting prices as shared by the developer; what they include is to be confirmed. Subject to change.</p>
<div class="sk-cta"><button class="btn btn-cu" type="button" data-open-modal>Get brochure &amp; site visit</button><a class="btn btn-line" href="#plans">View floor plans</a></div>
<div class="sk-facts"><div><b>6 acres</b>Campus</div><div><b>5 towers</b>23 and 24 storeys</div><div><b>30+</b>Lifestyle amenities</div></div>
</div>
<aside class="sk-herof" aria-label="Quick enquiry"><div class="card"><p class="ct">Get price &amp; brochure</p><small>We typically respond within the hour.</small>
{form("hero", pf, "Request callback")}
</div></aside>
<div class="sk-slider" role="region" aria-roledescription="carousel" aria-label="Canary Greens Charholi photos">
<div class="sk-track">{slides}</div>
<button class="sk-nav sk-prev" type="button" aria-label="Previous photo">&#8249;</button><button class="sk-nav sk-next" type="button" aria-label="Next photo">&#8250;</button>
<div class="sk-dots" role="group" aria-label="Choose photo">{dots}</div>
</div>
</section>

<section class="sk-sec sk-alt" id="why">
<div class="wrap">
<div class="sk-head"><p class="eyebrow rv">Why Canary Greens</p><h2 class="rv">Why choose Canary Greens Charholi</h2><p class="lead">Open, passage-free homes, play spaces for children and a campus that keeps greenery at its centre.</p></div>
<ul class="sk-why">{why}</ul>
<p class="sk-note">Features as described by the developer.</p>
</div>
</section>

<section class="sk-band" aria-label="Developer track record">
<div class="wrap">{stats}</div>
<p class="sk-note">Developer track record of Aakar Realties as stated in the sales brochure.</p>
</section>

<section class="sk-sec" id="overview">
<div class="wrap sk-split">
<div>
<p class="eyebrow rv">The address</p>
<h2 class="rv">Make room for the magic of childhood</h2>
<p><strong>Canary Greens Charholi</strong> is a new launch by {DEV}: five towers of 23 and 24 storeys across 6 acres at Charholi, Chovisawadi, Pune, with 2 and 3 BHK residences and more than 30 premium lifestyle amenities.</p>
<p>The developer's pitch is homes without distractions: passage-free, Vastu-compliant layouts with a storage or mandir space, double balconies and room for children to play.</p>
<div class="sk-chips">
<div><b>6 acres</b><span>5 towers</span></div>
<div><b>23 &amp; 24</b><span>Storeys</span></div>
<div><b>701 – 1,023</b><span>Carpet area, sq ft</span></div>
<div><b>30+</b><span>Lifestyle amenities</span></div>
</div>
</div>
<div class="sk-frame">{picture("bn-tower-" + N, [640, 960, 1400], IMG_TOWER, 1400, 597, sz="(max-width:960px) 92vw, 560px")}</div>
</div>
</section>

<section class="sk-sec sk-alt" id="residences">
<div class="wrap">
<div class="sk-head"><p class="eyebrow rv">Residences</p><h2 class="rv">Four homes, one standard of living</h2><p class="lead">Choose a 2 BHK or a 3 BHK layout. Areas are carpet areas from the typical unit plans; a 4 BHK is available on request.</p></div>
<div class="sk-res">{cards}</div>
<p class="sk-note">{PF}</p>
</div>
</section>

<section class="sk-sec sk-ivory" id="plans">
<div class="wrap">
<div class="sk-head"><p class="eyebrow">Floor plans</p><h2>Typical unit plans with room sizes</h2><p class="lead">Tap a plan to enlarge it. Every plan is the developer's typical layout.</p></div>
<div class="sk-tabs" role="tablist" aria-label="Floor plans">{tabs}</div>
<div class="sk-panels">{panels}</div>
<p class="sk-note">{PLAN_NOTE}</p>
</div>
</section>

<section class="sk-sec" id="features">
<div class="wrap">
<div class="sk-head"><p class="eyebrow rv">Inside the homes</p><h2 class="rv">Layouts planned around daily life</h2></div>
<ul class="sk-why">
<li><b>Passage-free, Vastu-compliant</b><span>No wasted corridors; every room opens off the living area.</span></li>
<li><b>Storage or mandir space</b><span>A dedicated store room in the 2 and 3 BHK homes, which can serve as a puja space.</span></li>
<li><b>Walk-in wardrobe</b><span>In the 3 BHK homes.</span></li>
<li><b>Double balcony</b><span>In the 2 and 3 BHK homes, for ventilation and views.</span></li>
<li><b>Private balconies</b><span>For the master bedroom and the kids' room.</span></li>
<li><b>Space-optimised layouts</b><span>Living and dining areas of 18 to 20 feet by 11 feet.</span></li>
</ul>
</div>
</section>

<section class="sk-sec sk-alt" id="amenities">
<div class="wrap">
<div class="sk-head"><p class="eyebrow rv">Amenities</p><h2 class="rv">30+ amenities for every age</h2><p class="lead">From a swimming pool and turf to a nana-nani park and a pet park, grouped by how you use them.</p></div>
<div class="sk-amgrid">{am}</div>
<h3 class="sk-galh rv">Photo gallery</h3>
<div class="sk-gal rv">{gallery}</div>
<p class="sk-note">Images are artist's impressions, indicative and for illustration only.</p>
</div>
</section>

<section class="sk-sec" id="location">
<div class="wrap sk-loc">
<div>
<p class="eyebrow rv">Location</p>
<h2 class="rv">Charholi: schools, hospitals and roads at a glance</h2>
<p class="sk-addr"><b>Site</b>{SITE_ADDR}</p>
<p class="lead">Travel times as listed in the developer's brochure:</p>
</div>
<div class="sk-tlg">{loc}</div>
<div>
<p class="lead" style="font-size:14.5px">{TIMES_NOTE}</p>
</div>
<div class="sk-map"><div><p>Tap to load the map of Charholi, Pune.</p><button class="btn btn-line" id="mapLoad" type="button" data-src="{MAP_EMBED}">Load map</button><p style="margin:16px 0 0"><a class="gl-quick" href="{MAP_LINK}" target="_blank" rel="noopener" style="display:inline"><span style="color:var(--cu-l)">Open in Google Maps</span></a></p></div></div>
</div>
</section>

<section class="sk-sec sk-alt" id="developers">
<div class="wrap sk-dev">
<div>
<p class="eyebrow rv">Developed by</p>
<h2 class="rv">{DEV}: 12+ years of legacy</h2>
<p>{PROJECT} is developed by {DEV}, with projects across Chovisawadi, PCMC and PMC. The developer cites 12+ years of legacy, 10+ completed projects, 2 ongoing projects and 2,500+ happy families.</p>
<p>Delivered projects named in the brochure: {deliv}. Ongoing: {ongo}.</p>
<p>MahaRERA No. <b>{RERA_NO}</b> (as provided to us; <a href="https://maharera.maharashtra.gov.in" target="_blank" rel="noopener">verify on MahaRERA</a>).</p>
<p>Sales enquiries are handled by {RM}, relationship manager for the project.</p>
<button class="btn btn-line" type="button" data-open-modal>Speak to {RM.split()[0]}</button>
</div>
</div>
</section>

<section class="sk-sec" id="faq">
<div class="wrap">
<div class="sk-head"><p class="eyebrow">Questions</p><h2>Canary Greens Charholi: frequently asked</h2></div>
<div class="faq sk-faq">{faqs}</div>
</div>
</section>

<section class="sk-sec sk-enq" id="enquire" aria-label="Enquire about {PROJECT}">
<div class="wrap">
<div class="card"><p class="ct">Get price &amp; brochure</p><small>We typically respond within the hour.</small>
{form("cta", pf, "Submit enquiry")}
</div>
</div>
</section>

<section class="sk-sec sk-alt">
<div class="wrap">
<p class="eyebrow">Guides</p>
<h2>Plan your move to Charholi</h2>
<p class="lead">Straightforward guides to help you decide with confidence.</p>
<div class="sk-scroll" tabindex="0" role="region" aria-label="All {PROJECT} guides, scroll sideways">{guides}</div>
<p class="gl-quick"><a href="blog/canary-greens/canary-greens-charholi-price-list/">Price list</a><a href="blog/canary-greens/canary-greens-charholi-floor-plans/">Floor plans</a><a href="blog/canary-greens/canary-greens-charholi-rera-details/">RERA details</a><a href="blog/canary-greens/canary-greens-charholi-amenities/">Amenities</a><a href="blog/canary-greens/canary-greens-charholi-overview/">Project overview</a></p>
<p style="margin-top:22px"><a class="btn btn-dark" href="blog/">All guides</a></p>
</div>
</section>
</main>
{footer(pf)}
<button class="wa-float" type="button" data-open-modal data-intent="whatsapp">WhatsApp us</button>
<div class="mbar" role="region" aria-label="Quick contact">
<a href="tel:+{PHONE}" style="background:#fff;color:#0f2a1d;border:1px solid #278252">Call</a>
<button type="button" data-open-modal data-intent="whatsapp" style="background:#157a3c;color:#fff">WhatsApp</button>
<button type="button" data-open-modal style="background:var(--cu);color:#fff">Enquire</button>
</div>
{modal(pf)}
{scripts(pf)}
</body>
</html>
"""
    w("index.html", out)


# ------------------------------------------------------------------ guide / info pages
GUIDE_CATS = {"canary-greens": "Canary Greens project", "buying-guides": "Buying guides", "locality": "Charholi locality"}
TILE = {"canary-greens": ("Project pages", "Prices, plans, areas, amenities and developer."), "buying-guides": ("Buying guides", "Areas, cost sheets and pre-booking checks."), "locality": ("Charholi", "Schools, hospitals, malls and connectivity.")}


def guide_page(g, depth):
    """depth: 3 for blog/<cat>/<slug>/, 1 for root keyword pages"""
    pf = "../" * depth
    cat = g["cat"]
    url = f"/blog/{cat}/{g['slug']}/" if cat else f"/{g['slug']}/"
    title, desc, h1, dek = g["title"], g["desc"], g["h1"], g["dek"]
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', g["body"])
    toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in heads)
    tk = "".join(f"<li>{x}</li>" for x in g.get("take", []))
    take = f'<div class="takeaways"><h2>Key takeaways</h2><ul>{tk}</ul></div>' if tk else ""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": h1, "description": desc, "datePublished": g.get("pub", PUB), "dateModified": g.get("pub", PUB), "inLanguage": "en-IN", "mainEntityOfPage": D + url,
         "author": {"@id": D + "/#org"}, "publisher": {"@id": D + "/#org"}, "image": D + "/images/blog/" + g["slug"] + "-og.jpg"},
        *([{"@type": "WebApplication", "@id": D + url + "#app", "name": h1, "url": D + url, "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": "en-IN", "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}}] if g["slug"] in ("home-loan-emi-calculator", "total-flat-cost-calculator") else []),
        {"@type": "WebPage", "@id": D + url + "#webpage", "url": D + url, "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": D + "/#website"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": D + "/"}, {"@type": "ListItem", "position": 2, "name": h1, "item": D + url}]}]}
    hero_img = g.get("img", "bn-wide-" + N)
    hero_alt = g.get("alt", GROUND_ALT)
    out = head(title, desc, url, pf, ld, og="article", css_blog=True, og_img="images/blog/" + g["slug"] + "-og.jpg")
    crumbs = f'<a href="{pf}">Home</a> › <a href="{pf}blog/">Guides</a>' + (f' › <a href="{pf}blog/{cat}/">{GUIDE_CATS[cat]}</a>' if cat else "")
    rel = "".join(f'<a class="gcard rv" href="{pf}{r["href"]}" data-title="{ea(r["h1"])}" data-tags="{r["cat"] or "keyword"}"><div class="im"><img src="{pf}images/{r.get("img","bn-wide-" + N)}-640.webp" width="640" height="273" loading="lazy" decoding="async" alt="{ea(r.get("alt", GROUND_ALT))}"></div><div class="tx"><small>{r["tag"]}</small><h3>{r["h1"]}</h3><p>{r["dek"]}</p><div class="ft"><span>{r.get("read","3 min read")}</span><em>Read guide →</em></div></div></a>' for r in g.get("related_objs", []))
    relblock = f'<h2 class="relh">Related guides</h2><div class="gcards two">{rel}</div>' if rel else ""
    out += f"""
<body>
<div id="rp" aria-hidden="true"></div>
{header(pf, "guides")}
<main id="main">
<section class="bhero">
<img src="{pf}images/{hero_img}-1400.webp" srcset="{pf}images/{hero_img}-640.webp 640w, {pf}images/{hero_img}-960.webp 960w, {pf}images/{hero_img}-1400.webp 1400w" sizes="100vw" width="1400" height="597" fetchpriority="high" decoding="async" alt="{ea(hero_alt)}">
<div class="wrap">
<p class="crumbs">{crumbs}</p>
<div class="tags" style="margin-top:12px"><span class="tag-pill">{g["tag"]}</span></div>
<h1>{h1}</h1>
<p class="dek">{dek}</p>
<div class="metarow"><span><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg> {g.get("read","3 min read")}</span><span><svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3v4M16 3v4M4 10h16"/></svg> {g.get("pub", PUB)}</span><span>{PROJECT}</span></div>
</div>
</section>
<div class="post-layout">
<article class="post-body">
{take}
{g["body"]}
<p class="note"><b>How this guide was compiled:</b> facts about {SHORT} come from the developer's brochure and sales material shared with the sales team; general advice is not specific to this project. Travel times are the brochure's own and the mode of travel is not stated. Anything not confirmed is marked "to be updated". Spotted an error? Tell us through the enquiry form.</p>
<div class="helpful"><b>Was this guide helpful?</b><button type="button" data-v="yes">Yes</button><button type="button" data-v="no">Not really</button><span class="thanks">Thanks for your feedback.</span></div>
{relblock}
</article>
<aside class="side"><details class="toc"><summary>On this page</summary><ol>{toc}</ol></details>
<div class="sidecta"><h3>Interested in Canary Greens?</h3><p>Get the total price, floor plans and a site visit from our relationship manager.</p>
<a class="btn btn-cu" href="{pf}#enquire">Get price &amp; floor plans</a>
<button type="button" class="btn btn-line" data-open-modal data-intent="whatsapp">Chat on WhatsApp</button>
<div class="mini"><div class="av">M</div><div>{RM}, Relationship Manager<br><a href="tel:+{PHONE}">Call us</a></div></div></div>
</aside>
</div>
</main>
{footer(pf)}
{modal(pf)}
<button id="toTop" type="button" aria-label="Back to top">↑</button>
{scripts(pf, blog=True)}
</body>
</html>
"""
    path = f"blog/{cat}/{g['slug']}/index.html" if cat else f"{g['slug']}/index.html"
    w(path, out)


def hub(cat, title, desc, h1, dek, items, depth, path, tag="Guides", pre="", h2="All guides"):
    pf = "../" * depth
    url = "/" + path.replace("index.html", "")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": D + url + "#webpage", "url": D + url, "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": D + "/#website"}},
        {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["h1"], "url": D + "/" + g["href"]} for i, g in enumerate(items)]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": D + "/"}, {"@type": "ListItem", "position": 2, "name": h1, "item": D + url}]}]}
    cards = "".join(f'<a class="gcard rv" href="{pf}{g["href"]}" data-title="{ea(g["h1"])}" data-tags="{g["cat"] or "keyword"}"><div class="im"><img src="{pf}images/{g.get("img","bn-wide-" + N)}-640.webp" width="640" height="273" loading="lazy" decoding="async" alt="{ea(g.get("alt", GROUND_ALT))}"></div><div class="tx"><small>{g["tag"]}</small><h3>{g["h1"]}</h3><p>{g["dek"]}</p><div class="ft"><span>{g.get("read","3 min read")}</span><em>Read guide →</em></div></div></a>' for g in items)
    crumb = f'<a href="{pf}">Home</a> › ' + ("Guides" if path == "blog/index.html" else f'<a href="{pf}blog/">Guides</a> › {h1}')
    out = head(title, desc, url, pf, ld, css_blog=True)
    out += f"""
<body>
<div id="rp" aria-hidden="true"></div>
{header(pf, "guides")}
<section class="bhero" role="region" aria-label="{ea(h1)}">
<img src="{pf}images/bn-podium-canary-greens-charholi-1400.webp" srcset="{pf}images/bn-podium-canary-greens-charholi-640.webp 640w, {pf}images/bn-podium-canary-greens-charholi-960.webp 960w, {pf}images/bn-podium-canary-greens-charholi-1400.webp 1400w" sizes="100vw" width="1400" height="597" fetchpriority="high" decoding="async" alt="{SKY_ALT}">
<div class="wrap">
<p class="crumbs">{crumb}</p>
<h1>{h1}</h1>
<p class="dek">{dek}</p>
</div>
</section>
<main class="wrap" id="main" style="padding-top:44px;padding-bottom:90px;max-width:1100px">
{pre}<h2 class="relh" style="margin-top:6px">{h2}</h2>
<div class="gcards">{cards}</div>
</main>
{footer(pf)}
{modal(pf)}
<button id="toTop" type="button" aria-label="Back to top">↑</button>
{scripts(pf, blog=True)}
</body>
</html>
"""
    w(path, out)


def utility():
    # thank-you
    pf = "../"
    out = f"""<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thank you | {PROJECT}</title>
<meta name="description" content="Thank you for your enquiry about {PROJECT}. Our relationship manager will contact you shortly.">
<meta name="robots" content="noindex, nofollow"><meta name="theme-color" content="#0f2a1d">
<link rel="canonical" href="{D}/thank-you/"><link rel="icon" href="../favicon.ico" sizes="any"><link rel="stylesheet" href="../css/site.css"><link rel="stylesheet" href="../css/skyline.css"></head>
<body><main class="post" style="text-align:center;padding-top:90px">
<div class="logo center"><img src="../images/logo/canary-greens-logo-sm.webp" width="321" height="43" alt="{PROJECT} logo" style="margin:0 auto 26px"></div><h1>Thank you for your Canary Greens enquiry</h1>
<p>Our relationship manager, {RM}, will contact you shortly with the total price and floor plans.</p>
<p><a class="btn btn-cu" href="tel:+{PHONE}">Call Now</a> <a class="btn btn-dark" href="../">Back to Canary Greens</a></p>
</main></body></html>
"""
    w("thank-you/index.html", out)
    pf = ""
    out404 = f"""<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page not found | {PROJECT}</title>
<meta name="description" content="This page could not be found. Visit the {PROJECT} home page for 2 BHK and 3 BHK flats in Charholi, Pune.">
<meta name="robots" content="noindex, nofollow"><meta name="theme-color" content="#0f2a1d">
<link rel="canonical" href="{D}/404.html"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="stylesheet" href="/css/site.css"><link rel="stylesheet" href="/css/skyline.css"></head>
<body><main class="post" style="text-align:center;padding-top:90px">
<img src="/images/logo/canary-greens-logo-sm.webp" width="321" height="43" alt="{PROJECT} logo" style="margin:0 auto 26px">
<h1>Page not found | Canary Greens Charholi</h1>
<p>The page you are looking for is not here. Try the home page or our guides for {PROJECT}, Charholi.</p>
<p><a class="btn btn-cu" href="/">Go to home</a> <a class="btn btn-dark" href="/blog/">Browse guides</a></p>
</main></body></html>
"""
    w("404.html", out404)


def sitemap_page(all_pages):
    pf = "../"
    sec = ""
    groups = [("Canary Greens, Charholi", [("Canary Greens Charholi: home page", "")] + [(n, "#" + a) for n, a in [("2 &amp; 3 BHK residences", "residences"), ("Floor plans", "plans"), ("Amenities", "amenities"), ("Location &amp; connectivity", "location"), ("Developer", "developers"), ("Frequently asked questions", "faq"), ("Enquire: price and brochure", "enquire")]]),]
    for cat, label in GUIDE_CATS.items():
        groups.append((label, [(g["h1"], f"blog/{cat}/{g['slug']}/") for g in GUIDES if g["cat"] == cat]))
    groups.append(("Flat guides for Charholi", [(g["h1"], g["slug"] + "/") for g in KW_PAGES]))
    groups.append(("About and policies", [("About this website", "about/"), ("Privacy Policy", "privacy-policy/"), ("Cookie Policy", "cookie-policy/"), ("All guides", "blog/")]))
    for h, items in groups:
        sec += f'<section class="rv"><h2>{h}</h2><ul>' + "".join(f'<li><a href="{pf}{u}">{n}</a></li>' for n, u in items) + "</ul></section>"
    title = f"Site Map | {PROJECT}"
    desc = f"Every page on the {PROJECT} website: home page sections, project pages, buying and locality guides and policies."
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "WebPage", "@id": D + "/sitemap/#webpage", "url": D + "/sitemap/", "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": D + "/#website"}},
                                                     {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": D + "/"}, {"@type": "ListItem", "position": 2, "name": "Site map", "item": D + "/sitemap/"}]}]}
    out = head(title, desc, "/sitemap/", pf, ld, css_blog=True)
    out += f"""
<body>
<div id="rp" aria-hidden="true"></div>
{header(pf)}
<section class="bhero" role="region" aria-label="Site map"><img src="{pf}images/bn-wide-canary-greens-charholi-1400.webp" width="1400" height="597" decoding="async" alt="{GROUND_ALT}"><div class="wrap"><p class="crumbs"><a href="{pf}">Home</a> › Site map</p><h1>{PROJECT} site map</h1><p class="dek">Every page on this website in one place.</p></div></section>
<main id="main" class="wrap" style="padding-top:44px;padding-bottom:90px;max-width:1100px"><div class="smap">{sec}</div></main>
{footer(pf)}
{modal(pf)}
<button id="toTop" type="button" aria-label="Back to top">↑</button>
{scripts(pf, blog=True)}
</body>
</html>
"""
    w("sitemap/index.html", out)


def main():
    apply_schedule()
    home()
    utility()
    for g in GUIDES:
        g["href"] = f"blog/{g['cat']}/{g['slug']}/"
    for g in KW_PAGES:
        g["cat"] = ""
        g["href"] = g["slug"] + "/"
    allp = GUIDES + KW_PAGES
    by = {g["slug"]: g for g in allp}
    for g in allp:
        g["related_objs"] = [by[s] for s in g.get("related", []) if s in by]
        guide_page(g, 3 if g["cat"] else 1)
    tiles = "".join(f'<a class="g" href="{cat}/"><small>{lab}</small><h3>{TILE[cat][0]}</h3><p>{TILE[cat][1]}</p><em>Browse →</em></a>' for cat, lab in GUIDE_CATS.items())
    feat = [by["canary-greens-charholi-price-list"], by["2-bhk-vs-3-bhk-in-charholi"], by["charholi-locality-overview"]]
    hub(None, f"Guides for Charholi Home Buyers | {SHORT}"[:60], "Straightforward guides on buying a new home in Charholi, Pune: Canary Greens project pages, buying guides and locality information.", f"{SHORT} guides for Charholi home buyers", "Straightforward guides on buying a new home in Charholi, Pune.", feat, 1, "blog/index.html", pre='<h2 class="relh" style="margin-top:0">Browse by topic</h2><div class="guides" style="margin-bottom:46px">' + tiles + "</div>", h2="Start here")
    for cat, label in GUIDE_CATS.items():
        items = [g for g in GUIDES if g["cat"] == cat]
        dek = {"canary-greens": f"Prices, floor plans, amenities and registration details for {PROJECT}.", "buying-guides": "Practical guides for first-time and upgrading buyers in Pune.", "locality": "Schools, hospitals, malls and connectivity listed around Charholi."}[cat]
        hub(cat, f"{label} | {SHORT}"[:60], dek + f" By {SHORT}.", f"{label}: {SHORT}", dek, items, 2, f"blog/{cat}/index.html")
    hub("flat-guides", f"Flat Guides for Charholi | {SHORT}"[:60], f"Pages for 2 BHK and 3 BHK flats in Charholi, Pune, with the carpet areas and starting prices published for {PROJECT}.", f"Flat guides for Charholi, Pune", "2 BHK and 3 BHK flats in Charholi, with the carpet areas and starting prices published for Canary Greens.", KW_PAGES, 1, "flat-guides/index.html")
    sitemap_page(allp)
    print("gen done:", len(allp), "content pages")


if __name__ == "__main__":
    main()
