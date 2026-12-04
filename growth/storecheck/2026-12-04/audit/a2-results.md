# Audit a2 — 2026-12-04 (store reads 18:42–19:02 UTC)

Auditor a2, 7 pages. Live pages fetched with curl at 18:42 UTC. Stores read directly: Shopify `<handle>.js` plus the rendered page, checkouts through cart permalinks (no checkout step taken), Amazon untagged `/dp/<ASIN>`. Stores that refuse curl (iallpowers.com, lumarysmart.com, us.ugreen.com, growattportable.com, sungoldpower.com, hqsolarpower.com, FOSSiBOT, AFERIY, ECO-WORTHY, OUPES, Jackery, Amazon) were read in background tabs of the agent's Chrome (9222), one at a time, each closed. `/go/` links were checked with the link-check bot user agent only (302 + Location, never followed).

Counting rule: one claim = one distinct fact (product × attribute × seller) per page; when the same fact is repeated (header, table, prose, Sources) it is counted once and every place is listed. Each distinct link is counted once per page.

Totals: 151 claims checked, 137 correct, 11 wrong, 3 internally inconsistent, 0 could not verify, 0 pick problems.

---

## 1. best-solar-generator-kit-under-1000-for-home-backup

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | P1800 + 600 W $798 on iallpowers.com | header, short answer, table, use table, Sources | $798.00, variant "P1800 + 1x SP039" (18:44) | correct |
| 2 | compare-at $1,059.98 | Sources | $1,059.98 | correct |
| 3 | 5% off a first order by itself ($758.10), which a code replaces | header, table | checkout: "WELCOME OFFER – 5% OFF YOUR FIRST ORDER −$39.90", total $758.10; with a code the welcome offer is gone (18:45) | correct |
| 4 | $718.20 through this link (DEALECTRIC10) | header, table, use table | checkout: DEALECTRIC10 −$79.80, $718.20 (18:45) | correct |
| 5 | pre-order, ships Dec 7 | header, short answer, table, Sources | "PRE-ORDER … SP-039 · Estimated dispatch: from Dec 7, 2026" | correct |
| 6 | /go/allpowers-p1800-600w-solar-kit | header, table, use table | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=/products/…with-600w-solar-panel = offers.json merchant_url; page is the 600 W kit | correct |
| 7 | name link /allpowers-p1800-600w-solar-kit | table | 200, right product | correct |
| 8 | P1800 + SP037 400 W $698 | table, use table, Sources | $698.00, "P1800 + 1x SP037" (18:44) | correct |
| 9 | 400 W kit pre-order, ships Dec 7 | table, alt line, Sources | "PRE-ORDER … SP-037 · Estimated dispatch: from Dec 7, 2026" | correct |
| 10 | 400 W kit first-order $663.10, $628.20 through link | table, alt line, use table | 698 × 0.95 = 663.10; × 0.90 = 628.20 (code verified on the 600 W kit) | correct |
| 11 | "Same idea for $100 less" | use table | 798 − 698 = 100 | correct |
| 12 | /go/allpowers-p1800-sp037-solar-kit | table, alt line, use table | 302 → …with-400w-solar-panel = merchant_url | correct |
| 13 | name link /allpowers-p1800-sp037-solar-kit | table | 200 | correct |
| 14 | P1800 + 200 W $638, not labelled pre-order ("ships now") | table, alt line, Sources | $638.00, "P1800 + 1x SF200", no pre-order label, Add to cart (18:44) | correct |
| 15 | 200 W kit $606.10 first order, $574.20 through link | table, alt line | 638 × 0.95 = 606.10; × 0.90 = 574.20 | correct |
| 16 | /go/allpowers-p1800-sf200-solar-kit | table, alt line | 302 → …with-200w-solar-panel = merchant_url; default variant is 1x SF200 | correct |
| 17 | name link /allpowers-p1800-sf200-solar-kit | table | 200 | correct |
| 18 | BLUETTI AC180 + 200 W $769 on bluettipower.com | table, use table, prose, Sources | variant 45427542491355 "AC180+200W Solar" $769.00 (18:45) | correct |
| 19 | compare-at $899 | Sources | $899.00 | correct |
| 20 | pre-order: AC180 ships from Dec 24, 200 W panel from Jan 20 | table, alt line, use table, Sources | "AC180 ships from 12.24. 200W and 350W Solar Panel ships from 1.20." (18:46) | correct |
| 21 | $730.55 through this link | table, use table | 769 × 0.95; DEALECTRIC took 5% in BLUETTI's checkout at 18:48 (RV kit) | correct |
| 22 | /go/bluetti-ac180-200w-solar-kit | table, use table | 302 → Awin → bluettipower.com/cart/45427542491355:1?discount=DEALECTRIC (the kit's variant) | correct |
| 23 | name link /bluetti-ac180-200w-solar-kit | table | 200 | correct |
| 24 | same bundle $999 on the solar-generator-ac180 listing | prose, Sources | variant "AC180+200W Solar" $999.00 | correct |
| 25 | alt line under AC180 row: panel ships Jan 20; P1800 + SP037 ships sooner (Dec 7), $628.20 | table | as rows 9, 10, 20; line sits under its row | correct |
| 26 | BLUETTI Elite 100 V2 + 200 W $699 | table, Sources | $699.00 (was $729.00) (18:45, 18:47) | correct |
| 27 | "$729 … (read 2026-11-14)" earlier price | Sources | compare-at $729.00 | correct |
| 28 | pre-order: station late December, 200 W panel Jan 19 | table, alt line, use table, Sources | "expected to begin shipping in late December for orders placed on or after Nov. 19"; "*200W panel ships from 1.19" (18:47) | correct |
| 29 | $664.05 through this link | table | 699 × 0.95 | correct |
| 30 | /go/bluetti-elite-100-v2-200w-solar-kit | table | 302 → cart/47048301347035:1?discount=DEALECTRIC (variant "Elite 100 V2 + 200W") | correct |
| 31 | name link /bluetti-elite-100-v2-200w-solar-kit | table | 200 | correct |
| 32 | alt line under Elite row: panel ships Jan 19; P1800 + SF200 ships now, $574.20 | table | as rows 14, 15, 28 | correct |
| 33 | Anker store: S2000 $999.99, $649.99 Black Friday price ended | prose, Sources | $999.99 (18:52) | correct |
| 34 | Anker store: orders since Nov. 26 ship within 7–13 weeks | prose, Sources | "Orders placed on or after Nov. 26 will ship within 7-13 weeks." | correct |
| 35 | Amazon S2000 $749.99, AnkerDirect, FREE delivery Friday, January 8, 2027 | prose, Sources | B0GY4TQ2P8: $749.99, Shipper / Seller AnkerDirect, "FREE delivery Friday, January 8" (18:57) | correct |
| 36 | Amazon link /dp/B0GY4TQ2P8 | Sources | lands on same ASIN, "Anker SOLIX S2000 Portable Power Station, 2,010Wh, 1,500W" | correct |
| 37 | price per sustained watt ($12.1, $15.8, $28.9, $34.9, $31.7; "$798 ÷ 66 W = $12", "$769 ÷ 22 W = $35") | table, prose | recomputed from the verified prices | correct |

No findings. Pick (P1800 + 600 W) can be ordered (pre-order) and matches the short answer.

---

## 2. lumary-discount-codes

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | No working code; BF20 rejected | lead, "Codes that did not work" | cart with ?discount=BF20: code not applied; total identical to a cart with no code (18:54) | correct |
| 2 | Black Friday sale: $150 off $1,299+, $200 off $1,699+, $300 off $1,999+ automatic; up to 35% off recessed, landscape and fan lights; still on | BF paragraph | banner "Spend $1,299+ Save $150 — Auto-Applied …"; /pages/black-friday-sale-2026 still live with 35% items (18:53) | correct |
| 3 | RGBAI Gimbal Pro 4-pack $149.99 | table | variant "4 pcs" $149.99, Add to cart (18:53) | correct (listed) |
| 4 | same row: "no code applies", After code $149.99; "Our Lumary prices below are the verified store prices" | table, lead | checkout takes an automatic "18% OFF (−$26.99)": $123.00 with no code entered (18:54) | wrong |
| 5 | /go/lumary-rgbai-gimbal-pro-4-inch-4-pack | table | 302 → CJ → …9w-780lm?variant=47796702150861 = merchant_url; variant is "4 pcs" | correct |
| 6 | name link /lumary-rgbai-gimbal-pro-4-inch-4-pack | table | 200 | correct |
| 7 | RGB Gimbal Ultra 4-pack $169.99 | table | variant "4pcs" $169.99, Add to cart (18:53) | correct (listed) |
| 8 | same row: After code $169.99 | table | checkout takes an automatic "30%OFF (−$50.99)": $119.00 (18:54) | wrong |
| 9 | /go/lumary-rgb-gimbal-ultra-4-inch-4-pack | table | 302 → …ultra-4-inch?variant=47824100950221 = merchant_url; "4pcs" | correct |
| 10 | name link /lumary-rgb-gimbal-ultra-4-inch-4-pack | table | 200 | correct |
| 11 | Wi-Fi Gimbal 4-pack $129.99 (sold out; last listed price) | table | $129.99 (was $144.99), "SOLD OUT" button disabled (18:53) | correct |
| 12 | /go/lumary-wifi-gimbal-4-inch-9w-4-pack | table | 302 → …recessed-light-4-inch-9w = merchant_url; page says sold out | correct |
| 13 | name link /lumary-wifi-gimbal-4-inch-9w-4-pack | table | 200 | correct |

### Findings
**2-A (wrong) — after-code price, RGBAI Gimbal Pro 4-pack.** Table row: `$149.99 | no code applies | – | $149.99`, and the lead: "Our Lumary prices below are the verified store prices." Store: listing shows $149.99, but Lumary's checkout applies an automatic discount labelled "18% OFF (−$26.99)" with no code entered; subtotal $123.00 (https://www.lumarysmart.com/cart/47796702150861:1, read 18:54 UTC; same with BF20 and with a nonsense code, so it is not a code). The product page itself does not show the lower price. Fix: "$149.99 listed; Lumary's checkout takes 18% off by itself, $123.00 (2026-12-04); no code applies".

**2-B (wrong) — after-code price, RGB Gimbal Ultra 4-pack.** Table row: `$169.99 | no code applies | – | $169.99`. Store: checkout applies an automatic "30%OFF (−$50.99)"; subtotal $119.00 (https://www.lumarysmart.com/cart/47824100950221:1, 18:54 UTC). Fix: "$169.99 listed; Lumary's checkout takes 30% off by itself, $119.00 (2026-12-04); no code applies".

---

## 3. allpowers-p1800-600w-solar-kit

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | $798 on iallpowers.com (verified 2026-12-04) | title line, code block | $798.00 (18:44) | correct |
| 2 | "$798 … (2026-11-14, compare-at $1,059.98)" | summary | $798.00 / $1,059.98 | correct |
| 3 | DEALECTRIC10: 10% off, saves $79.80, $718.20 | title, lead, code block | checkout: DEALECTRIC10 −$79.80, total $718.20 (18:45) | correct |
| 4 | ALLPOWERS26: 10% off, $79.80 off, $718.20 (checked 2026-12-04) | code block | checkout: ALLPOWERS26 −$79.80, $718.20 (18:45). Expiry 2026-12-30 is not shown by the store | correct |
| 5 | checkout usually takes one code per order | code block | the code replaced the automatic welcome offer; one discount line | correct |
| 6 | pre-order; dispatches from Dec 7, 2026 (600 W panel) | stock line, caveat 1 | "PRE-ORDER … SP-039 · Estimated dispatch: from Dec 7, 2026" | correct |
| 7 | "a kit ordered now will not ship before Dec 7, 2026" | caveat 3 | as above | correct |
| 8 | /go/allpowers-p1800-600w-solar-kit opens the kit page with the code applied | lead, Buy line, button | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=/products/…600w… = merchant_url; the same store URL pattern (R2500) landed on its product page with cookie discount_code=DEALECTRIC10 (19:00) | correct |

No findings.

---

## 4. tenergy-tn480u-combo-8-aa-8-aaa-premium-pro

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | $47.99 on Amazon (checked 2026-12-04) | title, Price line | B0CBQQJ5J3: $47.99 (18:57) | correct |
| 2 | Sold on Amazon.com; orderable | heading | Add to cart; ships from Amazon, sold by Tenergy Corporation; FREE delivery December 11–17 | correct |
| 3 | Discount code: none; any Amazon coupon shows on the listing | code line | no coupon shown on the listing | correct |
| 4 | Amazon link /dp/B0CBQQJ5J3 | Buy line, button | lands on B0CBQQJ5J3 "Tenergy 16 Pack 8 AA 8 AAA NiMH Rechargeable Batteries TN480U 8 Bay Charger", Size AA+AAA, 16 Count Premium PRO | correct |
| 5 | "such as the Amazon Basics 12 W (2.4 A) charger in this kit" | caveat 1 | there is no kit and no Amazon Basics charger on this page | wrong (structure) |

### Findings
**4-A (wrong, structure).** Caveat: "No wall adapter in the box: needs a USB supply of at least 5 V 2 A, such as the Amazon Basics 12 W (2.4 A) charger in this kit." The page is a single product page; nothing on it is a kit and no Amazon Basics charger appears or is linked (the sentence reads as carried over from the battery-kit comparison page). Read 18:42 UTC. Fix: "No wall adapter in the box: needs a USB supply of at least 5 V 2 A." (or name and link the charger).

---

## 5. off-grid-solar-system-for-rv-kits

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Full-timers kit $5,298 on bluettipower.com | header, table, trips table | RV kit 6 × 100W $4,999.00 + B1210 $299.00 = $5,298.00 (18:45) | correct |
| 2 | $5,033.10 through this link, both in the cart, discount applied (tested 2026-12-04) | header, table, trips table | checkout: both items, DEALECTRIC −$249.95 and −$14.95, subtotal $5,033.10 (18:48) | correct |
| 3 | /go/kit-bluetti-rv5-6x100w-b1210 | header, table, trips table | 302 → Awin → cart/47637308670171:1,47618465923291:1?discount=DEALECTRIC (the two right variants; kits have no offers.json record) | correct |
| 4 | name link /bluetti-5kwh-rv-kit-6x100w | table | 200 | correct |
| 5 | name link /bluetti-b1210-12v-100ah | table | 200 | correct |
| 6 | 5kWh RV Kit + 6 × 100W $4,999 (read 2026-12-01) | Sources | $4,999.00 | correct |
| 7 | B1210 $299 | Sources | $299.00, Buy Now active | correct |
| 8 | Weekenders kit "$1,558.79 on bluettipower.com, 2026-11-29" | table, trips table | bundle $1,499.00 + cable $29.00 = $1,528.00; cable sold out (18:45) | wrong |
| 9 | "$1,451.60 through this link … opens BLUETTI's checkout with both in the cart and the discount applied; tested 2026-11-29" | table, trips table | checkout holds only the bundle: "Out of stock — Solar Charging Cable (20A MC4 to XT60) SOLD OUT", removed; $1,499.00 − $74.95 = $1,424.05 (18:48) | wrong |
| 10 | name link /bluetti-elite-200-v2-2x200w-solar-kit | table | 200 | correct |
| 11 | name link /bluetti-solar-charging-cable-mc4-xt60-20a | table | 200 | correct |
| 12 | 200 W panel set ships Jan 19 (read 2026-12-03), so the kit ships then | alt line, trips table | "*200W panel ships from 1.19"; station "expected to ship in early January" (18:47) | correct |
| 13 | BLUETTI MC4-to-XT60 cable $29, sold out since 2026-11-30 | alt line, trips table, wiring prose, Sources | $29.00, "Out of Stock" (18:49) | correct |
| 14 | Elite 200 V2 + 2 × 200W bundle $1,499 | Sources | $1,499.00 | correct |
| 15 | Growatt INFINITY 2000 PRO + 3 × 200 W kit $1,349, ships now | alt line, trips table | variant "+ 3*200W Solar Panel" $1,349.00, ADD TO CART, no ship notice; checkout $1,349.00 (18:50, 19:01) | correct |
| 16 | /go/growatt-infinity-2000-pro-3x200w-solar-kit | alt line | 302 → Awin → …?variant=46405190582459 = merchant_url; that variant is the 3 × 200 W kit | correct |
| 17 | "listed under this kit in the table above"; "see the wiring notes below" | trips table | both true on the page | correct |
| 18 | Bateria Power MC4-to-XT60 cable $22.99 on Amazon (checked 2026-12-04), ships now | alt line | B0BPH1DGGY $22.99, In Stock, Bateria Power store, sold by Jiusheng Direct, ships from Amazon (18:58) | correct |
| 19 | Amazon link /dp/B0BPH1DGGY | alt line | lands on the same ASIN, 10 FT | correct |
| 20 | Sun Gold Power SGK-PRO3 "$2,111 (Sun Gold Power, 2026-11-21; sale, regular $3,248)"; "$2,111 (2026-11-13)" | table, Sources | 2 × 100 Ah variant $2,346.00, regular $3,128.00; checkout $2,346.00 (18:50, 18:51). 2 × 200 Ah: $2,934.00 | wrong |
| 21 | Sun Gold Power link (name and Buy cell, same URL) | table | right product, Add to cart | correct |
| 22 | HQST kit $884.99, regular $1,609.93 | table | $884.99 / $1,609.93 (18:50). Checkout takes an automatic "SPEND $400, GET 7% OFF": $823.05 (19:02) | correct (listed) |
| 23 | HQST kit "backordered" | table | "Ships within 2–5 business days"; Add to Cart and Buy Now active; no backorder notice (18:51) | wrong |
| 24 | HQST link | table | right product | correct |
| 25 | BLUETTI Y-branch pair $39, "out of stock on 2026-11-13" | wiring prose, Sources | $39.00, Add to cart active, available (18:49) | wrong (stale) |

### Findings
**5-A (wrong) — Weekenders kit list price.** Table row "Weekenders, no install": "$1,558.79 on bluettipower.com, 2026-11-29"; trips table: "The kit: Weekenders, no install (BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit + BLUETTI Solar Charging Cable): $1,558.79 on bluettipower.com". Store: Elite 200 V2 + 2*200W Solar $1,499.00 (https://www.bluettipower.com/products/elite-200-v2-2-sp200l) plus Solar Charging Cable $29.00 (https://www.bluettipower.com/products/apex300-solar-charging-cable, sold out) = $1,528.00; read 18:45 UTC. The page's own after-link figure ($1,451.60 = 95% of $1,528) does not match $1,558.79 either. Fix: "$1,528 on bluettipower.com ($1,499 bundle + $29 cable; the cable is sold out)".

**5-B (wrong) — Weekenders kit link price and cart contents.** Same two places: "$1,451.60 through this link", "opens BLUETTI's checkout with both in the cart and the discount applied; tested 2026-11-29" / "which opens BLUETTI's checkout with both in the cart and the discount already applied (tested 2026-11-29)". Store: the link's cart URL (bluettipower.com/cart/46252055363803:1,47351650091227:1?discount=DEALECTRIC) opens a checkout with only the bundle; BLUETTI shows "Out of stock … Solar Charging Cable (20A MC4 to XT60) SOLD OUT" and removes it; DEALECTRIC −$74.95, subtotal $1,424.05; read 18:48 UTC. Fix: "$1,499 on bluettipower.com, $1,424.05 through this link, which opens BLUETTI's checkout with the Elite 200 V2 + 2 × 200 W bundle and the discount applied; BLUETTI's cable is sold out and is not added (tested 2026-12-04)".

**5-C (wrong) — Sun Gold Power price.** Table row: "$2,111 (Sun Gold Power, 2026-11-21; sale, regular $3,248)"; Sources: "SGK-PRO3 contents and $2,111 (2026-11-13)". Store: $2,346.00, regular $3,128.00 ("SAVE $782.00"), 2X 100AH Lithium Battery variant; checkout $2,346.00; https://sungoldpower.com/products/off-grid-solar-kit-3000w-inverter-12vdc-120v-output-lifepo4-battery-600-watt-solar-back-up-sgk-pro3; read 18:50–18:51 UTC. Fix: "$2,346 (Sun Gold Power, 2026-12-04; sale, regular $3,128; with 2 × 100 Ah)".

**5-D (wrong) — HQST stock.** Table row: "$884.99 (maker, 2026-11-21; backordered, regular $1,609.93)". Store: "Ships within 2–5 business days", "Estimated delivery time: 2–5 business days", Add to Cart active, no backorder notice; https://www.hqsolarpower.com/products/400w-12v-rv-solar-kit-with-200ah-lifepo4-battery; read 18:51 UTC. Price is still $884.99 / $1,609.93; the checkout additionally takes an automatic "SPEND $400, GET 7% OFF", $823.05 (19:02 UTC). Fix: "$884.99 (maker, 2026-12-04; ships within 2–5 business days, regular $1,609.93; HQST's checkout takes 7% off by itself, $823.05)".

**5-E (wrong, stale dated claim) — Y-branch stock.** Prose: "BLUETTI's own $39 Y-branch pair was out of stock on 2026-11-13. Plan on MC4 parallel connectors rated above 18.3 A."; Sources: "BLUETTI MC4 Y-branch parallel pair: $39, 30 A, out of stock on 2026-11-13". Store: $39.00, Add to cart and Buy Now active, variant available; https://www.bluettipower.com/products/mc4-solar-y-branch-parallel-cable; read 18:49 UTC. Fix: "BLUETTI's own $39 Y-branch pair (30 A) was in stock on 2026-12-04; one pair joins two panels, so six panels in parallel need more than one pair or a 6-to-1 combiner rated above 18.3 A."

---

## 6. best-travel-charging-kit

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Laptop and phone kit $109.31 on us.ugreen.com (2026-12-04) | header, table, kit paragraph | checkout: $39.98 + $69.33 = $109.31 (18:56) | correct |
| 2 | /go/kit-laptop-phone-72wh opens checkout with both in the cart | header, table, kit paragraph | 302 → CJ → us.ugreen.com/cart/40083912261694:1,41186113880126:1; both items in checkout | correct |
| 3 | name link /ugreen-nexode-100w-4-port-gan-charger | table | 200 | correct |
| 4 | name link /ugreen-nexode-20000mah-100w-power-bank-cable-2-pack-bundle | table | 200 | correct |
| 5 | Bigger laptop kit $136.94 (2026-12-03) | table, kit paragraph | checkout: $53.78 + $83.16 = $136.94 (18:56) | correct |
| 6 | /go/kit-big-laptop-90wh | table, kit paragraph | 302 → cart/40324096196670:1,43272255602750:1; both in checkout | correct |
| 7 | name link /ugreen-nexode-100w-charger-100w-cable-2-pack-bundle | table | 200 | correct |
| 8 | name link /ugreen-145w-power-bank-240w-cable-bundle | table | 200 | correct |
| 9 | UK and Europe kit $109.22 (2026-12-04) | table, kit paragraph | checkout: $39.89 + $69.33 = $109.22 (18:57) | correct |
| 10 | /go/kit-uk-eu-65w | table, kit paragraph | 302 → cart/40362577657918:1,41186113880126:1; both in checkout | correct |
| 11 | name link /ugreen-nexode-65w-travel-charger-us-uk-eu | table | 200 | correct |
| 12 | 100W charger + two 100W cables bundle $53.78 | cart-cost prose, Sources | $53.78 (3.3 ft variant) (18:56) | correct |
| 13 | standalone 100W 4-port charger $54.99 (read 2026-11-29) | cart-cost prose, Sources | $39.98 (was $54.99) | wrong |
| 14 | 20,000 mAh bank + two 100W cables $69.33 | cart-cost prose, Sources | $69.33 | correct |
| 15 | bank alone $79.99; bundle is $10.66 less | cart-cost prose, Sources | $79.99; 79.99 − 69.33 = 10.66 | correct |
| 16 | 145W bank + 240W cable bundle $83.16 | not-recommended, Sources | $83.16 | correct |
| 17 | 145W bank + 100W cable 2-pack $84.99, "$1.83 more than the 240W-cable bundle" | not-recommended, Sources | $83.13; now $0.03 less than the $83.16 bundle | wrong |
| 18 | 65W travel charger $49.99 (2026-12-01) | cart-cost prose, Sources | $39.89 (was $49.99) | wrong |
| 19 | "$54.99 + $69.33 = $124.32"; "($124.32 against $136.94 on 2026-12-01)" | cart-cost prose, kit paragraph | $39.98 + $69.33 = $109.31, the figure the page's own header and table give | internally inconsistent |
| 20 | "$53.78 + $83.16 = $136.94" | cart-cost prose | as row 5 | correct |
| 21 | "$49.99 + $69.33 = $119.32" | cart-cost prose | $39.89 + $69.33 = $109.22, the figure the page's own table gives | internally inconsistent |
| 22 | "the lowest price of any kit with a 100 W wall charger" | kit paragraph | $109.31 against $136.94 (the third kit has a 65 W charger) | correct |

### Findings
**6-A (wrong, stale) — standalone 100W charger price.** Prose: "Cart cost (UGREEN US; prices read 2026-12-01, except the standalone 100W charger's $54.99, read 2026-11-29)"; Sources: "UGREEN Nexode 100W 4-port charger alone $54.99 (UGREEN US, 2026-11-29)". Store: $39.98 (regular $54.99), https://us.ugreen.com/products/100w-3c1a-gan-fast-charger, read 18:56 UTC. Fix: "$39.98 (UGREEN US, 2026-12-04; regular $54.99)".

**6-B (internally inconsistent) — kit 1 cart sum.** Prose: "$54.99 + $69.33 = $124.32"; kit paragraph: "for the lowest price of any kit with a 100 W wall charger ($124.32 against $136.94 on 2026-12-01)", in the same paragraph that opens with "$109.31 on us.ugreen.com (checked 2026-12-04)". Store checkout: $39.98 + $69.33 = $109.31 (18:56 UTC). Fix: "$39.98 + $69.33 = $109.31" and "($109.31 against $136.94 on 2026-12-04)".

**6-C (wrong, stale) — 65W travel charger price.** Sources: "UGREEN Nexode 65W 3-port travel charger with US/UK/EU plugs $49.99 (UGREEN US, 2026-12-01)"; prose sum uses $49.99. Store: $39.89 (regular $49.99), variant "65W Travel GaN Charger", https://us.ugreen.com/products/ugreen-65w-nexode-gan-usb-c-3-port-charger-with-us-uk-eu-plug-for-travel, read 18:56 UTC. Fix: "$39.89 (UGREEN US, 2026-12-04; regular $49.99)".

**6-D (internally inconsistent) — kit 3 cart sum.** Prose: "$49.99 + $69.33 = $119.32", while the table and kit paragraph say $109.22. Store checkout: $39.89 + $69.33 = $109.22 (18:57 UTC). Fix: "$39.89 + $69.33 = $109.22".

**6-E (wrong, stale) — 145W bank with 100W cables.** Not recommended: "The 145W 25,000 mAh bank in UGREEN's bundle with a 100W cable 2-pack: at $84.99 (read 2026-11-11) it costs $1.83 more than the 240W-cable bundle ($83.16, read 2026-12-01)"; Sources: "100W-cable bundle $84.99 (UGREEN US, 2026-11-11)". Store: $83.13 (regular $111.43), https://us.ugreen.com/products/ugreen-100w-25000mah-for-laptop-3-ports-power-bank-bundle, read 18:56 UTC; it is now $0.03 less than the 240W-cable bundle. Fix: "at $83.13 (2026-12-04) it costs about the same as the 240W-cable bundle ($83.16), and its 100W cables limit the 140 W port to 100 W."

---

## 7. best-2000wh-power-station-under-600

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | ALLPOWERS R2500 V2 $649 on iallpowers.com | header, short answer, table, prose, Sources | variant "R2500 v2" $649.00 (18:44) | correct |
| 2 | 5% first order by itself ($616.55) | header, table | 649 × 0.95 = 616.55; welcome offer seen in ALLPOWERS's checkout 18:45 | correct |
| 3 | $584.10 through this link (10% code), leaves $15.90 | header, short answer, table, use table, prose | 649 × 0.90 = 584.10; DEALECTRIC10 took 10% at 18:45; 600 − 584.10 = 15.90 | correct |
| 4 | pre-order, ships Dec 4 | header, short answer, table, prose, Sources | "PRE-ORDER … R2500 V2 · Estimated dispatch: from Dec 4, 2026" | correct |
| 5 | /go/allpowers-r2500-v2-1920wh | header, short answer, table, use table, prose | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=/products/…1920wh?variant=48261423005849 = merchant_url; lands on the R2500 V2 with the discount cookie set (19:00) | correct |
| 6 | name link /allpowers-r2500-v2-1920wh | table | 200 | correct |
| 7 | $0.304, $0.377, $0.419 per Wh | prose | 584.10/1,920; 584.10/1,550; 649/1,550 | correct |
| 8 | No station of 2,000 Wh or more on the page orderable for $600 or less; the R2500 V2 is the one station inside the budget | short answer, use table, prose | page's stations as read below; offers.json has no in-stock 1,900–2,400 Wh station under $600 besides the R2500 V2 | correct |
| 9 | FOSSiBOT US store: F2400 $599.00 (list $1,499.00), sold out, "Coming soon" | short answer, prose, price table, Sources | $599.00 / $1,499.00, "Sold out", button "COMING SOON" (18:51) | correct |
| 10 | FOSSiBOT global store: US version $669, sold out | prose, Sources | US Version $669.00, unavailable (18:51) | correct |
| 11 | F2400 row: "its Amazon listing now opens a pink F2400 sold by a third party (HK Hongli Tech) at $2,999" | table | B0H4W51ZMH redirects to B0C864NQN2 "Fossibot F2400 pink", $2,999.00, HK Hongli Tech, "Only 1 left in stock" (18:58) | correct |
| 12 | "its Amazon listing was sold out as well, with no offer from any seller" | short answer | as row 11: an offer exists at $2,999.00; contradicts the table row | internally inconsistent |
| 13 | Amazon link /dp/B0H4W51ZMH ("Amazon listing") | table | lands on sibling ASIN B0C864NQN2 (pink, third party), as the row itself says | correct (as described) |
| 14 | name link /fossibot-f2400-2048wh | table | 200 | correct |
| 15 | $0.292, $0.361, $0.396 per Wh at $599 | prose | 599/2,048; 599/1,659; 599/1,512 | correct |
| 16 | Dabbsson 2000L $659 on Amazon (checked 2026-12-04), in stock, shipped and sold by Dabbsson-US | short answer, use table, Sources | B0DTTVWHBG $659.00, Shipper / Seller Dabbsson-US, Add to cart, FREE delivery Dec 18; listing also shows "Save 5% at checkout" (≈$626.05) (18:58) | correct |
| 17 | "The closest in-stock 2,048 Wh option" | short answer | next: ECO-WORTHY $759, Growatt $799; offers.json has none cheaper in stock | correct |
| 18 | Amazon link /dp/B0DTTVWHBG | short answer, use table, Sources | same ASIN, DABBSSON 2000L 2048Wh | correct |
| 19 | Anker S2000 on Amazon: $749.99, AnkerDirect, FREE delivery Friday, January 8 | short answer, prose ×2, use table ×2 | B0GY4TQ2P8 $749.99, AnkerDirect, "FREE delivery Friday, January 8" (18:57) | correct |
| 20 | Anker store $999.99 | table, prose | $999.99 (18:52) | correct |
| 21 | Anker store: orders since Nov. 26 ship within 7–13 weeks (late January to early March 2027) | table, prose, use table | "Orders placed on or after Nov. 26 will ship within 7-13 weeks."; 7 weeks = Jan 22, 13 weeks = Mar 5 | correct |
| 22 | $149.99 over budget, $0.373 and $0.395 per Wh, $399.99 over, "$250 cheaper" | prose | recomputed | correct |
| 23 | /go/anker-solix-s2000 | table | 302 → Rakuten → ankersolix.com/products/s2000-portable-power-station = merchant_url | correct |
| 24 | name link /anker-solix-s2000 | table | 200 | correct |
| 25 | Anker's F2000 URL now serves the C2000 Gen 2 | prose, Sources | redirects to /products/c2000-gen2 (19:00) | correct |
| 26 | Jackery Explorer 2000 v2 $999 on Amazon (checked 2026-12-04) | table | B0DFG2WDQH $999.00, In Stock, Amazon.com (18:58) | correct |
| 27 | Amazon link /dp/B0DFG2WDQH | table | same ASIN, Explorer 2000 v2 | correct |
| 28 | name link to jackery.com | table | right product | correct |
| 29 | Jackery store $999.00, in stock | prose, use table, price table, Sources | $999.00, Add to cart (18:52) | correct |
| 30 | BLUETTI Elite 200 V2 $949 | table, use table | $949.00 (18:45) | correct |
| 31 | BLUETTI expects orders since Nov. 17 to ship in early January | table, alt line, use table | "expected to ship in early January for orders placed on or after Nov. 17 (PST)" (18:46) | correct |
| 32 | $901.55 through this link | table, use table | 949 × 0.95 | correct |
| 33 | /go/bluetti-elite-200-v2 | table, use table | 302 → Awin → cart/46252054544603:1?discount=DEALECTRIC (the product's only variant) | correct |
| 34 | name link /bluetti-elite-200-v2 | table | 200 | correct |
| 35 | Growatt INFINITY 2000 PRO $799, in stock / ships now, $199 over | short answer, alt line, use table, price table, Sources | $799.00, ADD TO CART; checkout $799.00 (18:50, 19:01) | correct |
| 36 | /go/growatt-infinity-2000-pro | alt line, use table | 302 → Awin → …/growatt-infinity-2000-pro-portable-power-station = merchant_url; default variant is the station alone | correct |
| 37 | ECO-WORTHY PS2400 $759.00, in stock | short answer, price table, Sources | $759 (was $899), Add to cart (18:52) | correct |
| 38 | AFERIY Haven2400 P210 $699.00, sold out | price table, Sources | $699.00, "Sold out" (18:52) | correct |
| 39 | OUPES Mega 2 $1,499.00, sold out | price table, Sources | $1,499.00, "(Sold Out)" (18:52) | correct |
| 40 | "Over a $600 budget by" column ($99, $159, $199, $399, $899; F2400 inside by $1.00) | price table | recomputed | correct |
| 41 | DYNESS B0GYF47VK2 now opens a 256 Wh DYNESS model | not-recommended, Sources | redirects to B0G6CZSJR3, "DYNESS Portable Power Station 300W, 256Wh", $129.99 (18:58) | correct |

### Findings
**7-A (internally inconsistent) — F2400 on Amazon.** Short answer: "FOSSiBOT's US store lists it at $599.00 but sold out ("Coming soon"), and its Amazon listing was sold out as well, with no offer from any seller". Table row for the F2400 on the same page: "its Amazon listing now opens a pink F2400 sold by a third party (HK Hongli Tech) at $2,999 (read 2026-12-03)". Amazon now: /dp/B0H4W51ZMH redirects to B0C864NQN2 "Fossibot F2400 pink", $2,999.00, Shipper / Seller HK Hongli Tech, "Only 1 left in stock - order soon."; read 18:58 UTC. Fix (short answer): "…sold out ("Coming soon"), and its Amazon listing now opens a pink F2400 from a third-party seller at $2,999, far over the budget".

Pick (R2500 V2) can be ordered (pre-order) and matches the short answer.

---

## Other observations (outside the brief's claim kinds; not counted)
- lumary-discount-codes: "Cyber Monday: no Cyber Monday dates announced yet. The codes below are re-tested in Lumary's cart every morning" — Cyber Monday has passed, and the page lists no working code "below". Same page: "We tested 1 codes". The boilerplate says "each of the 317 products a code applies to" and then "209 of the 327 products with a code" (same sentence pair is in offers.json `usage`).
- allpowers-p1800-600w-solar-kit, caveat 2: "The kit listing says only 'the included 600W solar panel' and doesn't name the model … Check at checkout which panel ships." The listing's variant is now named "P1800 + 1x SP039" and its dispatch line reads "SP-039 · Estimated dispatch: from Dec 7, 2026", so the listing does name the panel.
- tenergy page: the Returns line quotes Tenergy's own store policy (RMA, restocking fee), while the only buy link is Amazon, whose listing shows "FREE refund/replacement until Jan 31, 2027".
- best-travel-charging-kit: three product names are cut off in the header, table and kit paragraphs: "UGREEN Nexode Power Bank 20", "UGREEN 145W 25", "UGREEN Nexode 65W 3-Port GaN Travel Charger with US" (cut at a comma or slash). UGREEN's site prints code 26XMAS (8% off $89+), which the page does not mention; not tested.
- best-2000wh page: short answer says the R2500 code was "cart-tested 2026-12-03", the table says "tested 2026-12-04".
- Agent Chrome: a direct visit to https://us.ugreen.com/products/100w-3c1a-gan-fast-charger landed on a URL carrying Impact affiliate parameters (utm_source=impact, irclickid=…, partner_name=AimRoas, afsrc=1). I did not type them; either UGREEN's site or something in that Chrome profile adds another affiliate's click to UGREEN visits. Worth a look, since it could overwrite attribution in tests run there.
- Cart tests left carts and one discount cookie in the agent's Chrome; I cleared the cart and discount cookies for the stores I touched (ALLPOWERS, BLUETTI, Lumary, UGREEN, Sun Gold Power, Growatt, HQST) at 19:02 UTC. All tabs I opened are closed.

```json
{"pages": [
  {"page": "best-solar-generator-kit-under-1000-for-home-backup", "checked": 37, "correct": 37, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "lumary-discount-codes", "checked": 13, "correct": 11, "wrong": 2, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "allpowers-p1800-600w-solar-kit", "checked": 8, "correct": 8, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "tenergy-tn480u-combo-8-aa-8-aaa-premium-pro", "checked": 5, "correct": 4, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "off-grid-solar-system-for-rv-kits", "checked": 25, "correct": 20, "wrong": 5, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "best-travel-charging-kit", "checked": 22, "correct": 17, "wrong": 3, "inconsistent": 2, "cnv": 0, "pick": 0},
  {"page": "best-2000wh-power-station-under-600", "checked": 41, "correct": 40, "wrong": 0, "inconsistent": 1, "cnv": 0, "pick": 0}
 ],
 "findings": [
  {"page": "lumary-discount-codes", "verdict": "wrong", "where": "table row, Lumary RGBAI Gimbal Smart Recessed Lighting 4 Inch Pro (After code column); lead paragraph", "quote": "Our Lumary prices below are the verified store prices.", "store": "Listed $149.99, but Lumary's checkout applies an automatic '18% OFF (-$26.99)' with no code: $123.00. https://www.lumarysmart.com/cart/47796702150861:1", "read_utc": "18:54", "fix": "$149.99 listed; Lumary's checkout takes 18% off by itself, $123.00 (2026-12-04); no code applies"},
  {"page": "lumary-discount-codes", "verdict": "wrong", "where": "table row, Lumary Smart RGB Gimbal Light Ultra 4 Inch (After code column)", "quote": "$169.99", "store": "Listed $169.99, but Lumary's checkout applies an automatic '30%OFF (-$50.99)' with no code: $119.00. https://www.lumarysmart.com/cart/47824100950221:1", "read_utc": "18:54", "fix": "$169.99 listed; Lumary's checkout takes 30% off by itself, $119.00 (2026-12-04); no code applies"},
  {"page": "tenergy-tn480u-combo-8-aa-8-aaa-premium-pro", "verdict": "wrong", "where": "caveats, first line (structure)", "quote": "such as the Amazon Basics 12 W (2.4 A) charger in this kit", "store": "The page is a single product page: no kit and no Amazon Basics charger appear on it or are linked from it.", "read_utc": "18:42", "fix": "No wall adapter in the box: needs a USB supply of at least 5 V 2 A."},
  {"page": "off-grid-solar-system-for-rv-kits", "verdict": "wrong", "where": "table row 'Weekenders, no install' (Price) and 'Your trips' table row 2", "quote": "$1,558.79 on bluettipower.com", "store": "Elite 200 V2+2*200W Solar $1,499.00 + Solar Charging Cable (20A MC4 to XT60) $29.00 (sold out) = $1,528.00, BLUETTI US. https://www.bluettipower.com/products/elite-200-v2-2-sp200l", "read_utc": "18:45", "fix": "$1,528 on bluettipower.com ($1,499 bundle + $29 cable; the cable is sold out)"},
  {"page": "off-grid-solar-system-for-rv-kits", "verdict": "wrong", "where": "table row 'Weekenders, no install' (Buy) and 'Your trips' table row 2", "quote": "opens BLUETTI's checkout with both in the cart and the discount applied; tested 2026-11-29", "store": "The link's cart URL opens a checkout with only the bundle; BLUETTI shows 'Out of stock ... Solar Charging Cable ( 20A MC4 to XT60 ) SOLD OUT' and removes it. DEALECTRIC -$74.95, subtotal $1,424.05 (not $1,451.60). https://www.bluettipower.com/cart/46252055363803:1,47351650091227:1?discount=DEALECTRIC", "read_utc": "18:48", "fix": "$1,424.05 through this link, which opens BLUETTI's checkout with the Elite 200 V2 + 2 x 200 W bundle and the discount applied; BLUETTI's cable is sold out and is not added (tested 2026-12-04)"},
  {"page": "off-grid-solar-system-for-rv-kits", "verdict": "wrong", "where": "table row Sun Gold Power SGK-PRO3 (Price); Sources line 'SGK-PRO3 contents and $2,111 (2026-11-13)'", "quote": "$2,111 (Sun Gold Power, 2026-11-21; sale, regular $3,248)", "store": "$2,346.00, regular $3,128.00 (2X 100AH variant); checkout $2,346.00. Sun Gold Power. https://sungoldpower.com/products/off-grid-solar-kit-3000w-inverter-12vdc-120v-output-lifepo4-battery-600-watt-solar-back-up-sgk-pro3", "read_utc": "18:50", "fix": "$2,346 (Sun Gold Power, 2026-12-04; sale, regular $3,128; with 2 x 100 Ah)"},
  {"page": "off-grid-solar-system-for-rv-kits", "verdict": "wrong", "where": "table row HQST 400W 12V RV Solar Kit (Price)", "quote": "$884.99 (maker, 2026-11-21; backordered, regular $1,609.93)", "store": "Not backordered: 'Ships within 2-5 business days', Add to Cart active. Price $884.99 / $1,609.93 unchanged; checkout takes an automatic 'SPEND $400, GET 7% OFF', $823.05. https://www.hqsolarpower.com/products/400w-12v-rv-solar-kit-with-200ah-lifepo4-battery", "read_utc": "18:51", "fix": "$884.99 (maker, 2026-12-04; ships within 2-5 business days, regular $1,609.93; HQST's checkout takes 7% off by itself, $823.05)"},
  {"page": "off-grid-solar-system-for-rv-kits", "verdict": "wrong", "where": "prose 'Wiring each kit's panels'; Sources line 'BLUETTI MC4 Y-branch parallel pair'", "quote": "BLUETTI's own $39 Y-branch pair was out of stock on 2026-11-13", "store": "$39.00, in stock: Add to cart and Buy Now active (dated claim of 2026-11-13 no longer holds). https://www.bluettipower.com/products/mc4-solar-y-branch-parallel-cable", "read_utc": "18:49", "fix": "BLUETTI's own $39 Y-branch pair (30 A) was in stock on 2026-12-04"},
  {"page": "best-travel-charging-kit", "verdict": "wrong", "where": "prose 'Cart cost'; Sources line 'UGREEN Nexode 100W 4-port charger alone'", "quote": "UGREEN Nexode 100W 4-port charger alone $54.99 (UGREEN US, 2026-11-29)", "store": "$39.98 (regular $54.99), UGREEN US (dated 2026-11-29 figure no longer holds). https://us.ugreen.com/products/100w-3c1a-gan-fast-charger", "read_utc": "18:56", "fix": "UGREEN Nexode 100W 4-port charger alone $39.98 (UGREEN US, 2026-12-04; regular $54.99)"},
  {"page": "best-travel-charging-kit", "verdict": "inconsistent", "where": "prose 'Cart cost' and the 'Laptop and phone traveler' kit paragraph", "quote": "$54.99 + $69.33 = $124.32", "store": "Checkout: $39.98 + $69.33 = $109.31, the figure the page's own header and table give; the kit paragraph says both '$109.31' and '($124.32 against $136.94 on 2026-12-01)'. https://us.ugreen.com/cart/40083912261694:1,41186113880126:1", "read_utc": "18:56", "fix": "$39.98 + $69.33 = $109.31; and '($109.31 against $136.94 on 2026-12-04)'"},
  {"page": "best-travel-charging-kit", "verdict": "wrong", "where": "Sources line 'UGREEN Nexode 65W 3-port travel charger'; prose 'Cart cost'", "quote": "UGREEN Nexode 65W 3-port travel charger with US/UK/EU plugs $49.99 (UGREEN US, 2026-12-01)", "store": "$39.89 (regular $49.99), variant '65W Travel GaN Charger', UGREEN US. https://us.ugreen.com/products/ugreen-65w-nexode-gan-usb-c-3-port-charger-with-us-uk-eu-plug-for-travel", "read_utc": "18:56", "fix": "UGREEN Nexode 65W 3-port travel charger with US/UK/EU plugs $39.89 (UGREEN US, 2026-12-04; regular $49.99)"},
  {"page": "best-travel-charging-kit", "verdict": "inconsistent", "where": "prose 'Cart cost'", "quote": "$49.99 + $69.33 = $119.32", "store": "Checkout: $39.89 + $69.33 = $109.22, the figure the page's own table gives for this kit. https://us.ugreen.com/cart/40362577657918:1,41186113880126:1", "read_utc": "18:57", "fix": "$39.89 + $69.33 = $109.22"},
  {"page": "best-travel-charging-kit", "verdict": "wrong", "where": "'Not recommended' paragraph; Sources line 'UGREEN 145W 25,000 mAh bank'", "quote": "at $84.99 (read 2026-11-11) it costs $1.83 more than the 240W-cable bundle ($83.16, read 2026-12-01)", "store": "$83.13 (regular $111.43), now $0.03 less than the $83.16 240W-cable bundle. UGREEN US. https://us.ugreen.com/products/ugreen-100w-25000mah-for-laptop-3-ports-power-bank-bundle", "read_utc": "18:56", "fix": "at $83.13 (2026-12-04) it costs about the same as the 240W-cable bundle ($83.16), and its 100W cables limit the 140 W port to 100 W"},
  {"page": "best-2000wh-power-station-under-600", "verdict": "inconsistent", "where": "short answer", "quote": "its Amazon listing was sold out as well, with no offer from any seller", "store": "Contradicts the page's own F2400 table row. Amazon /dp/B0H4W51ZMH redirects to B0C864NQN2 'Fossibot F2400 pink', $2,999.00, Shipper / Seller HK Hongli Tech, 'Only 1 left in stock'. https://www.amazon.com/dp/B0H4W51ZMH", "read_utc": "18:58", "fix": "its Amazon listing now opens a pink F2400 from a third-party seller at $2,999, far over the budget"}
 ]}
```
