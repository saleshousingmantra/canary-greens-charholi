# -*- coding: utf-8 -*-
# Executed at the end of content.py (shares its namespace). Two more guides, added 24 Dec 2026.
# Facts: the price sheet (RES) and the amenity list (AMEN) only. EMI figures are our own arithmetic, labelled as illustrative.

def _emi_y(p, y, rate=9.0, down=20):
    loan = p * (1 - down / 100.0)
    r = rate / 1200.0
    n = y * 12
    return round(loan * r * (1 + r) ** n / ((1 + r) ** n - 1))


_rows_y = [[f"{t} {c} sq ft", _lk(p), "₹" + _ind(_emi_y(p, 15)), "₹" + _ind(_emi_y(p, 20)), "₹" + _ind(_emi_y(p, 25))] for t, c, p in RES]
_loan_rows = [[f"{t} {c} sq ft", "₹" + _ind(p * 20 // 100), "₹" + _ind(p * 80 // 100)] for t, c, p in RES]

G("buying-guides", "home-loan-for-a-canary-greens-flat", "Home Loan for a Canary Greens Flat: EMI & Checklist",
  "Home loan for a Canary Greens Charholi flat: sample EMIs and a checklist",
  "What a loan looks like for each Canary Greens home, with sample EMIs at three tenures and the steps to take before you book.",
  "Home loan for Canary Greens Charholi: sample EMIs for 701 to 1,023 sq ft homes at 15, 20 and 25 years, the down payment and what to check with the bank.",
  "Home loan", "Home loan for a Canary Greens flat", "Sample EMIs at three tenures, plus a loan checklist.",
  ["At 9%, 20 years and 20% down, the EMI ranges from about ₹" + _ind(_emi_y(5966000, 20)) + " to ₹" + _ind(_emi_y(8695000, 20)) + ".", "A longer tenure lowers the EMI but raises the total interest.", "These are our own illustrative figures, not a bank offer.", "Get the loan eligibility in writing before you pay a token."],
  f"""<p>Most buyers finance part of a flat with a home loan, so the monthly EMI often decides which home they can choose. This guide shows what a loan could look like for each home at {PROJECT}, using the starting prices shared by the developer. {PF}</p>
<h2 id="how">How these figures are worked out</h2>
<p>The tables use one set of assumptions so that homes can be compared: a down payment of 20% of the starting price, an interest rate of 9% a year and a fixed rate for the whole tenure. This is our own arithmetic for illustration. Your bank will quote its own rate, which depends on your income, credit history, the loan amount and the type of rate. Treat the numbers as a starting point for a conversation with your bank, not an offer.</p>
<h2 id="down">The down payment and the loan</h2>
{T(_loan_rows, ["Home", "Down payment (20%)", "Loan amount (80%)"], "Down payment and loan for each Canary Greens home")}
<p>The down payment is the money you bring yourself. In practice you may pay more than 20% of the starting price, because the total cost of a flat usually includes charges beyond the star price, such as registration and stamp duty. The brochure does not say what the star includes, so ask for the full cost sheet in writing and read the <a href="../how-to-read-a-cost-sheet/">guide to reading a cost sheet</a>.</p>
<h2 id="emi">Sample EMI by tenure</h2>
{T(_rows_y, ["Home", "Starting price", "EMI, 15 years", "EMI, 20 years", "EMI, 25 years"], "Sample monthly EMI for each Canary Greens home at 9% with 20% down")}
<p>A longer tenure lowers the monthly payment but you pay interest for more years, so the total you repay is higher. A shorter tenure does the opposite. Many buyers pick the shortest tenure that leaves a comfortable cushion each month, and prepay when they can. Check whether your bank charges a fee for prepayment on your type of loan.</p>
<h2 id="income">What income does it take?</h2>
<p>Banks look at how much of your monthly income goes to loan payments. A common rule of thumb is that all EMIs together should stay under about 40% of net monthly income, which is the basis of the "income at 40% rule" column on our <a href="../../../home-loan-emi-calculator/">EMI calculator page</a>. Your own bank may use a different limit. Include any car or personal loan EMIs when you test the number.</p>
<h2 id="steps">Steps before you book</h2>
{UL(["Ask two or three banks for a written eligibility letter, and compare the rate type, fees and prepayment terms.", "Ask the sales team whether the project is approved by the banks you plan to use.", "Get the total price, with every charge, and the payment schedule in writing.", "Keep a buffer for registration, stamp duty and moving costs.", "Verify the MahaRERA number shown on this website before you pay a token."])}
<h2 id="compare">Which home fits your budget?</h2>
<p>If the EMI needs to stay low, the 701 sq ft 2 BHK has the lowest starting price at {_lk(5966000)}. If you need a third bedroom, compare the two 3 BHK layouts on the <a href="../../canary-greens/canary-greens-charholi-3-bhk-floor-plans-areas/">3 BHK floor plan guide</a>. For a budget cap, see <a href="../../../flats-under-80-lakh-in-charholi/">flats under ₹80 lakh in Charholi</a> and <a href="../../../flats-under-1-crore-in-charholi/">flats under ₹1 crore</a>.</p>
<p><strong>Note:</strong> the EMI figures are illustrative arithmetic on the starting prices and do not include any charges beyond them.</p>
{SOFT}""",
  ["how-to-read-a-cost-sheet", P1 + "price-list"], img="frontage")

_fam = {h.split(" &")[0]: xs for h, xs in AMEN}
G("canary-greens", P1 + "for-families-kids-seniors-and-pets", "Canary Greens Charholi for Kids, Seniors & Pets",
  "Canary Greens Charholi for children, grandparents and pets: what the amenities offer",
  "A family-by-family reading of the Canary Greens amenity list: children, grandparents, fitness lovers and pet owners.",
  "Canary Greens Charholi for families: kids' zones, a nana-nani park, a yoga deck, a reflexology path and a pet park, with questions to ask before you book.",
  "Family living", "Canary Greens for kids, seniors and pets", "Who each amenity suits, and what to ask.",
  ["Children get a sand pit, a toddlers' play area, hopscotch, giant chess and a wall climb.", "Grandparents get a nana-nani park, sit-out areas, a yoga and meditation deck and a reflexology path.", "Pet owners get a pet park; the brochure lists nothing more.", "Ask which of these open with the first tower."],
  f"""<p>A new project is a home for several people at once: a toddler, a teenager, working parents and sometimes grandparents or a dog. The developer lists more than 30 amenities for {PROJECT}. This guide takes the list in the brochure and sorts it by who is likely to use each part. It adds only questions to ask, never facts the brochure does not give.</p>
<h2 id="kids">For children</h2>
<p>The Kids and family group is the longest in the list. It names a sand pit with green mounds, a play area, a slide and swing area, a toddlers' play area, hopscotch, giant chess, a wall climb and a blackboard and scribbling wall, besides green pockets. The mix covers small children, who need a safe and soft area, and older ones, who want to climb or play board games outdoors. The pool group adds a swimming pool, a splash pool, a pool slide and a changing room. Ask whether the toddlers' area is fenced from the rest, what surface is used, and whether the pool has a separate shallow section and trained staff.</p>
<h2 id="seniors">For grandparents</h2>
<p>The brochure names a nana-nani park and sit-out areas, a lawn and a terrace. In the Wellness and nature group it lists a yoga and meditation deck, a reflexology path and a herbal garden. The walking and jogging track also suits a slow morning walk. Together these give older residents shaded places to sit, a gentle exercise routine and a garden to spend time in. Ask for the number and size of lifts in each tower, whether routes between the towers and the garden are step-free, and what power backup the lifts have. The brochure does not describe these.</p>
<h2 id="fitness">For fitness lovers</h2>
<p>Runners and cyclists have a walking and jogging track, a cycling track and a skywalk. Others can use the indoor and outdoor gym, the calisthenics arena, the turf, the skating track and the wrestler's pole. A traditional Indian games ground adds something less common. Ask about gym hours, equipment and whether trainers are provided, and whether the turf can be booked.</p>
<h2 id="pets">For pet owners</h2>
<p>The brochure lists one pet-related feature, a pet park, and no other detail. Before you buy, ask whether pets are allowed in lifts and common areas, whether there are rules on breed or number, and how the pet park is maintained. Policies like these are usually set by the society after handover, so ask what the developer plans to put in the documents.</p>
<h2 id="together">When the whole family wants a break</h2>
<p>The Community and social group lists a multipurpose hall, a stage and canopy, a temple, a flag hoisting area, a catering deck and guest rooms. The Leisure and indoor group adds a spa room, a media room and a podcast room. These suit festivals, birthday parties and visitors. Ask whether the guest rooms and the spa room are chargeable and how they are booked. The full list is on the <a href="../canary-greens-charholi-amenities/">amenities page</a>.</p>
<h2 id="plan">Choosing the home</h2>
<p>The 3 BHK homes of 916 and 1,023 sq ft suit a family with two children or a grandparent in residence. The 785 sq ft 2 BHK has two balconies. If you are weighing sizes, read <a href="../../buying-guides/2-bhk-vs-3-bhk-in-charholi/">2 BHK vs 3 BHK in Charholi</a> and the <a href="../canary-greens-charholi-floor-plans/">floor plans page</a>. Images on this website are artist's impressions, so ask to see the approved plans.</p>
{SOFT}""",
  [P1 + "amenities", "2-bhk-vs-3-bhk-in-charholi"], img="podium")
