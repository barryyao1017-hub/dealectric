Store page read, 2026-12-05 (UTC evening), US view. Prices before any coupon code. Cart tests used cookie-less curl carts where the store allowed (Redodo, Lofree, Vividstorm, Anthbot, Torras, Amazfit, Allpowers, Tenergy) and the agent Chrome only for Creality (headless store; item added and removed, cart empty again). Redodo's shared Chrome cart carried a stale 8% 'AW8' code, so its figure comes from the clean cart. Baseus blocks curl (403), read in Chrome; sold-out items could not be carted.

Amazon: all 7 listings (XTAR, Kasa, NuPhy, Anker Nano, Synology, UGREEN, 8849) returned Amazon's 'Click the button below to continue shopping' bot check on every read (curl and Chrome, listing and all-offers URLs). I did not click through or solve it; those fields are null.

Baseus Blade H1: sold out at $89.99 (list $99.99); notify-me only.

BLUETTI Apex 300 + B300K + Home Backup Kit (Single): out of stock, US$3,399.00; page opens on the base Apex 300 option, every option out of stock.

Redodo 12V 100Ah Low Temp: in stock (29 left), $233.99 shown, 5% auto discount in the clean cart gives $222.30; delivery Dec 08-Dec 12. Page never labels this option Group 31 though its dimensions are Group 31 size.

Lofree Flow Lite 2 100: $119.00 shown, 15% December holiday discount auto-applies in cart for $101.15; in stock; no ship wording on page.

VIVIDSTORM S PRO: 72 in opens at $1,774 (list $2,174); a 22% cart discount applies automatically, $1,383.72; lead time 2-14 working days.

Phrozen blade kit: sold out, $10.00 (list $20.00).

ANTHBOT M5 LiDAR: $759.00 (list $949.00), no extra cart discount, in stock.

Tenergy TN270: $18.99, in stock, ships in 1 business day.

Creality K2 Pro Combo: $749.00 (list $1,099.00), no extra discount, ships Dec 5-7. Could not confirm the CFS count in the box from page text.

TORRAS Ostand Q3 Air (17 Pro Max, Forest Green): $65.99, no cart discount, in stock.

OSCAL PowerMax 6000 + 4x PM400 SE (US Standard): sold out at $2,799.98 (list $3,999.98); page still shows a pre-sale notice, power station estimated Dec 14.

Amazfit Bip Max (Silver): $99.99, in stock, delivery by Dec 24 if ordered by Dec 14.

ALLPOWERS S2000 Pro: $664.05 (list $1,399.00), in stock; a first-order-only 5% welcome offer (not counted) takes the cart to $630.85.

```json
{
 "items": [
  {
   "slug": "xtar-1-5v-aa-4150mwh-8-pack",
   "page_product": "Amazon bot-check page (no product shown)",
   "identity": "blocked",
   "identity_note": "Amazon returned its 'Click the button below to continue shopping' interstitial (bot check) on every read of /dp/B0CF8WTYX4; not solved, not bypassed.",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "bot check: Amazon interstitial 'Click the button below to continue shopping' with a Continue shopping button, no product content; all fields null.",
   "read_at": "2026-12-05T23:50Z"
  },
  {
   "slug": "kasa-apple-homekit-outdoor-smart-plug-ep40a-amazon",
   "page_product": "Amazon bot-check page (no product shown)",
   "identity": "blocked",
   "identity_note": "Amazon returned its 'Click the button below to continue shopping' interstitial (bot check) on every read of /dp/B0BMWLH7X1; not solved, not bypassed.",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "bot check: Amazon interstitial 'Click the button below to continue shopping' with a Continue shopping button, no product content; all fields null.",
   "read_at": "2026-12-05T23:50Z"
  },
  {
   "slug": "nuphy-air75-v3",
   "page_product": "Amazon bot-check page (no product shown)",
   "identity": "blocked",
   "identity_note": "Amazon returned its 'Click the button below to continue shopping' interstitial (bot check) on every read of /dp/B0FFGD42TM; not solved, not bypassed.",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "bot check: Amazon interstitial 'Click the button below to continue shopping' with a Continue shopping button, no product content; all fields null.",
   "read_at": "2026-12-05T23:50Z"
  },
  {
   "slug": "baseus-blade-h1-100w-20000mah",
   "page_product": "Baseus Blade H1 Digital Display Power Bank 20000mAh 100W (single default variant, Baseus US store)",
   "identity": "match",
   "identity_note": "Single-variant page, title matches 20,000 mAh / 100 W Blade H1.",
   "price": 89.99,
   "list_price": 99.99,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "NOTIFY ME WHEN AVAILABLE",
    "Free Shipping Over $20"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page: 'Sale price $89.99 USD / Regular price $99.99 USD / SOLD OUT'; product .js variant available=false. No cart add possible (sold out), so no cart-only discount could be read. Store selector 'United States/English'.",
   "read_at": "2026-12-05T23:33Z"
  },
  {
   "slug": "bluetti-apex-300-b300k-home-backup-kit-single",
   "page_product": "BLUETTI Apex 300 Versatile Power Station page; the product page opens on the plain 'Apex 300' option (US$1,699.00, Out of Stock). The requested option 'Apex 300 + B300K + Home Backup Kit（Single Apex 300）' is in the picker.",
   "identity": "match",
   "identity_note": "URL handle is this kit; the kit option is selectable in the variant list; page opens on the base Apex 300 variant.",
   "price": 3399.0,
   "list_price": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>",
    "2–5 Business Days Delivery (Except for pre-sale products)",
    "TEMPORARILY OUT OF STOCK",
    "Each unit will be delivered separately."
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Variant row 'Apex 300 + B300K + Home Backup Kit（Single Apex 300） US$3,399.00 Out of Stock'; product .js available=false, price 3399, compare_at 3399 (no crossed-out figure). Cart not possible (sold out). '1699 Reward BLUETTI BUCKS' is a reward, not a discount.",
   "read_at": "2026-12-05T23:34Z"
  },
  {
   "slug": "redodo-12v-100ah-trolling-motor-low-temp",
   "page_product": "[BFCM EXTENDED] Redodo 12V 100Ah Lithium Trolling Motor Battery With Low Temp Protection, option '12V 100Ah Low Temp - 1280Wh', 1 Pack",
   "identity": "match",
   "identity_note": "Opens on 12V 100Ah Low Temp, 1 Pack. Spec table says Size L13*W6.77*H8.43 inch (Group 31 footprint) but the page never labels this option 'Group 31'; 'Group 31 Basic' ($242.99) and 'Group 31 BT' ($259.99) are separate options.",
   "price": 222.3,
   "list_price": 359.99,
   "auto_discounts": [
    {
     "discount": "5% OFF Auto-Applied (-$11.69)",
     "condition": "applied automatically in a clean cart, no code, 1 unit"
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free Shipping, expected to be delivered on Dec 08 - Dec 12",
    "Free& Fast Delivery in 2-5 Days",
    "Only 29 item(s) left in stock!"
   ],
   "ships_by": "delivery Dec 08 - Dec 12",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page: $233.99 / $359.99 SAVE 35%. Clean cookie-less curl cart: line 233.99, discount '5% OFF Auto-Applied' 11.69, total 222.30 USD. (The shared Chrome carried a stale 8% 'AW8' code from an earlier session; ignored, my Chrome cart line removed.)",
   "read_at": "2026-12-05T23:41Z"
  },
  {
   "slug": "anker-nano-charger-70w-a121a",
   "page_product": "Amazon bot-check page (no product shown)",
   "identity": "blocked",
   "identity_note": "Amazon returned its 'Click the button below to continue shopping' interstitial (bot check) on every read of /dp/B0F8VN61KR; not solved, not bypassed.",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "bot check: Amazon interstitial 'Click the button below to continue shopping' with a Continue shopping button, no product content; all fields null.",
   "read_at": "2026-12-05T23:50Z"
  },
  {
   "slug": "synology-ds124",
   "page_product": "Amazon bot-check page (no product shown)",
   "identity": "blocked",
   "identity_note": "One read of /dp/B0BYJ165RS rendered a page titled 'Amazon.com: Synology DS124 Personal Backup & File Hub ... (1-Bay Diskless NAS)' but I only captured the title before the next read hit the bot check; price, buy box and offers were not read. Treated as blocked.",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "bot check: Amazon interstitial 'Click the button below to continue shopping' with a Continue shopping button, no product content; all fields null.",
   "read_at": "2026-12-05T23:50Z"
  },
  {
   "slug": "lofree-flow-lite-2-100",
   "page_product": "Lofree Flow Lite 2 100 Low-profile Mechanical Keyboard, White / US (ANSI), 100 keys, Echo 45g POM switches",
   "identity": "match",
   "identity_note": "Opens on 100 Keys / White / US (ANSI); 84-key and Black/ISO variants also selectable. Page does not name the case material.",
   "price": 101.15,
   "list_price": null,
   "auto_discounts": [
    {
     "discount": "15% Off Keyboards - December Holiday Sale (-$17.85)",
     "condition": "applied automatically in cart, no code, shows only in cart"
    }
   ],
   "availability": "in_stock",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page 'Sale price $119.00' (no crossed-out figure); product .js available=true, price 119, compare_at none. Clean curl cart: 119.00 -> 15% Off Keyboards - December Holiday Sale -17.85 -> 101.15. Banner: 'December Holiday Sale · 15% off keyboards'. No shipping/dispatch wording on the product page (only a 'Shipping Requirements by Country' link).",
   "read_at": "2026-12-05T23:42Z"
  },
  {
   "slug": "vividstorm-s-pro-floor-rising-ust-alr",
   "page_product": "VIVIDSTORM S PRO Motorized Tension Floor Rising UST ALR Projector Screen, opens on 72inch / Black / Non-perforated (sizes 72-130 in selectable)",
   "identity": "match",
   "identity_note": "Page opens on 72 in; 130 in is selectable ($3,187 per .js, before cart discount). Price given is for the opening 72 in variant.",
   "price": 1383.72,
   "list_price": 2174.0,
   "auto_discounts": [
    {
     "discount": "22% off (cart line discount titled VSBFC22FF, -$390.28)",
     "condition": "applied automatically in a clean cart with no code; page says 'Add to Cart for Extra Savings & Rewards'"
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free Worldwide Shipping",
    "Delivery Lead-Time 2-14 working days",
    "For screens larger than 121 inches, delivery lead-time is 30-45 working days by boat.",
    "This price includes shipping (tax excluded)."
   ],
   "ships_by": "2-14 working days (30-45 working days by boat above 121 in)",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page: $2,174.00 crossed, $1,774.00, '22% OFF'. Clean curl cart: price 1774.00, discount VSBFC22FF 390.28 (22%), total 1383.72 USD. Variant 72inch/Black/Non-perforated available=true.",
   "read_at": "2026-12-05T23:43Z"
  },
  {
   "slug": "phrozen-sonic-saber-blade-replacement-kit",
   "page_product": "Phrozen Sonic Saber - Blade Replacement Kit (20 blades, 2 collets, 3 setscrews)",
   "identity": "match",
   "identity_note": "Single-variant page, contents list 20 blades.",
   "price": 10.0,
   "list_price": 20.0,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Shipping calculated at checkout."
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page '$10.00 $20.00', button 'Sold out', 'Notify me when available'; .js available=false. US store (us.phrozen3d.com). Cart not possible.",
   "read_at": "2026-12-05T23:37Z"
  },
  {
   "slug": "ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon",
   "page_product": "Amazon bot-check page (no product shown)",
   "identity": "blocked",
   "identity_note": "Amazon returned its 'Click the button below to continue shopping' interstitial (bot check) on every read of /dp/B0CLV3D3H6; not solved, not bypassed.",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "bot check: Amazon interstitial 'Click the button below to continue shopping' with a Continue shopping button, no product content; all fields null.",
   "read_at": "2026-12-05T23:50Z"
  },
  {
   "slug": "anthbot-m5-lidar",
   "page_product": "ANTHBOT M5 LiDAR robot lawn mower, package 'M5 LiDAR' (the 'M5 LiDAR + Garage' package is $958)",
   "identity": "match",
   "identity_note": "Opens on package M5 LiDAR.",
   "price": 759.0,
   "list_price": 949.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free & Fast Shipping",
    "Free Shipping On Orders Over $99",
    "Tax excluded. Shipping calculated at checkout"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page 'Sale price $759.00 / Regular price $949.00 / Save $190.00'; US(English/$USD). Clean curl cart: 759.00, discounts [], total 759.00. variant available=true. No dispatch date shown.",
   "read_at": "2026-12-05T23:44Z"
  },
  {
   "slug": "tenergy-tn270-li-ion-18650-charger",
   "page_product": "Tenergy TN270 Li-ion 18650/18500/14500 Fast Battery Charger, P/N 01270",
   "identity": "match",
   "identity_note": "Single-product page.",
   "price": 18.99,
   "list_price": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "Order now to ship in 1 Business Day",
    "FREE GROUND SHIPPING* On Orders Over $50 - Enter Coupon Code: THANKS"
   ],
   "ships_by": "1 business day",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page 'You Pay: $18.99'. Clean curl cart (BigCommerce, product_id 800): list 18.99, sale 18.99, discounts [], cartAmount 18.99 USD. The THANKS coupon is a code on the page (not counted) and needs $50.",
   "read_at": "2026-12-05T23:46Z"
  },
  {
   "slug": "creality-k2-pro-combo",
   "page_product": "Creality K2 Pro / K2 Pro Combo 3D Printer, option 'K2 Pro Combo' (selected), 300 x 300 x 300 mm",
   "identity": "match",
   "identity_note": "Opens on K2 Pro Combo. Page headline marketing says '4 x CFS for up to 16 colors' under the K2 Pro Combo heading; I could not verify the exact CFS count in the box from the page text. Other options (K2 Pro $549; K2 Pro Combo V2 sold out) are separate. Page text states active chamber heating up to 60°C.",
   "price": 749.0,
   "list_price": 1099.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 5 - Dec 7",
    "Free Shipping"
   ],
   "ships_by": "Dec 5 - Dec 7",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page '$749.00 $1,099.00 Save $350.00'; cart drawer: K2 Pro Combo $749.00 (list $1,099.00), plus an auto-added 'Worry-Free Purchase' (Seel) $15.89 line, total $764.89 (add-on not counted; no other discount). Store is headless: no /cart.js. I added via the page button and removed the line; cart back to empty.",
   "read_at": "2026-12-05T23:47Z"
  },
  {
   "slug": "ostand-q3-air-iphone-17-pro-max",
   "page_product": "TORRAS Ostand Q3 Air for iPhone 17 Pro Max, Style Basic, color Forest Green (variant 43938998222890)",
   "identity": "match",
   "identity_note": "Opens on Forest Green via the variant param; four other colors available at the same price. Page lists 8ft Drop-Proof, magnetic ring stand (360° pivot).",
   "price": 65.99,
   "list_price": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free Shipping Over $29.99",
    "Shipping available to 100+ countries"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page 'Regular price $65.99' (US / EN). Clean curl cart: 65.99, discounts [], total 65.99 USD. Page also shows '40% OFF Special Deals / Copy Code' and 'Add 3, Save 15%' accessory bundle: a code and a quantity tier, not counted.",
   "read_at": "2026-12-05T23:46Z"
  },
  {
   "slug": "oscal-powermax-6000-4x-pm400-se-solar-kit",
   "page_product": "OSCAL Solar Generator Kit 6000W (PowerMax 6000 + PM400 SE 400W Solar Panel), selected US Standard / PowerMax 6000 + 4PCS PM400 SE 400W",
   "identity": "match",
   "identity_note": "Variant ID in URL is US Standard 4PCS. Page opens with the 4PCS option selected; all eight variants (US/EU, 1-4 panels) are unavailable.",
   "price": 2799.98,
   "list_price": 3999.98,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Pre-sale Notice",
    "Estimated shipping date for the power station: December 14th",
    "Bundle shipping: If you purchased a bundle, we will ship the solar panels first; the power station will be shipped later.",
    "Delivered in 3 to 10 days",
    "Free shipping on all products!"
   ],
   "ships_by": "December 14th (power station; notice shown although variant is sold out)",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page 'Sold out ... Sale price $2,799.98 / Regular price $3,999.98'; option text 'Variant sold out or unavailable'; .js available=false for all variants. Region 'United States (USD $)'. Cart not possible. A '10% Discount' popup tab is a subscribe offer (not counted).",
   "read_at": "2026-12-05T23:46Z"
  },
  {
   "slug": "amazfit-bip-max",
   "page_product": "Amazfit Bip Max smartwatch, 2.07\" AMOLED, color Silver (selected)",
   "identity": "match",
   "identity_note": "Opens on Silver; Dark Blue is sold out, Carbon Gray available.",
   "price": 99.99,
   "list_price": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Order by Dec 14 For delivery by Dec 24.",
    "Free shipping Orders over $99",
    "Ships to US & Canada only",
    "Order within 9d 05h 10m for delivery by Christmas"
   ],
   "ships_by": "delivery by Dec 24 if ordered by Dec 14",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page 'Regular price $99.99', button 'Add to cart $99.99'. Clean curl cart (Silver): 99.99, discounts [], total 99.99 USD. us.amazfit.com store.",
   "read_at": "2026-12-05T23:47Z"
  },
  {
   "slug": "allpowers-s2000-pro-1451wh",
   "page_product": "ALLPOWERS S2000 Pro Portable Power Station | 2400W 1451Wh (single default variant, SKU S2000-PLUS-US)",
   "identity": "match",
   "identity_note": "Single-variant page; the 1,451 Wh / 2,400 W model. Recommended add-on solar panels on the page are pre-order; the power station itself is not.",
   "price": 664.05,
   "list_price": 1399.0,
   "auto_discounts": [
    {
     "discount": "Welcome Offer – 5% Off Your First Order (-$33.20, cart total $630.85)",
     "condition": "first order only; not counted in price"
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Local delivery, 3-5 days delivery"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "Page 'Sale price $664.05 USD / Regular price $1,399.00 USD / Save 53%'. Clean curl cart: 664.05, first-order 5% welcome discount 33.20, total 630.85. variant available=true.",
   "read_at": "2026-12-05T23:48Z"
  },
  {
   "slug": "8849-tank-pad-5g-rugged-tablet-with-projector-amazon",
   "page_product": "Amazon bot-check page (no product shown)",
   "identity": "blocked",
   "identity_note": "Amazon returned its 'Click the button below to continue shopping' interstitial (bot check) on every read of /dp/B0FBFKTFLM; not solved, not bypassed.",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "bot check: Amazon interstitial 'Click the button below to continue shopping' with a Continue shopping button, no product content; all fields null.",
   "read_at": "2026-12-05T23:50Z"
  }
 ]
}
```
