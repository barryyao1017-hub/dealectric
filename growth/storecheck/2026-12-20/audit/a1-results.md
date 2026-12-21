# Blind audit a1, 2026-12-21 (reads 04:21 to 04:34 UTC)

Method: pages fetched with curl. Shopify stores and Amazon were read in Agent Chrome background tabs (curl got 429 from every Shopify store). Amazon was read untagged. /go/ links were checked with the linkcheck-bot curl only, never followed. Cart tests ran in an isolated browser context with no checkout. Codes tested: BLUETTI DEALECTRIC and Zowietek YK8SNYCD. ALLPOWERS DEALECTRIC12 and its 5% Welcome Offer could not be tested because the R3500 is sold out and cannot be added to a cart.

## qnap-ts-873a-8g
| Claim | Where | Store now | Verdict |
|---|---|---|---|
| $1,419.99 on Amazon (checked 2026-12-19) | header/title/price line | $1,419.99, sold by Amazon.com, B0GN4WFV67 "QNAP TS-873A-8G 8 Bay NAS" | correct |
| In stock on Amazon | stock line | In Stock | correct |
| Buy link amazon.com/dp/B0GN4WFV67 | buy | lands on the same ASIN, TS-873A-8G | correct |

No findings.

## best-3000w-power-station
| Claim | Where | Store now | Verdict |
|---|---|---|---|
| R3500 $1,139.05 at ALLPOWERS's checkout (Welcome Offer 5%) | header Pick | sold out, so it cannot be carted | cnv |
| R3500 $1,199 on iallpowers.com | header Pick | $1,199.00 (reg $2,099), sold out | correct |
| /go/allpowers-r3500-3168wh | header, table, prose | 302 → CJ → iallpowers.com/discount/DEALECTRIC12?redirect=/products/allpowers-r3500-… = merchant_url | correct |
| Dabbsson 3000L $969 at Dabbsson | short answer | $1,069.00 (reg $1,799) at dabbsson.com | wrong |
| Dabbsson 3000L Available | table | available | correct |
| Dabbsson 3000L $969 (maker, 2026-11-27) | table | $1,069.00 | wrong |
| Dabbsson name link and "Dabbsson's page" link | table | the 3000L product page | correct |
| R3500 Sold out (Dec 18) | table | Sold out | correct |
| R3500 $1,199 last listed | table | $1,199.00 | correct |
| R3500 5% first order $1,139.05 (2026-12-20) | table | cannot be carted (sold out) | cnv |
| DELTA 3 Max Plus Available (EcoFlow, Nov 27) | table | "Available to Order Again in Early January", every variant unavailable | wrong |
| DELTA 3 Max Plus $1,149 (maker, 2026-11-27) | table | $1,199.00 (cmp $1,599) | wrong |
| DELTA 3 Max Plus name and page links | table | the DELTA 3 Max Plus page | correct |
| Mango Power E Sold out | table | SOLD OUT | correct |
| Mango Power E $1,499 last listed | table, prose, sources | $1,499.00 | correct |
| /go/mango-power-e-3533wh | table, prose | 302 → Awin → mangopower.com/products/mango-power-e-… = merchant_url | correct |
| Pecron F3000LFP sold out | table | every variant unavailable, OUT OF STOCK | correct |
| Pecron $899 last listed, without cart | table, prose | Without Cart $899.00 | correct |
| Pecron link | table | the F3000LFP page | correct |
| Apex 200 $1,399 on bluettipower.com | table, prose | US$1,399.00 | correct |
| Apex 200 $1,329.05 with DEALECTRIC (saves $69.95) | table, prose | checkout shows DEALECTRIC (-$69.95), $1,329.05 | correct |
| Apex 200 ships early March 2027 | table, prose, not recommended | "Orders placed on or after Dec. 14 (PST): Ships starting early March" | correct |
| /go/bluetti-apex-200 | table, prose | 302 → Awin → bluettipower.com/cart/50933675655387:1?discount=DEALECTRIC (Apex 200 alone) | correct |
| Alternative: Dabbsson 3000L $1,069 on Amazon | alternative line | $1,069.00, seller Dabbsson-US, B0F2TKY83D | correct |
| Alternative: ships now | alternative line | In Stock | correct |
| Alternative Amazon link B0F2TKY83D | alternative line | the DABBSSON 3000L, same ASIN | correct |
| Mango Christmas Sale UP TO 70%OFF, no end date | sales line | banner "UP TO 70%OFF … Christmas Sale", no date | correct |
| DELTA 3 Max $949, ships now | prose, sources | $949 (cmp $1,199), available | correct |
| /go/ecoflow-delta-3-max-3 | prose | 302 → impact → us.ecoflow.com …delta-3-max…?variant=55917251526729 = merchant_url (base unit) | correct |
| Cost/Wh Dabbsson $0.32 | prose | $1,069 ÷ 3,072 = $0.35 | wrong |
| Cost/Wh EcoFlow $0.56 | prose | $1,199 ÷ 2,048 = $0.59 | wrong |
| Cost/Wh Pecron $0.29 | prose | $899 ÷ 3,072 = $0.29 | correct |
| R3500 sold out, last listed $1,199 | prose | as stated | correct |
| DEALECTRIC12 to $1,055.12 ($143.88 off) | prose | cannot be carted (sold out) | cnv |
| "The Dabbsson 3000L and EcoFlow DELTA 3 Max Plus were available on Nov 27" | prose | Max Plus cannot be ordered | wrong |
| Use table: Dabbsson $969 | use table | $1,069 | wrong |
| Use table, Mango row: "available for $969 at Dabbsson" | use table | $1,069 | wrong |
| Use table: Pecron sold out / Apex prices | use table | as stated | correct |
| Anker F3000 sold out | prose | "temporarily out of stock" | correct |
| Anker F3000 "3 to 7 week ship notice" | prose | no ship notice; "temporarily out of stock … Notify Me" | wrong |
| Anker F3000 $1,899.99 (Dec 3) | prose, sources | no price shown while sold out | cnv |
| /go/anker-solix-f3000 | prose | 302 → Rakuten → ankersolix.com/products/f3000 = merchant_url | correct |
| Sources: Dabbsson $969 | sources | $1,069 | wrong |
| Sources: DELTA 3 Max Plus $1,149, available | sources | $1,199, not orderable until early January | wrong |
| Sources: Anker sold out, ships in 3 to 7 weeks | sources | no ship notice | wrong |
| Sources: ALLPOWERS $1,139.05 at checkout (12-07) | sources | sold out, cannot be carted | cnv |
| Sources: ALLPOWERS sold out / Pecron / BLUETTI / Mango / DELTA 3 Max lines | sources | as stated | correct (5) |

Pick problems:
- The header Pick names the ALLPOWERS R3500. It is sold out at ALLPOWERS, the only seller the page links for it.
- The header Pick (ALLPOWERS R3500) names a different product than the short answer (Dabbsson 3000L).

### Findings (best-3000w-power-station)
1. **wrong**, short answer: "$969 at Dabbsson on Nov 27". dabbsson.com shows the 3000L (station alone) at $1,069.00 (regular $1,799), in stock; Amazon also $1,069. Read 04:25. Fix: "$1,069 at Dabbsson (read 2026-12-21)".
2. **wrong**, table Dabbsson row: "$969 (maker, 2026-11-27)". Store: $1,069.00. Fix: "$1,069 (maker, 2026-12-21)".
3. **wrong**, table EcoFlow DELTA 3 Max Plus row: "Available (EcoFlow, Nov 27)". us.ecoflow.com: "DELTA 3 Max Plus: previous orders have been shipped. Available to Order Again in Early January"; every variant is unavailable. Read 04:23. Fix: "Not orderable; EcoFlow says available to order again in early January (read 2026-12-21)".
4. **wrong**, table DELTA 3 Max Plus price: "$1,149 (maker, 2026-11-27)". Store: base variant $1,199.00 (compare-at $1,599), unavailable. Fix: "$1,199 (last listed; not orderable until early January)".
5. **wrong**, prose: "Cost per watt-hour. Dabbsson $969 ÷ 3,072 Wh = $0.32". Fix: "$1,069 ÷ 3,072 Wh = $0.35".
6. **wrong**, prose: "EcoFlow $1,149 ÷ 2,048 Wh = $0.56". Fix: "$1,199 ÷ 2,048 Wh = $0.59 (not orderable now)".
7. **wrong**, prose: "The Dabbsson 3000L and EcoFlow DELTA 3 Max Plus were available on Nov 27." The Max Plus cannot be ordered now. Fix: "The Dabbsson 3000L is available; EcoFlow takes DELTA 3 Max Plus orders again in early January."
8. **wrong**, use table: "TT-30 outlet, 3,072 Wh, $969 at Dabbsson on Nov 27, available." Fix: "$1,069 at Dabbsson (read 2026-12-21), available".
9. **wrong**, use table Mango row: "was available for $969 at Dabbsson on Nov 27". Fix: "is available for $1,069 at Dabbsson".
10. **wrong**, prose (Anker): "Anker's US store showed it sold out on Nov 27 with a 3 to 7 week ship notice". ankersolix.com now: "Sold Out … temporarily out of stock … Click Notify Me", with no ship estimate. Read 04:24. Fix: "Anker's US store shows it out of stock with no restock date (read 2026-12-21)".
11. **wrong**, sources: "Dabbsson 3000L: $969 station alone, available". Fix: "$1,069 station alone, available (read 2026-12-21)".
12. **wrong**, sources: "EcoFlow DELTA 3 Max Plus: $1,149, available". Fix: "$1,199; not orderable until early January (read 2026-12-21)".
13. **wrong**, sources: "sold out, ships in 3 to 7 weeks (read 2026-11-27)". Fix: "sold out, no restock date (read 2026-12-21)".
14. **cnv**, header Pick: "$1,139.05 at ALLPOWERS's checkout". The R3500 is sold out, so no cart can be built. The same applies to the table's "takes 5% off a first order by itself ($1,139.05)", the prose "DEALECTRIC12 … $1,055.12" and the sources "$1,139.05 at checkout (read 2026-12-07)".
15. **cnv**, prose/sources: "listed it at $1,899.99 on Dec 3". ankersolix.com shows no price while it is sold out.
16. **pick**, header: "Pick: ALLPOWERS R3500: $1,139.05 at ALLPOWERS's checkout". The R3500 is sold out at iallpowers.com, the only seller linked. The short answer names the Dabbsson 3000L, so the header Pick and the short answer disagree. Fix: make the header Pick the Dabbsson 3000L at $1,069 (in stock at Dabbsson and Amazon).

## zeskit-maya-certified-8k-hdmi-cable-3ft-amazon
| Claim | Where | Store now | Verdict |
|---|---|---|---|
| $14.99 on Amazon | title/price | $14.99, sold by Zeskit, ships from Amazon | correct |
| In stock | stock | In Stock | correct |
| Amazon link B07RZ8V78S | buy | same ASIN, "(Ultra High Speed, Maya 3ft)", size 3 ft | correct |

No findings.

## tp-link-discount-codes
| Claim | Where | Store now | Verdict |
|---|---|---|---|
| Roam 6 AX3000 $55.97 | table + prose | $55.97 new, sold by Amazon.com (open-box $47.67 also offered) | correct |
| Roam 6 AX3000 link B0DY8K122V | table | TL-WR3002X, same ASIN | correct |
| Roam 6 AX1500 $39.98 | table + prose | $39.98, Amazon.com | correct |
| Roam 6 AX1500 link B0HL23C6JW | table | TL-WR1502X, same ASIN | correct |
| Roam 7 $119.99 | table + prose | $119.99 new, sold by Lake Shore Sells, ships from Amazon (used $69.99) | correct |
| Roam 7 link B0FHZGXZH7 | table | "Roam 7 BE3600 Wi-Fi 7 Portable Travel Router", same ASIN | correct |

No findings.

## ugreen-nasync-dxp2800
| Claim | Where | Store now | Verdict |
|---|---|---|---|
| $379.99 (list $439.99) | title, price line, caveat | $379.99, compare-at $439.99 | correct |
| In stock | stock line | variant 45574141509826 available | correct |
| /go/ugreen-nasync-dxp2800 | buy | 302 → CJ → ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826 = merchant_url | correct |
| Christmas Deals "Save Up to $365 (on now)" | sales line | "Christmas Special are Live! Save Up to $365" | correct |
| Christmas Deals "no end date given" | sales line | the deals page shows "🕐 Dec. 8- 22" | wrong |
| Christmas Sale "Up to 45% Off (on now)" | sales line | ugreen.com shows "UGREEN Christmas Sale" with no 45% figure visible | cnv |

### Findings (ugreen-nasync-dxp2800)
1. **wrong**, sales line: "Christmas Deals, no end date given: Save Up to $365 (on now)". ai.ugreen.com/pages/ugreen-nas-christmas-deals shows "UGREEN Christmas Sale / Up to $365 OFF / 🕐 Dec. 8- 22". Read 04:33. Fix: "Christmas Deals, Dec 8–22: Save Up to $365 (on now)".
2. **cnv**, sales line: "Christmas Sale, no end date given: Up to 45% Off". Neither ugreen.com's home page nor the NAS store showed a 45% figure.

## zowietek-zowierec-4k-hdmi-video-recorder
| Claim | Where | Store now | Verdict |
|---|---|---|---|
| Store price $199 | price line | $199, both variants | correct |
| Code YK8SNYCD, 5%, $9.95 off | code line | cart: "Coupon: yk8snycd − $9.95" | correct |
| $189.05 after the code | title, header, price line | cart total $169.15: YK8SNYCD −$9.95 plus the automatic TFU8UWE5 10% −$19.90 | wrong |
| In stock | stock line | is_in_stock true | correct |
| "Standard shipping … quoted at up to 14 business days" | stock/shipping | cart: "Ships from our US warehouse. Estimated delivery: 3–5 business days" | wrong |
| /go/zowietek-… | buy | 302 → Awin → zowietek.com/store/product/4k-hdmi-video-recorder/?apply_coupon=YK8SNYCD = merchant_url plus coupon | correct |

### Findings (zowietek-zowierec-4k-hdmi-video-recorder)
1. **wrong**, title/header/price line: "$189.05 after the code at Zowietek's official US store" (the title says "$189.05 with code YK8SNYCD"). The product page shows "$199 / 10% OFF IN CART / Discount automatically applied … Offer ends December 25, 2026". In the cart (variant Without AV to HDMI Adapter) the store applies both YK8SNYCD (−$9.95) and TFU8UWE5 (10%, −$19.90): subtotal $199, total $169.15. Read 04:32. Fix: "$169.15 in Zowietek's cart with code YK8SNYCD ($9.95) plus the store's automatic 10% holiday discount (ends Dec 25)".
2. **wrong**, stock and shipping: "Standard shipping from the maker is free but quoted at up to 14 business days". The cart says "Ships from our US warehouse. Estimated delivery: 3–5 business days". Fix: "Ships from Zowietek's US warehouse; the cart estimates 3–5 business days (read 2026-12-21)".

## best-dash-cam-under-300
| Claim | Where | Store now | Verdict |
|---|---|---|---|
| Pick VIOFO A229 Pro 2CH, viofo.com link | header | the A229 Pro 2CH page | correct |
| S1 Pro Max 4K+4K $239.99 on vantrue.com | header, table, prose | variant "Front 4K + Rear 4K" $239.99, available | correct |
| /go/vantrue-s1-pro-max-4k-4k | header, table, prose | 302 → Awin → vantrue.com/products/s1-pro-max?variant=51188169212213 (4K+4K) = merchant_url | correct |
| A229 Pro $249.99 in cart, $349.99 list, "Christmas Sale: Automatic US$100 Off" | short answer, table, prose | cart: 349.99 → 249.99, "Christmas Sale: Automatic US$100 Off" | correct |
| HK4 $17.99–25.99 | table | $17.99 (no fuse) to $25.99 | correct |
| A229 Plus $169.99 in cart, $229.99 list, $60 off | table, prose, use table | cart: 229.99 → 169.99, "Christmas Sale: Automatic US$60 Off" | correct |
| A229 Plus link | table | the A229 Plus 2CH page | correct |
| S1 Pro 2CH $135.99 | table | Front + Rear $135.99 | correct |
| /go/vantrue-s1-pro-2ch | table | 302 → Awin → vantrue.com/products/sonnet-1-pro?variant=50976638075189 (Front + Rear) = merchant_url | correct |
| E1 Pro S $136.99 | table, prose | $136.99 | correct |
| /go/vantrue-element-1-pro-s | table, prose | 302 → Awin → vantrue.com/products/element-1-pro-s-4k-dashcam = merchant_url | correct |
| Universal ACC kit $24.99 names S1 Pro MAX and S1 Pro, lists E1 Pro not E1 Pro S | table | $24.99; the variant lists "E1 Pro … S1 Pro|S1 Pro MAX", no E1 Pro S | correct |
| A229 Pro + $17.99 HK4 = $267.98 | prose | cart: 249.99 + 17.99 | correct |
| A229 Plus + HK4 = $187.98 | prose, use table | 169.99 + 17.99 | correct |
| S1 Pro 2CH + kit $160.98 | use table | 135.99 + 24.99 | correct |
| A229 Ultra 2CH $329.99 in cart after $80 off $409.99; $355.98 with $25.99 HK4 | prose | cart: 409.99 → 329.99 "Automatic US$80 Off"; HK4 full-set $25.99 | correct |
| A229 Ultra "unavailable on Amazon that day" | prose | B0FNR7N74L: new $339.99 sold by OCD Tronic, ships from Amazon, delivery Jan 20 – Feb 3 | wrong |
| A229 Ultra Amazon source link | sources | the A229 Ultra 2CH, same ASIN | correct |
| Nexus 4S $209.99 (regular $359.99), $234.98 with kit | use table | $209.99, compare-at $359.99 | correct |
| N4 Pro S $294.99; + $24.99 kit over $300 | not recommended | $294.99 | correct |
| N4 Pro S pre-order shipping around Dec 25 | not recommended | "United States: Order Now – Shipping Starts Around Dec. 25" | correct |
| "the Vantrue N4 Pro S once its kit is added (below)" | prose (structure) | the Not recommended section below covers it | correct |
| Universal kit, N4 Pro S, HK4 source links | sources | each lands on the named product | correct |

### Findings (best-dash-cam-under-300)
1. **wrong** (dated), prose: "unavailable on Amazon that day". amazon.com/dp/B0FNR7N74L now has the VIOFO A229 Ultra 2CH new at $339.99, sold by OCD Tronic, shipped by Amazon, delivery Jan 20 – Feb 3. Read 04:26. Fix: "on Amazon $339.99 from a third-party seller with delivery in late January (read 2026-12-21)".

```json
{"pages": [
 {"page": "qnap-ts-873a-8g", "checked": 3, "correct": 3, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-3000w-power-station", "checked": 52, "correct": 34, "wrong": 13, "inconsistent": 0, "cnv": 5, "pick": 2},
 {"page": "zeskit-maya-certified-8k-hdmi-cable-3ft-amazon", "checked": 3, "correct": 3, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "tp-link-discount-codes", "checked": 6, "correct": 6, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "ugreen-nasync-dxp2800", "checked": 6, "correct": 4, "wrong": 1, "inconsistent": 0, "cnv": 1, "pick": 0},
 {"page": "zowietek-zowierec-4k-hdmi-video-recorder", "checked": 6, "correct": 4, "wrong": 2, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-dash-cam-under-300", "checked": 26, "correct": 25, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0}
],
 "findings": [
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "short answer", "quote": "$969 at Dabbsson on Nov 27", "store": "Dabbsson 3000L station alone $1,069.00 (reg $1,799), in stock, https://www.dabbsson.com/products/3000l-portable-power-station", "read_utc": "04:25", "fix": "$1,069 at Dabbsson (read 2026-12-21)"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "table, Dabbsson 3000L row, Price", "quote": "$969 (maker, 2026-11-27)", "store": "$1,069.00 at dabbsson.com", "read_utc": "04:25", "fix": "$1,069 (maker, 2026-12-21)"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "table, EcoFlow DELTA 3 Max Plus row, Ships", "quote": "Available (EcoFlow, Nov 27)", "store": "us.ecoflow.com: 'DELTA 3 Max Plus: previous orders have been shipped. Available to Order Again in Early January.' All variants unavailable", "read_utc": "04:23", "fix": "Not orderable; EcoFlow takes orders again in early January (read 2026-12-21)"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "table, EcoFlow DELTA 3 Max Plus row, Price", "quote": "$1,149 (maker, 2026-11-27)", "store": "base variant $1,199.00 (compare-at $1,599), unavailable, us.ecoflow.com", "read_utc": "04:23", "fix": "$1,199 (last listed; orderable again in early January)"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "prose, cost per watt-hour", "quote": "Dabbsson $969 ÷ 3,072 Wh = $0.32", "store": "$1,069 at dabbsson.com", "read_utc": "04:25", "fix": "Dabbsson $1,069 ÷ 3,072 Wh = $0.35"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "prose, cost per watt-hour", "quote": "EcoFlow $1,149 ÷ 2,048 Wh = $0.56", "store": "$1,199, not orderable", "read_utc": "04:23", "fix": "EcoFlow $1,199 ÷ 2,048 Wh = $0.59 (not orderable until early January)"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "prose", "quote": "The Dabbsson 3000L and EcoFlow DELTA 3 Max Plus were available on Nov 27.", "store": "DELTA 3 Max Plus: Available to Order Again in Early January", "read_utc": "04:23", "fix": "The Dabbsson 3000L is available; EcoFlow takes DELTA 3 Max Plus orders again in early January."},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "use table, Dabbsson row", "quote": "TT-30 outlet, 3,072 Wh, $969 at Dabbsson on Nov 27, available.", "store": "$1,069.00 at dabbsson.com", "read_utc": "04:25", "fix": "TT-30 outlet, 3,072 Wh, $1,069 at Dabbsson (read 2026-12-21), available."},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "use table, Mango Power E row", "quote": "was available for $969 at Dabbsson on Nov 27", "store": "$1,069.00 at dabbsson.com", "read_utc": "04:25", "fix": "is available for $1,069 at Dabbsson"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "prose, Anker SOLIX F3000 paragraph", "quote": "Anker's US store showed it sold out on Nov 27 with a 3 to 7 week ship notice", "store": "ankersolix.com/products/f3000: 'Sold Out … temporarily out of stock … Click Notify Me', no ship estimate", "read_utc": "04:24", "fix": "Anker's US store shows it out of stock with no restock date (read 2026-12-21)"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "sources", "quote": "Dabbsson 3000L: $969 station alone, available", "store": "$1,069.00 at dabbsson.com", "read_utc": "04:25", "fix": "Dabbsson 3000L: $1,069 station alone, available (read 2026-12-21)"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "sources", "quote": "EcoFlow DELTA 3 Max Plus: $1,149, available", "store": "$1,199, Available to Order Again in Early January", "read_utc": "04:23", "fix": "EcoFlow DELTA 3 Max Plus: $1,199, orderable again in early January (read 2026-12-21)"},
 {"page": "best-3000w-power-station", "verdict": "wrong", "where": "sources", "quote": "sold out, ships in 3 to 7 weeks (read 2026-11-27)", "store": "ankersolix.com: temporarily out of stock, no ship estimate", "read_utc": "04:24", "fix": "sold out, no restock date (read 2026-12-21)"},
 {"page": "best-3000w-power-station", "verdict": "cnv", "where": "header Pick, table R3500 row, prose, sources", "quote": "$1,139.05 at ALLPOWERS's checkout", "store": "R3500 sold out at iallpowers.com ($1,199.00), cannot be carted; Welcome Offer and DEALECTRIC12 ($1,055.12) untestable", "read_utc": "04:22", "fix": "drop the checkout price while the R3500 is sold out"},
 {"page": "best-3000w-power-station", "verdict": "cnv", "where": "prose and sources, Anker SOLIX F3000", "quote": "listed it at $1,899.99 on Dec 3", "store": "ankersolix.com shows no price while sold out", "read_utc": "04:24", "fix": "last listed $1,899.99 (Dec 3); no price shown while sold out"},
 {"page": "best-3000w-power-station", "verdict": "pick", "where": "header Pick", "quote": "Pick: ALLPOWERS R3500: $1,139.05 at ALLPOWERS's checkout", "store": "R3500 sold out at iallpowers.com, the only seller linked; the short answer picks the Dabbsson 3000L", "read_utc": "04:22", "fix": "Pick: Dabbsson 3000L, $1,069 at Dabbsson or Amazon (in stock)"},
 {"page": "best-3000w-power-station", "verdict": "pick", "where": "header Pick vs short answer", "quote": "Pick: ALLPOWERS R3500", "store": "the short answer names the Dabbsson 3000L", "read_utc": "04:22", "fix": "make the header Pick the short answer's Dabbsson 3000L"},
 {"page": "ugreen-nasync-dxp2800", "verdict": "wrong", "where": "store sales line", "quote": "Christmas Deals, no end date given: Save Up to $365 (on now)", "store": "ai.ugreen.com/pages/ugreen-nas-christmas-deals: 'Up to $365 OFF … Dec. 8- 22'", "read_utc": "04:33", "fix": "Christmas Deals, Dec 8–22: Save Up to $365 (on now)"},
 {"page": "ugreen-nasync-dxp2800", "verdict": "cnv", "where": "store sales line", "quote": "Christmas Sale, no end date given: Up to 45% Off (on now)", "store": "ugreen.com shows 'UGREEN Christmas Sale' with no 45% figure; NAS store nav shows '15% Off'", "read_utc": "04:33", "fix": "re-read the sale's percentage"},
 {"page": "zowietek-zowierec-4k-hdmi-video-recorder", "verdict": "wrong", "where": "title, header, price line", "quote": "$189.05 after the code at Zowietek's official US store", "store": "zowietek.com cart: subtotal $199, Coupon yk8snycd −$9.95, automatic Coupon tfu8uwe5 (10%, offer ends Dec 25) −$19.90, total $169.15", "read_utc": "04:32", "fix": "$169.15 in Zowietek's cart with code YK8SNYCD ($9.95) plus the store's automatic 10% holiday discount (ends Dec 25)"},
 {"page": "zowietek-zowierec-4k-hdmi-video-recorder", "verdict": "wrong", "where": "stock and shipping line", "quote": "Standard shipping from the maker is free but quoted at up to 14 business days", "store": "zowietek.com cart: 'Ships from our US warehouse. Estimated delivery: 3–5 business days'", "read_utc": "04:32", "fix": "Ships from Zowietek's US warehouse; the cart estimates 3–5 business days (read 2026-12-21)"},
 {"page": "best-dash-cam-under-300", "verdict": "wrong", "where": "prose, Why $300", "quote": "unavailable on Amazon that day", "store": "amazon.com/dp/B0FNR7N74L VIOFO A229 Ultra 2CH: new $339.99, sold by OCD Tronic, ships from Amazon, delivery Jan 20 – Feb 3", "read_utc": "04:26", "fix": "on Amazon $339.99 from a third-party seller, delivery late January (read 2026-12-21)"}
 ]}
```
