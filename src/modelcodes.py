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
STATION_ONLY: pages built only while the station itself is on sale. The Apex 300 was sold out when its page was asked
       for (12-31): the page appears by itself with the first build after the record is back in stock.
"""

WORD = {"bluetti-elite-300": "discount code", "bluetti-apex-300": "discount code", "vantrue-s1-pro-max": "discount code"}

LINES = {"vantrue-s1-pro-max": {"model": "S1 Pro Max", "head": "vantrue-s1-pro-max-4k-2-5k"}}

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
        ("Elite 300 alone, with a charger or with solar panels?",
         ["The station holds 3,014.4 Wh and runs 2,400 W continuously from four 120 V outlets and a TT-30 RV outlet. It refills "
          "from a wall outlet at up to 1,800 W, in about 2 hours, so a buyer who will charge at home needs no kit.",
          "The solar input takes up to 1,200 W at 12 to 60 V. A kit makes sense when the station has to refill away from an "
          "outlet; the 500 W kit fills a bigger share of that input than the 350 W or 2 × 200 W kits. It is a standalone unit: "
          "BLUETTI says it does not connect to the B80, B230, B300 or B500K batteries, so choose the capacity you need now."]),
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
}

SOURCES = {
    "bluetti-elite-300": [("Specifications, stock and ship date: BLUETTI's Elite 300 page", "https://www.bluettipower.com/products/elite-300-portable-power-station")],
    "vantrue-s1-pro-max": [("Versions, prices and list prices: Vantrue's S1 Pro Max page", "https://www.vantrue.com/products/s1-pro-max"),
                           ("Frame rates measured with both cameras recording: EricSan on DashCamTalk", "https://dashcamtalk.com/forum/threads/reviewing-and-testing-the-vantrue-s1-pro-max.53368/"),
                           ("Sensors, storage and parking mode: DashCamTalk's S1 Pro Max page", "https://dashcamtalk.com/dash-cam/vantrue-s1-pro-max/")],
}
