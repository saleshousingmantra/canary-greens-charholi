# -*- coding: utf-8 -*-
# Executed at the end of content.py (shares its namespace). Adds calculators, budget pages and keyword pages.
# Every number comes from the starting price sheet and the published carpet areas; EMI and per sq ft figures are computed.
from calc_assets import CALC_CSS, CALC_JS
TYPES_X = [(f"{t} {c} sq ft", p, c) for t, c, p in RES]


def _emi(p, rate=9.0, years=20, down=20):
    loan = p * (1 - down / 100.0)
    r = rate / 1200.0
    n = years * 12
    return round(loan * r * (1 + r) ** n / ((1 + r) ** n - 1))


def _field(i, lab, val, step="1"):
    return f'<div class="cf"><label for="{i}">{lab}</label><input id="{i}" type="number" inputmode="decimal" min="0" step="{step}" value="{val}"></div>'


_opts = '<option value="">Choose a home type to fill the price</option>' + "".join(f'<option value="{p}">{n}: {_lk(p)}</option>' for n, p, c in TYPES_X)
_kopts = '<option value="">Choose a home type to fill the price and area</option>' + "".join(f'<option value="{p}|{c}|{c}">{n}: {_lk(p)}</option>' for n, p, c in TYPES_X)
_CTA = f'<p class="soft-cta">Want the current price and a site visit for {PROJECT}? <a href="../#enquire">Send an enquiry</a> and {RM} will respond.</p>'
_emi_rows = [[n, _lk(p), "₹" + _ind(p * 0.2), "₹" + _ind(_emi(p)), "₹" + _ind(round(_emi(p) / 0.4))] for n, p, c in TYPES_X]

# fill the EMI placeholders in the 2 BHK vs 3 BHK guide
for _g in GUIDES:
    if _g["slug"] == "2-bhk-vs-3-bhk-in-charholi":
        _g["body"] = _g["body"].replace("{E1}", _ind(_emi(5966000))).replace("{E4}", _ind(_emi(8695000))).replace("{ED}", _ind(_emi(8695000) - _emi(5966000)))

G("", "home-loan-emi-calculator", "Home Loan EMI Calculator: Canary Greens Charholi", "Home loan EMI calculator for a Canary Greens Charholi flat",
  "See the monthly EMI, total interest and the income a lender may look for on each Canary Greens home.",
  "Home loan EMI calculator for a Canary Greens Charholi flat. Start from a 2 BHK or 3 BHK starting price and see EMI and total interest.",
  "Calculator", "Home loan EMI calculator", "EMI, interest and income needed.",
  ["Start from the starting price of your home type.", "At 9% for 20 years with 20% down, the 701 sq ft 2 BHK EMI is about ₹" + _ind(_emi(5966000)) + ".", "Test other rates and tenures: the figures are illustrative, not a bank offer."],
  CALC_CSS + '<h2 id="calc">Home loan EMI calculator</h2><p>Pick a Canary Greens home or type your own price, then set the down payment, interest rate and tenure. Every number is illustrative; your bank\'s offer will differ.</p><form class="calc" onsubmit="return false"><div class="cf"><label for="c-pick">Start from a home type</label><select id="c-pick">' + _opts + '</select></div>'
  + _field("c-price", "Home price (₹)", 5966000, "1000") + _field("c-down", "Down payment (%)", 20) + _field("c-rate", "Interest rate (% a year)", 9, "0.05") + _field("c-years", "Loan tenure (years)", 20)
  + '<dl class="out" aria-live="polite"><div><dt>Loan amount</dt><dd id="o-loan"></dd></div><div><dt>Monthly EMI</dt><dd id="o-emi"></dd></div><div><dt>Total interest</dt><dd id="o-int"></dd></div><div><dt>Down payment</dt><dd id="o-down"></dd></div><div><dt>Income at the 40% rule</dt><dd id="o-inc"></dd></div></dl></form>'
  '<p class="note">The 40% income figure is a common rule of thumb, not a lender decision. Maintenance, taxes and other charges are not included, and the starting prices carry the developer\'s star.</p>'
  '<h2 id="sample">A worked example for each home</h2><p>At 9% a year over 20 years with a 20% down payment, the four homes work out as follows. Change the inputs above to see your own case.</p>'
  + T(_emi_rows, ["Home", "Starting price", "Down payment (20%)", "Monthly EMI", "Income at 40% rule"], "Sample EMI for each Canary Greens home")
  + '<h2 id="formula">How the EMI is worked out</h2><p>The calculator uses the standard reducing-balance formula: EMI = P x r x (1 + r)^n / ((1 + r)^n - 1), where P is the loan amount, r is the monthly rate and n is the number of monthly instalments. Banks may round differently, add processing fees or change the rate over time, so your bank\'s schedule is the one that counts.</p>'
  '<h2 id="how">How to use it</h2>' + UL(["Start with the starting price of the home you are considering, then add what the full cost sheet shows.", "Try 8%, 9% and 10% to see how a rate change affects the EMI.", "Compare 15, 20 and 25 years: a longer tenure lowers the EMI but raises the total interest.", "For an under-construction flat the bank usually disburses in stages, so you pay interest only on the amount released until the last stage."])
  + '<p>Related: <a href="../total-flat-cost-calculator/">total flat cost calculator</a>, <a href="../flats-under-1-crore-in-charholi/">flats under ₹1 crore in Charholi</a> and <a href="../flat-guides/">all flat guides</a>.</p>' + CALC_JS + _CTA,
  ["total-flat-cost-calculator", "flats-under-1-crore-in-charholi"], img="tower")

_ps = [[n, _lk(p), f"{c} sq ft", "₹" + _ind(round(p / c))] for n, p, c in TYPES_X]
G("", "total-flat-cost-calculator", "Total Flat Cost Calculator: Canary Greens Charholi", "Total flat cost calculator for Canary Greens Charholi",
  "Add every line of a cost sheet and see the true price per sq ft of carpet area.",
  "Total flat cost calculator for Canary Greens Charholi: add price, stamp duty, registration and GST to see the total and the price per sq ft of carpet.",
  "Calculator", "Total flat cost calculator", "Total payable and price per sq ft.",
  ["Canary Greens shows starred starting prices; the star's inclusions are not stated.", "Use the calculator to compare quotes on price per sq ft of carpet area.", "Enter only the lines your own cost sheet shows."],
  CALC_CSS + '<h2 id="calc">Total flat cost calculator</h2><p>The base price below is pre-filled with the starting price of the home you choose and the other lines start at zero. When the developer\'s cost sheet lists charges separately, type each line to see the true total.</p><form class="calc" onsubmit="return false"><div class="cf"><label for="k-pick">Start from a home type</label><select id="k-pick">' + _kopts + '</select></div>'
  + _field("k-base", "Base price (₹)", 5966000, "1000") + _field("k-floor", "Floor rise and other add-ons (₹)", 0, "1000") + _field("k-stamp", "Stamp duty, if listed separately (₹)", 0, "1000") + _field("k-reg", "Registration, if listed separately (₹)", 0, "1000") + _field("k-gst", "GST, if listed separately (₹)", 0, "1000") + _field("k-other", "Parking, club, maintenance deposit and other charges (₹)", 0, "1000") + _field("k-area", "Carpet area (sq ft)", 701) + _field("k-sale", "Second area to compare, if any (sq ft)", 701)
  + '<dl class="out" aria-live="polite"><div><dt>Total payable</dt><dd id="k-total"></dd></div><div><dt>Per sq ft of carpet area</dt><dd id="k-ps"></dd></div><div><dt>Per sq ft of the second area</dt><dd id="k-pss"></dd></div></dl></form>'
  '<h2 id="rates">Canary Greens price per sq ft</h2><p>Dividing each starting price by the published carpet area gives these rates.</p>'
  + T(_ps, ["Home", "Starting price", "Carpet area", "Per sq ft of carpet"], "Canary Greens starting price per sq ft of carpet area")
  + '<p>Compare projects on the same basis: the same area measure and the same list of included charges. Read <a href="../blog/buying-guides/how-to-read-a-cost-sheet/">how to read a cost sheet</a> and <a href="../blog/buying-guides/carpet-area-vs-saleable-area/">carpet area vs saleable area</a> before you compare.</p>'
  '<h2 id="items">What usually appears on a cost sheet</h2>' + UL(["Base price: area multiplied by the rate.", "Floor rise, view or corner premiums, if any.", "Parking, often charged separately.", "Club charges and a maintenance deposit.", "Stamp duty, registration and GST where applicable; rates change, so confirm current figures with a registered professional."])
  + '<p>Related: <a href="../home-loan-emi-calculator/">home loan EMI calculator</a> and <a href="../flat-guides/">all flat guides</a>.</p>' + CALC_JS + _CTA,
  ["home-loan-emi-calculator", "flats-under-1-crore-in-charholi"], img="frontage")


def _budget(limit, label, picks, h, extra_p, lead):
    rows = [[n, _lk(p), f"{c} sq ft", "₹" + _ind(_emi(p)), "₹" + _ind(p * 20 // 100)] for n, p, c in picks]
    c0 = picks[0]
    return (f'<p>{lead}</p><h2 id="fit">Homes that fit {label}</h2>'
            + T(rows, ["Home", "Starting price", "Carpet area", "EMI (9%, 20 yrs, 20% down)", "Down payment (20%)"], f"Canary Greens homes within {label}")
            + f'<h2 id="{h[0]}">{h[1]}</h2>' + extra_p
            + f'<h2 id="loan">Plan the loan</h2><p>With a 20% down payment, the {c0[0]} at {_lk(c0[1])} needs a loan of about ₹{_ind(c0[1] * 80 // 100)} and an EMI near ₹{_ind(_emi(c0[1]))} at 9% over 20 years. Test other rates on the <a href="../home-loan-emi-calculator/">EMI calculator</a> and add up your own numbers on the <a href="../total-flat-cost-calculator/">total cost calculator</a>.</p>'
            f'<h2 id="check">Before you shortlist</h2><p>The prices carry the developer\'s star, and the material we have does not list what they include. Ask for the full cost sheet, because parking, taxes and deposits can move a home across your budget line. See the <a href="../blog/canary-greens/canary-greens-charholi-price-list/">price list</a> and the <a href="../flats-in-charholi-pune/">flats in Charholi</a> overview.</p>')


G("", "flats-under-70-lakh-in-charholi", "Flats Under ₹70 Lakh in Charholi: Canary Greens", "Flats under ₹70 Lakh in Charholi, Pune: Canary Greens 2 BHK",
  "Which Canary Greens homes start below ₹70 lakh, with EMI worked out.",
  "Flats under ₹70 Lakh in Charholi, Pune: Canary Greens 2 BHK from ₹59.66 Lakh* and ₹66.76 Lakh*, with carpet areas and worked EMI examples.",
  "Budget", "Flats under ₹70 Lakh", "Two 2 BHK homes from ₹59.66 Lakh*.",
  ["Both 2 BHK layouts, ₹59.66 Lakh* and ₹66.76 Lakh*, start below ₹70 lakh.", "That leaves headroom for parking, taxes and interiors, depending on what the star covers.", "Check the current price with the relationship manager."],
  _budget(70, "₹70 lakh", TYPES_X[:2], ("room", "What ₹70 lakh buys"), f'<p>The 701 sq ft 2 BHK costs about ₹{_ind(round(5966000 / 701))} per sq ft of carpet area and the 785 sq ft 2 BHK about ₹{_ind(round(6676000 / 785))}, so the larger home is the better value only if you want its second balcony and store room. The 785 sq ft plan leaves about ₹3.24 lakh of a ₹70 lakh budget; the 701 sq ft plan leaves about ₹10.34 lakh for interiors, parking and taxes. Read the <a href="../blog/canary-greens/canary-greens-charholi-2-bhk-floor-plan-areas/">2 BHK floor plan guide</a> for the room sizes.</p>', "If your budget is ₹70 lakh, both 2 BHK layouts at Canary Greens Charholi start below it. These are the developer's starting prices and may change."),
  ["flats-under-80-lakh-in-charholi", "2-bhk-flats-in-charholi"], img="tower")
G("", "flats-under-80-lakh-in-charholi", "Flats Under ₹80 Lakh in Charholi: Canary Greens", "Flats under ₹80 Lakh in Charholi, Pune: Canary Greens 2 & 3 BHK",
  "Three Canary Greens homes start under ₹80 lakh: both 2 BHK and the 916 sq ft 3 BHK.",
  "Flats under ₹80 Lakh in Charholi, Pune: Canary Greens 2 BHK from ₹59.66 Lakh* and 3 BHK at ₹77.86 Lakh*, with carpet areas and EMI examples.",
  "Budget", "Flats under ₹80 Lakh", "Both 2 BHK and a 3 BHK.",
  ["Both 2 BHK layouts and the 916 sq ft 3 BHK (₹77.86 Lakh*) start below ₹80 lakh.", "The 3 BHK leaves only about ₹2.14 lakh of headroom, so confirm the total cost.", "Compare EMIs before you decide."],
  _budget(80, "₹80 lakh", TYPES_X[:3], ("choose", "Which one to choose"), f'<p>The 916 sq ft 3 BHK at ₹77.86 lakh is the only three-bedroom home under ₹80 lakh, and it leaves just ₹2.14 lakh of room, which parking or taxes could consume if the star excludes them. The 785 sq ft 2 BHK costs ₹11.10 lakh less for 131 sq ft less carpet area, one bedroom fewer and a double balcony. A household that needs three bedrooms should price the 3 BHK carefully; a couple may prefer the 2 BHK and a lighter EMI. See the <a href="../blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK comparison</a>.</p>', "If your budget is ₹80 lakh, three Canary Greens Charholi homes start below it: both 2 BHK layouts and the 916 sq ft 3 BHK. These are the developer's starting prices."),
  ["flats-under-1-crore-in-charholi", "3-bhk-flats-in-charholi"], img="wide")
G("", "flats-under-1-crore-in-charholi", "Flats Under ₹1 Crore in Charholi: Canary Greens", "Flats under ₹1 crore in Charholi, Pune: Canary Greens 2 & 3 BHK",
  "All four Canary Greens layouts start below ₹1 crore, from ₹59.66 to ₹86.95 Lakh.",
  "Flats under ₹1 crore in Charholi, Pune: Canary Greens 2 BHK and 3 BHK from ₹59.66 to ₹86.95 Lakh*, with carpet areas and EMI examples.",
  "Budget", "Flats under ₹1 crore", "All four homes, ₹59.66 to ₹86.95 Lakh*.",
  ["All four homes start below ₹1 crore, from ₹59.66 to ₹86.95 Lakh*.", "Even the 1,023 sq ft 3 BHK leaves about ₹13 lakh of headroom.", "Per sq ft rates are close across the four homes."],
  _budget(100, "₹1 crore", TYPES_X, ("compare", "How the four compare"), f'<p>The 1,023 sq ft 3 BHK at ₹86.95 lakh has the largest carpet area and the walk-in wardrobe, and still leaves about ₹13.05 lakh under ₹1 crore for parking, taxes and interiors. Per sq ft of carpet area the four homes cost about ₹{_ind(round(5966000 / 701))}, ₹{_ind(round(6676000 / 785))}, ₹{_ind(round(7786000 / 916))} and ₹{_ind(round(8695000 / 1023))}, so you pay for size, not for a premium on the larger layouts. A 4 BHK is also available; ask its price. Read the <a href="../blog/canary-greens/canary-greens-charholi-3-bhk-floor-plans-areas/">3 BHK floor plan guide</a> for the layouts.</p>', "If your budget is ₹1 crore, every Canary Greens Charholi layout starts below it, from the 701 sq ft 2 BHK to the 1,023 sq ft 3 BHK. These are the developer's starting prices."),
  ["flats-under-80-lakh-in-charholi", "home-loan-emi-calculator"], img="garden")

# ---------------------------------------------------------------- keyword pages
G("", "flats-in-charholi-pune", "Flats in Charholi Pune: 2 & 3 BHK Canary Greens", "Flats in Charholi, Pune: 2 &amp; 3 BHK at Canary Greens",
  "A buyer's overview of new flats in Charholi, with the Canary Greens homes, prices and what to check.",
  "Flats in Charholi, Pune: Canary Greens offers 2 BHK from 701 sq ft and 3 BHK up to 1,023 sq ft carpet, from ₹59.66 Lakh*, by Aakar Realties.",
  "Flats in Charholi", "Flats in Charholi Pune", "2 and 3 BHK at Canary Greens.",
  ["Canary Greens has 2 BHK (701 and 785 sq ft) and 3 BHK (916 and 1,023 sq ft) homes, plus a 4 BHK on request.", "Starting prices run from ₹59.66 Lakh* to ₹86.95 Lakh*.", "Schools, hospitals and malls are listed at 2 to 42 minutes."],
  f"""<p>Charholi, in the Chovisawadi area of northern Pune, is where Aakar Realties has launched Canary Greens: 6 acres, 5 towers of 23 and 24 storeys and 30+ amenities. This page summarises the flats on offer.</p>
<h2 id="homes">Flats at Canary Greens</h2>
{AREA_TABLE}
<p>A 4 BHK is also available; its size and price are shared on request. Prices carry the developer's star, so ask what they include.</p>
<h2 id="features">What the layouts offer</h2>
{UL(["Passage-free, Vastu-compliant planning.", "A dedicated storage or mandir space in the 2 and 3 BHK homes.", "A walk-in wardrobe in the 3 BHK.", "Double balconies in the 2 and 3 BHK homes."])}
<h2 id="budget">By budget</h2>
<p>Under ₹70 lakh: the <a href="../flats-under-70-lakh-in-charholi/">two 2 BHK homes</a>. Under ₹80 lakh: <a href="../flats-under-80-lakh-in-charholi/">both 2 BHK homes and the 916 sq ft 3 BHK</a>. Under ₹1 crore: <a href="../flats-under-1-crore-in-charholi/">all four</a>. Test your loan on the <a href="../home-loan-emi-calculator/">EMI calculator</a>.</p>
<h2 id="area">The area</h2>
<p>The brochure lists schools such as Radcliffe International School at 2 minutes, hospitals such as KK Care at 9 minutes, and employment hubs including Bhosari MIDC at 32 minutes. Read the <a href="../blog/locality/charholi-locality-overview/">Charholi locality overview</a> and the <a href="../blog/canary-greens/canary-greens-charholi-overview/">project overview</a>.</p>
<h2 id="verify">Verify before you book</h2>
<p>Verify the MahaRERA number on the official website, ask for the possession date (not yet published), and use the <a href="../blog/buying-guides/what-to-check-before-booking-a-flat/">pre-booking checklist</a>.</p>""",
  [P1 + "overview", "2-bhk-flats-in-charholi"], img="wide")
G("", "2-bhk-flats-in-charholi", "2 BHK Flats in Charholi Pune: Canary Greens", "2 BHK flats in Charholi, Pune: Canary Greens 701 and 785 sq ft",
  "Two 2 BHK layouts at Canary Greens, with room sizes, starting prices and EMI examples.",
  "2 BHK flats in Charholi, Pune: Canary Greens 701 sq ft at ₹59.66 Lakh* and 785 sq ft at ₹66.76 Lakh* carpet area, with room sizes and EMI.",
  "2 BHK", "2 BHK flats in Charholi", "701 and 785 sq ft homes.",
  ["Two layouts: 701 sq ft (₹59.66 Lakh*) and 785 sq ft (₹66.76 Lakh*).", "Both have two bedrooms of 10'0\" x 11'0\".", f"EMI at 9%, 20 years, 20% down: about ₹{_ind(_emi(5966000))} and ₹{_ind(_emi(6676000))}."],
  f"""<p>Canary Greens Charholi offers two 2 BHK layouts, both with an open living and dining area, two equal bedrooms and a kitchen with a utility area.</p>
<h2 id="layouts">The two layouts</h2>
{T([[t, f"{c} sq ft", _lk(p), "₹" + _ind(_emi(p))] for t, c, p in RES[:2]], ["Home", "Carpet area", "Starting price", "EMI (9%, 20 yrs, 20% down)"], "Canary Greens 2 BHK layouts")}
<h2 id="rooms">Rooms and layout</h2>
<p>The 785 sq ft plan has a living and dining area of 18'8" x 11'0", two bedrooms of 10'0" x 11'0", two balconies and a 4'0" x 7'2" store room. The 701 sq ft plan has a living and dining area of 18'3" x 11'0", two bedrooms of the same size and one balcony. Plans are indicative.</p>
<h2 id="who">Who they suit</h2>
<p>First-time buyers, couples and small families often start with a 2 BHK, especially where the starting price leaves room for the full cost. If you may need a third room later, compare the <a href="../3-bhk-flats-in-charholi/">3 BHK flats</a> and read <a href="../blog/buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK</a>.</p>
<h2 id="cost">Budget and loan</h2>
<p>See <a href="../flats-under-70-lakh-in-charholi/">flats under ₹70 lakh</a> and the <a href="../home-loan-emi-calculator/">EMI calculator</a>. Full room sizes are on the <a href="../blog/canary-greens/canary-greens-charholi-2-bhk-floor-plan-areas/">2 BHK floor plan guide</a>.</p>""",
  [P1 + "2-bhk-floor-plan-areas", "flats-under-70-lakh-in-charholi"], img="tower")
G("", "3-bhk-flats-in-charholi", "3 BHK Flats in Charholi Pune: Canary Greens", "3 BHK flats in Charholi, Pune: Canary Greens 916 and 1,023 sq ft",
  "Two 3 BHK layouts at Canary Greens, with the walk-in wardrobe plan, starting prices and EMI examples.",
  "3 BHK flats in Charholi, Pune: Canary Greens 916 sq ft at ₹77.86 Lakh* and 1,023 sq ft at ₹86.95 Lakh* carpet area, with room sizes and EMI.",
  "3 BHK", "3 BHK flats in Charholi", "916 and 1,023 sq ft homes.",
  ["Two layouts: 916 sq ft (₹77.86 Lakh*) and 1,023 sq ft (₹86.95 Lakh*).", "The 1,023 sq ft plan has a walk-in wardrobe and two balconies.", f"EMI at 9%, 20 years, 20% down: about ₹{_ind(_emi(7786000))} and ₹{_ind(_emi(8695000))}."],
  f"""<p>Canary Greens Charholi offers two 3 BHK layouts, both with a store room, a utility area and a living and dining area of more than 19 feet.</p>
<h2 id="layouts">The two layouts</h2>
{T([[t, f"{c} sq ft", _lk(p), "₹" + _ind(_emi(p))] for t, c, p in RES[2:]], ["Home", "Carpet area", "Starting price", "EMI (9%, 20 yrs, 20% down)"], "Canary Greens 3 BHK layouts")}
<h2 id="rooms">Rooms and layout</h2>
<p>The 916 sq ft plan has three bedrooms of 10'0" x 11'0" and a balcony of 7'7" x 6'2". The 1,023 sq ft plan has bedrooms of 10'0" x 12'0" (two) and 10'0" x 11'0", a walk-in wardrobe of 4'0" x 7'0" and balconies of 4'0" x 6'7" and 7'0" x 6'2". A 4 BHK is available on request.</p>
<h2 id="who">Who they suit</h2>
<p>Families with two children, households with grandparents and anyone working from home often need the third room. If a lower EMI matters more, compare the <a href="../2-bhk-flats-in-charholi/">2 BHK flats</a>.</p>
<h2 id="cost">Budget and loan</h2>
<p>The 916 sq ft home falls under ₹80 lakh at the starting price (<a href="../flats-under-80-lakh-in-charholi/">flats under ₹80 lakh</a>) and both fall under <a href="../flats-under-1-crore-in-charholi/">₹1 crore</a>. See the room sizes on the <a href="../blog/canary-greens/canary-greens-charholi-3-bhk-floor-plans-areas/">3 BHK floor plan guide</a>.</p>""",
  [P1 + "3-bhk-floor-plans-areas", "flats-under-1-crore-in-charholi"], img="garden")

HOME_GUIDES[:] = [g for g in GUIDES if g["slug"] in ("2-bhk-vs-3-bhk-in-charholi", "how-to-read-a-cost-sheet", "charholi-locality-overview")]


import json as _json, os as _os, datetime as _dt
_SCHED_FILE = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "guides_schedule.json")


def apply_schedule():
    """Drop guides whose release date is in the future. BLOG_DATE=YYYY-MM-DD overrides today (UTC)."""
    import re as _re, shutil, glob
    try:
        sched = {k: v for k, v in _json.load(open(_SCHED_FILE, encoding="utf8")).items() if not k.startswith("_")}
    except Exception:
        sched = {}
    today = _os.environ.get("BLOG_DATE") or _dt.datetime.utcnow().strftime("%Y-%m-%d")
    for lst in (GUIDES, KW_PAGES):
        for g in list(lst):
            d = sched.get(g["slug"])
            if d:
                if d > today:
                    lst.remove(g)
                else:
                    g["pub"] = d
    held = [k for k, v in sched.items() if v > today]
    if held:   # unlink references to guides that are not live yet (text stays, link goes)
        pat = _re.compile(r'<a href="[^"]*/(?:' + "|".join(_re.escape(k) for k in held) + r')/">(.*?)</a>', _re.S)
        for lst in (GUIDES, KW_PAGES):
            for g in lst:
                g["body"] = pat.sub(r"\1", g["body"])
    root = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
    for slug, d in sched.items():
        if d > today:   # a preview build may have left a page for a guide that is not released yet
            for path in glob.glob(_os.path.join(root, "blog", "*", slug)) + glob.glob(_os.path.join(root, slug)):
                shutil.rmtree(path, ignore_errors=True)
    print("schedule: today", today, "| held back:", sorted(held))
