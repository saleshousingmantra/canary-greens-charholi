# -*- coding: utf-8 -*-
"""Facts and page copy for Canary Greens Charholi. Every figure comes from the sales message and the developer's brochure (marked internal).
Not supplied (and therefore never stated): possession date, site address, coordinates, saleable areas, what the starred prices include."""

import os
DOMAIN = "https://canarygreenscharholi.com"
PROJECT = "Canary Greens Charholi"
SHORT = "Canary Greens Charholi"
DEV = "Aakar Realties"
RM = "Megha Kagade"
PHONE = "919272563026"
PUB = "2026-12-19"
ADDR_SHORT = "Charholi (Chovisawadi), Pune"
SITE_ADDR = "Charholi (Chovisawadi), Pune. Exact site address and map pin: <span class=\"todo\">to be updated</span>"
MAP_LINK = "https://www.google.com/maps/search/?api=1&query=Charholi+Pune"
MAP_EMBED = "https://www.google.com/maps?q=Charholi+Pune&output=embed"

HOME_TITLE = "Canary Greens Charholi | 2 & 3 BHK from ₹59.66 Lakh"
HOME_DESC = "Canary Greens Charholi by Aakar Realties: 2 & 3 BHK homes from ₹59.66 Lakh* on 6 acres with 5 towers and 30+ amenities near Chovisawadi, Pune."
OG_ALT = "Canary Greens Charholi by Aakar Realties, 2 and 3 BHK homes in Charholi, Pune"
IMG_ENT = "Entrance pergola and signage of Canary Greens, Charholi at night (artist's impression)"
IMG_TOWER = "Tallest tower of Canary Greens, Charholi, Pune at sunset (artist's impression)"
IMG_FRONT = "Street frontage of Canary Greens, Charholi, Pune at dusk (artist's impression)"
IMG_WIDE = "Row of towers at Canary Greens, Charholi, Pune with podium amenities (artist's impression)"
IMG_PODIUM = "Aerial view of the podium play areas and sports court at Canary Greens, Charholi (artist's impression)"
IMG_GARDEN = "Landscaped garden and courts at Canary Greens, Charholi, Pune seen from above (artist's impression)"
HERO_ALT = IMG_ENT
SKY_ALT = IMG_PODIUM
GROUND_ALT = IMG_WIDE
IMGS = {"entrance": IMG_ENT, "tower": IMG_TOWER, "frontage": IMG_FRONT, "wide": IMG_WIDE, "podium": IMG_PODIUM, "garden": IMG_GARDEN}
N = "canary-greens-charholi"

# ---- price sheet (₹ lakh figures as supplied; the star is the developer's)
RES = [("2 BHK", 701, 5966000), ("2 BHK", 785, 6676000), ("3 BHK", 916, 7786000), ("3 BHK", 1023, 8695000)]
INTEREST_OPTIONS = [(f"{t} {c} sq ft", f"₹{p / 100000:.2f} Lakh*") for t, c, p in RES] + [("4 BHK", "Details on request")]

RESIDENCES = [
    {"name": "2 BHK", "tag": "Compact and efficient", "carpet": "701", "interest": "2 BHK 701 sq ft", "price": "₹59.66 Lakh*", "note": "Starting price, dedicated store room"},
    {"name": "2 BHK", "tag": "Room to spread out", "carpet": "785", "interest": "2 BHK 785 sq ft", "price": "₹66.76 Lakh*", "note": "Starting price, double balcony"},
    {"name": "3 BHK", "tag": "Three bedrooms, one balcony", "carpet": "916", "interest": "3 BHK 916 sq ft", "price": "₹77.86 Lakh*", "note": "Starting price, store room"},
    {"name": "3 BHK", "tag": "The largest layout", "carpet": "1,023", "interest": "3 BHK 1023 sq ft", "price": "₹86.95 Lakh*", "note": "Starting price, walk-in wardrobe"},
]


def _cta(plan):
    return f'<button class="btn btn-cu" type="button" data-open-modal data-plan="{plan}">Get total price</button>'


PLANS = [
    {"id": "p785", "tab": "2 BHK · 785", "title": "2 BHK, 785 sq ft carpet", "img": "plan-2bhk-785-" + N, "r": 0.6118,
     "alt": "2 BHK 785 sq ft unit plan with room sizes, Canary Greens, Charholi",
     "rows": [("Carpet area", "785 sq ft"), ("Living + dining", "18'8\" x 11'0\""), ("Kitchen", "8'0\" x 12'0\""), ("Bedrooms", "10'0\" x 11'0\" (two)"), ("Balconies", "6'8\" x 6'2\" and 9'6\" x 4'0\""), ("Store room", "4'0\" x 7'2\"")],
     "note": "A double-balcony 2 BHK with a store room that can serve as a dedicated puja space, an entrance lobby and a utility area, as drawn on the developer's typical unit plan.", "cta": _cta("2 BHK 785 sq ft")},
    {"id": "p701", "tab": "2 BHK · 701", "title": "2 BHK, 701 sq ft carpet", "img": "plan-2bhk-701-" + N,
     "alt": "2 BHK 701 sq ft unit plan with room sizes, Canary Greens, Charholi",
     "rows": [("Carpet area", "701 sq ft"), ("Living + dining", "18'3\" x 11'0\""), ("Kitchen", "12'0\" x 8'0\""), ("Bedrooms", "10'0\" x 11'0\" (two)"), ("Balcony", "6'8\" x 6'2\""), ("Toilets", "4'0\" x 7'0\" and 4'7\" x 6'0\"")],
     "note": "The compact 2 BHK: two equal bedrooms, a living and dining area, an entrance lobby, a utility area and two toilets, as drawn on the developer's typical unit plan.", "cta": _cta("2 BHK 701 sq ft")},
    {"id": "p916", "tab": "3 BHK · 916", "title": "3 BHK, 916 sq ft carpet", "img": "plan-3bhk-916-" + N,
     "alt": "3 BHK 916 sq ft unit plan with room sizes, Canary Greens, Charholi",
     "rows": [("Carpet area", "916 sq ft"), ("Living + dining", "19'3\" x 11'0\""), ("Kitchen", "11'0\" x 8'0\""), ("Bedrooms", "10'0\" x 11'0\" (three)"), ("Balcony", "7'7\" x 6'2\""), ("Store room", "4'0\" x 8'0\"")],
     "note": "Three bedrooms of the same size, a balcony off the living area, a store room, two attached toilets of 7'0\" x 4'0\" and a common toilet, as drawn on the developer's typical unit plan.", "cta": _cta("3 BHK 916 sq ft")},
    {"id": "p1023", "tab": "3 BHK · 1,023", "title": "3 BHK, 1,023 sq ft carpet", "img": "plan-3bhk-1023-" + N,
     "alt": "3 BHK 1023 sq ft unit plan with walk-in wardrobe and room sizes, Canary Greens, Charholi",
     "rows": [("Carpet area", "1,023 sq ft"), ("Living + dining", "20'6\" x 11'0\""), ("Kitchen", "12'0\" x 8'0\""), ("Bedrooms", "10'0\" x 12'0\" (two) and 10'0\" x 11'0\""), ("Balconies", "4'0\" x 6'7\" and 7'0\" x 6'2\""), ("Walk-in wardrobe", "4'0\" x 7'0\""), ("Store", "4'0\" x 8'0\"")],
     "note": "The largest layout shown in the brochure, with a walk-in wardrobe, two balconies, a store and three toilets, as drawn on the developer's typical unit plan.", "cta": _cta("3 BHK 1023 sq ft")},
]
PLAN_NOTE = "Plans are the developer's typical unit plans from a brochure marked for internal sales training. Layouts, dimensions and areas are indicative and may change as per approvals."

AMEN = [
    ("Arrival &amp; landscape", ["Entrance pergola", "Landscaped entrance area", "Grade separation landscape", "Security cabin"]),
    ("Community &amp; social", ["Multipurpose hall", "Stage and canopy", "Temple", "Flag hoisting area", "Catering deck", "Guest rooms", "Sit-out areas", "Lawn", "Terrace"]),
    ("Pool &amp; recreation", ["Swimming pool", "Splash pool", "Pool slide", "Changing room"]),
    ("Fitness &amp; sports", ["Indoor and outdoor gym", "Calisthenics arena", "Cycling track", "Turf", "Walking and jogging track", "Skywalk", "Traditional Indian games ground", "Wrestler's pole", "Skating track"]),
    ("Wellness &amp; nature", ["Yoga and meditation deck", "Reflexology path", "Herbal garden", "Garden flat"]),
    ("Kids &amp; family", ["Sand pit with green mounts", "Play area", "Slide and swing area", "Toddlers' play area", "Hopscotch", "Nana-nani park", "Giant chess", "Wall climbing", "Blackboard and scribbling wall", "Green pockets"]),
    ("Leisure &amp; indoor", ["Spa room", "Media room", "Podcast room"]),
    ("Pet friendly", ["Pet park"]),
]
AMEN_ALL = [a for _, xs in AMEN for a in xs]
GROUND_AM = AMEN_ALL

SCHOOLS = [("Radcliffe International School", "2"), ("RKL Galaxy International School", "9"), ("Apex International School", "11"), ("MIT School", "11"), ("Ajeenkya DY Patil University", "27")]
MALLS = [("Spine City Mall", "20"), ("D Mart", "24"), ("ELPRO Mall", "37"), ("City One Mall", "39"), ("Phoenix Avenue of Stars", "42")]
HOTELS = [("Shambhavi Bliss Cafe Pure Veg", "5"), ("Surabhi Family Restaurant", "5"), ("Hotel Shree Ashoka Veg Regency", "10"), ("Hotel Ojas", "10"), ("Pandurang Veg Court", "11"), ("Chandraphool Garden", "11")]
HOSPITALS = [("KK Care Hospital", "9"), ("Rahane Hospital", "10"), ("Accord Hospital", "17"), ("Orchid Hospital", "32"), ("Aditya Birla Hospital", "38")]
CONN = [("Pune Nashik Highway", "23"), ("Bhosari MIDC", "32"), ("Pune International Airport", "35"), ("Chakan MIDC", "36"), ("Viman Nagar IT Park", "43"), ("Talawade IT Park", "48"), ("Kharadi IT Park", "53"), ("Pune Mumbai Expressway", "60")]
UPCOMING = ["Upcoming 90 m road", "Upcoming Charholi IT Park"]
TIMES_NOTE = "Travel times are as printed in the developer's brochure. The brochure does not say which mode of travel or what time of day they assume, so check your own routes."


def place(n, m):
    """Name as a Google Maps search link (no coordinates are claimed); plain text when it is not a real place."""
    if not str(m).isdigit():
        return n
    from urllib.parse import quote_plus
    q = quote_plus(n.replace("&amp;", "and") + " Charholi Pune")
    return f'<a href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">{n}</a>'


def tt_li(rows):
    return "".join(f"<li><span>{place(n, m)}</span><b>{m} min</b></li>" for n, m in rows)


WHY = [("6 acres, 5 towers", "A large, low-density campus of 23 and 24 storeys."),
 ("30+ lifestyle amenities", "Pool, gym, turf, skywalk, temple and a pet park."),
 ("Passage-free, Vastu-compliant homes", "Layouts without wasted corridors."),
 ("Storage or mandir space", "In every 2 and 3 BHK layout."),
 ("Walk-in wardrobe in 3 BHK", "Dedicated dressing space in the master suite."),
 ("Double balcony in 2 and 3 BHK", "Ventilation and views from more rooms."),
 ("Dedicated kids' play areas", "Sand pit, hopscotch, giant chess and a wall climb."),
 ("Tallest tower in the vicinity", "As described by the developer."),
 ("Upcoming 90 m road", "Planned connectivity the brochure highlights."),
 ("Schools within minutes", "Radcliffe International School is listed at 2 minutes."),
 ("Pet park and nana-nani park", "Amenities for every age and companion."),
 ("12+ years of developer legacy", "Aakar Realties cites 10+ completed projects.")]

LEGACY = [("12+", "Years of legacy"), ("10+", "Completed projects"), ("2", "Ongoing projects"), ("2,500+", "Happy families")]
DELIVERED = ["Indigo", "Coral Park", "Sapphire Towers", "Avila", "Olive Homes"]
ONGOING = ["Ivory Heights", "Topaz Towers"]

RERA_NO = "PM1261012603020"   # supplied by the client on 2026-12-19; not checked by us on the MahaRERA portal

FAQ_LINKS = {
    "Who is the developer of Canary Greens?": ("Canary Greens is developed by Aakar Realties", "blog/canary-greens/canary-greens-charholi-developer/"),
    "Which home types are available?": ("2 BHK homes of 701 and 785 sq ft carpet area", "blog/canary-greens/canary-greens-charholi-floor-plans/"),
    "What are the prices at Canary Greens?": ("Starting prices", "blog/canary-greens/canary-greens-charholi-price-list/"),
    "What amenities does Canary Greens offer?": ("More than 30 amenities", "blog/canary-greens/canary-greens-charholi-amenities/"),
    "How far are schools and hospitals?": ("The brochure lists", "blog/canary-greens/canary-greens-charholi-location-connectivity/"),
    "What is the MahaRERA number of Canary Greens?": ("MahaRERA registration number", "blog/canary-greens/canary-greens-charholi-rera-details/"),
    "What is the possession date?": ("The possession date", "canary-greens-charholi-possession-date/"),
    "How can I book a site visit?": ("will arrange your visit", "canary-greens-charholi-site-visit-guide/"),
}
FAQ = [
    ("How big is Canary Greens Charholi?", "Canary Greens is spread across 6 acres with 5 towers of 23 and 24 storeys and 30+ lifestyle amenities, by Aakar Realties."),
    ("Where is Canary Greens located?", "The project is at Charholi (also written Charoli), Chovisawadi, Pune. The exact site address and map pin are being added to this website; ask the relationship manager for the pin."),
    ("Who is the developer of Canary Greens?", "Canary Greens is developed by Aakar Realties. The developer cites 12+ years of legacy, 10+ completed projects, 2 ongoing projects and 2,500+ happy families, across Chovisawadi, PCMC and PMC."),
    ("Which home types are available?", "2 BHK homes of 701 and 785 sq ft carpet area and 3 BHK homes of 916 and 1,023 sq ft carpet area. A 4 BHK is also available; ask the relationship manager for its details."),
    ("What are the prices at Canary Greens?", "Starting prices are ₹59.66 Lakh* for the 701 sq ft 2 BHK, ₹66.76 Lakh* for the 785 sq ft 2 BHK, ₹77.86 Lakh* for the 916 sq ft 3 BHK and ₹86.95 Lakh* for the 1,023 sq ft 3 BHK. The star is the developer's; ask what the price includes and get the cost sheet in writing."),
    ("What amenities does Canary Greens offer?", "More than 30 amenities, including a swimming pool, splash pool and pool slide, indoor and outdoor gym, turf, skywalk, cycling and jogging tracks, temple, multipurpose hall, guest rooms, spa, media and podcast rooms, kids' play zones and a pet park."),
    ("What is special about the home layouts?", "The developer highlights passage-free, Vastu-compliant layouts, a dedicated storage or mandir space in 2 and 3 BHK homes, a walk-in wardrobe in 3 BHK homes, double balconies in 2 and 3 BHK homes and good ventilation."),
    ("How far are schools and hospitals?", "The brochure lists Radcliffe International School at 2 minutes and KK Care Hospital at 9 minutes, along with other schools, hospitals, malls and hotels. These are the developer's travel times; check your own routes."),
    ("What is the MahaRERA number of Canary Greens?", f"The MahaRERA registration number shown for Canary Greens is {RERA_NO}, as provided to us. Verify it, and which towers it covers, on the MahaRERA website before you pay any token amount."),
    ("What is the possession date?", "The possession date has not been published on this website. Ask the relationship manager, and compare the answer with the date on the MahaRERA project page."),
    ("How can I book a site visit?", f"Call or WhatsApp us, or fill in the enquiry form, and {RM} will arrange your visit."),
]

HOME_GUIDES = []


def T(rows, head, cap):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw" tabindex="0" role="region" aria-label="{cap}"><table class="compare"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def UL(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def TT(rows, cap, head=("Place", "Travel time")):
    return T([[place(n, m), f"{m} min"] for n, m in rows], list(head), cap)


def _ind(n):
    s = str(int(n))
    if len(s) <= 3:
        return s
    h, t = s[:-3], s[-3:]
    out = []
    while len(h) > 2:
        out.insert(0, h[-2:]); h = h[:-2]
    if h:
        out.insert(0, h)
    return ",".join(out) + "," + t


def _lk(p):
    return f"₹{p / 100000:.2f} Lakh*"


AREA_TABLE = T([[t, f"{c} sq ft", _lk(p), "₹" + _ind(round(p / c)) + " per sq ft"] for t, c, p in RES],
               ["Home type", "Carpet area", "Starting price", "Price per sq ft of carpet (our arithmetic)"], "Canary Greens Charholi home types, areas and starting prices")

GUIDES = []
KW_PAGES = []


def G(cat, slug, title, h1, dek, desc, tag, card, blurb, take, body, related=(), img="entrance", alt=None, read="3 min read"):
    alt = alt or IMGS[img]
    g = dict(cat=cat, slug=slug, title=title, h1=h1, dek=dek, desc=desc, tag=tag, card=card, blurb=blurb, take=take, body=body, related=list(related), img=f"bn-{img}-{N}", alt=alt, read=read)
    (GUIDES if cat else KW_PAGES).append(g)
    return g


P1 = "canary-greens-charholi-"
PF = "*Starting prices as shared by the developer. The brochure does not say what the star includes, so ask for the full cost sheet in writing."
SOFT = f'<p class="soft-cta">Want the current price and a site visit for {PROJECT}? <a href="../../../#enquire">Send an enquiry</a> and {RM} will respond.</p>'

# ---------------------------------------------------------------- project pages
G("canary-greens", P1 + "overview", "Canary Greens Charholi Overview & Amenities", "Canary Greens Charholi project overview: 2 &amp; 3 BHK homes in 5 towers",
  "Everything about Canary Greens at Charholi, Pune in one place: land, towers, homes, amenities and developer.",
  "Canary Greens Charholi overview: 6 acres, 5 towers of 23 and 24 storeys, 2 and 3 BHK homes from 701 sq ft carpet and 30+ amenities by Aakar Realties.",
  "Project overview", "Canary Greens Charholi project overview", "Land, towers, homes, amenities and developer in one place.",
  ["Canary Greens is a 6-acre, 5-tower project by Aakar Realties at Charholi (Chovisawadi), Pune.", "Towers are 23 and 24 storeys; the brochure calls the tallest tower the tallest in the vicinity.", "2 BHK (701 and 785 sq ft) and 3 BHK (916 and 1,023 sq ft) carpet areas, with a 4 BHK also available.", "More than 30 amenities, from a swimming pool and turf to a pet park."],
  f"""<p>Canary Greens Charholi is a new residential launch by Aakar Realties at Charholi, Chovisawadi, Pune. The developer's brochure describes it as a home for "the little joys of life": slower mornings, open living, play areas for children and a campus designed around greenery.</p>
<h2 id="at-a-glance">Canary Greens Charholi at a glance</h2>
{T([["Location", "Charholi (Chovisawadi), Pune"], ["Developer", "Aakar Realties"], ["Land and towers", "6 acres with 5 towers"], ["Height", "23 and 24 storeys"], ["Home types", "2 BHK, 3 BHK; 4 BHK available on request"], ["Amenities", "30+ lifestyle amenities"], ["Relationship manager", RM]], ["Detail", "Information"], "Canary Greens Charholi at a glance")}
<h2 id="homes">The homes</h2>
<p>The brochure prints four typical unit plans: two 2 BHK layouts of 701 and 785 sq ft carpet area and two 3 BHK layouts of 916 and 1,023 sq ft carpet area. The developer stresses passage-free, Vastu-compliant planning, a dedicated storage or mandir space in the 2 and 3 BHK homes, a walk-in wardrobe in the 3 BHK and double balconies. Read the sizes in the <a href="../canary-greens-charholi-floor-plans/">floor plans guide</a>, or see how the sizes compare in <a href="../../buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK in Charholi</a>.</p>
<h2 id="lifestyle">Lifestyle spaces</h2>
<p>Amenities are grouped into arrival and landscape, community and social, pool and recreation, fitness and sports, wellness and nature, kids and family, leisure and indoor, and pet friendly. The full lists are on the <a href="../canary-greens-charholi-amenities/">amenities page</a>.</p>
<h2 id="location">Location</h2>
<p>The brochure lists travel times to schools, hospitals, malls, restaurants and employment hubs, and mentions an upcoming 90 m road and an upcoming Charholi IT park. See the <a href="../canary-greens-charholi-location-connectivity/">location and connectivity guide</a>.</p>
<h2 id="next">What to do next</h2>
<p>Ask for the total price of the home you prefer, and verify the MahaRERA number shown on this website yourself. The <a href="../canary-greens-charholi-price-list/">price list page</a> explains what we can and cannot publish, and the <a href="../canary-greens-charholi-rera-details/">RERA details page</a> shows how to check registration.</p>
<p class="note">{PF}</p>""",
  [P1 + "price-list", P1 + "floor-plans"], img="wide")

G("canary-greens", P1 + "price-list", "Canary Greens Charholi Price List: 2 & 3 BHK", "Canary Greens Charholi price list: 2 &amp; 3 BHK starting prices",
  "The starting price of each home at Canary Greens, what the star means and what to ask for in writing.",
  "Canary Greens Charholi price list: 2 BHK from ₹59.66 Lakh* and 3 BHK from ₹77.86 Lakh*, with carpet areas and price per sq ft worked out.",
  "Price list", "Canary Greens Charholi price list", "Starting price of each home, with carpet areas.",
  ["2 BHK starts at ₹59.66 Lakh* (701 sq ft) and ₹66.76 Lakh* (785 sq ft).", "3 BHK starts at ₹77.86 Lakh* (916 sq ft) and ₹86.95 Lakh* (1,023 sq ft).", "All four work out to about ₹8,500 per sq ft of carpet area (our arithmetic).", "The star is the developer's; ask for a full cost sheet in writing."],
  f"""<p>This page lists what the developer has shared for Canary Greens Charholi. These are starting prices marked with a star in the sales material and they may change.</p>
<h2 id="home-prices">Starting price of each home</h2>
{AREA_TABLE}
<p>Dividing each price by its carpet area gives almost the same rate for every layout, close to ₹8,500 per sq ft of carpet area. The larger homes therefore cost more because they are bigger, not because each foot is dearer. A 4 BHK is also available; its size and price are shared on request.</p>
<h2 id="star">What the star means</h2>
<p>The material we hold shows the prices with an asterisk and does not list what is included. We therefore do not call them all-inclusive. Before you compare, ask whether the price covers parking, club membership, GST, stamp duty, registration and maintenance deposits. {RM} shares the current total on a call or on WhatsApp; use the form on the <a href="../../../#enquire">home page</a> to request it.</p>
<h2 id="ask">What to ask for</h2>
{UL(["The total price in writing, with the unit number, floor and tower.", "A line-by-line cost sheet, including parking and all taxes.", "The payment schedule and the amount due at each stage.", "The MahaRERA number, so you can verify the project."])}
<p>For help reading a cost sheet, see <a href="../../buying-guides/how-to-read-a-cost-sheet/">how to read a cost sheet</a>, and plan your loan on the <a href="../../../home-loan-emi-calculator/">EMI calculator</a>. Prices change with approvals and availability, so treat any figure as indicative until it is in writing.</p>
<p class="note">{PF}</p>""",
  [P1 + "overview", P1 + "rera-details"], img="entrance")

G("canary-greens", P1 + "floor-plans", "Canary Greens Charholi Floor Plans & Areas", "Canary Greens Charholi floor plans and areas: 2 BHK and 3 BHK",
  "Carpet areas and room sizes for each layout, with the typical unit plans published by the developer.",
  "Canary Greens Charholi floor plans: 2 BHK 701 and 785 sq ft and 3 BHK 916 and 1,023 sq ft carpet area, with room sizes from the typical unit plans.",
  "Floor plans", "Canary Greens Charholi floor plans", "Carpet areas and room sizes for each layout.",
  ["2 BHK: 701 and 785 sq ft carpet.", "3 BHK: 916 and 1,023 sq ft carpet.", "Every plan shows a living and dining area of 18 to 20 feet by 11 feet.", "Plans are typical and indicative."],
  f"""<p>The developer's brochure prints four typical unit plans for Canary Greens Charholi, each with room dimensions. Here are the figures from those plans.</p>
<h2 id="areas">Areas by home type</h2>
{AREA_TABLE}
<p>The brochure gives carpet areas only. It does not print saleable areas, so we do not state any. Read why that matters in <a href="../../buying-guides/carpet-area-vs-saleable-area/">carpet area vs saleable area</a>.</p>
<h2 id="plans-published">Plans published</h2>
{UL(["Typical 2 BHK plan of 785 sq ft with two balconies and a store room.", "Typical 2 BHK plan of 701 sq ft.", "Typical 3 BHK plan of 916 sq ft.", "Typical 3 BHK plan of 1,023 sq ft with a walk-in wardrobe."])}
<p>All four plans are shown on the <a href="../../../#plans">home page</a> with a zoom view. The room-by-room sizes of each home are on the <a href="../canary-greens-charholi-2-bhk-floor-plan-areas/">2 BHK page</a> and the <a href="../canary-greens-charholi-3-bhk-floor-plans-areas/">3 BHK page</a>.</p>
<h2 id="how-to-use">How to use the plans</h2>
<p>Pick your layout by the way you live: how many bedrooms you need, how much time you spend in the living area and whether you want a second balcony or a walk-in wardrobe. Then ask for the units that are available on your preferred floor and tower. The plans are drawn for a typical floor, so floor-specific layouts and views are confirmed by the sales team.</p>
<p class="note">{PLAN_NOTE}</p>""",
  [P1 + "2-bhk-floor-plan-areas", P1 + "3-bhk-floor-plans-areas"], img="tower")

G("canary-greens", P1 + "rera-details", "Canary Greens Charholi RERA Details & Developer", "Canary Greens Charholi RERA details and developer information",
  "The MahaRERA number shown for Canary Greens and how to verify it on the official website before you pay any token amount.",
  "Canary Greens Charholi RERA details: MahaRERA number PM1261012603020, developer Aakar Realties and how to verify it before you pay.",
  "RERA details", "Canary Greens Charholi RERA details", "Developer and how to verify registration.",
  [f"The MahaRERA number shown for Canary Greens is {RERA_NO}, as provided to us.", "Verify it on the MahaRERA website and confirm which towers it covers before paying any token.", "Developer: Aakar Realties."],
  f"""<p>A registered project can be checked in a few minutes on the official MahaRERA website. This page lists what we know about Canary Greens Charholi and how to run that check.</p>
<h2 id="status">Registration status on this website</h2>
<p>The MahaRERA registration number shown for Canary Greens is <b>{RERA_NO}</b>. It was provided to us, and we have not checked it on the MahaRERA portal ourselves, so please verify it there. We do not know which towers or phases it covers, so ask {RM} for the number of the phase and tower you are buying in. Towers or phases of a large project can be registered separately.</p>
<h2 id="verify">How to verify</h2>
{UL(["Note the registration number shown above and ask the relationship manager which towers it covers.", "Open the MahaRERA website and choose the project search.", "Search by the number or by the project name and developer, Aakar Realties.", "Check the promoter name, the project address, the declared completion date and the sanctioned plans."])}
<h2 id="dev">The developer</h2>
<p>Canary Greens is developed by Aakar Realties, which cites 12+ years of legacy, 10+ completed projects, 2 ongoing projects and 2,500+ happy families across Chovisawadi, PCMC and PMC. Read more in the <a href="../canary-greens-charholi-developer/">developer guide</a>.</p>
<h2 id="why">Why registration matters</h2>
<p>Registration puts the project's plans, timelines and the promoter's declarations on a public record, and it gives you a route to complain if the project departs from them. Compare the date and carpet areas in your agreement with the registered ones, and confirm that your payments go to the project's designated account.</p>
<h2 id="complaint">If something does not match</h2>
<p>If the registered details differ from what you were told, ask for a written explanation before you pay. Also read the <a href="../../buying-guides/what-to-check-before-booking-a-flat/">pre-booking checklist</a> and ask for the <a href="../../../canary-greens-charholi-possession-date/">possession date</a> in writing.</p>""",
  [P1 + "developer", P1 + "price-list"], img="frontage")

_am_sections = "".join(f'<h3>{h}</h3>{UL(xs)}' for h, xs in AMEN)
G("canary-greens", P1 + "amenities", "Canary Greens Charholi Amenities: Pool, Gym & Turf", "Canary Greens Charholi amenities: 30+ lifestyle features",
  "The full amenity list for Canary Greens, grouped by use, with questions to ask about each.",
  "Canary Greens Charholi amenities: swimming pool, splash pool, gym, turf, skywalk, temple, kids' zones, spa, media room and a pet park, in 8 groups.",
  "Amenities", "Canary Greens Charholi amenities", "Pool, gym, turf, kids' zones and a pet park.",
  ["The developer lists 30+ amenities in 8 groups.", "Highlights are a swimming pool with a splash pool and slide, a skywalk, turf, a temple, a spa room and a pet park.", "Kids get a sand pit, hopscotch, giant chess and a wall climb.", "Ask which amenities open with which tower."],
  f"""<p>Canary Greens Charholi is planned with more than 30 lifestyle amenities across a 6-acre campus. The brochure groups them as follows.</p>
<h2 id="list">Amenities by group</h2>
{_am_sections}
<h2 id="families">What it means for families</h2>
<p>The kids and family group is the longest on the list, with a sand pit with green mounds, a toddlers' play area, a slide and swing area, hopscotch, giant chess, a wall climb and a scribbling wall. A nana-nani park and sit-out areas give grandparents their own spaces, and the temple, flag hoisting area and catering deck suit community events.</p>
<h2 id="fitness">For fitness and wellbeing</h2>
<p>Runners and cyclists get a walking and jogging track, a cycling track and a skywalk. There is a turf, a calisthenics arena, a skating track, a wrestler's pole and a traditional Indian games ground, besides indoor and outdoor gyms. A yoga and meditation deck, a reflexology path and a herbal garden cover quieter routines.</p>
<h2 id="ask">What to ask</h2>
{UL(["Which amenities are in the first phase and when each will be ready.", "How the clubhouse, pool and guest rooms are maintained and what they cost.", "Whether guest rooms and the spa room are chargeable.", "How the podium and ground-level spaces are shared between the 5 towers."])}
<p>Images on this website are artist's impressions, so ask to see the approved plans. See also the <a href="../canary-greens-charholi-overview/">project overview</a> and <a href="../../locality/charholi-locality-overview/">the Charholi locality overview</a>.</p>""",
  [P1 + "overview", P1 + "floor-plans"], img="podium")

G("canary-greens", P1 + "2-bhk-floor-plan-areas", "Canary Greens Charholi 2 BHK Floor Plan & Areas", "Canary Greens Charholi 2 BHK floor plan: 701 and 785 sq ft",
  "Room-by-room sizes of both 2 BHK layouts and how the two compare.",
  "Canary Greens Charholi 2 BHK floor plan: 701 and 785 sq ft carpet area with room sizes, balconies, store room, starting prices and EMI examples.",
  "2 BHK plan", "Canary Greens Charholi 2 BHK floor plan", "Room sizes of the 701 and 785 sq ft homes.",
  ["Two 2 BHK layouts: 701 sq ft (₹59.66 Lakh*) and 785 sq ft (₹66.76 Lakh*).", "Both have two bedrooms of 10'0\" x 11'0\".", "The 785 sq ft plan adds a second balcony and a 4'0\" x 7'2\" store room.", "Check the details on the typical plan with the sales team."],
  f"""<p>Canary Greens Charholi has two 2 BHK layouts. This page sets out the room sizes printed on each typical unit plan.</p>
<h2 id="numbers">The numbers side by side</h2>
{T([["Carpet area", "701 sq ft", "785 sq ft"], ["Starting price", "₹59.66 Lakh*", "₹66.76 Lakh*"], ["Living + dining", "18'3\" x 11'0\"", "18'8\" x 11'0\""], ["Kitchen", "12'0\" x 8'0\"", "8'0\" x 12'0\""], ["Bedrooms", "10'0\" x 11'0\" (two)", "10'0\" x 11'0\" (two)"], ["Balconies", "6'8\" x 6'2\" (one)", "6'8\" x 6'2\" and 9'6\" x 4'0\""], ["Toilets", "4'0\" x 7'0\" and 4'7\" x 6'0\"", "4'0\" x 7'0\" (two)"], ["Store room", "Not on the plan", "4'0\" x 7'2\""], ["Entrance lobby", "3'6\" x 4'2\"", "4'0\" x 4'2\""]], ["Feature", "701 sq ft", "785 sq ft"], "Canary Greens 2 BHK layouts compared")}
<h2 id="rooms-detail">Room by room</h2>
<p>Both homes have an open living and dining area of about 18 feet by 11 feet, which is wide enough for a six-seat table and a sofa wall. The kitchens are of the same size but drawn differently, with a utility area beside them. The bedrooms are identical in size, so children or guests do not have to take the smaller room.</p>
<h2 id="balconies">Balconies and storage</h2>
<p>The 785 sq ft plan carries a second balcony of 9'6" x 4'0" off the two bedrooms, which gives the double-balcony layout the developer highlights, and a store room that the brochure suggests can double as a dedicated puja space. The 701 sq ft plan has one balcony off the living area and keeps a compact footprint.</p>
<h2 id="choose">Which one to choose</h2>
<p>The 84 sq ft difference costs about ₹7.10 lakh at the starting prices, or around ₹8,500 per sq ft of carpet area, the same rate as the smaller home. If you want the second balcony and the store room, the 785 sq ft plan is the straightforward choice. If your priority is the lowest entry price, the 701 sq ft plan is it. Test both on the <a href="../../../home-loan-emi-calculator/">EMI calculator</a>.</p>
<p>See the <a href="../canary-greens-charholi-floor-plans/">floor plans overview</a> and <a href="../canary-greens-charholi-3-bhk-floor-plans-areas/">3 BHK layouts</a> for comparison. {PLAN_NOTE}</p>""",
  [P1 + "floor-plans", P1 + "price-list"], img="tower")

G("canary-greens", P1 + "3-bhk-floor-plans-areas", "Canary Greens Charholi 3 BHK 916 & 1,023 sq ft Plans", "Canary Greens Charholi 3 BHK floor plans: 916 and 1,023 sq ft",
  "Room-by-room sizes of both 3 BHK layouts, including the walk-in wardrobe plan.",
  "Canary Greens Charholi 3 BHK floor plans: 916 and 1,023 sq ft carpet area with room sizes, walk-in wardrobe, balconies and starting prices.",
  "3 BHK plans", "Canary Greens Charholi 3 BHK floor plans", "Room sizes of the 916 and 1,023 sq ft homes.",
  ["Two 3 BHK layouts: 916 sq ft (₹77.86 Lakh*) and 1,023 sq ft (₹86.95 Lakh*).", "The 1,023 sq ft plan has a 4'0\" x 7'0\" walk-in wardrobe and two balconies.", "The 916 sq ft plan has three equal bedrooms of 10'0\" x 11'0\".", "Both have a store room and a utility area."],
  f"""<p>Canary Greens Charholi offers two 3 BHK layouts. The sizes below are read from the developer's typical unit plans.</p>
<h2 id="numbers">The numbers side by side</h2>
{T([["Carpet area", "916 sq ft", "1,023 sq ft"], ["Starting price", "₹77.86 Lakh*", "₹86.95 Lakh*"], ["Living + dining", "19'3\" x 11'0\"", "20'6\" x 11'0\""], ["Kitchen", "11'0\" x 8'0\"", "12'0\" x 8'0\""], ["Bedrooms", "10'0\" x 11'0\" (three)", "10'0\" x 12'0\" (two) and 10'0\" x 11'0\""], ["Balconies", "7'7\" x 6'2\"", "4'0\" x 6'7\" and 7'0\" x 6'2\""], ["Walk-in wardrobe", "Not on the plan", "4'0\" x 7'0\""], ["Store", "4'0\" x 8'0\"", "4'0\" x 8'0\""], ["Entrance lobby", "3'8\" x 5'0\"", "4'0\" x 4'8\""]], ["Feature", "916 sq ft", "1,023 sq ft"], "Canary Greens 3 BHK layouts compared")}
<h2 id="rooms3">Rooms and layout</h2>
<p>The 916 sq ft plan keeps all three bedrooms at the same size and stacks two toilets of 7'0" x 4'0" beside the second bedroom, with a common toilet of 4'0" x 6'0" near the kitchen. The 1,023 sq ft plan places the bedroom with the walk-in wardrobe and a balcony on one side of the living area and the other two bedrooms on the other.</p>
<h2 id="wardrobe">The walk-in wardrobe</h2>
<p>The brochure lists a walk-in wardrobe in 3 BHK residences and shows it on the 1,023 sq ft plan, between the master bedroom and an attached toilet, with a 750 mm opening in the wall. If a wardrobe matters to you, confirm with the sales team which 3 BHK units include it.</p>
<h2 id="choose">Which one to choose</h2>
<p>The 107 sq ft difference costs about ₹9.09 lakh at the starting prices. You get a larger living room of 20'6", a bigger kitchen, two bedrooms of 12 feet depth and the wardrobe. If you need three equal bedrooms for children, the 916 sq ft plan is the efficient option. Check the loan impact on the <a href="../../../home-loan-emi-calculator/">EMI calculator</a>.</p>
<p>See also the <a href="../canary-greens-charholi-2-bhk-floor-plan-areas/">2 BHK layouts</a> and the <a href="../../buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK comparison</a>. {PLAN_NOTE}</p>""",
  [P1 + "floor-plans", P1 + "price-list"], img="garden")

G("canary-greens", P1 + "developer", "Aakar Realties: Canary Greens Developer", "Aakar Realties, developer of Canary Greens Charholi",
  "What the developer says about its legacy, its delivered projects and how to check them yourself.",
  "Aakar Realties, developer of Canary Greens Charholi: 12+ years, 10+ completed projects, 2,500+ families, and how to check a developer's record.",
  "Developer", "Aakar Realties developer profile", "Legacy, delivered projects and how to check them.",
  ["Aakar Realties cites 12+ years of legacy and 10+ completed projects.", "It names Indigo, Coral Park, Sapphire Towers, Avila and Olive Homes as delivered projects.", "Ivory Heights and Topaz Towers are listed as ongoing.", "Visit a delivered project and talk to residents before you decide."],
  f"""<p>Canary Greens Charholi is developed by Aakar Realties. This page repeats the developer's own figures and suggests how to check them.</p>
<h2 id="figures">The developer's figures</h2>
{T([["Years of legacy", "12+"], ["Completed projects", "10+"], ["Ongoing projects", "2"], ["Happy families", "2,500+"], ["Locations", "Chovisawadi, PCMC and PMC"]], ["Measure", "As stated by the developer"], "Aakar Realties figures")}
<p>These are the developer's own claims from the sales brochure, and we have not audited them.</p>
<h2 id="projects">Named projects</h2>
<p>The brochure names five delivered projects: {", ".join(DELIVERED)}. Two projects are listed as ongoing: {" and ".join(ONGOING)}. Canary Greens is a new launch beyond these.</p>
<h2 id="check">How to check a developer</h2>
{UL(["Ask for the addresses of two delivered projects and visit them.", "Talk to residents about build quality, maintenance and how the handover went.", "Search MahaRERA for the promoter's other projects and read their declared and actual completion dates.", "Ask how many units each project delivered and when the occupancy certificate was issued."])}
<h2 id="legal">Legal checks</h2>
<p>Ask a lawyer to read the title documents and the draft agreement. Our <a href="../canary-greens-charholi-rera-details/">RERA guide</a> covers registration, and the <a href="../../buying-guides/what-to-check-before-booking-a-flat/">pre-booking checklist</a> lists the paperwork to ask for.</p>
<h2 id="role">Your contact</h2>
<p>Sales enquiries for Canary Greens are handled by {RM}, relationship manager for the project, who can arrange a site visit and share the cost sheet.</p>""",
  [P1 + "rera-details", P1 + "overview"], img="frontage")

G("canary-greens", P1 + "location-connectivity", "Canary Greens Charholi Location & Connectivity", "Canary Greens Charholi location and connectivity: travel times",
  "Travel times from the developer's brochure to schools, hospitals, malls and employment hubs, and what is still to be confirmed.",
  "Canary Greens Charholi location and connectivity: the brochure's travel times to schools, hospitals, malls, MIDC areas, the airport and IT parks.",
  "Location", "Canary Greens Charholi location and connectivity", "Brochure travel times to schools, hospitals and hubs.",
  ["Canary Greens is at Charholi (Chovisawadi), Pune.", "The brochure lists Radcliffe International School at 2 minutes and KK Care Hospital at 9 minutes.", "It lists the airport at 35 minutes and Bhosari MIDC at 32 minutes.", "An upcoming 90 m road and an upcoming Charholi IT park are mentioned."],
  f"""<p>This guide collects the connectivity details from the Canary Greens brochure. {TIMES_NOTE}</p>
<h2 id="map">Where it is</h2>
<p>Canary Greens is at Charholi, also written Charoli, in the Chovisawadi area of Pune. We have not yet received the exact site address or a map pin, so open <a href="{MAP_LINK}" target="_blank" rel="noopener">Charholi on Google Maps</a> for the area and ask {RM} for the project pin.</p>
<h2 id="highlights">Quick reference</h2>
{T([["Nearest school listed", "Radcliffe International School, 2 min"], ["Nearest hospital listed", "KK Care Hospital, 9 min"], ["Pune Nashik Highway", "23 min"], ["Airport", "Pune International Airport, 35 min"], ["Nearest mall listed", "Spine City Mall, 20 min"]], ["Need", "Brochure travel time"], "Canary Greens quick connectivity reference")}
<h2 id="upcoming">Upcoming infrastructure</h2>
<p>The brochure mentions an upcoming 90 m road and an upcoming Charholi IT park. We do not know their timelines, so treat them as plans, not facts on the ground. Ask the sales team for the source and for the status.</p>
<h2 id="read">How to read the travel times</h2>
{UL(["Drive or ride your own route at the hour you would commute, on two different days.", "Check the first stretch to the main road, as it often decides the whole journey.", "Compare the brochure's number with what a maps app shows at peak hour.", "Read the detailed lists on the schools, hospitals, daily needs and IT hubs guides below."])}
<p>See <a href="../../locality/schools-near-canary-greens-charholi/">schools</a>, <a href="../../locality/hospitals-near-canary-greens-charholi/">hospitals</a>, <a href="../../locality/daily-needs-near-canary-greens-charholi/">malls and daily needs</a> and <a href="../../locality/it-hubs-and-connectivity-from-charholi/">IT hubs and highways</a>.</p>""",
  [P1 + "overview", "charholi-locality-overview"], img="wide")

# ---------------------------------------------------------------- root info pages
G("", P1 + "possession-date", "Canary Greens Charholi Possession Date", "Canary Greens Charholi possession date: what to ask and verify",
  "The possession date has not been published here; this guide shows how to confirm it.",
  "Canary Greens Charholi possession date: not yet published on this website. Learn what to ask the sales team and how to verify it on MahaRERA.",
  "Possession", "Canary Greens possession date", "What to ask and where to verify.",
  ["The possession date is not published on this website.", "Ask the relationship manager and compare with the MahaRERA project page.", "Ask what happens if the date slips."],
  f"""<p>The possession date of Canary Greens Charholi is not stated in the material we have, so we do not state one. This page explains how to get a reliable answer.</p>
<h2 id="ask">Ask the sales team</h2>
{UL(["The expected possession date for the tower you are buying in.", "The construction stage today, as an update with photographs.", "What the agreement says if the date is delayed, including interest or compensation.", "Whether the 5 towers are handed over together or one after another."])}
<h2 id="verify">Verify it yourself</h2>
<p>Each registered project declares a completion date on the MahaRERA website, together with periodic updates. Compare the date you are told with that page. Our <a href="../blog/canary-greens/canary-greens-charholi-rera-details/">RERA details guide</a> shows how.</p>
<h2 id="plan">Plan around it</h2>
<p>If you are renting now, ask for the lease to run a few months beyond the declared date. If you are taking a home loan, ask the bank about disbursal against construction stages, and use the <a href="../home-loan-emi-calculator/">EMI calculator</a> to see what interest you pay on the amount released so far.</p>""",
  [P1 + "site-visit-guide"], img="tower")

G("", P1 + "site-visit-guide", "Canary Greens Charholi Site Visit Guide", "Canary Greens Charholi site visit guide: what to see and ask",
  "How to prepare for a visit, what to look at and which questions to carry.",
  "Canary Greens Charholi site visit guide: how to book, what to inspect at the site and which questions to ask the relationship manager.",
  "Site visit", "Canary Greens site visit guide", "What to see and ask.",
  ["Book a visit by call, WhatsApp or the enquiry form.", "Carry the floor plan of your preferred layout and a list of questions.", "Check the approach road, the surroundings and the plan of your unit."],
  f"""<p>A site visit is the best way to judge a project. Here is how to prepare for a visit to Canary Greens Charholi.</p>
<h2 id="book">Book the visit</h2>
<p>Call or WhatsApp {RM}, or fill in the form on the <a href="../#enquire">home page</a>. Mention the home type you prefer so that the right plans are ready, and ask for the project pin because the exact address is still being added to this website.</p>
<h2 id="look">What to look at</h2>
{UL(["The approach road and the surroundings of the site.", "The tower and floor where your preferred home sits, and the direction its balconies face.", "The model flat or the plan of your layout, if available.", "The entrance, the podium and where the pool, turf and play areas will be."])}
<h2 id="ask">What to ask</h2>
{UL(["The total price in writing, with every charge, and what the star on the price means.", "The MahaRERA number and the declared completion date.", "The payment schedule and the maintenance estimate.", "Which amenities open first."])}
<h2 id="after">After the visit</h2>
<p>Compare what you saw with the <a href="../blog/buying-guides/what-to-check-before-booking-a-flat/">pre-booking checklist</a> and the <a href="../canary-greens-charholi-possession-date/">possession date guide</a>, then ask for the unit you like in writing before you pay a token.</p>""",
  [P1 + "possession-date", "flats-in-charholi-pune"], img="entrance")

# ---------------------------------------------------------------- buying guides
G("buying-guides", "2-bhk-vs-3-bhk-in-charholi", "2 BHK vs 3 BHK in Charholi: Which to Buy?", "2 BHK vs 3 BHK in Charholi: which should you buy?",
  "A practical comparison of the four Canary Greens layouts by size, price, EMI and how a household lives in them.",
  "2 BHK vs 3 BHK in Charholi: compare Canary Greens layouts of 701 to 1,023 sq ft by size, starting price, EMI and who each suits.",
  "Comparison", "2 BHK vs 3 BHK in Charholi", "Size, price, EMI and who each suits.",
  ["The four Canary Greens layouts run from 701 to 1,023 sq ft carpet.", "Rate per sq ft of carpet is close across all four, so price tracks size.", "Choose by household and budget: couples and first-time buyers often start at 2 BHK, families with children or a home office often prefer 3 BHK."],
  f"""<p>Choosing between a 2 BHK and a 3 BHK is mostly about how long you plan to stay and how your household may change. Canary Greens Charholi offers both, so we use its figures as a worked example.</p>
<h2 id="sizes">Size and price compared</h2>
{AREA_TABLE}
<h2 id="monthly">The monthly cost</h2>
<p>At 9% a year over 20 years with a 20% down payment, the 701 sq ft 2 BHK has an EMI of about ₹{{E1}} and the 1,023 sq ft 3 BHK about ₹{{E4}}. The gap, roughly ₹{{ED}} a month, is the price of a third bedroom, a larger living room and a walk-in wardrobe. Try your own numbers on the <a href="../../../home-loan-emi-calculator/">EMI calculator</a>.</p>
<h2 id="who">Who each suits</h2>
{UL(["A couple or a first-time buyer watching the EMI: the 701 sq ft 2 BHK.", "A couple who works from home or expects a child: the 785 sq ft 2 BHK with two balconies and a store room.", "A family with two children who want separate rooms of equal size: the 916 sq ft 3 BHK.", "A family that wants a walk-in wardrobe, a bigger living room and space for grandparents: the 1,023 sq ft 3 BHK."])}
<h2 id="resale">Think about the next ten years</h2>
<p>A home that fits you now but not in five years means another round of stamp duty, brokerage and moving. Equally, stretching to a larger home with an EMI that strains your budget is a risk. A common rule of thumb is that the EMI should stay at or below about 40% of take-home income; it is a guide, not a lender's decision.</p>
<h2 id="next">Next steps</h2>
<p>Read the room sizes on the <a href="../../canary-greens/canary-greens-charholi-2-bhk-floor-plan-areas/">2 BHK</a> and <a href="../../canary-greens/canary-greens-charholi-3-bhk-floor-plans-areas/">3 BHK</a> pages, then ask for a site visit through the <a href="../../../#enquire">enquiry form</a>.</p>""",
  [P1 + "floor-plans", "how-to-read-a-cost-sheet"], img="tower")

G("buying-guides", "carpet-area-vs-saleable-area", "Carpet Area vs Saleable Area: What Buyers Should Know", "Carpet area vs saleable area: what Charholi, Pune buyers should know",
  "Why two flats with the same price can differ, and how Canary Greens states its areas.",
  "Carpet area vs saleable area explained for Pune buyers, with Canary Greens Charholi as an example that states carpet areas only.",
  "Areas", "Carpet area vs saleable area", "What each measure includes and why it matters.",
  ["Carpet area is the usable floor area inside the walls; saleable area adds a share of common areas.", "RERA requires the carpet area to be disclosed.", "Canary Greens states carpet areas only; ask for the saleable area if you want to compare."],
  f"""<p>Flat sizes in India are quoted in more than one way, and the difference can be large. Knowing which measure a price is based on is the first step to comparing projects fairly.</p>
<h2 id="carpet">Carpet area</h2>
<p>Carpet area is the net usable floor area within the walls of the unit. Under RERA, it includes the area covered by the internal partition walls but excludes the thickness of the outer walls, the balcony or verandah and open terrace. It is the figure to use when you ask what you actually get to live in.</p>
<h2 id="saleable">Saleable area</h2>
<p>Saleable area, also called super built-up area, adds a share of common spaces such as lobbies, staircases, lifts and clubhouse, and often the walls and balconies. It is always larger than carpet area, and the loading varies from project to project, so it is a poor basis for comparison unless the loading is stated.</p>
<h2 id="canary">Canary Greens as a worked case</h2>
<p>The Canary Greens brochure prints carpet areas of 701, 785, 916 and 1,023 sq ft and does not print saleable areas, so we state only carpet areas. That keeps the comparison clean: at the starting prices, each layout costs about ₹8,500 per sq ft of carpet area. If you want to compare with another project that quotes saleable area, ask both sellers for carpet area and divide the price by it.</p>
{T([["701 sq ft 2 BHK", "₹59.66 Lakh*", "₹" + _ind(round(5966000 / 701))], ["785 sq ft 2 BHK", "₹66.76 Lakh*", "₹" + _ind(round(6676000 / 785))], ["916 sq ft 3 BHK", "₹77.86 Lakh*", "₹" + _ind(round(7786000 / 916))], ["1,023 sq ft 3 BHK", "₹86.95 Lakh*", "₹" + _ind(round(8695000 / 1023))]], ["Home", "Starting price", "Per sq ft of carpet"], "Canary Greens price per sq ft of carpet area")}
<h2 id="balcony">Balconies and usable space</h2>
<p>Because carpet area normally excludes balconies, a plan with two balconies may feel larger than its carpet figure suggests. Read the balcony sizes on the <a href="../../canary-greens/canary-greens-charholi-floor-plans/">floor plans page</a> and judge the usable space yourself.</p>
<h2 id="agreement">What your agreement should say</h2>
<p>The agreement for sale should state the carpet area of your unit, and the price should be tied to it. Compare the number in your agreement with the registered one on the MahaRERA website. See also <a href="../how-to-read-a-cost-sheet/">how to read a cost sheet</a>.</p>""",
  [P1 + "floor-plans", "how-to-read-a-cost-sheet"], img="wide")

G("buying-guides", "how-to-read-a-cost-sheet", "How to Read a Flat Cost Sheet in Pune", "How to read a flat cost sheet in Charholi, Pune: every line explained",
  "A line-by-line guide to a builder's cost sheet, with the questions to ask about a starred price.",
  "How to read a flat cost sheet in Pune: base rate, floor rise, parking, club charges, GST, stamp duty and registration, with a Canary Greens example.",
  "Cost sheet", "How to read a cost sheet", "Every line explained.",
  ["Only the total is comparable; a base rate alone is not.", "Ask whether parking, club charges, GST, stamp duty and registration are in the price.", "Canary Greens shows starred starting prices; ask what the star includes."],
  f"""<p>A cost sheet turns a headline rate into the amount you will actually pay. Reading it line by line is the best protection against surprises.</p>
<h2 id="lines">The lines you will usually see</h2>
{UL(["Base price: the carpet or saleable area multiplied by the rate.", "Floor rise, view or corner premiums, if any.", "Parking, often charged separately.", "Club or amenity charges and a maintenance deposit.", "GST on under-construction property, as applicable.", "Stamp duty and registration, which depend on current government rates, so confirm them with a registered professional."])}
<h2 id="star">A starred price</h2>
<p>Canary Greens quotes starting prices of ₹59.66 Lakh*, ₹66.76 Lakh*, ₹77.86 Lakh* and ₹86.95 Lakh*. The material we have does not say what the star covers. Ask in writing whether each of the lines above is inside the price or on top of it. Only then can you compare with a project that quotes a different way.</p>
<h2 id="example">A worked example</h2>
<p>Take the 785 sq ft 2 BHK at ₹66.76 lakh. If parking, club charges and deposits come on top, and taxes and registration follow, the amount you pay can be materially higher than the headline. Enter each line in the <a href="../../../total-flat-cost-calculator/">total flat cost calculator</a> to see the true total and the price per sq ft.</p>
<h2 id="payment">Payment schedule</h2>
<p>For an under-construction home you usually pay in stages linked to construction progress. Ask for the schedule, what percentage falls due at each stage and whether your bank will disburse to match it.</p>
<h2 id="red">Warning signs</h2>
{UL(["A total that is not written down.", "Charges described as 'to be decided'.", "Different areas quoted in different documents.", "Pressure to pay a token before you have seen the cost sheet."])}
<p>Read <a href="../carpet-area-vs-saleable-area/">carpet area vs saleable area</a> and the <a href="../../canary-greens/canary-greens-charholi-price-list/">Canary Greens price list</a> next.</p>""",
  [P1 + "price-list", "carpet-area-vs-saleable-area"], img="frontage")

G("buying-guides", "what-to-check-before-booking-a-flat", "What to Check Before Booking a Flat in Pune", "What to check before booking a flat in Charholi: a 12-point list",
  "A checklist of documents, approvals and terms to confirm before you pay a token amount.",
  "What to check before booking a flat in Pune: RERA number, approvals, carpet area, cost sheet, payment schedule, possession date and the agreement.",
  "Checklist", "What to check before booking a flat", "A 12-point checklist.",
  ["Verify the MahaRERA number and the promoter's name.", "Get the cost sheet, the payment schedule and the possession date in writing.", "Read the agreement for sale with a lawyer before paying a token."],
  f"""<p>Booking a flat is the largest purchase most families make. This checklist applies to Canary Greens Charholi and to any other project you consider.</p>
<h2 id="project">The project</h2>
{UL(["The MahaRERA registration number, checked on the official website, and the tower or phase it covers.", "The sanctioned plans and the commencement certificate.", "The land title and any encumbrances, checked by your lawyer.", "The declared completion date and the construction stage today."])}
<h2 id="unit">Your unit</h2>
{UL(["The tower, floor and unit number, with the carpet area printed on the registered documents.", "The direction of the balconies and the view.", "The parking allotted to you and its dimensions."])}
<h2 id="money">The money</h2>
{UL(["The full cost sheet, with and without taxes.", "The payment schedule and the account to which payments are made.", "The loan options and the banks that have approved the project."])}
<h2 id="agreement">The agreement</h2>
<p>Ask for the draft agreement for sale before you pay the token and have a lawyer read it. Check what happens if possession is delayed, how defects are handled after handover and what maintenance you will pay.</p>
<h2 id="canary">At Canary Greens</h2>
<p>Items we have not published yet and you should ask {RM} for: the towers covered by the <a href="../../canary-greens/canary-greens-charholi-rera-details/">MahaRERA number</a>, the <a href="../../../canary-greens-charholi-possession-date/">possession date</a>, the exact site address and what the star on each starting price includes. Use the <a href="../../../canary-greens-charholi-site-visit-guide/">site visit guide</a> to prepare your questions.</p>""",
  [P1 + "rera-details", "how-to-read-a-cost-sheet"], img="entrance")

# ---------------------------------------------------------------- locality
G("locality", "charholi-locality-overview", "Charholi Pune Locality Overview for Home Buyers", "Charholi Pune locality overview for home buyers",
  "What the Canary Greens brochure says about living in Charholi, and how to judge the area yourself.",
  "Charholi, Pune locality overview for home buyers: schools, hospitals, malls, MIDC areas, highways and what to check when you visit.",
  "Locality", "Charholi locality overview", "Schools, hospitals, malls and hubs near the project.",
  ["Charholi (Chovisawadi) sits in Pune's northern belt; the brochure lists schools, hospitals and malls at 2 to 42 minutes.", "Employment hubs listed include Bhosari MIDC at 32 minutes and Chakan MIDC at 36 minutes.", "An upcoming 90 m road and an upcoming Charholi IT park are mentioned; their timelines are not stated."],
  f"""<p>Charholi, also spelt Charoli, lies in the Chovisawadi area on Pune's northern side. This overview uses only what the developer's brochure for Canary Greens lists, and tells you how to check the rest.</p>
<h2 id="daily">Daily life</h2>
<p>For schooling the brochure lists Radcliffe International School at 2 minutes, RKL Galaxy International School at 9 minutes and Apex International School and MIT School at 11 minutes. For healthcare it lists KK Care Hospital at 9 minutes and Rahane Hospital at 10 minutes. Everyday restaurants such as Shambhavi Bliss Cafe Pure Veg and Surabhi Family Restaurant are listed at 5 minutes.</p>
<h2 id="work">Work and highways</h2>
<p>The Pune Nashik Highway is listed at 23 minutes, Bhosari MIDC at 32 minutes and Chakan MIDC at 36 minutes. The brochure also lists the airport at 35 minutes and the IT parks of Viman Nagar, Talawade and Kharadi at 43, 48 and 53 minutes. See the full table on the <a href="../it-hubs-and-connectivity-from-charholi/">IT hubs and connectivity guide</a>.</p>
<h2 id="future">What is planned</h2>
<p>The brochure highlights an upcoming 90 m road and an upcoming Charholi IT park. We do not know their timelines. Treat them as possible future improvements and ask what approvals are in place.</p>
<h2 id="visit">Judge the area in person</h2>
{UL(["Visit at peak commuting hours and time your own route.", "Walk around the neighbourhood and look at daily-needs shops.", "Ask residents of nearby buildings about water supply and traffic.", "Check the road you will use daily to reach work or school."])}
<h2 id="project">Your home in the area</h2>
<p>Canary Greens spreads across 6 acres with 5 towers. See the <a href="../../canary-greens/canary-greens-charholi-location-connectivity/">project connectivity guide</a> and the <a href="../../../flats-in-charholi-pune/">flats in Charholi</a> overview.</p>""",
  [P1 + "location-connectivity", "schools-near-canary-greens-charholi"], img="wide")

G("locality", "schools-near-canary-greens-charholi", "Schools Near Canary Greens Charholi", "Schools near Canary Greens Charholi: travel times",
  "The schools and university the brochure lists around Canary Greens, with travel times.",
  "Schools near Canary Greens Charholi: Radcliffe International at 2 min, RKL Galaxy, Apex International and MIT School, with how to choose.",
  "Schools", "Schools near Canary Greens Charholi", "Five schools and a university, with travel times.",
  ["Radcliffe International School is listed at 2 minutes.", "RKL Galaxy at 9 minutes, Apex International and MIT School at 11 minutes.", "Ajeenkya DY Patil University is listed at 27 minutes."],
  f"""<p>For many families the school run decides where to buy. The Canary Greens brochure lists these institutions with travel times. {TIMES_NOTE}</p>
<h2 id="list">Schools and colleges listed</h2>
{TT(SCHOOLS, "Schools and university near Canary Greens Charholi", ("Institution", "Travel time"))}
<h2 id="choose">How to choose a school</h2>
{UL(["Check the board and the admission process well before you book, as seats can be limited.", "Ask about the school bus routes that cover Charholi.", "Visit during the morning drop-off to see the traffic.", "Compare fees and ask for the previous year's results where published."])}
<h2 id="route">Test the route</h2>
<p>The nearest school on the list, at 2 minutes, is a short hop, but even a short stretch can be slow during school hours. Ride the route at 8 am and again at 2 pm. For the longer 27-minute link to the university, check public transport and the exact campus you need.</p>
<h2 id="kids">At home</h2>
<p>Within the project, children get a sand pit, a toddlers' play area, a slide and swing area and a wall climb, so after-school time does not need a trip. See the <a href="../../canary-greens/canary-greens-charholi-amenities/">amenities guide</a> and the <a href="../charholi-locality-overview/">locality overview</a>.</p>""",
  ["charholi-locality-overview", "hospitals-near-canary-greens-charholi"], img="podium")

G("locality", "hospitals-near-canary-greens-charholi", "Hospitals Near Canary Greens Charholi", "Hospitals near Canary Greens Charholi: travel times",
  "The five hospitals the brochure lists around Canary Greens, with travel times and what to ask.",
  "Hospitals near Canary Greens Charholi: KK Care at 9 min, Rahane at 10, Accord at 17, Orchid at 32 and Aditya Birla at 38, per the brochure.",
  "Hospitals", "Hospitals near Canary Greens Charholi", "Five hospitals with travel times.",
  ["KK Care Hospital is listed at 9 minutes and Rahane Hospital at 10 minutes.", "Accord Hospital is at 17, Orchid at 32 and Aditya Birla at 38 minutes.", "Check emergency services and specialities before you rely on any of them."],
  f"""<p>Healthcare access matters most when you need it quickly. The brochure lists these hospitals around Canary Greens Charholi. {TIMES_NOTE}</p>
<h2 id="list">Hospitals listed</h2>
{TT(HOSPITALS, "Hospitals near Canary Greens Charholi", ("Hospital", "Travel time"))}
<h2 id="read">How to use the list</h2>
<p>The two nearest hospitals are within about 10 minutes, and the others cover wider specialities at longer distances. We do not know which have emergency departments or which specialities each offers, so call the hospital or check its website before you rely on it.</p>
<h2 id="ask">Questions to ask</h2>
{UL(["Does it have a 24-hour emergency department and an ambulance service?", "Which specialities are available, such as paediatrics and maternity?", "Is it empanelled with your health insurer for cashless treatment?", "How does the route behave at night and during rain?"])}
<h2 id="prepare">Prepare your household</h2>
<p>Save the nearest hospital's number, note the quickest route and keep your insurance card handy. Read the <a href="../charholi-locality-overview/">locality overview</a> and the <a href="../it-hubs-and-connectivity-from-charholi/">connectivity guide</a> for the wider picture, and the <a href="../../canary-greens/canary-greens-charholi-location-connectivity/">project location page</a> for all lists in one table.</p>""",
  ["schools-near-canary-greens-charholi", "daily-needs-near-canary-greens-charholi"], img="garden")

G("locality", "daily-needs-near-canary-greens-charholi", "Malls & Daily Needs Near Canary Greens Charholi", "Malls, hotels and daily needs near Canary Greens Charholi",
  "The malls, supermarkets and restaurants the brochure lists around Canary Greens, with travel times.",
  "Malls and daily needs near Canary Greens Charholi: Spine City Mall, D Mart, ELPRO, City One and Phoenix, plus six restaurants, with travel times.",
  "Daily needs", "Malls and daily needs near Canary Greens Charholi", "Malls, D Mart and restaurants with travel times.",
  ["Spine City Mall is listed at 20 minutes and D Mart at 24 minutes.", "Six hotels and restaurants are listed at 5 to 11 minutes.", "Phoenix Avenue of Stars is the farthest mall at 42 minutes."],
  f"""<p>Groceries, a weekend meal and a day at the mall all shape daily life. The brochure lists these places around Canary Greens. {TIMES_NOTE}</p>
<h2 id="malls">Malls and essentials</h2>
{TT(MALLS, "Malls and essentials near Canary Greens Charholi", ("Place", "Travel time"))}
<h2 id="food">Hotels and restaurants</h2>
{TT(HOTELS, "Hotels and restaurants near Canary Greens Charholi", ("Place", "Travel time"))}
<h2 id="read">What the list tells you</h2>
<p>Restaurants are the closest category, with two at 5 minutes. Large malls are at 20 minutes and beyond, so weekly shopping is more likely to be a planned trip than a quick errand. For everyday groceries, walk the neighbourhood when you visit and see which shops are nearby; the brochure does not list neighbourhood stores.</p>
<h2 id="ask">Questions to ask</h2>
{UL(["Which grocery and pharmacy options are within walking distance of the site?", "Are home delivery services available in Charholi?", "Are shops planned within Canary Greens itself? The material we have does not say."])}
<p>See the <a href="../charholi-locality-overview/">locality overview</a> and the <a href="../hospitals-near-canary-greens-charholi/">hospitals guide</a>.</p>""",
  ["hospitals-near-canary-greens-charholi", "it-hubs-and-connectivity-from-charholi"], img="frontage")

G("locality", "it-hubs-and-connectivity-from-charholi", "IT Hubs, Airport & Highways from Charholi Pune", "IT hubs, airport and highways from Charholi, Pune: travel times",
  "Travel times from the brochure to the airport, the Pune Nashik Highway, MIDC areas, IT parks and the expressway.",
  "IT hubs, airport and highways from Charholi, Pune: Bhosari and Chakan MIDC, Viman Nagar, Talawade and Kharadi IT parks, with brochure travel times.",
  "Connectivity", "IT hubs and connectivity from Charholi", "Airport, highways, MIDC and IT parks.",
  ["The Pune Nashik Highway is listed at 23 minutes and the airport at 35 minutes.", "Bhosari MIDC is at 32 minutes and Chakan MIDC at 36 minutes.", "Viman Nagar, Talawade and Kharadi IT parks are at 43, 48 and 53 minutes.", "An upcoming 90 m road and Charholi IT park are mentioned."],
  f"""<p>Commute time decides how much of your day you keep. The Canary Greens brochure lists these connectivity points. {TIMES_NOTE}</p>
<h2 id="table">Connectivity listed</h2>
{TT(CONN, "Connectivity from Canary Greens Charholi", ("Destination", "Travel time"))}
<h2 id="upcoming">Upcoming</h2>
{UL(UPCOMING)}
<p>The brochure lists both without dates. They may improve connectivity once built, but we do not know when, so make your decision on today's routes.</p>
<h2 id="read">Who this suits</h2>
<p>People who work in the Bhosari or Chakan MIDC areas have the shortest listed commutes, at 32 and 36 minutes. The listed IT parks are farther, at 43 to 53 minutes, so a daily commute there is a long one, and hybrid work patterns may suit it better. The airport at 35 minutes and the expressway at 60 minutes serve frequent travellers.</p>
<h2 id="test">Test before you decide</h2>
{UL(["Run your own route at your commute hours on two days.", "Check whether a bus or shuttle serves your workplace.", "Ask the sales team for the source of the brochure's times."])}
<p>Read the <a href="../charholi-locality-overview/">locality overview</a> for the wider area and the <a href="../../canary-greens/canary-greens-charholi-location-connectivity/">project connectivity page</a> for a quick reference.</p>""",
  ["charholi-locality-overview", "schools-near-canary-greens-charholi"], img="entrance")

# resolve the EMI placeholders used in the 2 vs 3 BHK guide, then attach calculators and keyword pages
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "extra.py"), encoding="utf8").read(), "extra.py", "exec"))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "content_more.py"), encoding="utf8").read(), "content_more.py", "exec"))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "guides_dec25.py"), encoding="utf8").read(), "guides_dec25.py", "exec"))
