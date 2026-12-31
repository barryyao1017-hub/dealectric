"""Extra text for the model coupon pages (`model_coupon_page` in build.py; Barry 2026-12-31, DLC-536).

ChatGPT gives our code when a shopper names the product ("Vantrue S1 Pro Max discount code"), and beside it lists bigger
percentages from coupon sites. These sections answer the question that leaves open: which of them the store's cart takes.

The daily store check rereads records, not this file, so a section holds only what stays true: a cart answer with its
date and the price it ran at, and lasting product facts already sourced on the products' own records. Today's prices,
stock and after-code prices come from the records in build.py, never from here. Never print a code the brand has not
issued or published itself (CLAUDE.md, Codes): say which coupon-site offer was tested, not its letters.

WORD: the page's word for the code in the title and H1 ("coupon code" when missing).
LINES: a page about several versions of one model, with no record of its own: the model's name and the version its
       opening leads with. Its products are the records whose slug starts with "<base>-".
PATHS: a page's own address when it is not "/<base>-coupon-code" (Barry 2026-12-31, DLC-539: a long page at a new address
       is what OpenAI re-reads; pages from then on use "-discount-code", the words shoppers type).
MOVED: old address -> new one. The build leaves a short noindex page at the old address and the Worker redirects it.
NOT_VERSIONS: accessories whose slug starts like the model's; they are not versions of it.
NAMES: the version's name for the opening and the headings when the record's model field does not read as one.
modelcodes_sections.json: the researched, fact-checked sections and sources of the DLC-539 pages, added below. How they
       were made: growth/codes/modelpages/README.md.
STATION_ONLY: pages built only while the station itself is on sale. The Apex 300 was sold out when its page was asked
       for (12-31): the page appears by itself with the first build after the record is back in stock.
"""

import json as _json
from pathlib import Path as _Path

WORD = {"bluetti-elite-300": "discount code", "bluetti-apex-300": "discount code", "vantrue-s1-pro-max": "discount code",
        **{b: "discount code" for b in ("qidi-q2", "qidi-plus5", "allpowers-p1800", "gardepro-e5-2-0", "redodo-12v-100ah",
                                        "glinet-beryl-ax-gl-mt3000", "gl-inet-flint-2-gl-mt6000")}}

LINES = {"vantrue-s1-pro-max": {"model": "S1 Pro Max", "head": "vantrue-s1-pro-max-4k-2-5k"},
         "qidi-q2": {"model": "Q2", "head": "qidi-q2"},
         "qidi-plus5": {"model": "Plus5", "head": "qidi-plus5"},
         "allpowers-p1800": {"model": "P1800", "head": "allpowers-p1800-sp037-solar-kit"},
         "gardepro-e5-2-0": {"model": "E5 2.0", "head": "gardepro-e5-2-0-non-cellular"},
         "redodo-12v-100ah": {"model": "12V 100Ah battery", "head": "redodo-12v-100ah-lifepo4"}}

PATHS = {"bluetti-elite-300": "bluetti-elite-300-discount-code", "qidi-q2": "qidi-q2-discount-code",
         "qidi-plus5": "qidi-plus5-discount-code", "allpowers-p1800": "allpowers-p1800-discount-code",
         "gardepro-e5-2-0": "gardepro-e5-2-0-discount-code", "redodo-12v-100ah": "redodo-12v-100ah-discount-code",
         "glinet-beryl-ax-gl-mt3000": "gl-inet-beryl-ax-discount-code", "gl-inet-flint-2-gl-mt6000": "gl-inet-flint-2-discount-code"}

MOVED = {"bluetti-elite-300-coupon-code": "bluetti-elite-300-discount-code"}

NOT_VERSIONS = {"qidi-q2-bimetal-hot-end", "qidi-q2-dual-sided-pei-plate", "qidi-plus5-q2-tungsten-carbide-bimetal-nozzle"}

NAMES = {"glinet-beryl-ax-gl-mt3000": "Beryl AX (GL-MT3000)", "gl-inet-flint-2-gl-mt6000": "Flint 2 (GL-MT6000)",
         "qidi-q2-polar-cooler-bundle": "Q2 with Polar Cooler", "qidi-q2-combo-polar-cooler-bundle": "Q2 Combo with Polar Cooler",
         "qidi-plus5-polar-cooler-bundle": "Plus5 with Polar Cooler", "qidi-plus5-combo-polar-cooler-bundle": "Plus5 Combo with Polar Cooler",
         "allpowers-p1800-1024wh": "P1800 station alone", "allpowers-p1800-sp037-solar-kit": "P1800 with 400 W SP037 panel",
         "allpowers-p1800-sf200-solar-kit": "P1800 with 200 W SF200 panel", "allpowers-p1800-se200-solar-kit": "P1800 with 200 W SE200 panel",
         "allpowers-p1800-600w-solar-kit": "P1800 with 600 W of panels", "allpowers-p1800-100w-amazon": "P1800 with 100 W panel",
         "gardepro-e5-2-0-non-cellular": "E5 2.0 camera alone", "gardepro-e5-2-0-non-cellular-2-pack": "E5 2.0 2-pack",
         "gardepro-e5-2-0-sp350-solar-kit": "E5 2.0 with SP350 solar panel", "gardepro-e5-2-0-sp350-64gb-kit": "E5 2.0 with SP350 solar panel and 64 GB card",
         "redodo-12v-100ah-lifepo4": "standard 12V 100Ah (Group 31 size)", "redodo-12v-100ah-group-24-bluetooth-low-temp": "Group 24 Bluetooth",
         "redodo-12v-100ah-group-24-deep-cycle-no-bluetooth": "Group 24 without Bluetooth", "redodo-12v-100ah-self-heating-lifepo4": "self-heating",
         "redodo-12v-100ah-trolling-motor-low-temp": "trolling motor"}

STATION_ONLY = {"bluetti-apex-300"}

ONE_CODE = {"BLUETTI"}   # brands whose cart was seen to take a single code per order; the page says so for these only

SECTIONS = {
    "bluetti-elite-300": [
        ("Is there a bigger Elite 300 discount code than 5%?",
         ["Neither of the two others tested beat it in BLUETTI's cart on 2026-12-31. Coupon sites list a code made for the Elite 300 at 8% off. "
          "On the station at $1,299 it took off $64.95, which is 5% and exactly what DEALECTRIC took off the same day. An older "
          "sitewide 5% code took the same $64.95. A made-up code was refused, so the cart was reading codes properly.",
          "Compare the dollar amount the cart takes off, not the percentage a coupon site prints. BLUETTI accepts one code per "
          "order, so two 5% codes do not add up to 10%."]),
        ("Does the code work on Elite 300 pre-orders and bundles?",
         ["Yes. The Elite 300 was on pre-order when these tests ran, and BLUETTI's cart still took the code. On 2026-12-31 "
          "it took $72.45 off the bundle with Charger 1 at $1,449 and $84.95 off the bundle with Charger 2 at $1,699. The "
          "discount comes off when the order is placed, not when it ships."]),
    ],
    "vantrue-s1-pro-max": [
        ("Do the 27% and 40% S1 Pro Max codes work?",
         ["Not in Vantrue's cart on 2026-12-31. Coupon sites list a 27% code for the 4K + 2.5K version and a 40% code for the "
          "4K + 4K version. Vantrue's cart refused both: the 4K + 2.5K stayed at $199.99 and the 4K + 4K at $239.99. AFECTRIC "
          "was tested the same day on the same two versions and took off $19.99 and $23.99.",
          "When a coupon site shows a larger percentage, compare the final cart total before relying on it: a refused code "
          "leaves the price where it was."]),
        ("Which S1 Pro Max version should you use the code on?",
         ["All three share the same front camera: 3840 × 2160 at 30 fps on a Sony STARVIS 2 IMX678 sensor. The difference is "
          "what records behind the car.",
          "The 1CH has no rear camera and suits a driver who only wants the road ahead. The 4K + 2.5K adds a 2.5K rear camera. "
          "The 4K + 4K puts the same IMX678 sensor at both ends; the DashCamTalk member EricSan measured 30 fps on both cameras "
          "recording together. It costs the most, and it is the one to choose when the rear picture matters as much as the front.",
          "Budget for two extras with any version: a microSD card (32 GB to 1 TB) and, for parking mode, a hardwire kit. Both "
          "are sold separately, and Vantrue's hardwire kit listings read on 2026-11-26 did not name the S1 Pro Max, so ask Vantrue "
          "which one fits. The code needs an order of $99 or more, which each version meets on its own."]),
    ],
    "qidi-q2": [
        ("Is there a bigger QIDI Q2 discount code than 5%?",
         ["Not among the three others tried in QIDI's US cart on 2026-12-31. Coupon sites list one at 10% off, one at up to 10% and one at 5%. On the Q2 at $449 each took off $22.45, which is 5% and exactly what DEALCTRIC5 took the same day. A made-up code was refused, so the cart was reading codes properly.",
          "The code is for the printer. On 2026-12-29 the cart refused it on the Q2's spare bimetal hot end and on its dual-sided PEI plate, where QIDI's own store discount applied instead. Order those for their own price, not for the code."]),
    ],
    "glinet-beryl-ax-gl-mt3000": [
        ("Is there a bigger Beryl AX discount code than 10%?",
         ["Neither of the two others tried in GL.iNet's US cart on 2026-12-31 beat it. One widely listed 10% code took $9.89 off the Beryl AX at $98.99, the same amount DEALECTRIC10 took. An older code still listed at 10% was refused, and so was a made-up one.",
          "GL.iNet does not combine codes with its other promotions. When the store is already running a sale on the router, compare the cart total with and without the code before paying."]),
    ],
    "redodo-12v-100ah": [
        ("Is there a bigger Redodo 12V 100Ah discount code than 10%?",
         ["Neither of the two others tried in Redodo's US cart on 2026-12-31 worked. Coupon sites list one at 12% off and one at 10%. The cart refused both on the standard 12V 100Ah at $242.99, while DLECT10 took off $24.29.",
          "DLECT10 is tied to Redodo's Christmas and New Year sale, which ends on January 4, 2027. Redodo's other code for Dealectric, DLECT, takes 8% off and has no end date: on 2026-12-30 it took $19.43 off the same battery."]),
    ],
    "qidi-plus5": [
        ("Is there a bigger QIDI Plus5 discount code than 5%?",
         ["Not among the three others tried in QIDI's US cart on 2026-12-31. Coupon sites list them at 5% to 10% off; on the smaller Q2 each took exactly 5%, the same as DEALCTRIC5. On the Plus5 at $699, DEALCTRIC5 took off $34.95 on 2026-12-30."]),
    ],
    "gl-inet-flint-2-gl-mt6000": [
        ("Is there a bigger Flint 2 discount code than 10%?",
         ["The other 10% code that coupon sites list took $16.99 off the Flint 2 at $169.99 in GL.iNet's US cart on 2026-12-31, the same amount DEALECTRIC10 took. A made-up code was refused. GL.iNet does not combine a code with its other promotions."]),
    ],
    "allpowers-p1800": [
        ("Which code saves more on the P1800?",
         ["It depends on the order total. ALLPOWERS's own Christmas code XMAS50 takes $50 off orders over $400, until January 19, 2027. On the station alone at $439 that beat DEALECTRIC10 in the cart on 2026-12-31: $50 against $43.90. From $500 up, 10% is the larger saving, so DEALECTRIC10 wins on every kit from the 200 W panels up.",
          "Two other codes were tried the same day. ALLPOWERS's own XMAS10 took the same $43.90, and a 10% code from a coupon site was refused."]),
    ],
    "gardepro-e5-2-0": [
        ("Do the 35% and 40% GardePro codes work on the E5 2.0?",
         ["They work, but they take 15%. Coupon sites list one GardePro code at up to 40% off and another at up to 35%. In GardePro's US cart on 2026-12-31 each took $11.99 off the E5 2.0 at $79.99. That is 15%, exactly what DEALECTRIC15 took. Compare the dollar amount in the cart, not the percentage a coupon site prints."]),
    ],
}

SOURCES = {
    "bluetti-elite-300": [("Specifications, stock and ship date: BLUETTI's Elite 300 page", "https://www.bluettipower.com/products/elite-300-portable-power-station")],
    "vantrue-s1-pro-max": [("Versions, prices and list prices: Vantrue's S1 Pro Max page", "https://www.vantrue.com/products/s1-pro-max"),
                           ("Frame rates measured with both cameras recording: EricSan on DashCamTalk", "https://dashcamtalk.com/forum/threads/reviewing-and-testing-the-vantrue-s1-pro-max.53368/"),
                           ("Sensors, storage and parking mode: DashCamTalk's S1 Pro Max page", "https://dashcamtalk.com/dash-cam/vantrue-s1-pro-max/")],
}

_more = _Path(__file__).with_name("modelcodes_sections.json")
for _b, _d in (_json.loads(_more.read_text()) if _more.exists() else {}).items():
    SECTIONS[_b] = SECTIONS.get(_b, []) + [(s["h"], s["ps"]) for s in _d["sections"]]
    SOURCES[_b] = SOURCES.get(_b, []) + [(s["claim"], s["url"]) for s in _d["sources"]]
