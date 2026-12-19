# Blind audit a1 — live dealectric.com pages, store check day 2026-12-18

Auditor a1. Pages fetched with curl at 18:54 UTC on 2026-12-19; stores read 18:57–20:32 UTC the same day, in the agent Chrome (background tabs, US exit, each store in USD) because curl from this Mac exits in Japan and most stores answered it with 429. Every `/go/` link was asked only for its redirect with the linkcheck bot agent (162 distinct links, all 302) and its store URL compared with `offers.json`; no `/go/` or tagged Amazon link was opened. Codes were tested in the stores' carts through cart links, never past the first checkout step.

How claims are counted: one claim per price, per stock or ship note, per code cell (code, saving and after-code price together, or "no code applies"), per distinct link, per arithmetic statement and per source line. A table row with no stock note is not counted as a separate stock claim unless the store showed it unavailable. Where the same sentence repeats on a page it is counted once unless it sits in a different part of the page (short answer, table, use table, sources).

## Totals

| page | checked | correct | wrong | inconsistent | could not verify | pick |
|---|---|---|---|---|---|---|
| black-friday-3d-printer-deals | 400 | 366 | 29 | 3 | 2 | 0 |
| best-open-ear-headphones-with-mic | 41 | 34 | 6 | 1 | 0 | 0 |
| ugreen-discount-codes | 277 | 251 | 23 | 1 | 2 | 0 |
| 3dmakerpro-lynx-3d-scanner | 8 | 7 | 0 | 0 | 1 | 0 |
| best-solar-generator-kit-under-700 | 89 | 76 | 12 | 1 | 0 | 0 |
| 3dmakerpro-seal-lite-3d-scanner | 10 | 4 | 5 | 0 | 1 | 0 |
| best-dash-cam-under-75-dollars | 34 | 31 | 2 | 1 | 0 | 0 |
| **all** | 859 | 769 | 77 | 7 | 6 | 0 |


## black-friday-3d-printer-deals

https://dealectric.com/black-friday-3d-printer-deals — 400 claims checked, 34 findings.

Notes that are not counted as findings: several rows share one store page whose default selection is a dearer configuration than the row (Bambu Lab A1 opens on the A1 Combo at $359, H2D on the AMS Combo at $1,649, H2S on the AMS Combo at $1,299, P2S on the Combo at $649, X2D on the AMS Combo at $799; Creality K2 Pro opens on the K2 Pro Combo at $749); the row's configuration is one click away on the same page, so the links are counted correct. The table lists the same product more than once under one name (Bambu Lab P2S three times, A1 mini, X2D and S1 twice, Revopoint MetroX twice). No pick on this page.

| # | claim | where | store value | verdict |
|---|---|---|---|---|
| 1 | Store price $194 | table row "3DMakerpro Mole 3D Scanner", Store price | $194 — store product data (.js), US/USD view, read 18:58 UTC | correct |
| 2 | Code MO15 , $15 (8%) applied by the buy link; price after code $179 | table row "3DMakerpro Mole 3D Scanner", Best tested code / Price after code | cart: MO15 (-$15.00), $194.00 → $179.00, 19:12 | correct |
| 3 | Buy link https://dealectric.com/go/3dmakerpro-mole-3d-scanner | table row "3DMakerpro Mole 3D Scanner", Buy link | 302 → https://store.3dmakerpro.com/discount/MO15?redirect=%2Fproducts%2Fmole (matches offers.json merchant_url); store page is "Mole 3D Scanner" | correct |
| 4 | Product-name link /3dmakerpro-mole-3d-scanner | table row "3DMakerpro Mole 3D Scanner", Product | dealectric.com/3dmakerpro-mole-3d-scanner → HTTP 200 | correct |
| 5 | Store price $209 | table row "3DMakerpro Fox 3D Scanner", Store price | $209 — store product data (.js), US/USD view, read 18:58 UTC | correct |
| 6 | Code Save15 , $15 (7%) applied by the buy link; price after code $194 | table row "3DMakerpro Fox 3D Scanner", Best tested code / Price after code | code Save15  cart-tested on another 3DMakerpro product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 7 | Buy link https://dealectric.com/go/3dmakerpro-fox-3d-scanner | table row "3DMakerpro Fox 3D Scanner", Buy link | 302 → https://store.3dmakerpro.com/discount/Save15?redirect=%2Fproducts%2Ffox (matches offers.json merchant_url); store page is "Fox 3D Scanner" | correct |
| 8 | Product-name link /3dmakerpro-fox-3d-scanner | table row "3DMakerpro Fox 3D Scanner", Product | dealectric.com/3dmakerpro-fox-3d-scanner → HTTP 200 | correct |
| 9 | Store price $230 | table row "3DMakerpro Lynx 3D Scanner", Store price | $230 — store product data (.js), US/USD view, read 18:58 UTC | correct |
| 10 | Code Save15 , $15 (7%) applied by the buy link; price after code $215 | table row "3DMakerpro Lynx 3D Scanner", Best tested code / Price after code | cart: SAVE15 (-$15.00), $230.00 → $215.00, 19:13 | correct |
| 11 | Buy link https://dealectric.com/go/3dmakerpro-lynx-3d-scanner | table row "3DMakerpro Lynx 3D Scanner", Buy link | 302 → https://store.3dmakerpro.com/discount/Save15?redirect=%2Fproducts%2Flynx%3Fvariant%3D40564636254277 (matches offers.json merchant_url); store page is "Lynx 3D Scanner" | correct |
| 12 | Product-name link /3dmakerpro-lynx-3d-scanner | table row "3DMakerpro Lynx 3D Scanner", Product | dealectric.com/3dmakerpro-lynx-3d-scanner → HTTP 200 | correct |
| 13 | Store price $239 | table row "3DMakerpro Moose Lite 3D Scanner", Store price | $239 — store product data (.js), US/USD view, read 18:58 UTC | correct |
| 14 | Code Save15 , $15 (6%) applied by the buy link; price after code $224 | table row "3DMakerpro Moose Lite 3D Scanner", Best tested code / Price after code | code Save15  cart-tested on another 3DMakerpro product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 15 | Buy link https://dealectric.com/go/3dmakerpro-moose-lite-3d-scanner | table row "3DMakerpro Moose Lite 3D Scanner", Buy link | 302 → https://store.3dmakerpro.com/discount/Save15?redirect=%2Fproducts%2Fmoose-lite%3Fvariant%3D42127948382277 (matches offers.json merchant_url); store page is "3DMakerpro Moose Lite Scanner" | correct |
| 16 | Product-name link /3dmakerpro-moose-lite-3d-scanner | table row "3DMakerpro Moose Lite 3D Scanner", Product | dealectric.com/3dmakerpro-moose-lite-3d-scanner → HTTP 200 | correct |
| 17 | Store price $2,069 | table row "Creality Sermoon P1S All-in-One 3D Scanner", Store price | $2,069 — rendered store page, read 19:38 UTC | correct |
| 18 | Code CREAFF5-US , $103.45 (5%); price after code $1,965.55 | table row "Creality Sermoon P1S All-in-One 3D Scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 19 | Buy link https://dealectric.com/go/creality-sermoon-p1s | table row "Creality Sermoon P1S All-in-One 3D Scanner", Buy link | 302 → https://store.creality.com/products/creality-sermoon-p1s-all-in-one-3d-scanner (matches offers.json merchant_url); store page is "Creality Sermoon P1S All-in-One 3D Scanner" | correct |
| 20 | Product-name link /creality-sermoon-p1s | table row "Creality Sermoon P1S All-in-One 3D Scanner", Product | dealectric.com/creality-sermoon-p1s → HTTP 200 | correct |
| 21 | Store price $2,064 | table row "Creality K2 Plus + Raptor Pro combo", Store price | $2,064 — rendered store page, read 19:35 UTC | correct |
| 22 | Code CREAFF5-US , $103.20 (5%); price after code $1,960.80 | table row "Creality K2 Plus + Raptor Pro combo", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 23 | Buy link https://dealectric.com/go/creality-k2-plus-raptor-pro-combo | table row "Creality K2 Plus + Raptor Pro combo", Buy link | 302 → https://store.creality.com/products/combo-offer-k2-plus-raptor-pro (matches offers.json merchant_url); store page is "[Combo Offer] K2 Plus + Raptor Pro" | correct |
| 24 | Product-name link /creality-k2-plus-raptor-pro-combo | table row "Creality K2 Plus + Raptor Pro combo", Product | dealectric.com/creality-k2-plus-raptor-pro-combo → HTTP 200 | correct |
| 25 | Store price $1,959 | table row "Creality K2 Pro Combo + Raptor Pro combo", Store price | $1,959 — rendered store page, read 19:36 UTC | correct |
| 26 | Code CREAFF5-US , $97.95 (5%); price after code $1,861.05 | table row "Creality K2 Pro Combo + Raptor Pro combo", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 27 | Buy link https://dealectric.com/go/creality-k2-pro-combo-raptor-pro-combo | table row "Creality K2 Pro Combo + Raptor Pro combo", Buy link | 302 → https://store.creality.com/products/combo-offer-k2-pro-combo-raptor-pro (matches offers.json merchant_url); store page is "[Combo Offer] K2 Pro Combo + Raptor Pro" | correct |
| 28 | Product-name link /creality-k2-pro-combo-raptor-pro-combo | table row "Creality K2 Pro Combo + Raptor Pro combo", Product | dealectric.com/creality-k2-pro-combo-raptor-pro-combo → HTTP 200 | correct |
| 29 | Store price $1,619 | table row "Creality Raptor Pro Max 3D Scanner", Store price | $1,619 — rendered store page, read 19:38 UTC | correct |
| 30 | Code CREAFF5-US , $80.95 (5%); price after code $1,538.05 | table row "Creality Raptor Pro Max 3D Scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 31 | Buy link https://dealectric.com/go/creality-raptor-pro-max | table row "Creality Raptor Pro Max 3D Scanner", Buy link | 302 → https://store.creality.com/products/creality-raptor-pro-max-3d-scanner (matches offers.json merchant_url); store page is "Creality Raptor Pro Max 42-Line Blue Laser 3D Scanner" | correct |
| 32 | Product-name link /creality-raptor-pro-max | table row "Creality Raptor Pro Max 3D Scanner", Product | dealectric.com/creality-raptor-pro-max → HTTP 200 | correct |
| 33 | Store price $1,373 | table row "Creality K1 Max + CR-Scan Raptor combo", Store price | $1,373 — rendered store page, read 19:34 UTC | correct |
| 34 | Code CREAFF5-US , $68.65 (5%); price after code $1,304.35 | table row "Creality K1 Max + CR-Scan Raptor combo", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 35 | Buy link https://dealectric.com/go/creality-k1-max-raptor-combo | table row "Creality K1 Max + CR-Scan Raptor combo", Buy link | 302 → https://store.creality.com/products/k1-max-3d-printer-with-scanner-high-end-combo (matches offers.json merchant_url); store page is "K1 MAX+Raptor" | correct |
| 36 | Product-name link /creality-k1-max-raptor-combo | table row "Creality K1 Max + CR-Scan Raptor combo", Product | dealectric.com/creality-k1-max-raptor-combo → HTTP 200 | correct |
| 37 | Store price $1,349 | table row "Creality Raptor Pro 3D Scanner", Store price | $1,349 — rendered store page, read 19:38 UTC | correct |
| 38 | Code CREAFF5-US , $67.45 (5%); price after code $1,281.55 | table row "Creality Raptor Pro 3D Scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 39 | Buy link https://dealectric.com/go/creality-raptor-pro | table row "Creality Raptor Pro 3D Scanner", Buy link | 302 → https://store.creality.com/products/creality-raptor-pro-3d-scanner (matches offers.json merchant_url); store page is "Creality Raptor Pro 3D Scanner – High-Speed, Ultra-Precise S" | correct |
| 40 | Product-name link /creality-raptor-pro | table row "Creality Raptor Pro 3D Scanner", Product | dealectric.com/creality-raptor-pro → HTTP 200 | correct |
| 41 | Store price $1,099 | table row "Creality K2 Plus Combo Enclosed CoreXY 3D Printer with one CFS", Store price | $1,099 — rendered store page, read 19:35 UTC | correct |
| 42 | Code CREAFF5-US , $54.95 (5%); price after code $1,044.05 | table row "Creality K2 Plus Combo Enclosed CoreXY 3D Printer with one CFS", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 43 | Buy link https://dealectric.com/go/creality-k2-plus-combo | table row "Creality K2 Plus Combo Enclosed CoreXY 3D Printer with one CFS", Buy link | 302 → https://store.creality.com/products/creality-k2-plus-combo-3d-printer (matches offers.json merchant_url); store page is "K2 Plus Combo 3D Printer - Large Volume, Multi-Color" | correct |
| 44 | Product-name link /creality-k2-plus-combo | table row "Creality K2 Plus Combo Enclosed CoreXY 3D Printer with one CFS", Product | dealectric.com/creality-k2-plus-combo → HTTP 200 | correct |
| 45 | Store price $1,049 | table row "QIDI Max4 Large Enclosed CoreXY 3D Printer", Store price | $1,049 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 46 | Stock/shipping: pre-order, ships Jan 18, 2027 | table row "QIDI Max4 Large Enclosed CoreXY 3D Printer", Store price cell | QIDI's Max4 / Standard / Polar Cooler*1 option shows "In stock, ready to ship"; Shipping Notice: "Order will be shipped out from the US warehouse within 1-3 business days once it is processed." and "The Polar Cooler will be shipped separately within 1 month." No pre-order label, no Jan 18 date (us.qidi3d.com/products/max4?variant=51271374078272) (read 19:06 UTC) | wrong |
| 47 | Code DEALCTRIC5 , $52.45 (5%) ends 2027-02-18 applied by the buy link; price after code $996.55 | table row "QIDI Max4 Large Enclosed CoreXY 3D Printer", Best tested code / Price after code | code DEALCTRIC5  cart-tested on another QIDI product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 48 | Buy link https://dealectric.com/go/qidi-max4 | table row "QIDI Max4 Large Enclosed CoreXY 3D Printer", Buy link | 302 → https://us.qidi3d.com/cart/51271374078272:1?discount=DEALCTRIC5 (matches offers.json merchant_url); store page is "QIDI Max4 3D Printer" | correct |
| 49 | Product-name link /qidi-max4 | table row "QIDI Max4 Large Enclosed CoreXY 3D Printer", Product | dealectric.com/qidi-max4 → HTTP 200 | correct |
| 50 | Store price $899 | table row "Creality K2 Plus Enclosed CoreXY 3D Printer", Store price | $899 — rendered store page, read 19:35 UTC | correct |
| 51 | Code CREAFF5-US , $44.95 (5%); price after code $854.05 | table row "Creality K2 Plus Enclosed CoreXY 3D Printer", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 52 | Buy link https://dealectric.com/go/creality-k2-plus | table row "Creality K2 Plus Enclosed CoreXY 3D Printer", Buy link | 302 → https://store.creality.com/products/creality-k2-plus-3d-printer (matches offers.json merchant_url); store page is "K2 Plus Combo 3D Printer - Large Volume, Multi-Color" | correct |
| 53 | Product-name link /creality-k2-plus | table row "Creality K2 Plus Enclosed CoreXY 3D Printer", Product | dealectric.com/creality-k2-plus → HTTP 200 | correct |
| 54 | Store price $879 | table row "Creality CR-Scan Raptor 3D Scanner", Store price | $879 — rendered store page, read 19:33 UTC | correct |
| 55 | Code CREAFF5-US , $43.95 (5%); price after code $835.05 | table row "Creality CR-Scan Raptor 3D Scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 56 | Buy link https://dealectric.com/go/creality-cr-scan-raptor | table row "Creality CR-Scan Raptor 3D Scanner", Buy link | 302 → https://store.creality.com/products/cr-scan-raptor-3d-scanner (matches offers.json merchant_url); store page is "CR-Scan Raptor 3D Scanner \| Metrology Grade Accuracy, 7 Blue" | correct |
| 57 | Product-name link /creality-cr-scan-raptor | table row "Creality CR-Scan Raptor 3D Scanner", Product | dealectric.com/creality-cr-scan-raptor → HTTP 200 | correct |
| 58 | Store price $849 | table row "Creality K3 Multi-Material & Multicolor 3D Printer", Store price | $849 — rendered store page, read 19:36 UTC | correct |
| 59 | Stock/shipping: pre-order, ships early January 2027 | table row "Creality K3 Multi-Material & Multicolor 3D Printer", Store price cell | Estimated Shipping Date: Early January (store.creality.com), read 19:36 UTC | correct |
| 60 | Code CREAFF5-US , $42.45 (5%); price after code $806.55 | table row "Creality K3 Multi-Material & Multicolor 3D Printer", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 61 | Buy link https://dealectric.com/go/creality-k3 | table row "Creality K3 Multi-Material & Multicolor 3D Printer", Buy link | 302 → https://store.creality.com/products/k3-multi-material-multicolor-3d-printer (matches offers.json merchant_url); store page is "Creality K3 Multicolor 3D Printer \| 4 KliTek Nozzles" | correct |
| 62 | Product-name link /creality-k3 | table row "Creality K3 Multi-Material & Multicolor 3D Printer", Product | dealectric.com/creality-k3 → HTTP 200 | correct |
| 63 | Store price $749 | table row "Creality K2 Pro Combo Enclosed CoreXY 3D Printer with one CFS", Store price | $749 — rendered store page, read 19:36 UTC | correct |
| 64 | Code CREAFF5-US , $37.45 (5%); price after code $711.55 | table row "Creality K2 Pro Combo Enclosed CoreXY 3D Printer with one CFS", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 65 | Buy link https://dealectric.com/go/creality-k2-pro-combo | table row "Creality K2 Pro Combo Enclosed CoreXY 3D Printer with one CFS", Buy link | 302 → https://store.creality.com/products/k2-pro-combo-3d-printer (matches offers.json merchant_url); store page is "Creality K2 Pro 3D Printer \| 16-Color & AI Printing Power" | correct |
| 66 | Product-name link /creality-k2-pro-combo | table row "Creality K2 Pro Combo Enclosed CoreXY 3D Printer with one CFS", Product | dealectric.com/creality-k2-pro-combo → HTTP 200 | correct |
| 67 | Store price $719 | table row "Creality CR-Scan Otter 3D Scanner", Store price | $719 — rendered store page, read 19:33 UTC | correct |
| 68 | Code CREAFF5-US , $35.95 (5%); price after code $683.05 | table row "Creality CR-Scan Otter 3D Scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 69 | Buy link https://dealectric.com/go/creality-cr-scan-otter | table row "Creality CR-Scan Otter 3D Scanner", Buy link | 302 → https://store.creality.com/products/cr-scan-otter-3d-scanner (matches offers.json merchant_url); store page is "Creality CR-Scan Otter 3D Scanner: Ultra-Accurate, Smooth Sc" | correct |
| 70 | Product-name link /creality-cr-scan-otter | table row "Creality CR-Scan Otter 3D Scanner", Product | dealectric.com/creality-cr-scan-otter → HTTP 200 | correct |
| 71 | Store price $699 | table row "QIDI Plus5 Enclosed CoreXY 3D Printer", Store price | $699 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 72 | Code DEALCTRIC5 , $34.95 (5%) ends 2027-02-18 applied by the buy link; price after code $664.05 | table row "QIDI Plus5 Enclosed CoreXY 3D Printer", Best tested code / Price after code | code DEALCTRIC5  cart-tested on another QIDI product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 73 | Buy link https://dealectric.com/go/qidi-plus5 | table row "QIDI Plus5 Enclosed CoreXY 3D Printer", Buy link | 302 → https://us.qidi3d.com/cart/52704701088064:1?discount=DEALCTRIC5 (matches offers.json merchant_url); store page is "QIDI Plus5 3D Printer" | correct |
| 74 | Product-name link /qidi-plus5 | table row "QIDI Plus5 Enclosed CoreXY 3D Printer", Product | dealectric.com/qidi-plus5 → HTTP 200 | correct |
| 75 | Store price $649 | table row "Creality K1 Max Enclosed CoreXY 3D Printer", Store price | $649 — rendered store page, read 19:34 UTC | correct |
| 76 | Code CREAFF5-US , $32.45 (5%); price after code $616.55 | table row "Creality K1 Max Enclosed CoreXY 3D Printer", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 77 | Buy link https://dealectric.com/go/creality-k1-max | table row "Creality K1 Max Enclosed CoreXY 3D Printer", Buy link | 302 → https://store.creality.com/products/k1-max-3d-printer (matches offers.json merchant_url); store page is "K1 Max 3D Printer: Fast, Smart AI & Precision" | correct |
| 78 | Product-name link /creality-k1-max | table row "Creality K1 Max Enclosed CoreXY 3D Printer", Product | dealectric.com/creality-k1-max → HTTP 200 | correct |
| 79 | Store price $607 | table row "Creality Otter Lite 3D Scanner with Lite Bridge battery handle", Store price | $607 — rendered store page, read 19:37 UTC | correct |
| 80 | Code CREAFF5-US , $30.35 (5%); price after code $576.65 | table row "Creality Otter Lite 3D Scanner with Lite Bridge battery handle", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 81 | Buy link https://dealectric.com/go/creality-otter-lite-3d-scanner | table row "Creality Otter Lite 3D Scanner with Lite Bridge battery handle", Buy link | 302 → https://store.creality.com/products/otter-lite-3d-scanner (matches offers.json merchant_url); store page is "(🔥 Hot Sale) Otter Lite/Basic 3D Scanner" | correct |
| 82 | Product-name link /creality-otter-lite-3d-scanner | table row "Creality Otter Lite 3D Scanner with Lite Bridge battery handle", Product | dealectric.com/creality-otter-lite-3d-scanner → HTTP 200 | correct |
| 83 | Store price $2,629 | table row "Creality RaptorX 3D scanner", Store price | $2,629 — rendered store page, read 19:38 UTC | correct |
| 84 | Code CREAFF5-US , $131.45 (5%); price after code $2,497.55 | table row "Creality RaptorX 3D scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 85 | Buy link https://dealectric.com/go/creality-raptorx | table row "Creality RaptorX 3D scanner", Buy link | 302 → https://store.creality.com/products/creality-raptorx (matches offers.json merchant_url); store page is "Creality RaptorX: Wireless Hybrid Blue Laser & NIR Scanner" | correct |
| 86 | Product-name link /creality-raptorx | table row "Creality RaptorX 3D scanner", Product | dealectric.com/creality-raptorx → HTTP 200 | correct |
| 87 | Store price $1,606 | table row "Creality Otter Lite + K2 Plus combo", Store price | $1,606 — rendered store page, read 19:37 UTC | correct |
| 88 | Code CREAFF5-US , $80.30 (5%); price after code $1,525.70 | table row "Creality Otter Lite + K2 Plus combo", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 89 | Buy link https://dealectric.com/go/creality-otter-lite-k2-plus-combo | table row "Creality Otter Lite + K2 Plus combo", Buy link | 302 → https://store.creality.com/products/otter-lite-3d-scanners-all-in-one-combo?variant=51915688477037 (matches offers.json merchant_url); store page is "Otter Lite+3D Printer（All-In-One Combo）" | correct |
| 90 | Product-name link /creality-otter-lite-k2-plus-combo | table row "Creality Otter Lite + K2 Plus combo", Product | dealectric.com/creality-otter-lite-k2-plus-combo → HTTP 200 | correct |
| 91 | Store price $629 | table row "Creality Pika Portable 3D Scanner", Store price | $629 — rendered store page, read 19:37 UTC | correct |
| 92 | Code CREAFF5-US , $31.45 (5%); price after code $597.55 | table row "Creality Pika Portable 3D Scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 93 | Buy link https://dealectric.com/go/creality-pika-3d-scanner | table row "Creality Pika Portable 3D Scanner", Buy link | 302 → https://store.creality.com/products/creality-pika-3d-scanner (matches offers.json merchant_url); store page is "Creality Pika 3D Scanner \| Portable AI Scanner" | correct |
| 94 | Product-name link /creality-pika-3d-scanner | table row "Creality Pika Portable 3D Scanner", Product | dealectric.com/creality-pika-3d-scanner → HTTP 200 | correct |
| 95 | Store price $549 | table row "Creality K2 Pro Enclosed CoreXY 3D Printer", Store price | $549 — rendered store page, read 19:36 UTC | correct |
| 96 | Code CREAFF5-US , $27.45 (5%); price after code $521.55 | table row "Creality K2 Pro Enclosed CoreXY 3D Printer", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 97 | Buy link https://dealectric.com/go/creality-k2-pro | table row "Creality K2 Pro Enclosed CoreXY 3D Printer", Buy link | 302 → https://store.creality.com/products/k2-pro-combo-3d-printer (matches offers.json merchant_url); store page is "Creality K2 Pro 3D Printer \| 16-Color & AI Printing Power" | correct |
| 98 | Product-name link /creality-k2-pro | table row "Creality K2 Pro Enclosed CoreXY 3D Printer", Product | dealectric.com/creality-k2-pro → HTTP 200 | correct |
| 99 | Store price $519 | table row "Creality Ender-3 V3 Mega Large-Format 3D Printer", Store price | $519 — rendered store page, read 19:33 UTC | correct |
| 100 | Code CREAFF5-US , $25.95 (5%); price after code $493.05 | table row "Creality Ender-3 V3 Mega Large-Format 3D Printer", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 101 | Buy link https://dealectric.com/go/creality-ender-3-v3-mega | table row "Creality Ender-3 V3 Mega Large-Format 3D Printer", Buy link | 302 → https://store.creality.com/products/ender-3-v3-mega-3d-printer (matches offers.json merchant_url); store page is "Creality Ender-3 V3 Mega \| Large Format 3D Printer" | correct |
| 102 | Product-name link /creality-ender-3-v3-mega | table row "Creality Ender-3 V3 Mega Large-Format 3D Printer", Product | dealectric.com/creality-ender-3-v3-mega → HTTP 200 | correct |
| 103 | Store price $499 | table row "Creality K1C Enclosed CoreXY 3D Printer", Store price | $499 — rendered store page, read 19:35 UTC | correct |
| 104 | Code CREAFF5-US , $24.95 (5%); price after code $474.05 | table row "Creality K1C Enclosed CoreXY 3D Printer", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 105 | Buy link https://dealectric.com/go/creality-k1c | table row "Creality K1C Enclosed CoreXY 3D Printer", Buy link | 302 → https://store.creality.com/products/k1c-3d-printer (matches offers.json merchant_url); store page is "K1C Carbon Fiber 3D Printer - Creality Store" | correct |
| 106 | Product-name link /creality-k1c | table row "Creality K1C Enclosed CoreXY 3D Printer", Product | dealectric.com/creality-k1c → HTTP 200 | correct |
| 107 | Store price $499 | table row "Creality K2 Combo Enclosed CoreXY 3D Printer with one CFS", Store price | $499 — rendered store page, read 19:35 UTC | correct |
| 108 | Code CREAFF5-US , $24.95 (5%); price after code $474.05 | table row "Creality K2 Combo Enclosed CoreXY 3D Printer with one CFS", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 109 | Buy link https://dealectric.com/go/creality-k2-combo | table row "Creality K2 Combo Enclosed CoreXY 3D Printer with one CFS", Buy link | 302 → https://store.creality.com/products/k2-combo-3d-printer (matches offers.json merchant_url); store page is "Creality K2 Combo: Plug-and-Play 16 Color Printing" | correct |
| 110 | Product-name link /creality-k2-combo | table row "Creality K2 Combo Enclosed CoreXY 3D Printer with one CFS", Product | dealectric.com/creality-k2-combo → HTTP 200 | correct |
| 111 | Store price $459 | table row "Creality Otter Lite Basic 3D scanner", Store price | $459 — rendered store page, read 19:37 UTC | correct |
| 112 | Code CREAFF5-US , $22.95 (5%); price after code $436.05 | table row "Creality Otter Lite Basic 3D scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 113 | Buy link https://dealectric.com/go/creality-otter-lite-basic | table row "Creality Otter Lite Basic 3D scanner", Buy link | 302 → https://store.creality.com/products/otter-lite-3d-scanner?variant=52184977932653 (matches offers.json merchant_url); store page is "(🔥 Hot Sale) Otter Lite/Basic 3D Scanner" | correct |
| 114 | Product-name link /creality-otter-lite-basic | table row "Creality Otter Lite Basic 3D scanner", Product | dealectric.com/creality-otter-lite-basic → HTTP 200 | correct |
| 115 | Store price $449 | table row "QIDI Q2 Enclosed CoreXY 3D Printer", Store price | $449 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 116 | Code DEALCTRIC5 , $22.45 (5%) ends 2027-02-18 applied by the buy link; price after code $426.55 | table row "QIDI Q2 Enclosed CoreXY 3D Printer", Best tested code / Price after code | cart: DEALCTRIC5 (-$22.45), $449.00 → $426.55, 19:14 | correct |
| 117 | Buy link https://dealectric.com/go/qidi-q2 | table row "QIDI Q2 Enclosed CoreXY 3D Printer", Buy link | 302 → https://us.qidi3d.com/cart/50968342233408:1?discount=DEALCTRIC5 (matches offers.json merchant_url); store page is "QIDI Q2 3D Printer" | correct |
| 118 | Product-name link /qidi-q2 | table row "QIDI Q2 Enclosed CoreXY 3D Printer", Product | dealectric.com/qidi-q2 → HTTP 200 | correct |
| 119 | Store price $359 | table row "Creality CR-Scan Ferret Pro 3D Scanner", Store price | $359 — rendered store page, read 19:33 UTC | correct |
| 120 | Code CREAFF5-US , $17.95 (5%); price after code $341.05 | table row "Creality CR-Scan Ferret Pro 3D Scanner", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 121 | Buy link https://dealectric.com/go/creality-cr-scan-ferret-pro | table row "Creality CR-Scan Ferret Pro 3D Scanner", Buy link | 302 → https://store.creality.com/products/cr-scan-ferret-pro-3d-scanner (matches offers.json merchant_url); store page is "CR-Scan Ferret Pro 3D Scanner - CrealityStore" | correct |
| 122 | Product-name link /creality-cr-scan-ferret-pro | table row "Creality CR-Scan Ferret Pro 3D Scanner", Product | dealectric.com/creality-cr-scan-ferret-pro → HTTP 200 | correct |
| 123 | Store price $329 | table row "Creality mBox AI 3D Printer for Kids", Store price | $329 — rendered store page, read 19:36 UTC | correct |
| 124 | Stock/shipping: pre-order, ships Dec 21, 2026 | table row "Creality mBox AI 3D Printer for Kids", Store price cell | Estimated Shipping Date: Dec 21 (store.creality.com), read 19:36 UTC | correct |
| 125 | Code CREAFF5-US , $16.45 (5%); price after code $312.55 | table row "Creality mBox AI 3D Printer for Kids", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 126 | Buy link https://dealectric.com/go/creality-mbox | table row "Creality mBox AI 3D Printer for Kids", Buy link | 302 → https://store.creality.com/products/creality-mbox-ai-3d-printer-for-kids (matches offers.json merchant_url); store page is "Creality mBox AI 3D Printer for Kids" | correct |
| 127 | Product-name link /creality-mbox | table row "Creality mBox AI 3D Printer for Kids", Product | dealectric.com/creality-mbox → HTTP 200 | correct |
| 128 | Store price $319 | table row "Creality SPARKX i7 Color Combo 3D Printer with CFS Lite", Store price | $319 — rendered store page, read 19:38 UTC | correct |
| 129 | Code CREAFF5-US , $15.95 (5%); price after code $303.05 | table row "Creality SPARKX i7 Color Combo 3D Printer with CFS Lite", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 130 | Buy link https://dealectric.com/go/creality-sparkx-i7-color-combo | table row "Creality SPARKX i7 Color Combo 3D Printer with CFS Lite", Buy link | 302 → https://store.creality.com/products/sparkx-i7-3d-printer (matches offers.json merchant_url); store page is "SPARKX i7 3D Printer – AI Photo to Print, Fast & Quiet" | correct |
| 131 | Product-name link /creality-sparkx-i7-color-combo | table row "Creality SPARKX i7 Color Combo 3D Printer with CFS Lite", Product | dealectric.com/creality-sparkx-i7-color-combo → HTTP 200 | correct |
| 132 | Store price $299 | table row "Creality CR-Scan Ferret SE", Store price | $299 — rendered store page, read 19:33 UTC | correct |
| 133 | Code CREAFF5-US , $14.95 (5%); price after code $284.05 | table row "Creality CR-Scan Ferret SE", Best tested code / Price after code | cart: CREAFF5-US -$14.95, $299.00 → $284.05, 20:06 | correct |
| 134 | Buy link https://dealectric.com/go/creality-cr-scan-ferret-se | table row "Creality CR-Scan Ferret SE", Buy link | 302 → https://store.creality.com/products/cr-scan-ferret-se-3d-scanner (matches offers.json merchant_url); store page is "Creality CR-Scan Ferret SE 3D Scanner" | correct |
| 135 | Product-name link /creality-cr-scan-ferret-se | table row "Creality CR-Scan Ferret SE", Product | dealectric.com/creality-cr-scan-ferret-se → HTTP 200 | correct |
| 136 | Store price $269 | table row "Creality SPARKX i7 Nano Combo 3D Printer with CFS Nano", Store price | $269 — rendered store page, read 19:39 UTC | correct |
| 137 | Code CREAFF5-US , $13.45 (5%); price after code $255.55 | table row "Creality SPARKX i7 Nano Combo 3D Printer with CFS Nano", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 138 | Buy link https://dealectric.com/go/creality-sparkx-i7-nano-combo | table row "Creality SPARKX i7 Nano Combo 3D Printer with CFS Nano", Buy link | 302 → https://store.creality.com/products/sparkx-i7-nano-3d-printer (matches offers.json merchant_url); store page is "SPARKX i7 Nano Combo 3D Printer" | correct |
| 139 | Product-name link /creality-sparkx-i7-nano-combo | table row "Creality SPARKX i7 Nano Combo 3D Printer with CFS Nano", Product | dealectric.com/creality-sparkx-i7-nano-combo → HTTP 200 | correct |
| 140 | Store price $239 | table row "Creality HALOT-X1 Neo 9K Resin 3D Printer", Store price | $239 — rendered store page, read 19:34 UTC | correct |
| 141 | Code CREAFF5-US , $11.95 (5%); price after code $227.05 | table row "Creality HALOT-X1 Neo 9K Resin 3D Printer", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 142 | Buy link https://dealectric.com/go/creality-halot-x1-neo | table row "Creality HALOT-X1 Neo 9K Resin 3D Printer", Buy link | 302 → https://store.creality.com/products/halot-x1-neo-resin-3d-printer (matches offers.json merchant_url); store page is "HALOT-X1 Neo Resin 3D Printer" | correct |
| 143 | Product-name link /creality-halot-x1-neo | table row "Creality HALOT-X1 Neo 9K Resin 3D Printer", Product | dealectric.com/creality-halot-x1-neo → HTTP 200 | correct |
| 144 | Store price $169 | table row "Creality Ender-3 V3 SE 3D Printer", Store price | $169 — rendered store page, read 19:34 UTC | correct |
| 145 | Code CREAFF5-US , $8.45 (5%); price after code $160.55 | table row "Creality Ender-3 V3 SE 3D Printer", Best tested code / Price after code | code CREAFF5-US  cart-tested on another Creality product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 146 | Buy link https://dealectric.com/go/creality-ender-3-v3-se | table row "Creality Ender-3 V3 SE 3D Printer", Buy link | 302 → https://store.creality.com/products/ender-3-v3-se-3d-printer (matches offers.json merchant_url); store page is "Ender 3 v3 Se - High-Speed Printing & Hassle-Free Assembly" | correct |
| 147 | Product-name link /creality-ender-3-v3-se | table row "Creality Ender-3 V3 SE 3D Printer", Product | dealectric.com/creality-ender-3-v3-se → HTTP 200 | correct |
| 148 | Store price $359 verified 2026-12-18 | table row "3DMakerpro Seal Lite 3D Scanner", Store price | $215.00 (regular $359.00) at store.3dmakerpro.com/products/seal-lite, "Christmas Sale Ends Dec 30"; cart subtotal $215.00 (read 19:12 UTC) | wrong |
| 149 | Code ECTRIC15 , $15 (4%) applied by the buy link; price after code $344 | table row "3DMakerpro Seal Lite 3D Scanner", Price after code | Cart test without buying: ECTRIC15 accepted: -$15.00 off $215.00, total $200.00 (not $344) (read 19:12 UTC) | wrong |
| 150 | Buy link https://dealectric.com/go/3dmakerpro-seal-lite-3d-scanner | table row "3DMakerpro Seal Lite 3D Scanner", Buy link | 302 → https://store.3dmakerpro.com/discount/ECTRIC15?redirect=%2Fproducts%2Fseal-lite (matches offers.json merchant_url); store page is "Seal Lite 3D Scanner" | correct |
| 151 | Product-name link /3dmakerpro-seal-lite-3d-scanner | table row "3DMakerpro Seal Lite 3D Scanner", Product | dealectric.com/3dmakerpro-seal-lite-3d-scanner → HTTP 200 | correct |
| 152 | Store price $419 | table row "3DMakerpro Moose 3D Scanner", Store price | $419 — store product data (.js), US/USD view, read 18:58 UTC | correct |
| 153 | Code ECTRIC15 , $15 (4%) applied by the buy link; price after code $404 | table row "3DMakerpro Moose 3D Scanner", Best tested code / Price after code | code ECTRIC15 took $15 off the Seal ($419.00 → $404.00) and Seal Lite in the same cart, 19:12-19:13 | correct |
| 154 | Buy link https://dealectric.com/go/3dmakerpro-moose-3d-scanner | table row "3DMakerpro Moose 3D Scanner", Buy link | 302 → https://store.3dmakerpro.com/discount/ECTRIC15?redirect=%2Fproducts%2Fmoose%3Fvariant%3D44612441440325 (matches offers.json merchant_url); store page is "3DMakerpro Moose Scanner" | correct |
| 155 | Product-name link /3dmakerpro-moose-3d-scanner | table row "3DMakerpro Moose 3D Scanner", Product | dealectric.com/3dmakerpro-moose-3d-scanner → HTTP 200 | correct |
| 156 | Store price $1,599 verified 2026-12-18 | table row "EINSTAR VEGA All-in-One Wireless 3D Scanner with built-in screen and computer", Store price | $1,999.00 at www.einstar.com/products/einstar-vega (cart line $1,999.00) (read 19:14 UTC) | wrong |
| 157 | Code EINSTARSAS , $50 (3%); price after code $1,549 | table row "EINSTAR VEGA All-in-One Wireless 3D Scanner with built-in screen and computer", Price after code | Cart test without buying: EINSTARSAS (-$50.00) off $1,999.00, total $1,949.00 (not $1,549) (read 19:14 UTC) | wrong |
| 158 | Buy link https://dealectric.com/go/einstar-vega | table row "EINSTAR VEGA All-in-One Wireless 3D Scanner with built-in screen and computer", Buy link | 302 → https://www.einstar.com/products/einstar-vega (matches offers.json merchant_url); store page is "EINSTAR VEGA" | correct |
| 159 | Product-name link /einstar-vega | table row "EINSTAR VEGA All-in-One Wireless 3D Scanner with built-in screen and computer", Product | dealectric.com/einstar-vega → HTTP 200 | correct |
| 160 | Store price $699 verified 2026-12-18 | table row "3DMakerpro Seal 3D Scanner", Store price | $419.00 (regular $699.00) at store.3dmakerpro.com/products/seal, "Christmas Sale Ends Dec 30"; cart subtotal $419.00 (read 19:13 UTC) | wrong |
| 161 | Code ECTRIC15 , $15 (2%) applied by the buy link; price after code $684 | table row "3DMakerpro Seal 3D Scanner", Price after code | Cart test without buying: ECTRIC15 accepted: -$15.00 off $419.00, total $404.00 (not $684) (read 19:13 UTC) | wrong |
| 162 | Buy link https://dealectric.com/go/3dmakerpro-seal-3d-scanner | table row "3DMakerpro Seal 3D Scanner", Buy link | 302 → https://store.3dmakerpro.com/discount/ECTRIC15?redirect=%2Fproducts%2Fseal (matches offers.json merchant_url); store page is "Seal 3D Scanner" | correct |
| 163 | Product-name link /3dmakerpro-seal-3d-scanner | table row "3DMakerpro Seal 3D Scanner", Product | dealectric.com/3dmakerpro-seal-3d-scanner → HTTP 200 | correct |
| 164 | Store price $1,500 | table row "Revopoint MetroY Ultra Wireless Blue Laser 3D Scanner", Store price | $1,500 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 165 | Code SAS07 , $30 (2%) ends 2026-12-28; price after code $1,470 | table row "Revopoint MetroY Ultra Wireless Blue Laser 3D Scanner", Best tested code / Price after code | code SAS07  cart-tested on another Revopoint product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 166 | Buy link https://dealectric.com/go/revopoint-metroy-ultra-standard | table row "Revopoint MetroY Ultra Wireless Blue Laser 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/products/metroy-ultra-metrology-solution (matches offers.json merchant_url); store page is "Revopoint MetroY Ultra: High-Performance Wireless 3D Scanner" | correct |
| 167 | Product-name link /revopoint-metroy-ultra-standard | table row "Revopoint MetroY Ultra Wireless Blue Laser 3D Scanner", Product | dealectric.com/revopoint-metroy-ultra-standard → HTTP 200 | correct |
| 168 | Store price $1,088 | table row "Revopoint MetroX Pro Blue Laser and Full-field Structured Light 3D Scanner", Store price | $1,088 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 169 | Code SAS07 , $21.76 (2%) ends 2026-12-28 applied by the buy link; price after code $1,066.24 | table row "Revopoint MetroX Pro Blue Laser and Full-field Structured Light 3D Scanner", Best tested code / Price after code | code SAS07  cart-tested on another Revopoint product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 170 | Buy link https://dealectric.com/go/revopoint-metrox-pro-standard | table row "Revopoint MetroX Pro Blue Laser and Full-field Structured Light 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/cart/52816658137453:1?discount=SAS07 (matches offers.json merchant_url); store page is "Revopoint MetroX & MetroX Pro: Blue Laser Line and Full-fiel" | correct |
| 171 | Product-name link /revopoint-metrox-pro-standard | table row "Revopoint MetroX Pro Blue Laser and Full-field Structured Light 3D Scanner", Product | dealectric.com/revopoint-metrox-pro-standard → HTTP 200 | correct |
| 172 | Store price $755 | table row "Revopoint POP 4 Wireless Hybrid 3D Scanner", Store price | $755 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 173 | Code SAS07 , $15.10 (2%) ends 2026-12-28; price after code $739.90 | table row "Revopoint POP 4 Wireless Hybrid 3D Scanner", Best tested code / Price after code | code SAS07  cart-tested on another Revopoint product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 174 | Buy link https://dealectric.com/go/revopoint-pop-4-3d-scanner | table row "Revopoint POP 4 Wireless Hybrid 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/products/pop4-wireless-hybrid-3d-scanner (matches offers.json merchant_url); store page is "Revopoint POP 4: 5-in-1 Versatile 3D Scanner with Blue Laser" | correct |
| 175 | Product-name link /revopoint-pop-4-3d-scanner | table row "Revopoint POP 4 Wireless Hybrid 3D Scanner", Product | dealectric.com/revopoint-pop-4-3d-scanner → HTTP 200 | correct |
| 176 | Store price $746 | table row "Revopoint MINI 2 3D Scanner", Store price | $746 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 177 | Code SAS07 , $14.92 (2%) ends 2026-12-28 applied by the buy link; price after code $731.08 | table row "Revopoint MINI 2 3D Scanner", Best tested code / Price after code | code SAS07  cart-tested on another Revopoint product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 178 | Buy link https://dealectric.com/go/revopoint-mini-2-3d-scanner | table row "Revopoint MINI 2 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/cart/43175051985096:1?discount=SAS07 (matches offers.json merchant_url); store page is "MINI 2 3D Scanner: Blue Light丨Precision 0.02mm" | correct |
| 179 | Product-name link /revopoint-mini-2-3d-scanner | table row "Revopoint MINI 2 3D Scanner", Product | dealectric.com/revopoint-mini-2-3d-scanner → HTTP 200 | correct |
| 180 | Store price $557 | table row "Revopoint POP 3 Plus", Store price | $557 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 181 | Code SAS07 , $11.14 (2%) ends 2026-12-28; price after code $545.86 | table row "Revopoint POP 3 Plus", Best tested code / Price after code | code SAS07  cart-tested on another Revopoint product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 182 | Buy link https://dealectric.com/go/revopoint-pop-3-plus | table row "Revopoint POP 3 Plus", Buy link | 302 → https://www.revopoint3d.com/products/portable-3d-scanner-pop3?variant=43986798706888 (matches offers.json merchant_url); store page is "POP 3 Plus: The Handheld 3D Scanner with Color Scans - Revop" | correct |
| 183 | Product-name link /revopoint-pop-3-plus | table row "Revopoint POP 3 Plus", Product | dealectric.com/revopoint-pop-3-plus → HTTP 200 | correct |
| 184 | Store price $494 | table row "Revopoint INSPIRE 2 3D Scanner", Store price | $494 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 185 | Stock/shipping: ships approximately 30 days after payment; Revopoint gives Jan 18, 2027 | table row "Revopoint INSPIRE 2 3D Scanner", Store price cell | Revopoint's page says only "Ships approximately 30 days after payment." No ship date is shown on the product page or at the first checkout step; Jan 18 looks derived (Dec 18 + ~30 days), not given by Revopoint (read 19:06 UTC) | could not verify |
| 186 | Code SAS07 , $9.88 (2%) ends 2026-12-28; price after code $484.12 | table row "Revopoint INSPIRE 2 3D Scanner", Best tested code / Price after code | cart: SAS07 (-$9.88), $494.00 → $484.12, 19:14 | correct |
| 187 | Buy link https://dealectric.com/go/revopoint-inspire-2-3d-scanner | table row "Revopoint INSPIRE 2 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/products/infrared-laser-3d-scanner-inspire2 (matches offers.json merchant_url); store page is "Revopoint INSPIRE 2: Wireless Infrared Laser and Structured " | correct |
| 188 | Product-name link /revopoint-inspire-2-3d-scanner | table row "Revopoint INSPIRE 2 3D Scanner", Product | dealectric.com/revopoint-inspire-2-3d-scanner → HTTP 200 | correct |
| 189 | Store price $351 | table row "Revopoint RANGE 3 3D Scanner", Store price | $351 — store product data (.js), US/USD view, read 19:01 UTC | correct |
| 190 | Code SAS07 , $7.02 (2%) ends 2026-12-28; price after code $343.98 | table row "Revopoint RANGE 3 3D Scanner", Best tested code / Price after code | code SAS07  cart-tested on another Revopoint product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 191 | Buy link https://dealectric.com/go/revopoint-range-3-3d-scanner | table row "Revopoint RANGE 3 3D Scanner", Buy link | 302 → https://store.revopoint3d.com/products/range3-wireless-handheld-3d-scanner?variant=68146226692331 (matches offers.json merchant_url); store page is "Revopoint RANGE 3 & RANGE 3 Pro: Wireless VCSEL & Laser 3D S" | correct |
| 192 | Product-name link /revopoint-range-3-3d-scanner | table row "Revopoint RANGE 3 3D Scanner", Product | dealectric.com/revopoint-range-3-3d-scanner → HTTP 200 | correct |
| 193 | Store price $1,899 | table row "Revopoint MIRACO Pro Standalone 3D Scanner", Store price | $1,899 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 194 | Code SAS07 , $37.98 (2%) ends 2026-12-28; price after code $1,861.02 | table row "Revopoint MIRACO Pro Standalone 3D Scanner", Best tested code / Price after code | code SAS07  cart-tested on another Revopoint product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 195 | Buy link https://dealectric.com/go/revopoint-miraco-pro | table row "Revopoint MIRACO Pro Standalone 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/products/standalone-3d-scanner-miraco?variant=43041893613768 (matches offers.json merchant_url); store page is "Revopoint MIRACO - Standalone 3D Scanner for Small to Large " | correct |
| 196 | Product-name link /revopoint-miraco-pro | table row "Revopoint MIRACO Pro Standalone 3D Scanner", Product | dealectric.com/revopoint-miraco-pro → HTTP 200 | correct |
| 197 | Store price $1,199 | table row "3DMakerpro Toucan", Store price | $1,199 — store product data (.js), US/USD view, read 18:59 UTC | correct |
| 198 | Stock/shipping: pre-order, ships no date given | table row "3DMakerpro Toucan", Store price cell | Store title line carries a "Pre-order" tag, no date shown; variant Standard $1,199.00 can be added to cart, read 18:59 UTC | correct |
| 199 | Code Save15 , $15 (1%) applied by the buy link; price after code $1,184 | table row "3DMakerpro Toucan", Best tested code / Price after code | code Save15  cart-tested on another 3DMakerpro product today (accepted); this row's saving and total recomputed from the store price read: consistent | correct |
| 200 | Buy link https://dealectric.com/go/3dmakerpro-toucan-standard | table row "3DMakerpro Toucan", Buy link | 302 → https://store.3dmakerpro.com/discount/Save15?redirect=%2Fproducts%2Ftoucan%3Fvariant%3D43588799135813 (matches offers.json merchant_url); store page is "Toucan 3D Scanner" | correct |
| 201 | Product-name link /3dmakerpro-toucan-standard | table row "3DMakerpro Toucan", Product | dealectric.com/3dmakerpro-toucan-standard → HTTP 200 | correct |
| 202 | Store price $1,095 | table row "Revopoint MetroY Wireless Handheld Blue Laser 3D Scanner", Store price | $1,095 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 203 | Best tested code: no code applies; price after code $1,095 | table row "Revopoint MetroY Wireless Handheld Blue Laser 3D Scanner", Best tested code | Cart test without buying: code SAS07 was accepted and took $21.90 off, total $1,073.10 (www.revopoint3d.com cart permalink for this variant). (read 19:49 UTC) | wrong |
| 204 | Buy link https://dealectric.com/go/revopoint-metroy | table row "Revopoint MetroY Wireless Handheld Blue Laser 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/cart/52142806040941:1 (matches offers.json merchant_url); store page is "Revopoint MetroY & MetroY Pro: Wireless Blue Laser 3D Scanne" | correct |
| 205 | Product-name link /revopoint-metroy | table row "Revopoint MetroY Wireless Handheld Blue Laser 3D Scanner", Product | dealectric.com/revopoint-metroy → HTTP 200 | correct |
| 206 | Store price $29.99 | table row "BIQU Panda CryoGrip Pro Frostbite Cold Build Plate", Store price | $29.99 — store product data (.js), US/USD view, read 18:59 UTC | correct |
| 207 | Best tested code: no code applies | table row "BIQU Panda CryoGrip Pro Frostbite Cold Build Plate", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 208 | Buy link https://dealectric.com/go/biqu-panda-cryogrip-pro-frostbite-256 | table row "BIQU Panda CryoGrip Pro Frostbite Cold Build Plate", Buy link | 302 → https://www.biqu.equipment/products/biqu-panda-buildplate-cryogrip-pro?variant=41446028902498 (matches offers.json merchant_url); store page is "BIQU Panda BuildPlate CryoGrip Pro for Bambu X2D/X1/P1/P2/A1" | correct |
| 209 | Product-name link /biqu-panda-cryogrip-pro-frostbite-256 | table row "BIQU Panda CryoGrip Pro Frostbite Cold Build Plate", Product | dealectric.com/biqu-panda-cryogrip-pro-frostbite-256 → HTTP 200 | correct |
| 210 | Store price $23.99 | table row "BIQU Panda CryoGrip Pro Frostbite Cold Build Plate", Store price | $23.99 — store product data (.js), US/USD view, read 18:59 UTC | correct |
| 211 | Best tested code: no code applies | table row "BIQU Panda CryoGrip Pro Frostbite Cold Build Plate", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 212 | Buy link https://dealectric.com/go/biqu-panda-cryogrip-pro-frostbite-a1-mini | table row "BIQU Panda CryoGrip Pro Frostbite Cold Build Plate", Buy link | 302 → https://www.biqu.equipment/products/biqu-panda-buildplate-cryogrip-pro?variant=41574696157282 (matches offers.json merchant_url); store page is "BIQU Panda BuildPlate CryoGrip Pro for Bambu X2D/X1/P1/P2/A1" | correct |
| 213 | Product-name link /biqu-panda-cryogrip-pro-frostbite-a1-mini | table row "BIQU Panda CryoGrip Pro Frostbite Cold Build Plate", Product | dealectric.com/biqu-panda-cryogrip-pro-frostbite-a1-mini → HTTP 200 | correct |
| 214 | Store price $22.99 | table row "BIQU Panda CryoGrip Pro Glacier Build Plate", Store price | $22.99 — store product data (.js), US/USD view, read 18:59 UTC | correct |
| 215 | Best tested code: no code applies | table row "BIQU Panda CryoGrip Pro Glacier Build Plate", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 216 | Buy link https://dealectric.com/go/biqu-panda-cryogrip-pro-glacier-256 | table row "BIQU Panda CryoGrip Pro Glacier Build Plate", Buy link | 302 → https://www.biqu.equipment/products/biqu-panda-buildplate-cryogrip-pro?variant=41446028935266 (matches offers.json merchant_url); store page is "BIQU Panda BuildPlate CryoGrip Pro for Bambu X2D/X1/P1/P2/A1" | correct |
| 217 | Product-name link /biqu-panda-cryogrip-pro-glacier-256 | table row "BIQU Panda CryoGrip Pro Glacier Build Plate", Product | dealectric.com/biqu-panda-cryogrip-pro-glacier-256 → HTTP 200 | correct |
| 218 | Store price $270 | table row "Phrozen Sonic Mini 8K S 7.1" LCD Resin 3D Printer", Store price | $270 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 219 | Stock/shipping: pre-order, ships mid-January 2027 | table row "Phrozen Sonic Mini 8K S 7.1" LCD Resin 3D Printer", Store price cell | "ETA: Middle of Jan, 2027"; "is backordered and will ship as soon as it is back in stock" (us.phrozen3d.com), read 19:00 UTC | correct |
| 220 | Best tested code: no code applies | table row "Phrozen Sonic Mini 8K S 7.1" LCD Resin 3D Printer", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 221 | Buy link https://dealectric.com/go/phrozen-sonic-mini-8k-s | table row "Phrozen Sonic Mini 8K S 7.1" LCD Resin 3D Printer", Buy link | 302 → https://us.phrozen3d.com/products/sonic-mini-8k-s (matches offers.json merchant_url); store page is "Phrozen Sonic Mini 8K S 7.1" LCD 3D Printer" | correct |
| 222 | Product-name link /phrozen-sonic-mini-8k-s | table row "Phrozen Sonic Mini 8K S 7.1" LCD Resin 3D Printer", Product | dealectric.com/phrozen-sonic-mini-8k-s → HTTP 200 | correct |
| 223 | Store price $899 verified 2026-12-18 | table row "EINSTAR 2 Wireless Hybrid 3D Scanner", Store price | $1,249.00 at www.einstar.com/products/einstar-2 (EINSTAR 2 option; rendered buy box and cart) (read 19:05 UTC) | wrong |
| 224 | Best tested code: no code applies; price after code $899 | table row "EINSTAR 2 Wireless Hybrid 3D Scanner", Best tested code | Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $1,199.00 (off the store's $1,249.00) (www.einstar.com cart permalink for this variant). (read 19:51 UTC) | wrong |
| 225 | Buy link https://dealectric.com/go/einstar-2 | table row "EINSTAR 2 Wireless Hybrid 3D Scanner", Buy link | 302 → https://www.einstar.com/products/einstar-2 (matches offers.json merchant_url); store page is "EINSTAR 2" | correct |
| 226 | Product-name link /einstar-2 | table row "EINSTAR 2 Wireless Hybrid 3D Scanner", Product | dealectric.com/einstar-2 → HTTP 200 | correct |
| 227 | Store price $1,519 verified 2026-12-18 | table row "EINSTAR Rockit Wireless Hybrid 3D Scanner", Store price | $1,899.00 at www.einstar.com/products/einstar-rockit (EINSTAR Rockit option; cart line $1,899.00) (read 19:52 UTC) | wrong |
| 228 | Best tested code: no code applies; price after code $1,519 | table row "EINSTAR Rockit Wireless Hybrid 3D Scanner", Best tested code | Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $1,849.00 (off the store's $1,899.00) (www.einstar.com cart permalink for this variant). (read 19:51 UTC) | wrong |
| 229 | Buy link https://dealectric.com/go/einstar-rockit | table row "EINSTAR Rockit Wireless Hybrid 3D Scanner", Buy link | 302 → https://www.einstar.com/products/einstar-rockit (matches offers.json merchant_url); store page is "EINSTAR Rockit" | correct |
| 230 | Product-name link /einstar-rockit | table row "EINSTAR Rockit Wireless Hybrid 3D Scanner", Product | dealectric.com/einstar-rockit → HTTP 200 | correct |
| 231 | Store price $228 | table row "QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2", Store price | $228 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 232 | Best tested code: no code applies | table row "QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2", Best tested code | Cart test: DEALCTRIC5 took nothing off the QIDI Box ($228.00 total), 19:50 UTC | correct |
| 233 | Buy link https://dealectric.com/go/qidi-box on a row named "… for QIDI Q2" | table row "QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2", Product / Buy link | The link answers 302 to us.qidi3d.com/products/qidi-box?variant=53011328729408 (= offers.json), which is the "Plus5 / In Stock" box (SKU PLUS5BOX001), while the row is named for the Q2. On the store the "Q2 / In Stock" variant is Sold Out; "Q2 / Pre-Sale" is $228.00 (read 19:00 UTC) | internally inconsistent |
| 234 | Product-name link /qidi-box | table row "QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2", Product | dealectric.com/qidi-box → HTTP 200 | correct |
| 235 | Store price $3,329 | table row "Revopoint Trackit SR Wireless Optical Tracking 3D Scanner", Store price | $3,329 — store product data (.js), US/USD view, read 19:01 UTC | correct |
| 236 | Best tested code: no code applies; price after code $3,329 | table row "Revopoint Trackit SR Wireless Optical Tracking 3D Scanner", Best tested code | Cart test without buying: code SAS07 was accepted and took $66.58 off, total $3,262.42 (www.revopoint3d.com cart permalink for this variant). (read 19:50 UTC) | wrong |
| 237 | Buy link https://dealectric.com/go/revopoint-trackit-sr-standard | table row "Revopoint Trackit SR Wireless Optical Tracking 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/products/wireless-tracking-3d-scanner-trackit-sr?variant=53500981674349 (matches offers.json merchant_url); store page is "Revopoint Trackit SR: Wireless Optical Tracking 3D Scanner \|" | correct |
| 238 | Product-name link /revopoint-trackit-sr-standard | table row "Revopoint Trackit SR Wireless Optical Tracking 3D Scanner", Product | dealectric.com/revopoint-trackit-sr-standard → HTTP 200 | correct |
| 239 | Store price $999 | table row "EINSTAR EZ GO Wireless Handheld 3D Scanner", Store price | $999 — store product data (.js), US/USD view, read 18:59 UTC | correct |
| 240 | Best tested code: no code applies; price after code $999 | table row "EINSTAR EZ GO Wireless Handheld 3D Scanner", Best tested code | Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $949.00 (www.einstar.com cart permalink for this variant). (read 19:52 UTC) | wrong |
| 241 | Buy link https://dealectric.com/go/einstar-ez-go | table row "EINSTAR EZ GO Wireless Handheld 3D Scanner", Buy link | 302 → https://www.einstar.com/products/ez-go?variant=68011686297774 (matches offers.json merchant_url); store page is "EINSTAR EZ GO" | correct |
| 242 | Product-name link /einstar-ez-go | table row "EINSTAR EZ GO Wireless Handheld 3D Scanner", Product | dealectric.com/einstar-ez-go → HTTP 200 | correct |
| 243 | Store price $436 | table row "Revopoint RANGE 3 Pro Wireless 3D Scanner", Store price | $436 — store product data (.js), US/USD view, read 19:01 UTC | correct |
| 244 | Best tested code: no code applies; price after code $436 | table row "Revopoint RANGE 3 Pro Wireless 3D Scanner", Best tested code | Cart test without buying: code SAS07 was accepted and took $8.72 off, total $427.28 (www.revopoint3d.com cart permalink for this variant). (read 19:51 UTC) | wrong |
| 245 | Buy link https://dealectric.com/go/revopoint-range-3-pro-3d-scanner | table row "Revopoint RANGE 3 Pro Wireless 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/products/range3-wireless-handheld-3d-scanner?variant=67754452910445 (matches offers.json merchant_url); store page is "Revopoint RANGE 3 & RANGE 3 Pro: Wireless VCSEL & Laser 3D S" | correct |
| 246 | Product-name link /revopoint-range-3-pro-3d-scanner | table row "Revopoint RANGE 3 Pro Wireless 3D Scanner", Product | dealectric.com/revopoint-range-3-pro-3d-scanner → HTTP 200 | correct |
| 247 | Store price $4,699 | table row "EINSTAR EinScan Rigil Standalone 3D Scanner", Store price | $4,699 — store product data (.js), US/USD view, read 18:59 UTC | correct |
| 248 | Best tested code: no code applies; price after code $4,699 | table row "EINSTAR EinScan Rigil Standalone 3D Scanner", Best tested code | Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $4,649.00 (www.einstar.com cart permalink for this variant). (read 19:52 UTC) | wrong |
| 249 | Buy link https://dealectric.com/go/einstar-einscan-rigil-24gb | table row "EINSTAR EinScan Rigil Standalone 3D Scanner", Buy link | 302 → https://www.einstar.com/products/einscan-rigil (matches offers.json merchant_url); store page is "EinScan Rigil" | correct |
| 250 | Product-name link /einstar-einscan-rigil-24gb | table row "EINSTAR EinScan Rigil Standalone 3D Scanner", Product | dealectric.com/einstar-einscan-rigil-24gb → HTTP 200 | correct |
| 251 | Store price $3,099 verified 2026-12-18 | table row "EINSTAR EinScan Rigil Lite Standalone 3D Scanner", Store price | $3,499.00 at www.einstar.com (EinScan Rigil Lite 24GB+512GB; cart line $3,499.00) (read 19:53 UTC) | wrong |
| 252 | Best tested code: no code applies; price after code $3,099 | table row "EINSTAR EinScan Rigil Lite Standalone 3D Scanner", Best tested code | Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $3,449.00 (off the store's $3,499.00) (www.einstar.com cart permalink for this variant). (read 19:53 UTC) | wrong |
| 253 | Buy link https://dealectric.com/go/einstar-einscan-rigil-lite | table row "EINSTAR EinScan Rigil Lite Standalone 3D Scanner", Buy link | 302 → https://www.einstar.com/products/einscan-rigil-lite (matches offers.json merchant_url); store page is "EinScan Rigil Lite" | correct |
| 254 | Product-name link /einstar-einscan-rigil-lite | table row "EINSTAR EinScan Rigil Lite Standalone 3D Scanner", Product | dealectric.com/einstar-einscan-rigil-lite → HTTP 200 | correct |
| 255 | Store price $599 | table row "QIDI Q2 Combo Enclosed CoreXY 3D Printer with QIDI Box", Store price | $599 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 256 | Best tested code: no code applies; price after code $599 | table row "QIDI Q2 Combo Enclosed CoreXY 3D Printer with QIDI Box", Best tested code | Cart test without buying: code DEALCTRIC5 was accepted and took $29.95 off, total $569.05 (us.qidi3d.com cart permalink for this variant). (read 19:49 UTC) | wrong |
| 257 | Buy link https://dealectric.com/go/qidi-q2-combo | table row "QIDI Q2 Combo Enclosed CoreXY 3D Printer with QIDI Box", Buy link | 302 → https://us.qidi3d.com/products/qidi-q2 (matches offers.json merchant_url); store page is "QIDI Q2 3D Printer" | correct |
| 258 | Product-name link /qidi-q2-combo | table row "QIDI Q2 Combo Enclosed CoreXY 3D Printer with QIDI Box", Product | dealectric.com/qidi-q2-combo → HTTP 200 | correct |
| 259 | Store price $849 | table row "QIDI Plus5 Combo Enclosed CoreXY 3D Printer with QIDI Box", Store price | $849 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 260 | Best tested code: no code applies; price after code $849 | table row "QIDI Plus5 Combo Enclosed CoreXY 3D Printer with QIDI Box", Best tested code | Cart test without buying: code DEALCTRIC5 was accepted and took $42.45 off, total $806.55 (us.qidi3d.com cart permalink for this variant). QIDI's own page code 30FOR700 also took $30.00 off this $849.00 cart (19:48). (read 19:48 UTC) | wrong |
| 261 | Buy link https://dealectric.com/go/qidi-plus5-combo | table row "QIDI Plus5 Combo Enclosed CoreXY 3D Printer with QIDI Box", Buy link | 302 → https://us.qidi3d.com/products/plus5 (matches offers.json merchant_url); store page is "QIDI Plus5 3D Printer" | correct |
| 262 | Product-name link /qidi-plus5-combo | table row "QIDI Plus5 Combo Enclosed CoreXY 3D Printer with QIDI Box", Product | dealectric.com/qidi-plus5-combo → HTTP 200 | correct |
| 263 | Store price $1,049 | table row "Sovol SV08 Max Large-Format CoreXY 3D Printer", Store price | $1,049 — store product data (.js), US/USD view, read 19:01 UTC | correct |
| 264 | Best tested code: no code applies | table row "Sovol SV08 Max Large-Format CoreXY 3D Printer", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 265 | Buy link https://dealectric.com/go/sovol-sv08-max | table row "Sovol SV08 Max Large-Format CoreXY 3D Printer", Buy link | 302 → https://sovol3d.sjv.io/c/7945788/3963679/55332?subId1=sovol-sv08-max.84d17d3d10&u=https%3A%2F%2Fwww.sovol3d.co (matches offers.json merchant_url); store page is "Sovol SV08 Max 3D Printer" | correct |
| 266 | Product-name link /sovol-sv08-max | table row "Sovol SV08 Max Large-Format CoreXY 3D Printer", Product | dealectric.com/sovol-sv08-max → HTTP 200 | correct |
| 267 | Store price $359 | table row "Bambu Lab A1 Combo 3D Printer with AMS lite", Store price | $359 — rendered store page, read 19:29 UTC | correct |
| 268 | Best tested code: no code applies | table row "Bambu Lab A1 Combo 3D Printer with AMS lite", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 269 | Buy link https://dealectric.com/go/bambu-lab-a1-combo | table row "Bambu Lab A1 Combo 3D Printer with AMS lite", Buy link | 302 → https://us.store.bambulab.com/products/a1?skr=yes (matches offers.json merchant_url); store page is "Buy Bambu Lab A1: Full-Size Multi-Color 3D Printer for Begin" | correct |
| 270 | Product-name link /bambu-lab-a1-combo | table row "Bambu Lab A1 Combo 3D Printer with AMS lite", Product | dealectric.com/bambu-lab-a1-combo → HTTP 200 | correct |
| 271 | Store price $299 | table row "Bambu Lab A1 mini Combo 3D Printer with AMS lite", Store price | $299 — rendered store page, read 19:40 UTC | correct |
| 272 | Stock/shipping: pre-order, ships Jan 16, 2027 | table row "Bambu Lab A1 mini Combo 3D Printer with AMS lite", Store price cell | A1 mini Combo $299.00: "ETD: Ship around January 16, 2027", Backorder, read 19:40 UTC | correct |
| 273 | Best tested code: no code applies | table row "Bambu Lab A1 mini Combo 3D Printer with AMS lite", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 274 | Buy link https://dealectric.com/go/bambu-lab-a1-mini-combo | table row "Bambu Lab A1 mini Combo 3D Printer with AMS lite", Buy link | 302 → https://us.store.bambulab.com/products/a1-mini?skr=yes (matches offers.json merchant_url); store page is "Buy Bambu Lab A1 mini: Compact Multi-Color 3D Printer for Be" | correct |
| 275 | Product-name link /bambu-lab-a1-mini-combo | table row "Bambu Lab A1 mini Combo 3D Printer with AMS lite", Product | dealectric.com/bambu-lab-a1-mini-combo → HTTP 200 | correct |
| 276 | Store price $19.99 | table row "Bambu Lab AMS Hub - A1 Series", Store price | $19.99 — rendered store page, read 19:30 UTC | correct |
| 277 | Best tested code: no code applies | table row "Bambu Lab AMS Hub - A1 Series", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 278 | Buy link https://dealectric.com/go/bambu-lab-ams-hub-a1-series | table row "Bambu Lab AMS Hub - A1 Series", Buy link | 302 → https://us.store.bambulab.com/products/ams-hub-a1-series?skr=yes (matches offers.json merchant_url); store page is "AMS Hub - A1 Series \| Bambu Lab US Store" | correct |
| 279 | Product-name link /bambu-lab-ams-hub-a1-series | table row "Bambu Lab AMS Hub - A1 Series", Product | dealectric.com/bambu-lab-ams-hub-a1-series → HTTP 200 | correct |
| 280 | Store price $32.99 | table row "Bambu Lab AMS 2 Pro Switching Adapter", Store price | $32.99 — rendered store page, read 19:30 UTC | correct |
| 281 | Best tested code: no code applies | table row "Bambu Lab AMS 2 Pro Switching Adapter", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 282 | Buy link https://dealectric.com/go/bambu-lab-ams-2-pro-switching-adapter-us | table row "Bambu Lab AMS 2 Pro Switching Adapter", Buy link | 302 → https://us.store.bambulab.com/products/ams-2-pro-switching-adapter?skr=yes (matches offers.json merchant_url); store page is "AMS 2 Pro Switching Adapter \| Bambu Lab US Store" | correct |
| 283 | Product-name link /bambu-lab-ams-2-pro-switching-adapter-us | table row "Bambu Lab AMS 2 Pro Switching Adapter", Product | dealectric.com/bambu-lab-ams-2-pro-switching-adapter-us → HTTP 200 | correct |
| 284 | Store price $5.99 | table row "Bambu Lab Bambu Bus Cable - 6pin for AMS 2 Pro and AMS HT", Store price | $5.99 — rendered store page, read 19:30 UTC | correct |
| 285 | Stock: listed at $5.99 with no stock note (in stock implied) | table row "Bambu Lab Bambu Bus Cable - 6pin for AMS 2 Pro and AMS HT", Store price cell | Bambu Lab US shows the cable at $5.99 with "ETA: December 24, 2026" and only a "Notify Me When Available" button; it cannot be added to the cart (us.store.bambulab.com/products/bambu-bus-cable-6pin-for-ams-2-pro-and-ams-ht) (read 19:30 UTC) | wrong |
| 286 | Best tested code: no code applies | table row "Bambu Lab Bambu Bus Cable - 6pin for AMS 2 Pro and AMS HT", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 287 | Buy link https://dealectric.com/go/bambu-lab-ams-2-pro-6-pin-bus-cable | table row "Bambu Lab Bambu Bus Cable - 6pin for AMS 2 Pro and AMS HT", Buy link | 302 → https://us.store.bambulab.com/products/bambu-bus-cable-6pin-for-ams-2-pro-and-ams-ht?skr=yes (matches offers.json merchant_url); store page is "Bambu Bus Cable - 6pin for AMS 2 Pro and AMS HT \| Bambu Lab " | correct |
| 288 | Product-name link /bambu-lab-ams-2-pro-6-pin-bus-cable | table row "Bambu Lab Bambu Bus Cable - 6pin for AMS 2 Pro and AMS HT", Product | dealectric.com/bambu-lab-ams-2-pro-6-pin-bus-cable → HTTP 200 | correct |
| 289 | Store price $379.99 | table row "LONGER LK10 Plus Large-Format FDM 3D Printer", Store price | $379.99 — store product data (.js), US/USD view, read 18:59 UTC | correct |
| 290 | Best tested code: no code applies | table row "LONGER LK10 Plus Large-Format FDM 3D Printer", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 291 | Buy link https://dealectric.com/go/longer-lk10-plus | table row "LONGER LK10 Plus Large-Format FDM 3D Printer", Buy link | 302 → https://www.longer.net/cart/53261432127851:1 (matches offers.json merchant_url); store page is "LK10 Plus FDM 3D Printer" | correct |
| 292 | Product-name link /longer-lk10-plus | table row "LONGER LK10 Plus Large-Format FDM 3D Printer", Product | dealectric.com/longer-lk10-plus → HTTP 200 | correct |
| 293 | Store price $199 | table row "Bambu Lab A1 mini", Store price | $199 — rendered store page, read 19:30 UTC | correct |
| 294 | Stock/shipping: pre-order, ships Jan 15, 2027 | table row "Bambu Lab A1 mini", Store price cell | A1 mini $199.00: "ETD: Ship around January 15, 2027", Backorder, read 19:30 UTC | correct |
| 295 | Best tested code: no code applies | table row "Bambu Lab A1 mini", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 296 | Buy link https://dealectric.com/go/bambu-lab-a1-mini | table row "Bambu Lab A1 mini", Buy link | 302 → https://us.store.bambulab.com/products/a1-mini (matches offers.json merchant_url); store page is "Buy Bambu Lab A1 mini: Compact Multi-Color 3D Printer for Be" | correct |
| 297 | Product-name link /bambu-lab-a1-mini | table row "Bambu Lab A1 mini", Product | dealectric.com/bambu-lab-a1-mini → HTTP 200 | correct |
| 298 | Store price $449 | table row "Bambu Lab P2S", Store price | $449 — rendered store page, read 19:41 UTC | correct |
| 299 | Best tested code: no code applies | table row "Bambu Lab P2S", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 300 | Buy link https://dealectric.com/go/bambu-lab-p2s | table row "Bambu Lab P2S", Buy link | 302 → https://us.store.bambulab.com/products/p2s (matches offers.json merchant_url); store page is "Buy Bambu Lab P2S: Multi-filament 3D Printer \| Bambu Lab US " | correct |
| 301 | Product-name link /bambu-lab-p2s | table row "Bambu Lab P2S", Product | dealectric.com/bambu-lab-p2s → HTTP 200 | correct |
| 302 | Store price $449 | table row "Bambu Lab P2S", Store price | $449 — rendered store page, read 19:41 UTC | correct |
| 303 | Best tested code: no code applies | table row "Bambu Lab P2S", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 304 | Buy link https://dealectric.com/go/bambu-lab-p2s-2 | table row "Bambu Lab P2S", Buy link | 302 → https://us.store.bambulab.com/products/p2s?id=664977091405410307 (matches offers.json merchant_url); store page is "Buy Bambu Lab P2S: Multi-filament 3D Printer \| Bambu Lab US " | correct |
| 305 | Product-name link /bambu-lab-p2s-2 | table row "Bambu Lab P2S", Product | dealectric.com/bambu-lab-p2s-2 → HTTP 200 | correct |
| 306 | Store price $199 | table row "Bambu Lab A1 mini", Store price | $199 — rendered store page, read 19:30 UTC | correct |
| 307 | Stock/shipping: pre-order, ships Jan 15, 2027 | table row "Bambu Lab A1 mini", Store price cell | A1 mini $199.00: "ETD: Ship around January 15, 2027", Backorder, read 19:30 UTC | correct |
| 308 | Best tested code: no code applies | table row "Bambu Lab A1 mini", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 309 | Buy link https://dealectric.com/go/bambu-lab-a1-mini-2 | table row "Bambu Lab A1 mini", Buy link | 302 → https://us.store.bambulab.com/products/a1-mini (matches offers.json merchant_url); store page is "Buy Bambu Lab A1 mini: Compact Multi-Color 3D Printer for Be" | correct |
| 310 | Product-name link /bambu-lab-a1-mini-2 | table row "Bambu Lab A1 mini", Product | dealectric.com/bambu-lab-a1-mini-2 → HTTP 200 | correct |
| 311 | Store price $599 | table row "Bambu Lab X2D", Store price | $599 — rendered store page, read 19:41 UTC | correct |
| 312 | Stock/shipping: pre-order, ships Ship around December 24, 2026 | table row "Bambu Lab X2D", Store price cell | X2D $599.00: "ETD: Ship around December 24, 2026", Backorder (us.store.bambulab.com/products/x2d, X2D option). The date is right; the cell's wording doubles the verb ("ships Ship around") (read 19:41 UTC) | internally inconsistent |
| 313 | Best tested code: no code applies | table row "Bambu Lab X2D", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 314 | Buy link https://dealectric.com/go/bambu-lab-x2d | table row "Bambu Lab X2D", Buy link | 302 → https://us.store.bambulab.com/products/x2d (matches offers.json merchant_url); store page is "Buy Bambu Lab X2D: Affordable Dual-Nozzle 3D Printer \| Bambu" | correct |
| 315 | Product-name link /bambu-lab-x2d | table row "Bambu Lab X2D", Product | dealectric.com/bambu-lab-x2d → HTTP 200 | correct |
| 316 | Store price $1,449 | table row "Bambu Lab H2D", Store price | $1,449 — rendered store page, read 19:40 UTC | correct |
| 317 | Best tested code: no code applies | table row "Bambu Lab H2D", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 318 | Buy link https://dealectric.com/go/bambu-lab-h2d | table row "Bambu Lab H2D", Buy link | 302 → https://us.store.bambulab.com/products/h2d (matches offers.json merchant_url); store page is "Buy Bambu Lab H2D: Dual-Nozzle 3D Printer + Laser All-in-One" | correct |
| 319 | Product-name link /bambu-lab-h2d | table row "Bambu Lab H2D", Product | dealectric.com/bambu-lab-h2d → HTTP 200 | correct |
| 320 | Store price $649 | table row "QIDI Plus4", Store price | $649 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 321 | Best tested code: no code applies; price after code $649 | table row "QIDI Plus4", Best tested code | Cart test without buying: code DEALCTRIC5 was accepted and took $32.45 off, total $616.55 (us.qidi3d.com cart permalink for this variant). (read 19:50 UTC) | wrong |
| 322 | Buy link https://dealectric.com/go/qidi-plus4 | table row "QIDI Plus4", Buy link | 302 → https://us.qidi3d.com/products/plus4-3d-printer?variant=50737704501568 (matches offers.json merchant_url); store page is "QIDI Plus4 3D Printer" | correct |
| 323 | Product-name link /qidi-plus4 | table row "QIDI Plus4", Product | dealectric.com/qidi-plus4 → HTTP 200 | correct |
| 324 | Store price $449 | table row "Bambu Lab P2S", Store price | $449 — rendered store page, read 19:41 UTC | correct |
| 325 | Best tested code: no code applies | table row "Bambu Lab P2S", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 326 | Buy link https://dealectric.com/go/bambu-lab-p2s-3 | table row "Bambu Lab P2S", Buy link | 302 → https://us.store.bambulab.com/products/p2s (matches offers.json merchant_url); store page is "Buy Bambu Lab P2S: Multi-filament 3D Printer \| Bambu Lab US " | correct |
| 327 | Product-name link /bambu-lab-p2s-3 | table row "Bambu Lab P2S", Product | dealectric.com/bambu-lab-p2s-3 → HTTP 200 | correct |
| 328 | Store price $599 | table row "Bambu Lab X2D", Store price | $599 — rendered store page, read 19:41 UTC | correct |
| 329 | Stock/shipping: pre-order, ships Dec 24, 2026 | table row "Bambu Lab X2D", Store price cell | X2D $599.00: "ETD: Ship around December 24, 2026", Backorder, read 19:41 UTC | correct |
| 330 | Best tested code: no code applies | table row "Bambu Lab X2D", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 331 | Buy link https://dealectric.com/go/bambu-lab-x2d-2 | table row "Bambu Lab X2D", Buy link | 302 → https://us.store.bambulab.com/products/x2d (matches offers.json merchant_url); store page is "Buy Bambu Lab X2D: Affordable Dual-Nozzle 3D Printer \| Bambu" | correct |
| 332 | Product-name link /bambu-lab-x2d-2 | table row "Bambu Lab X2D", Product | dealectric.com/bambu-lab-x2d-2 → HTTP 200 | correct |
| 333 | Store price $1,099 | table row "Bambu Lab H2S", Store price | $1,099 — rendered store page, read 19:40 UTC | correct |
| 334 | Stock/shipping: pre-order, ships Dec 31, 2026 | table row "Bambu Lab H2S", Store price cell | H2S $1,099.00: "ETD: Ship around December 31, 2026", Backorder, read 19:40 UTC | correct |
| 335 | Best tested code: no code applies | table row "Bambu Lab H2S", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 336 | Buy link https://dealectric.com/go/bambu-lab-h2s | table row "Bambu Lab H2S", Buy link | 302 → https://us.store.bambulab.com/products/h2s (matches offers.json merchant_url); store page is "Buy Bambu Lab H2S: Biggest Build Volume 3D Printer \| Bambu L" | correct |
| 337 | Product-name link /bambu-lab-h2s | table row "Bambu Lab H2S", Product | dealectric.com/bambu-lab-h2s → HTTP 200 | correct |
| 338 | Store price $1,699 | table row "Bambu Lab S1", Store price | $1,699 — rendered store page, read 19:32 UTC | correct |
| 339 | Stock/shipping: pre-order, ships Jan 9, 2027 | table row "Bambu Lab S1", Store price cell | S1 $1,699.00: "ETD: Ship around January 09, 2027", Pre-order, read 19:32 UTC | correct |
| 340 | Best tested code: no code applies | table row "Bambu Lab S1", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 341 | Buy link https://dealectric.com/go/bambu-lab-s1 | table row "Bambu Lab S1", Buy link | 302 → https://us.store.bambulab.com/products/s1 (matches offers.json merchant_url); store page is "Buy Bambu Lab S1 3D Scanner: Easy, Precise Handheld Scanning" | correct |
| 342 | Product-name link /bambu-lab-s1 | table row "Bambu Lab S1", Product | dealectric.com/bambu-lab-s1 → HTTP 200 | correct |
| 343 | Store price $1,699 | table row "Bambu Lab S1", Store price | $1,699 — rendered store page, read 19:32 UTC | correct |
| 344 | Stock/shipping: pre-order, ships Jan 9, 2027 | table row "Bambu Lab S1", Store price cell | S1 $1,699.00: "ETD: Ship around January 09, 2027", Pre-order, read 19:32 UTC | correct |
| 345 | Best tested code: no code applies | table row "Bambu Lab S1", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 346 | Buy link https://dealectric.com/go/bambu-lab-s1-2 | table row "Bambu Lab S1", Buy link | 302 → https://us.store.bambulab.com/products/s1 (matches offers.json merchant_url); store page is "Buy Bambu Lab S1 3D Scanner: Easy, Precise Handheld Scanning" | correct |
| 347 | Product-name link /bambu-lab-s1-2 | table row "Bambu Lab S1", Product | dealectric.com/bambu-lab-s1-2 → HTTP 200 | correct |
| 348 | Store price $529 | table row "Sovol SV08", Store price | $529 — store product data (.js), US/USD view, read 19:01 UTC | correct |
| 349 | Best tested code: no code applies | table row "Sovol SV08", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 350 | Buy link https://dealectric.com/go/sovol-sv08-us | table row "Sovol SV08", Buy link | 302 → https://sovol3d.sjv.io/c/7945788/3963679/55332?subId1=sovol-sv08-us.cecb2005c5&u=https%3A%2F%2Fwww.sovol3d.com (matches offers.json merchant_url); store page is "Sovol SV08 3D Printer" | correct |
| 351 | Product-name link /sovol-sv08-us | table row "Sovol SV08", Product | dealectric.com/sovol-sv08-us → HTTP 200 | correct |
| 352 | Store price $259 | table row "Bambu Lab A1", Store price | $259 — rendered store page, read 19:39 UTC | correct |
| 353 | Best tested code: no code applies | table row "Bambu Lab A1", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 354 | Buy link https://dealectric.com/go/bambu-lab-a1 | table row "Bambu Lab A1", Buy link | 302 → https://us.store.bambulab.com/products/a1 (matches offers.json merchant_url); store page is "Buy Bambu Lab A1: Full-Size Multi-Color 3D Printer for Begin" | correct |
| 355 | Product-name link /bambu-lab-a1 | table row "Bambu Lab A1", Product | dealectric.com/bambu-lab-a1 → HTTP 200 | correct |
| 356 | Store price $349 | table row "Bambu Lab P1S", Store price | $349 — rendered store page, read 19:31 UTC | correct |
| 357 | Best tested code: no code applies | table row "Bambu Lab P1S", Best tested code | No code for this brand is listed anywhere on the page to test | correct |
| 358 | Buy link https://dealectric.com/go/bambu-lab-p1s | table row "Bambu Lab P1S", Buy link | 302 → https://us.store.bambulab.com/products/p1s (matches offers.json merchant_url); store page is "Buy Bambu Lab P1S: High-Speed Enclosed 3D Printer \| Bambu La" | correct |
| 359 | Product-name link /bambu-lab-p1s | table row "Bambu Lab P1S", Product | dealectric.com/bambu-lab-p1s → HTTP 200 | correct |
| 360 | Store price $999 | table row "Revopoint MetroX Blue Laser 3D Scanner", Store price | $999 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 361 | Stock/shipping: sold out; last listed price | table row "Revopoint MetroX Blue Laser 3D Scanner", Store price cell | MetroX Standard Edition $999.00, unavailable (sold out), read 19:00 UTC | correct |
| 362 | Best tested code: no code applies | table row "Revopoint MetroX Blue Laser 3D Scanner", Best tested code | No code for this brand is listed anywhere on the page to test (product sold out) | correct |
| 363 | Buy link https://dealectric.com/go/revopoint-metrox-3d-scanner | table row "Revopoint MetroX Blue Laser 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/products/3d-laser-scanner-metrox?variant=51666981060973 (matches offers.json merchant_url); store page is "Revopoint MetroX & MetroX Pro: Blue Laser Line and Full-fiel" | correct |
| 364 | Product-name link /revopoint-metrox-3d-scanner | table row "Revopoint MetroX Blue Laser 3D Scanner", Product | dealectric.com/revopoint-metrox-3d-scanner → HTTP 200 | correct |
| 365 | Store price $999 | table row "Revopoint MetroX Blue Laser and Full-field Structured Light 3D Scanner", Store price | $999 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 366 | Stock/shipping: sold out; last listed price | table row "Revopoint MetroX Blue Laser and Full-field Structured Light 3D Scanner", Store price cell | MetroX Standard Edition $999.00, unavailable (sold out), read 19:00 UTC | correct |
| 367 | Best tested code: no code applies | table row "Revopoint MetroX Blue Laser and Full-field Structured Light 3D Scanner", Best tested code | No code for this brand is listed anywhere on the page to test (product sold out) | correct |
| 368 | Buy link https://dealectric.com/go/revopoint-metrox-standard | table row "Revopoint MetroX Blue Laser and Full-field Structured Light 3D Scanner", Buy link | 302 → https://www.revopoint3d.com/products/3d-laser-scanner-metrox?variant=51666981060973 (matches offers.json merchant_url); store page is "Revopoint MetroX & MetroX Pro: Blue Laser Line and Full-fiel" | correct |
| 369 | Product-name link /revopoint-metrox-standard | table row "Revopoint MetroX Blue Laser and Full-field Structured Light 3D Scanner", Product | dealectric.com/revopoint-metrox-standard → HTTP 200 | correct |
| 370 | Store price $349 | table row "QIDI Q2C", Store price | $349 — store product data (.js), US/USD view, read 19:00 UTC | correct |
| 371 | Stock/shipping: sold out; last listed price | table row "QIDI Q2C", Store price cell | Q2C $349.00 "Sold Out" (both Q2C variants unavailable), read 19:00 UTC | correct |
| 372 | Best tested code: no code applies | table row "QIDI Q2C", Best tested code | No code for this brand is listed anywhere on the page to test (product sold out) | correct |
| 373 | Buy link https://dealectric.com/go/qidi-q2c | table row "QIDI Q2C", Buy link | 302 → https://us.qidi3d.com/products/q2c (matches offers.json merchant_url); store page is "QIDI Q2C 3D Printer" | correct |
| 374 | Product-name link /qidi-q2c | table row "QIDI Q2C", Product | dealectric.com/qidi-q2c → HTTP 200 | correct |
| 375 | Store price $1,999 | table row "Bambu Lab H2C AMS Combo", Store price | $1,999 — rendered store page, read 19:31 UTC | correct |
| 376 | Stock/shipping: sold out; last listed price | table row "Bambu Lab H2C AMS Combo", Store price cell | H2C AMS Combo $1,999.00: "RESTOCKING", "Notify Me When Available", read 19:31 UTC | correct |
| 377 | Best tested code: no code applies | table row "Bambu Lab H2C AMS Combo", Best tested code | No code for this brand is listed anywhere on the page to test (product sold out) | correct |
| 378 | Buy link https://dealectric.com/go/bambu-lab-h2c-ams-combo | table row "Bambu Lab H2C AMS Combo", Buy link | 302 → https://us.store.bambulab.com/products/h2c (matches offers.json merchant_url); store page is "Buy Bambu Lab H2C: Vortek Multi-Material 3D Printer \| Bambu " | correct |
| 379 | Product-name link /bambu-lab-h2c-ams-combo | table row "Bambu Lab H2C AMS Combo", Product | dealectric.com/bambu-lab-h2c-ams-combo → HTTP 200 | correct |
| 380 | Amazon link for FLASHFORGE Adventurer 5M Pro 3D Printer (dp/B0CFD49V4S) | "Sold on Amazon.com" line under the table | amazon.com/dp/B0CFD49V4S lands on ASIN B0CFD49V4S "FLASHFORGE Adventurer 5M Pro 3D Printer, One-Click Auto-Prin", $339.00, read 19:54 UTC | correct |
| 381 | Amazon link for Snapmaker U1 3D Printer (dp/B0GYP89RTN) | "Sold on Amazon.com" line under the table | amazon.com/dp/B0GYP89RTN lands on ASIN B0GYP89RTN "Snapmaker U1 3D Printer,4-Toolhead with 5s Toolchanger,Multi", $699.00, read 19:55 UTC | correct |
| 382 | Amazon link for Anycubic Kobra 3 Max V2 3D Printer Only (dp/B0H715R6HV) | "Sold on Amazon.com" line under the table | amazon.com/dp/B0H715R6HV lands on ASIN B0H715R6HV "Anycubic Kobra 3 Max V2 3D Printer Only, 420×420×500mm³ Larg", $449.99, read 19:55 UTC | correct |
| 383 | Amazon link for Revopoint INSPIRE 2 3D Scanner (dp/B0G4LZY823) | "Sold on Amazon.com" line under the table | amazon.com/dp/B0G4LZY823 lands on ASIN B0G4LZY823 "Revopoint INSPIRE 2 3D Scanner, Outdoor Scan, for 3D Printin", $411.75, read 19:55 UTC | correct |
| 384 | Short answer: Mole 3D Scanner $179 with MO15 ($15, 8%, off $194) | short answer | cart: MO15 (-$15.00), $194.00 → $179.00, 19:12 UTC | correct |
| 385 | Short answer superlative: Mole is "the biggest discount confirmed at checkout" | short answer | By percent it still is: 7.7% (Seal Lite at today's $215 with $15 off is 7.0%) | correct |
| 386 | Short answer: QIDI Q2 $426.55 with DEALCTRIC5 ($22.45, 5%, off $449) | short answer | cart: DEALCTRIC5 (-$22.45), $449.00 → $426.55, 19:14 UTC | correct |
| 387 | Short answer links /go/3dmakerpro-mole-3d-scanner and /go/qidi-q2 | short answer | same links as the table rows (302, right products) | correct |
| 388 | Short answer: "3 of these 10 brands still have a sale running; still running today: BIQU" | short answer | At least seven of the ten stores show a sale today: 3DMakerpro "Christmas Sale Ends Dec 30", Creality Black Friday Sale page still up, QIDI "Christmas Sale", BIQU Christmas Sale to Dec 31, Phrozen "Christmas Sale: Save Up to 40%", Bambu Lab "Holiday Sale", LONGER "2026 Christmas Sales"; EINSTAR runs "Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31" (read 19:58 UTC) | wrong |
| 389 | "49 of the 95 3D printers, scanners and build plates below" | line under the short answer | The page shows 90 table rows plus 4 Amazon-only products = 94, not 95; and at least 11 rows marked "no code applies" accepted a code in the cart today (see row findings) (read 19:53 UTC) | internally inconsistent |
| 390 | Sale now: 3DMakerpro — Black Friday Sale: up to 50% off 3D scanners (on when we checked, Nov 29; no end date given) | "Sale dates for these brands" table, row 3DMakerpro (the same text repeats in the "Brand's sale now" column of that brand's product rows) | The store now runs "Christmas Sale · Up to 50% off selected models", "Christmas Sale Ends Dec 30 · 10:00 UTC"; the linked https://store.3dmakerpro.com/collections/black-friday returns "404 Not Found" (read 19:58 UTC) | wrong |
| 391 | Sale now: Creality — Black Friday Sale: up to 50% off with a 30-day price match (on when we checked, Nov 29) | "Sale dates for these brands" table, row Creality | store.creality.com/pages/black-friday-mega-sale still loads as "Creality Black Friday Sale: Up to 50% Off", read 19:58 UTC | correct |
| 392 | Sale now: QIDI — Nothing announced on QIDI's US site when we checked (2026-11-29). | "Sale dates for these brands" table, row QIDI (the same text repeats in the "Brand's sale now" column of that brand's product rows) | us.qidi3d.com home shows "Christmas Sale" / "Sale is underway!"; product pages print "USE CODE:30FOR700 Spend $700, Save $30" and "USE CODE:50FOR1000 Spend $1000, Save $50", and 30FOR700 took $30.00 off an $849.00 cart at 19:48 UTC, so the codes the Cyber Monday column calls "(ended)" still work (read 20:00 UTC) | wrong |
| 393 | Sale now: EINSTAR — Nothing announced on EINSTAR's US site when we checked (2026-11-29). | "Sale dates for these brands" table, row EINSTAR (the same text repeats in the "Brand's sale now" column of that brand's product rows) | einstar.com banner: "Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31!"; and the Black Friday prices are gone (EINSTAR 2 $1,249, Rockit $1,899, VEGA $1,999, Rigil Lite $3,499) (read 20:00 UTC) | wrong |
| 394 | Sale now: Revopoint — Nothing announced on Revopoint's US site when we checked (2026-11-29). | "Sale dates for these brands" table, row Revopoint | No sale banner on revopoint3d.com home (Christmas blog posts only), read 19:59 UTC | correct |
| 395 | Sale now: BIQU — Christmas Sale, Dec 10–31: up to 60% off (on now) | "Sale dates for these brands" table, row BIQU (the same text repeats in the "Brand's sale now" column of that brand's product rows) | The linked sale page is live, "End on Dec 31, 2026 (UTC+8)", but the only figure it shows is "Up to 50% Off"; "up to 60%" and the Dec 10 start were not found on it (read 19:58 UTC) | could not verify |
| 396 | Sale now: Phrozen — Nothing announced on Phrozen's US site when we checked (2026-11-29). | "Sale dates for these brands" table, row Phrozen (the same text repeats in the "Brand's sale now" column of that brand's product rows) | us.phrozen3d.com: "Christmas Sale: Save Up to 40% + Get a FREE Mystery Gift Box with Any Printer" (read 19:59 UTC) | wrong |
| 397 | Sale now: Sovol — Nothing announced on Sovol's US site when we checked (2026-11-29). | "Sale dates for these brands" table, row Sovol | No dated sale banner on sovol3d.com home, read 19:59 UTC | correct |
| 398 | Sale now: Bambu Lab — Nothing announced on Bambu Lab's US site when we checked (2026-11-29). | "Sale dates for these brands" table, row Bambu Lab (the same text repeats in the "Brand's sale now" column of that brand's product rows) | us.store.bambulab.com: "Holiday Deals — Christmas Bundles & festive savings!", "Holiday Sale"; product pages label prices "Extend Black Friday Price" (read 19:59 UTC) | wrong |
| 399 | Sale now: LONGER — Nothing announced on LONGER's US site when we checked (2026-11-29). | "Sale dates for these brands" table, row LONGER (the same text repeats in the "Brand's sale now" column of that brand's product rows) | longer.net: "2026 Christmas Sales \| Save Up to $2048 Off" (read 20:00 UTC) | wrong |
| 400 | Sale links: Creality and BIQU sale pages | "Sale dates for these brands" table | both load the brand's sale page (19:58 UTC); the 3DMakerpro link is in its row finding | correct |

### Findings

**black-friday-3d-printer-deals-1 — wrong**
- Page text: "$1,049 (pre-order, ships Jan 18, 2027)"
- Where: table row "QIDI Max4 Large Enclosed CoreXY 3D Printer", Store price cell
- Store now: QIDI's Max4 / Standard / Polar Cooler*1 option shows "In stock, ready to ship"; Shipping Notice: "Order will be shipped out from the US warehouse within 1-3 business days once it is processed." and "The Polar Cooler will be shipped separately within 1 month." No pre-order label, no Jan 18 date (us.qidi3d.com/products/max4?variant=51271374078272)
- Read: 19:06 UTC, 2026-12-19
- Corrected wording: $1,049 (in stock, ships in 1-3 business days; the free Polar Cooler gift ships separately within 1 month)

**black-friday-3d-printer-deals-2 — wrong**
- Page text: "$359"
- Where: table row "3DMakerpro Seal Lite 3D Scanner", Store price
- Store now: $215.00 (regular $359.00) at store.3dmakerpro.com/products/seal-lite, "Christmas Sale Ends Dec 30"; cart subtotal $215.00
- Read: 19:12 UTC, 2026-12-19
- Corrected wording: $215 (store price read 2026-12-19); code ECTRIC15 takes $15 (7%), $200 after code

**black-friday-3d-printer-deals-3 — wrong**
- Page text: "$344"
- Where: table row "3DMakerpro Seal Lite 3D Scanner", Price after code
- Store now: Cart test without buying: ECTRIC15 accepted: -$15.00 off $215.00, total $200.00 (not $344)
- Read: 19:12 UTC, 2026-12-19
- Corrected wording: ECTRIC15, $15 (7%) | $200

**black-friday-3d-printer-deals-4 — wrong**
- Page text: "$1,599"
- Where: table row "EINSTAR VEGA All-in-One Wireless 3D Scanner with built-in screen and computer", Store price
- Store now: $1,999.00 at www.einstar.com/products/einstar-vega (cart line $1,999.00)
- Read: 19:14 UTC, 2026-12-19
- Corrected wording: $1,999 (store price read 2026-12-19); EINSTARSAS takes $50 (3%), $1,949 after code

**black-friday-3d-printer-deals-5 — wrong**
- Page text: "$1,549"
- Where: table row "EINSTAR VEGA All-in-One Wireless 3D Scanner with built-in screen and computer", Price after code
- Store now: Cart test without buying: EINSTARSAS (-$50.00) off $1,999.00, total $1,949.00 (not $1,549)
- Read: 19:14 UTC, 2026-12-19
- Corrected wording: EINSTARSAS, $50 (3%) | $1,949

**black-friday-3d-printer-deals-6 — wrong**
- Page text: "$699"
- Where: table row "3DMakerpro Seal 3D Scanner", Store price
- Store now: $419.00 (regular $699.00) at store.3dmakerpro.com/products/seal, "Christmas Sale Ends Dec 30"; cart subtotal $419.00
- Read: 19:13 UTC, 2026-12-19
- Corrected wording: $419 (store price read 2026-12-19); code ECTRIC15 takes $15, $404 after code

**black-friday-3d-printer-deals-7 — wrong**
- Page text: "$684"
- Where: table row "3DMakerpro Seal 3D Scanner", Price after code
- Store now: Cart test without buying: ECTRIC15 accepted: -$15.00 off $419.00, total $404.00 (not $684)
- Read: 19:13 UTC, 2026-12-19
- Corrected wording: ECTRIC15, $15 (4%) | $404

**black-friday-3d-printer-deals-8 — could not verify**
- Page text: "$494 (ships approximately 30 days after payment; Revopoint gives Jan 18, 2027)"
- Where: table row "Revopoint INSPIRE 2 3D Scanner", Store price cell
- Store now: Revopoint's page says only "Ships approximately 30 days after payment." No ship date is shown on the product page or at the first checkout step; Jan 18 looks derived (Dec 18 + ~30 days), not given by Revopoint
- Read: 19:06 UTC, 2026-12-19
- Corrected wording: $494 (Revopoint: "ships approximately 30 days after payment"; no date given)

**black-friday-3d-printer-deals-9 — wrong**
- Page text: "no code applies"
- Where: table row "Revopoint MetroY Wireless Handheld Blue Laser 3D Scanner", Best tested code
- Store now: Cart test without buying: code SAS07 was accepted and took $21.90 off, total $1,073.10 (www.revopoint3d.com cart permalink for this variant).
- Read: 19:49 UTC, 2026-12-19
- Corrected wording: SAS07, $21.90 off; $1,073.10 after code

**black-friday-3d-printer-deals-10 — wrong**
- Page text: "$899"
- Where: table row "EINSTAR 2 Wireless Hybrid 3D Scanner", Store price
- Store now: $1,249.00 at www.einstar.com/products/einstar-2 (EINSTAR 2 option; rendered buy box and cart)
- Read: 19:05 UTC, 2026-12-19
- Corrected wording: $1,249 (store price read 2026-12-19); code EINSTARSAS takes $50, $1,199 after code

**black-friday-3d-printer-deals-11 — wrong**
- Page text: "no code applies"
- Where: table row "EINSTAR 2 Wireless Hybrid 3D Scanner", Best tested code
- Store now: Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $1,199.00 (off the store's $1,249.00) (www.einstar.com cart permalink for this variant).
- Read: 19:51 UTC, 2026-12-19
- Corrected wording: EINSTARSAS, $50.00 off; $1,199.00 after code

**black-friday-3d-printer-deals-12 — wrong**
- Page text: "$1,519"
- Where: table row "EINSTAR Rockit Wireless Hybrid 3D Scanner", Store price
- Store now: $1,899.00 at www.einstar.com/products/einstar-rockit (EINSTAR Rockit option; cart line $1,899.00)
- Read: 19:52 UTC, 2026-12-19
- Corrected wording: $1,899 (store price read 2026-12-19); code EINSTARSAS takes $50, $1,849 after code

**black-friday-3d-printer-deals-13 — wrong**
- Page text: "no code applies"
- Where: table row "EINSTAR Rockit Wireless Hybrid 3D Scanner", Best tested code
- Store now: Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $1,849.00 (off the store's $1,899.00) (www.einstar.com cart permalink for this variant).
- Read: 19:51 UTC, 2026-12-19
- Corrected wording: EINSTARSAS, $50.00 off; $1,849.00 after code

**black-friday-3d-printer-deals-14 — internally inconsistent**
- Page text: "QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2"
- Where: table row "QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2", Product / Buy link
- Store now: The link answers 302 to us.qidi3d.com/products/qidi-box?variant=53011328729408 (= offers.json), which is the "Plus5 / In Stock" box (SKU PLUS5BOX001), while the row is named for the Q2. On the store the "Q2 / In Stock" variant is Sold Out; "Q2 / Pre-Sale" is $228.00
- Read: 19:00 UTC, 2026-12-19
- Corrected wording: Name the row as the store does (QIDI Box, compatibility chosen on the page: Q2 version is pre-sale only) or link the Q2 variant

**black-friday-3d-printer-deals-15 — wrong**
- Page text: "no code applies"
- Where: table row "Revopoint Trackit SR Wireless Optical Tracking 3D Scanner", Best tested code
- Store now: Cart test without buying: code SAS07 was accepted and took $66.58 off, total $3,262.42 (www.revopoint3d.com cart permalink for this variant).
- Read: 19:50 UTC, 2026-12-19
- Corrected wording: SAS07, $66.58 off; $3,262.42 after code

**black-friday-3d-printer-deals-16 — wrong**
- Page text: "no code applies"
- Where: table row "EINSTAR EZ GO Wireless Handheld 3D Scanner", Best tested code
- Store now: Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $949.00 (www.einstar.com cart permalink for this variant).
- Read: 19:52 UTC, 2026-12-19
- Corrected wording: EINSTARSAS, $50.00 off; $949.00 after code

**black-friday-3d-printer-deals-17 — wrong**
- Page text: "no code applies"
- Where: table row "Revopoint RANGE 3 Pro Wireless 3D Scanner", Best tested code
- Store now: Cart test without buying: code SAS07 was accepted and took $8.72 off, total $427.28 (www.revopoint3d.com cart permalink for this variant).
- Read: 19:51 UTC, 2026-12-19
- Corrected wording: SAS07, $8.72 off; $427.28 after code

**black-friday-3d-printer-deals-18 — wrong**
- Page text: "no code applies"
- Where: table row "EINSTAR EinScan Rigil Standalone 3D Scanner", Best tested code
- Store now: Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $4,649.00 (www.einstar.com cart permalink for this variant).
- Read: 19:52 UTC, 2026-12-19
- Corrected wording: EINSTARSAS, $50.00 off; $4,649.00 after code

**black-friday-3d-printer-deals-19 — wrong**
- Page text: "$3,099"
- Where: table row "EINSTAR EinScan Rigil Lite Standalone 3D Scanner", Store price
- Store now: $3,499.00 at www.einstar.com (EinScan Rigil Lite 24GB+512GB; cart line $3,499.00)
- Read: 19:53 UTC, 2026-12-19
- Corrected wording: $3,499 (store price read 2026-12-19); code EINSTARSAS takes $50, $3,449 after code

**black-friday-3d-printer-deals-20 — wrong**
- Page text: "no code applies"
- Where: table row "EINSTAR EinScan Rigil Lite Standalone 3D Scanner", Best tested code
- Store now: Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $3,449.00 (off the store's $3,499.00) (www.einstar.com cart permalink for this variant).
- Read: 19:53 UTC, 2026-12-19
- Corrected wording: EINSTARSAS, $50.00 off; $3,449.00 after code

**black-friday-3d-printer-deals-21 — wrong**
- Page text: "no code applies"
- Where: table row "QIDI Q2 Combo Enclosed CoreXY 3D Printer with QIDI Box", Best tested code
- Store now: Cart test without buying: code DEALCTRIC5 was accepted and took $29.95 off, total $569.05 (us.qidi3d.com cart permalink for this variant).
- Read: 19:49 UTC, 2026-12-19
- Corrected wording: DEALCTRIC5, $29.95 off; $569.05 after code

**black-friday-3d-printer-deals-22 — wrong**
- Page text: "no code applies"
- Where: table row "QIDI Plus5 Combo Enclosed CoreXY 3D Printer with QIDI Box", Best tested code
- Store now: Cart test without buying: code DEALCTRIC5 was accepted and took $42.45 off, total $806.55 (us.qidi3d.com cart permalink for this variant). QIDI's own page code 30FOR700 also took $30.00 off this $849.00 cart (19:48).
- Read: 19:48 UTC, 2026-12-19
- Corrected wording: DEALCTRIC5, $42.45 off; $806.55 after code

**black-friday-3d-printer-deals-23 — wrong**
- Page text: "$5.99"
- Where: table row "Bambu Lab Bambu Bus Cable - 6pin for AMS 2 Pro and AMS HT", Store price cell
- Store now: Bambu Lab US shows the cable at $5.99 with "ETA: December 24, 2026" and only a "Notify Me When Available" button; it cannot be added to the cart (us.store.bambulab.com/products/bambu-bus-cable-6pin-for-ams-2-pro-and-ams-ht)
- Read: 19:30 UTC, 2026-12-19
- Corrected wording: $5.99 (out of stock; Bambu Lab gives ETA Dec 24, 2026)

**black-friday-3d-printer-deals-24 — internally inconsistent**
- Page text: "$599 (pre-order, ships Ship around December 24, 2026)"
- Where: table row "Bambu Lab X2D", Store price cell
- Store now: X2D $599.00: "ETD: Ship around December 24, 2026", Backorder (us.store.bambulab.com/products/x2d, X2D option). The date is right; the cell's wording doubles the verb ("ships Ship around")
- Read: 19:41 UTC, 2026-12-19
- Corrected wording: $599 (pre-order, ships around Dec 24, 2026)

**black-friday-3d-printer-deals-25 — wrong**
- Page text: "no code applies"
- Where: table row "QIDI Plus4", Best tested code
- Store now: Cart test without buying: code DEALCTRIC5 was accepted and took $32.45 off, total $616.55 (us.qidi3d.com cart permalink for this variant).
- Read: 19:50 UTC, 2026-12-19
- Corrected wording: DEALCTRIC5, $32.45 off; $616.55 after code

**black-friday-3d-printer-deals-26 — wrong**
- Page text: "3 of these 10 brands still have a sale running; still running today: BIQU Dec 10–31 (up to 60% off)."
- Where: short answer
- Store now: At least seven of the ten stores show a sale today: 3DMakerpro "Christmas Sale Ends Dec 30", Creality Black Friday Sale page still up, QIDI "Christmas Sale", BIQU Christmas Sale to Dec 31, Phrozen "Christmas Sale: Save Up to 40%", Bambu Lab "Holiday Sale", LONGER "2026 Christmas Sales"; EINSTAR runs "Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31"
- Read: 19:58 UTC, 2026-12-19
- Corrected wording: Recount from today's store banners (7 of 10 with a sale on) and name them

**black-friday-3d-printer-deals-27 — internally inconsistent**
- Page text: "49 of the 95 3D printers, scanners and build plates below have a code that passed"
- Where: line under the short answer
- Store now: The page shows 90 table rows plus 4 Amazon-only products = 94, not 95; and at least 11 rows marked "no code applies" accepted a code in the cart today (see row findings)
- Read: 19:53 UTC, 2026-12-19
- Corrected wording: Count the products actually listed (94) and the rows whose code passes

**black-friday-3d-printer-deals-28 — wrong**
- Page text: "Black Friday Sale: up to 50% off 3D scanners (on when we checked, Nov 29; no end date given)"
- Where: "Sale dates for these brands" table, row 3DMakerpro (the same text repeats in the "Brand's sale now" column of that brand's product rows)
- Store now: The store now runs "Christmas Sale · Up to 50% off selected models", "Christmas Sale Ends Dec 30 · 10:00 UTC"; the linked https://store.3dmakerpro.com/collections/black-friday returns "404 Not Found"
- Read: 19:58 UTC, 2026-12-19
- Corrected wording: Christmas Sale, until Dec 30: up to 50% off selected models (on now); link the live sale page

**black-friday-3d-printer-deals-29 — wrong**
- Page text: "Nothing announced on QIDI's US site when we checked (2026-11-29)."
- Where: "Sale dates for these brands" table, row QIDI (the same text repeats in the "Brand's sale now" column of that brand's product rows)
- Store now: us.qidi3d.com home shows "Christmas Sale" / "Sale is underway!"; product pages print "USE CODE:30FOR700 Spend $700, Save $30" and "USE CODE:50FOR1000 Spend $1000, Save $50", and 30FOR700 took $30.00 off an $849.00 cart at 19:48 UTC, so the codes the Cyber Monday column calls "(ended)" still work
- Read: 20:00 UTC, 2026-12-19
- Corrected wording: Christmas Sale (on now); codes 30FOR700 ($30 off $700+) and 50FOR1000 ($50 off $1,000+) still printed on product pages

**black-friday-3d-printer-deals-30 — wrong**
- Page text: "Nothing announced on EINSTAR's US site when we checked (2026-11-29)."
- Where: "Sale dates for these brands" table, row EINSTAR (the same text repeats in the "Brand's sale now" column of that brand's product rows)
- Store now: einstar.com banner: "Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31!"; and the Black Friday prices are gone (EINSTAR 2 $1,249, Rockit $1,899, VEGA $1,999, Rigil Lite $3,499)
- Read: 20:00 UTC, 2026-12-19
- Corrected wording: Buy Rigil, get a free $399 bundle, until Dec 31 (on now); Black Friday prices ended

**black-friday-3d-printer-deals-31 — could not verify**
- Page text: "Christmas Sale, Dec 10–31: up to 60% off (on now)"
- Where: "Sale dates for these brands" table, row BIQU (the same text repeats in the "Brand's sale now" column of that brand's product rows)
- Store now: The linked sale page is live, "End on Dec 31, 2026 (UTC+8)", but the only figure it shows is "Up to 50% Off"; "up to 60%" and the Dec 10 start were not found on it
- Read: 19:58 UTC, 2026-12-19
- Corrected wording: Christmas Sale, until Dec 31 (on now); quote the figure the sale page shows

**black-friday-3d-printer-deals-32 — wrong**
- Page text: "Nothing announced on Phrozen's US site when we checked (2026-11-29)."
- Where: "Sale dates for these brands" table, row Phrozen (the same text repeats in the "Brand's sale now" column of that brand's product rows)
- Store now: us.phrozen3d.com: "Christmas Sale: Save Up to 40% + Get a FREE Mystery Gift Box with Any Printer"
- Read: 19:59 UTC, 2026-12-19
- Corrected wording: Christmas Sale: up to 40% off plus a free mystery gift box with any printer (on now)

**black-friday-3d-printer-deals-33 — wrong**
- Page text: "Nothing announced on Bambu Lab's US site when we checked (2026-11-29)."
- Where: "Sale dates for these brands" table, row Bambu Lab (the same text repeats in the "Brand's sale now" column of that brand's product rows)
- Store now: us.store.bambulab.com: "Holiday Deals — Christmas Bundles & festive savings!", "Holiday Sale"; product pages label prices "Extend Black Friday Price"
- Read: 19:59 UTC, 2026-12-19
- Corrected wording: Holiday Sale: Christmas bundles and extended Black Friday prices (on now)

**black-friday-3d-printer-deals-34 — wrong**
- Page text: "Nothing announced on LONGER's US site when we checked (2026-11-29)."
- Where: "Sale dates for these brands" table, row LONGER (the same text repeats in the "Brand's sale now" column of that brand's product rows)
- Store now: longer.net: "2026 Christmas Sales | Save Up to $2048 Off"
- Read: 20:00 UTC, 2026-12-19
- Corrected wording: 2026 Christmas Sales: save up to $2,048 (on now)


## best-open-ear-headphones-with-mic

https://dealectric.com/best-open-ear-headphones-with-mic — 41 claims checked, 7 findings.

Pick check: the header Pick and the short answer name the same product (Shokz OpenComm2 2025) and it is in stock on Amazon at the stated price. No pick problem.

| # | claim | where | store value | verdict |
|---|---|---|---|---|
| 1 | Pick: Shokz OpenComm2 (2025), $134.95 on Amazon (checked 2026-12-17) | header Pick line | amazon.com/dp/B0DFWM4TWW: $134.95, In Stock, sold by Shokz Official, read 19:55 UTC | correct |
| 2 | Amazon link dp/B0DFWM4TWW (header and row) | header / table row Shokz OpenComm2 (2025) | lands on ASIN B0DFWM4TWW "SHOKZ OpenComm2 Open-Ear Bluetooth Headset, Noise-Canceling Mic", 19:55 UTC | correct |
| 3 | Row OpenComm2 (2025): $134.95 on Amazon | table row | $134.95 (list $159.95), 19:55 UTC | correct |
| 4 | Maker link shokz.com/products/opencomm2-2025-upgrade | table row, Model | "OpenComm2 2025 Upgrade", $134.95, available (shokz.com product data, 19:45 UTC) | correct |
| 5 | Row AeroClip 2: $143.99 on soundcore.com | table row | $143.99 (list $169.99) at www.soundcore.com, read 19:46 UTC | correct |
| 6 | Row AeroClip 2: (pre-order, ships Dec 20, 2026) | table row, Price | Soundcore: "Due to overwhelming demand, Orders will ship no later than December 20th." (no "pre-order" label; same date), read 19:46 UTC | correct |
| 7 | Buy link /go/soundcore-aeroclip-2 (row and prose) | table row / prose | 302 → www.soundcore.com/products/d1105-aeroclip-2-clip-on-earbuds-with-clearest-calls (= offers.json); page is the AeroClip 2 | correct |
| 8 | Product-name links /soundcore-aeroclip-2, /soundcore-aerofit-2 | table | HTTP 200 | correct |
| 9 | Row Nuroum OpenEar Pro 2: $129.00 (maker, 2026-11-08) | table row | $129.00 (was $149.99) at nuroum.com/business-headsets/openear-pro, read 19:47 UTC | correct |
| 10 | Nuroum links (Model and "Nuroum's page") | table row | lands on "Nuroum Open Ear Pro 2" product page | correct |
| 11 | Row OpenComm2 UC (2025): $169.95 on Amazon (checked 2026-12-18) | table row | amazon.com/dp/B0DFWM3H87: $169.95, In Stock, sold by Shokz Official, 19:54 UTC | correct |
| 12 | Amazon link dp/B0DFWM3H87 | table row | lands on "SHOKZ OpenComm2 UC Open-Ear Headset, USB-C Dongle" | correct |
| 13 | Maker link shokz.com/products/opencomm2uc-2025-upgrade | table row | "OpenComm2 UC 2025 Upgrade", $169.95 (compare-at $199.95), 19:45 UTC | correct |
| 14 | Row Shokz OpenFit 2: $179.95 on Amazon (checked 2026-12-18) | table row "Shokz OpenFit 2", Price | amazon.com/dp/B0DN11MTZ6 "SHOKZ OpenFit 2 Open-Ear Earhook Bluetooth Earbuds, Black": $179.00, "Only 14 left in stock", sold by World-Sellers Same Day Shipping (a third-party seller, not Shokz or Amazon) (read 19:54 UTC) | wrong |
| 15 | Amazon link dp/B0DN11MTZ6 | table row | lands on ASIN B0DN11MTZ6, OpenFit 2 Black | correct |
| 16 | Maker link shokz.com/products/openfit2 | table row | "OpenFit 2", $179.95, both colours unavailable (sold out), 19:45 UTC | correct |
| 17 | Row AeroFit 2: $69.99 on soundcore.com | table row | $69.99 (list $129.99), in stock, 19:47 UTC | correct |
| 18 | Buy link /go/soundcore-aerofit-2 | table row | 302 → www.soundcore.com/products/a3874-aerofit-2-open-earbuds (= offers.json) | correct |
| 19 | Row OpenDots 2: $139.95 on Amazon | table row | amazon.com/dp/B0GQ3MD31D: $139.95 (list $199.95), In Stock, Shokz Official, 19:54 UTC | correct |
| 20 | Amazon link dp/B0GQ3MD31D and maker link shokz.com/products/opendots-2 | table row | both land on OpenDots 2 ($139.95 at Shokz too) | correct |
| 21 | Row Bose Ultra Open Earbuds (2nd Gen): $259 on Amazon | table row | amazon.com/dp/B0HF8PYLWS: $259.00 (list $299.00), In Stock, sold by Amazon.com, 19:54 UTC | correct |
| 22 | Amazon link dp/B0HF8PYLWS and bose.com link | table row | both land on Bose Ultra Open Earbuds (2nd Gen); bose.com $259.00 | correct |
| 23 | Price per talk hour: OpenComm2 $8.43, Nuroum $10.75, AeroClip 2 $28.80 / $7.20 | prose "What the differences mean" | 134.95/16=8.43; 129.00/12=10.75; 143.99/5=28.80; 143.99/20=7.20 at today's prices | correct |
| 24 | OpenComm2 UC $12.50 per talk hour ($199.95 ÷ 16 h) | prose "Price per rated talk hour" | The UC is $169.95 today at Shokz (compare-at $199.95) and on Amazon, which is also the price in this page's own table; $169.95 ÷ 16 h = $10.62 (read 19:45 UTC) | wrong |
| 25 | UC extra cost "$65.00 more ($199.95 − $134.95)" | prose "What the UC's extra cost buys" | UC $169.95 at Shokz and Amazon, OpenComm2 $134.95: the difference is $35.00 (read 19:54 UTC) | wrong |
| 26 | "the Nuroum costs $70.95 less than the OpenComm2 UC ($199.95 − $129.00)" | prose "Cheapest boom headset with a dongle" | UC $169.95 at Shokz and Amazon; Nuroum $129.00: the difference is $40.95 (read 19:47 UTC) | wrong |
| 27 | Fits table: AeroClip 2 "with a ship date of Dec 20, 2026 at Soundcore" | fits table | "Orders will ship no later than December 20th", 19:46 UTC | correct |
| 28 | Fits table: OpenFit 2 "was $139.95 on Amazon (checked 2026-12-08)" | fits table, row "Music and workouts with the odd call" | Amazon dp/B0DN11MTZ6 is $179.00 today (third-party seller); the page's own table says $179.95. Sold out at Shokz is still true (read 19:54 UTC) | wrong |
| 29 | Fits table: OpenFit 2 "sold out at Shokz's US store" | fits table | shokz.com OpenFit 2: both variants unavailable, 19:45 UTC | correct |
| 30 | Prose: AeroClip 2 $143.99 at Soundcore, ship date Dec 20, 2026 | prose "Call hours are not music hours" | $143.99; "ship no later than December 20th". The "no automatic discount in the cart" clause was not re-tested (Soundcore's cart link did not open a cart) | correct |
| 31 | Not recommended: first-gen AeroClip $99.99 (list $169.99) | prose | www.soundcore.com/products/a3388-aeroclip-open-earbuds: $99.99, list $169.99, 19:47 UTC | correct |
| 32 | "The AeroClip 2 costs $143.99 … $44.00 less ($143.99 − $99.99)" | prose "Not recommended" | Both prices are right ($143.99 and $99.99), but the sentence has the AeroClip 2 costing "$44.00 less"; it costs $44.00 more than the first-generation AeroClip (read 19:47 UTC) | internally inconsistent |
| 33 | Sources: OpenComm2 (2025) $134.95 (maker store) | sources | shokz.com $134.95, 19:45 UTC | correct |
| 34 | Sources: Shokz OpenComm2 UC (2025): $199.95 (maker store, read 2026-11-08) | sources | shokz.com/products/opencomm2uc-2025-upgrade: $169.95, compare-at $199.95 (both USB-A and USB-C variants) (read 19:45 UTC) | wrong |
| 35 | Sources: AeroClip 2 $143.99; ship date Dec 20, 2026 | sources | $143.99; ships no later than December 20th | correct |
| 36 | Sources: Nuroum OpenEar Pro 2 $129.00 | sources | $129.00 | correct |
| 37 | Sources: AeroFit 2 $69.99 | sources | $69.99 | correct |
| 38 | Sources: OpenFit 2 $179.95; sold out at the maker store | sources | shokz.com $179.95, unavailable | correct |
| 39 | Sources: OpenDots 2 $139.95 (regular $199.95) | sources | shokz.com $139.95, compare-at $199.95 | correct |
| 40 | Sources: Bose $259.00 (regular $299.00) | sources | bose.com $259.00 / $299.00, 19:47 UTC | correct |
| 41 | Sources: first-generation AeroClip $99.99 (list $169.99) | sources | $99.99 / $169.99 | correct |

### Findings

**best-open-ear-headphones-with-mic-1 — wrong**
- Page text: "$179.95 on Amazon (checked 2026-12-18)"
- Where: table row "Shokz OpenFit 2", Price
- Store now: amazon.com/dp/B0DN11MTZ6 "SHOKZ OpenFit 2 Open-Ear Earhook Bluetooth Earbuds, Black": $179.00, "Only 14 left in stock", sold by World-Sellers Same Day Shipping (a third-party seller, not Shokz or Amazon)
- Read: 19:54 UTC, 2026-12-19
- Corrected wording: $179.00 on Amazon from a third-party seller (checked 2026-12-19)

**best-open-ear-headphones-with-mic-2 — wrong**
- Page text: "OpenComm2 UC $12.50 ($199.95 ÷ 16 h)"
- Where: prose "Price per rated talk hour"
- Store now: The UC is $169.95 today at Shokz (compare-at $199.95) and on Amazon, which is also the price in this page's own table; $169.95 ÷ 16 h = $10.62
- Read: 19:45 UTC, 2026-12-19
- Corrected wording: OpenComm2 UC $10.62 ($169.95 ÷ 16 h)

**best-open-ear-headphones-with-mic-3 — wrong**
- Page text: "$65.00 more ($199.95 − $134.95)"
- Where: prose "What the UC's extra cost buys"
- Store now: UC $169.95 at Shokz and Amazon, OpenComm2 $134.95: the difference is $35.00
- Read: 19:54 UTC, 2026-12-19
- Corrected wording: $35.00 more ($169.95 − $134.95)

**best-open-ear-headphones-with-mic-4 — wrong**
- Page text: "the Nuroum costs $70.95 less than the OpenComm2 UC ($199.95 − $129.00)"
- Where: prose "Cheapest boom headset with a dongle"
- Store now: UC $169.95 at Shokz and Amazon; Nuroum $129.00: the difference is $40.95
- Read: 19:47 UTC, 2026-12-19
- Corrected wording: the Nuroum costs $40.95 less than the OpenComm2 UC ($169.95 − $129.00)

**best-open-ear-headphones-with-mic-5 — wrong**
- Page text: "was $139.95 on Amazon (checked 2026-12-08)"
- Where: fits table, row "Music and workouts with the odd call"
- Store now: Amazon dp/B0DN11MTZ6 is $179.00 today (third-party seller); the page's own table says $179.95. Sold out at Shokz is still true
- Read: 19:54 UTC, 2026-12-19
- Corrected wording: which is sold out at Shokz's US store and $179.00 on Amazon from a third-party seller (checked 2026-12-19)

**best-open-ear-headphones-with-mic-6 — internally inconsistent**
- Page text: "$44.00 less ($143.99 − $99.99)"
- Where: prose "Not recommended"
- Store now: Both prices are right ($143.99 and $99.99), but the sentence has the AeroClip 2 costing "$44.00 less"; it costs $44.00 more than the first-generation AeroClip
- Read: 19:47 UTC, 2026-12-19
- Corrected wording: The AeroClip 2 costs $143.99 at Soundcore, $44.00 more ($143.99 − $99.99)

**best-open-ear-headphones-with-mic-7 — wrong**
- Page text: "Shokz OpenComm2 UC (2025): $199.95"
- Where: sources
- Store now: shokz.com/products/opencomm2uc-2025-upgrade: $169.95, compare-at $199.95 (both USB-A and USB-C variants)
- Read: 19:45 UTC, 2026-12-19
- Corrected wording: Shokz OpenComm2 UC (2025): $169.95 (regular $199.95, read 2026-12-19)


## ugreen-discount-codes

https://dealectric.com/ugreen-discount-codes — 277 claims checked, 26 findings.

Every product row was read on UGREEN's US stores (us.ugreen.com and ai.ugreen.com). UGREEN prints a product code on 14 in-stock product pages that this page marks "no code applies"; each of those codes was entered in the cart and accepted. The banner code 26XMAS was tried on every other in-stock "no code applies" row: it took money off one (the Nexode 200W power bank) and nothing off the rest.

| # | claim | where | store value | verdict |
|---|---|---|---|---|
| 1 | Code UL15976: "$34 off … (the cart takes $34.00 off $109.99)" | codes table, row UL15976, "What it takes off" (same text in the intro paragraph) | Cart test without buying: UL15976 (-$26.40), $109.99 → $83.59; UGREEN's page prints "$83.59 with code, Save 24%, Code: UL15976". The page's own log and product row say $26.40 (read 19:15 UTC) | wrong |
| 2 | Code UL55549: $50 off the Nexode 500W (cart takes $50.00 off $249.99) | codes table, row UL55549 | cart: UL55549 (-$50.00), $249.99 → $199.99, 19:15 UTC; UGREEN prints "Save 20% Code: UL55549" | correct |
| 3 | Code UL75247: "30% off the MagFlow Pro Qi2 25W magnetic charger only (UGREEN's page: 'Save 30%')" | codes table, row UL75247, "What it takes off" (same text in the intro paragraph) | Cart: UL75247 (-$11.50), $49.99 → $38.49, which is 23%; UGREEN's page now prints "$38.49 with code, Save 23%, Code: UL75247" (read 19:17 UTC) | wrong |
| 4 | Code UL75248: "20% off the MagFlow Pro Qi2 25W 2-in-1 stand only (UGREEN's page: 'Save 20%')" | codes table, row UL75248, "What it takes off" (same text in the intro paragraph) | Cart: UL75248 (-$12.00), $99.99 → $87.99, which is 12%; UGREEN's page now prints "$87.99 with code, Save 12%, Code: UL75248" (read 19:18 UTC) | wrong |
| 5 | UL15976 last passing cart test: $26.40 off | codes table, "Last passing cart test" | cart today: -$26.40, total $83.59, 19:15 UTC | correct |
| 6 | Cart test log: UL15976 took $26.40 off, total $83.59 | cart test log table | cart today: same figures, 19:15 UTC | correct |
| 7 | UL55549 last passing cart test: $50 off | codes table, "Last passing cart test" | cart today: -$50, total $199.99, 19:15 UTC | correct |
| 8 | Cart test log: UL55549 took $50 off, total $199.99 | cart test log table | cart today: same figures, 19:15 UTC | correct |
| 9 | UL75247 last passing cart test: $11.50 off | codes table, "Last passing cart test" | cart today: -$11.50, total $38.49, 19:17 UTC | correct |
| 10 | Cart test log: UL75247 took $11.50 off, total $38.49 | cart test log table | cart today: same figures, 19:17 UTC | correct |
| 11 | UL75248 last passing cart test: $12 off | codes table, "Last passing cart test" | cart today: -$12, total $87.99, 19:18 UTC | correct |
| 12 | Cart test log: UL75248 took $12 off, total $87.99 | cart test log table | cart today: same figures, 19:18 UTC | correct |
| 13 | Store sales line: "Christmas Sale … 8% Off $89+ \| 8% Off $159+ \| 15% Off $219+ ( ) (on now)" | store sales line above the codes table | The line gives 8% for two different tiers and carries an empty "( )". UGREEN's banner today: "Up to 45% Off + Up to Extra 10%Off \| Code: 26XMAS"; in the cart 26XMAS took $4.49 (5%) off an $89.99 Nexode 200W power bank (19:19 UTC) (read 19:19 UTC) | internally inconsistent |
| 14 | Price $49.99 | product table row "UGREEN MagFlow Pro Qi2 25W Magnetic Wireless Charger with Cooling", Price | $49.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 15 | Code UL75247, saves $11.50, $38.49 after code (applied by the buy link) | product table row "UGREEN MagFlow Pro Qi2 25W Magnetic Wireless Charger with Cooling" | cart today: UL75247 accepted, same saving and total, 19:17 UTC | correct |
| 16 | Buy link https://dealectric.com/go/ugreen-magflow-pro-qi2-25w-magnetic-charger | product table row "UGREEN MagFlow Pro Qi2 25W Magnetic Wireless Charger with Cooling", Buy link | 302 → https://us.ugreen.com/discount/UL75247?redirect=%2Fproducts%2Fmagflow-pro-qi2-25w-magnetic-wire (= offers.json product); store page "UGREEN MagFlow Pro Qi2 25W Magnetic Charger with C" | correct |
| 17 | Product-name link /ugreen-magflow-pro-qi2-25w-magnetic-charger | product table row "UGREEN MagFlow Pro Qi2 25W Magnetic Wireless Charger with Cooling" | HTTP 200 | correct |
| 18 | Price $99.99 | product table row "UGREEN MagFlow Pro Qi2 25W 2-in-1 Wireless Charging Stand with Cooling", Price | $99.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 19 | Code UL75248, saves $12, $87.99 after code (applied by the buy link) | product table row "UGREEN MagFlow Pro Qi2 25W 2-in-1 Wireless Charging Stand with Cooling" | cart today: UL75248 accepted, same saving and total, 19:18 UTC | correct |
| 20 | Buy link https://dealectric.com/go/ugreen-magflow-pro-qi2-25w-2-in-1-stand | product table row "UGREEN MagFlow Pro Qi2 25W 2-in-1 Wireless Charging Stand with Cooling", Buy link | 302 → https://us.ugreen.com/discount/UL75248?redirect=%2Fproducts%2Fmagflow-pro-qi2-25w-2-in-1-wirele (= offers.json product); store page "UGREEN MagFlow Pro Qi2 25W 2-in-1 Wireless Charger" | correct |
| 21 | Product-name link /ugreen-magflow-pro-qi2-25w-2-in-1-stand | product table row "UGREEN MagFlow Pro Qi2 25W 2-in-1 Wireless Charging Stand with Cooling" | HTTP 200 | correct |
| 22 | Price $119.99 | product table row "UGREEN MagFlow Qi2 25W 3-in-1 Foldable Wireless Charging Station", Price | $119.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 23 | Stock: sold out | product table row "UGREEN MagFlow Qi2 25W 3-in-1 Foldable Wireless Charging Station", Price | variant unavailable (Sold out) on the store, read 19:07 UTC | correct |
| 24 | "no code applies" | product table row "UGREEN MagFlow Qi2 25W 3-in-1 Foldable Wireless Charging Station", Code | product sold out; nothing to test | correct |
| 25 | Buy link https://dealectric.com/go/ugreen-magflow-qi2-25w-3-in-1-foldable-station | product table row "UGREEN MagFlow Qi2 25W 3-in-1 Foldable Wireless Charging Station", Buy link | 302 → https://us.ugreen.com/products/magflow-qi2-25w-3-in-1-wireless-charger (= offers.json product); store page "UGREEN MagFlow Qi2 25W 3-in-1 Wireless Charger wit" | correct |
| 26 | Product-name link /ugreen-magflow-qi2-25w-3-in-1-foldable-station | product table row "UGREEN MagFlow Qi2 25W 3-in-1 Foldable Wireless Charging Station" | HTTP 200 | correct |
| 27 | Alternative line: Checked Dec 20: sold out. Close match that ships now: UGREEN MagFlow 3-in-1 Foldable Magnetic Wireless Charger, Same foldable 3-in-1, 25 W Qi2 and inc | product table, alternative line | ugreen-magflow-qi2-25w-3-in-1-foldable-55964: $98.99, available True (store product data (.js), US/USD view, read 19:07 UTC); link 302 → https://us.ugreen.com/products/ugreen-25w-3-in-1-iphone-charger-stand?variant=41 | correct |
| 28 | Price $89.99 | product table row "UGREEN Nexode 200W Power Bank", Price | $89.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 29 | "no code applies"; after-code price $89.99 | product table row "UGREEN Nexode 200W Power Bank", Code | UGREEN's site banner prints "Code: 26XMAS"; in the cart it took −$4.49 off this power bank at $89.99, total $85.50 (read 19:19 UTC) | wrong |
| 30 | Buy link https://dealectric.com/go/ugreen-nexode-25000mah-200w-power-bank | product table row "UGREEN Nexode 200W Power Bank", Buy link | 302 → https://us.ugreen.com/products/ugreen-nexode-power-bank-25000mah-200w-with-smart-digital-displa (= offers.json product); store page "UGREEN Nexode Power Bank 25000mAh 200W with Smart " | correct |
| 31 | Product-name link /ugreen-nexode-25000mah-200w-power-bank | product table row "UGREEN Nexode 200W Power Bank" | HTTP 200 | correct |
| 32 | Price $39.98 | product table row "UGREEN Nexode 100W 4-Port GaN Charger", Price | $42.99 (compare-at $54.99) on us.ugreen.com; cart line $42.99 (read 19:28 UTC) | wrong |
| 33 | "no code applies" | product table row "UGREEN Nexode 100W 4-Port GaN Charger", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $42.99), 20:27 UTC | correct |
| 34 | Buy link https://dealectric.com/go/ugreen-nexode-100w-4-port-gan-charger | product table row "UGREEN Nexode 100W 4-Port GaN Charger", Buy link | 302 → https://us.ugreen.com/products/100w-3c1a-gan-fast-charger (= offers.json product); store page "UGREEN Nexode 100W 4-Port Charger" | correct |
| 35 | Product-name link /ugreen-nexode-100w-4-port-gan-charger | product table row "UGREEN Nexode 100W 4-Port GaN Charger" | HTTP 200 | correct |
| 36 | Price $619.99 | product table row "UGREEN NASync DXP4800 Plus 4-Bay NAS", Price | $619.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 37 | "no code applies" | product table row "UGREEN NASync DXP4800 Plus 4-Bay NAS", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $619.99), 20:16 UTC | correct |
| 38 | Buy link https://dealectric.com/go/ugreen-nasync-dxp4800-plus | product table row "UGREEN NASync DXP4800 Plus 4-Bay NAS", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dxp4800-plus-nas-storage?variant=45573994512578 (= offers.json product); store page "UGREEN NASync DXP4800 Plus" | correct |
| 39 | Product-name link /ugreen-nasync-dxp4800-plus | product table row "UGREEN NASync DXP4800 Plus 4-Bay NAS" | HTTP 200 | correct |
| 40 | Price $379.99 | product table row "UGREEN NASync DXP2800 2-Bay NAS", Price | $379.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 41 | "no code applies" | product table row "UGREEN NASync DXP2800 2-Bay NAS", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $379.99), 20:16 UTC | correct |
| 42 | Buy link https://dealectric.com/go/ugreen-nasync-dxp2800 | product table row "UGREEN NASync DXP2800 2-Bay NAS", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826 (= offers.json product); store page "UGREEN NASync DXP2800" | correct |
| 43 | Product-name link /ugreen-nasync-dxp2800 | product table row "UGREEN NASync DXP2800 2-Bay NAS" | HTTP 200 | correct |
| 44 | Price $67.99 | product table row "UGREEN Nexode 200W 4-Port GaN Charger", Price | $67.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 45 | "no code applies" | product table row "UGREEN Nexode 200W 4-Port GaN Charger", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $67.99), 20:30 UTC | correct |
| 46 | Buy link https://dealectric.com/go/ugreen-nexode-200w-4-port-charger | product table row "UGREEN Nexode 200W 4-Port GaN Charger", Buy link | 302 → https://us.ugreen.com/products/ugreen-200w-dual-laptop-type-c-charge (= offers.json product); store page "UGREEN 200W 4-Port Laptop Charger" | correct |
| 47 | Product-name link /ugreen-nexode-200w-4-port-charger | product table row "UGREEN Nexode 200W 4-Port GaN Charger" | HTTP 200 | correct |
| 48 | Price $249.99 | product table row "UGREEN Nexode 500W 6-Port Desktop Charger", Price | $249.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 49 | Code UL55549, saves $50, $199.99 after code (applied by the buy link) | product table row "UGREEN Nexode 500W 6-Port Desktop Charger" | cart today: UL55549 accepted, same saving and total, 19:15 UTC | correct |
| 50 | Buy link https://dealectric.com/go/ugreen-nexode-500w-6-port-desktop-charger | product table row "UGREEN Nexode 500W 6-Port Desktop Charger", Buy link | 302 → https://us.ugreen.com/discount/UL55549?redirect=%2Fproducts%2Fugreen-500w-usbc-desktop-charger (= offers.json product); store page "UGREEN Nexode 500W 6-Port Desktop Charger" | correct |
| 51 | Product-name link /ugreen-nexode-500w-6-port-desktop-charger | product table row "UGREEN Nexode 500W 6-Port Desktop Charger" | HTTP 200 | correct |
| 52 | Price $799.99 | product table row "UGREEN NASync DXP480T Plus All-NVMe NAS", Price | $799.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 53 | "no code applies" | product table row "UGREEN NASync DXP480T Plus All-NVMe NAS", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $799.99), 20:16 UTC | correct |
| 54 | Buy link https://dealectric.com/go/ugreen-nasync-dxp480t-plus | product table row "UGREEN NASync DXP480T Plus All-NVMe NAS", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dxp480t-plus-nas-storage?variant=45598323605698 (= offers.json product); store page "UGREEN NASync DXP480T Plus" | correct |
| 55 | Product-name link /ugreen-nasync-dxp480t-plus | product table row "UGREEN NASync DXP480T Plus All-NVMe NAS" | HTTP 200 | correct |
| 56 | Price $39.89 | product table row "UGREEN Nexode 65W 3-Port GaN Travel Charger with US", Price | $39.89 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 57 | "no code applies" | product table row "UGREEN Nexode 65W 3-Port GaN Travel Charger with US", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $39.89), 20:22 UTC | correct |
| 58 | Buy link https://dealectric.com/go/ugreen-nexode-65w-travel-charger-us-uk-eu | product table row "UGREEN Nexode 65W 3-Port GaN Travel Charger with US", Buy link | 302 → https://us.ugreen.com/products/ugreen-65w-nexode-gan-usb-c-3-port-charger-with-us-uk-eu-plug-fo (= offers.json product); store page "UGREEN Nexode 65W 3-Port Travel Charger with US/UK" | correct |
| 59 | Product-name link /ugreen-nexode-65w-travel-charger-us-uk-eu | product table row "UGREEN Nexode 65W 3-Port GaN Travel Charger with US" | HTTP 200 | correct |
| 60 | Price $42.99 | product table row "UGREEN USB-C Switch", Price | $42.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 61 | Stock: sold out | product table row "UGREEN USB-C Switch", Price | variant unavailable (Sold out) on the store, read 19:08 UTC | correct |
| 62 | "no code applies" | product table row "UGREEN USB-C Switch", Code | product sold out; nothing to test | correct |
| 63 | Buy link https://dealectric.com/go/ugreen-usb-c-switch-2-computers-4-port-10gbps | product table row "UGREEN USB-C Switch", Buy link | 302 → https://us.ugreen.com/products/ugreen-usbc-switch-2-port (= offers.json product); store page "UGREEN USBC Switch - 2-Port, 4 x USB 3.2, 10Gbps D" | correct |
| 64 | Product-name link /ugreen-usb-c-switch-2-computers-4-port-10gbps | product table row "UGREEN USB-C Switch" | HTTP 200 | correct |
| 65 | Alternative line: Checked Dec 20: sold out. Close match that ships now: RSHTECH USB 3.2/USB C Switch 10Gbps, same 10 Gb/s 2-computer switch, wired remote; 2 USB-A + 2 U | product table, alternative line | amazon.com/dp/B0DYTFBGLQ: "RSHTECH USB 3.2/USB C Switch 10Gbps 2 Computers Sh", $29.99, In Stock {, read 19:56 UTC | correct |
| 66 | Price $109.99 | product table row "UGREEN 40Gbps M.2 NVMe SSD Enclosure with Cooling Fan", Price | $109.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 67 | Code UL15976, saves $26.40, $83.59 after code (applied by the buy link) | product table row "UGREEN 40Gbps M.2 NVMe SSD Enclosure with Cooling Fan" | cart today: UL15976 accepted, same saving and total, 19:15 UTC | correct |
| 68 | Buy link https://dealectric.com/go/ugreen-40gbps-nvme-enclosure-cooling-fan | product table row "UGREEN 40Gbps M.2 NVMe SSD Enclosure with Cooling Fan", Buy link | 302 → https://us.ugreen.com/discount/UL15976?redirect=%2Fproducts%2Fugreen-40gbps-m-2-nvme-enclosure- (= offers.json product); store page "UGREEN 40Gbps Hard Drive Enclosure with Cooling Fa" | correct |
| 69 | Product-name link /ugreen-40gbps-nvme-enclosure-cooling-fan | product table row "UGREEN 40Gbps M.2 NVMe SSD Enclosure with Cooling Fan" | HTTP 200 | correct |
| 70 | Price $229.99 | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure (fanless)", Price | $229.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 71 | Stock: listed at $229.99 with no stock note (in stock implied) | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure (fanless)", Price | https://us.ugreen.com/products/ugreen-thunderbolt-5-nvme-enclosure shows "Sold out" (variant unavailable); UGREEN prints "$229.99 / $159.98 with code, Save 30%, Code: UL95583" on it (read 19:08 UTC) | wrong |
| 72 | "no code applies" | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure (fanless)", Code | product sold out; nothing to test | correct |
| 73 | Buy link https://dealectric.com/go/ugreen-thunderbolt-5-nvme-enclosure-80gbps | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure (fanless)", Buy link | 302 → https://us.ugreen.com/products/ugreen-thunderbolt-5-nvme-enclosure (= offers.json product); store page "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure" | correct |
| 74 | Product-name link /ugreen-thunderbolt-5-nvme-enclosure-80gbps | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure (fanless)" | HTTP 200 | correct |
| 75 | Price $159.98 | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure with Cooling Fan", Price | $159.98 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 76 | "no code applies" | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure with Cooling Fan", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $159.98), 20:24 UTC | correct |
| 77 | Buy link https://dealectric.com/go/ugreen-thunderbolt-5-nvme-enclosure-with-fan | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure with Cooling Fan", Buy link | 302 → https://us.ugreen.com/products/ugreen-nvme-80gbps-storage-case-8tb (= offers.json product); store page "UGREEN NVMe SSD Enclosure" | correct |
| 78 | Product-name link /ugreen-thunderbolt-5-nvme-enclosure-with-fan | product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure with Cooling Fan" | HTTP 200 | correct |
| 79 | Price $45.99 | product table row "UGREEN Thunderbolt 5 USB-C Cable", Price | $45.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 80 | "no code applies"; after-code price $45.99 | product table row "UGREEN Thunderbolt 5 USB-C Cable", Code | UGREEN's own product page prints "Code: UL45996" for this product, and the cart accepted it without buying: UL45996 (-$6.00), total $39.99 (read 19:27 UTC) | wrong |
| 81 | Buy link https://dealectric.com/go/ugreen-thunderbolt-5-cable-80gbps-240w | product table row "UGREEN Thunderbolt 5 USB-C Cable", Buy link | 302 → https://us.ugreen.com/products/ugreen-thunderbolt-5-usb-c-cable (= offers.json product); store page "UGREEN Thunderbolt 5 USB-C Cable, 80Gbps & 240W" | correct |
| 82 | Product-name link /ugreen-thunderbolt-5-cable-80gbps-240w | product table row "UGREEN Thunderbolt 5 USB-C Cable" | HTTP 200 | correct |
| 83 | Price $1,207.99 | product table row "UGREEN NASync DXP8800 Plus 8-Bay NAS", Price | $1,207.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 84 | Stock: sold out | product table row "UGREEN NASync DXP8800 Plus 8-Bay NAS", Price | variant unavailable (Sold out) on the store, read 19:09 UTC | correct |
| 85 | "no code applies" | product table row "UGREEN NASync DXP8800 Plus 8-Bay NAS", Code | product sold out; nothing to test | correct |
| 86 | Buy link https://dealectric.com/go/ugreen-nasync-dxp8800-plus | product table row "UGREEN NASync DXP8800 Plus 8-Bay NAS", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dxp8800-plus-nas-storage (= offers.json product); store page "UGREEN NASync DXP8800 Plus" | correct |
| 87 | Product-name link /ugreen-nasync-dxp8800-plus | product table row "UGREEN NASync DXP8800 Plus 8-Bay NAS" | HTTP 200 | correct |
| 88 | Alternative line: Checked Dec 20: sold out. Close match that ships now: UGREEN NASync DXP6800 Ultra 6-Bay NAS, 6 bays not 8; same 2× 10GbE, Thunderbolt 4 and PCIe slot, | product table, alternative line | ugreen-nasync-dxp6800-ultra: $1,229.99, available True (store product data (.js), US/USD view, read 19:09 UTC); link 302 → https://ai.ugreen.com/products/ugreen-nasync-dxp6800-ultra-nas-storage | correct |
| 89 | Price $2,099.99 | product table row "UGREEN NASync iDX6011 6-Bay AI NAS", Price | $2,099.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 90 | "no code applies" | product table row "UGREEN NASync iDX6011 6-Bay AI NAS", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $2,099.99), 20:17 UTC | correct |
| 91 | Buy link https://dealectric.com/go/ugreen-nasync-idx6011-32gb | product table row "UGREEN NASync iDX6011 6-Bay AI NAS", Buy link | 302 → https://ai.ugreen.com/products/ugreen-idx6011-32gb-ai-nas (= offers.json product); store page "UGREEN iDX6011 32GB 6-Bay AI NAS" | correct |
| 92 | Product-name link /ugreen-nasync-idx6011-32gb | product table row "UGREEN NASync iDX6011 6-Bay AI NAS" | HTTP 200 | correct |
| 93 | Price $1,229.99 | product table row "UGREEN NASync DXP6800 Ultra 6-Bay NAS", Price | $1,229.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 94 | "no code applies" | product table row "UGREEN NASync DXP6800 Ultra 6-Bay NAS", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $1,229.99), 20:17 UTC | correct |
| 95 | Buy link https://dealectric.com/go/ugreen-nasync-dxp6800-ultra | product table row "UGREEN NASync DXP6800 Ultra 6-Bay NAS", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dxp6800-ultra-nas-storage (= offers.json product); store page "UGREEN NASync DXP6800 Ultra" | correct |
| 96 | Product-name link /ugreen-nasync-dxp6800-ultra | product table row "UGREEN NASync DXP6800 Ultra 6-Bay NAS" | HTTP 200 | correct |
| 97 | Price $109.99 | product table row "UGREEN NAS UPS US3000", Price | $109.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 98 | "no code applies" | product table row "UGREEN NAS UPS US3000", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $109.99), 20:15 UTC | correct |
| 99 | Buy link https://dealectric.com/go/ugreen-nas-ups-us3000-120w | product table row "UGREEN NAS UPS US3000", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nas-backup-power-120w-12000mah (= offers.json product); store page "UGREEN NAS UPS US3000 120W (Compatible with 2-4 Ba" | correct |
| 100 | Product-name link /ugreen-nas-ups-us3000-120w | product table row "UGREEN NAS UPS US3000" | HTTP 200 | correct |
| 101 | Price $209.99 | product table row "UGREEN NASync DH2300 2-Bay Home NAS", Price | $209.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 102 | "no code applies" | product table row "UGREEN NASync DH2300 2-Bay Home NAS", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $209.99), 20:15 UTC | correct |
| 103 | Buy link https://dealectric.com/go/ugreen-nasync-dh2300 | product table row "UGREEN NASync DH2300 2-Bay Home NAS", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dh2300-nas-storage?variant=45841636786370 (= offers.json product); store page "UGREEN NASync DH2300" | correct |
| 104 | Product-name link /ugreen-nasync-dh2300 | product table row "UGREEN NASync DH2300 2-Bay Home NAS" | HTTP 200 | correct |
| 105 | Price $36.56 | product table row "UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling", Price | $36.56 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 106 | "no code applies" | product table row "UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $36.56), 20:13 UTC | correct |
| 107 | Buy link https://dealectric.com/go/ugreen-magflow-pro-qi2-25w-car-charger-cooling | product table row "UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling", Buy link | 302 → https://us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-car-charger (= offers.json product); store page "UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger wi" | correct |
| 108 | Product-name link /ugreen-magflow-pro-qi2-25w-car-charger-cooling | product table row "UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling" | HTTP 200 | correct |
| 109 | Price $64.78 | product table row "UGREEN Nexode Pro 160W 5-Port GaN Charger (two 140 W USB-C ports)", Price | $64.78 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 110 | "no code applies" | product table row "UGREEN Nexode Pro 160W 5-Port GaN Charger (two 140 W USB-C ports)", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $64.78), 20:23 UTC | correct |
| 111 | Buy link https://dealectric.com/go/ugreen-nexode-pro-160w-5-port | product table row "UGREEN Nexode Pro 160W 5-Port GaN Charger (two 140 W USB-C ports)", Buy link | 302 → https://us.ugreen.com/products/ugreen-nexode-pro-160w-usb-c-charger (= offers.json product); store page "UGREEN Nexode Pro 160W 5-Port USB-C Charger" | correct |
| 112 | Product-name link /ugreen-nexode-pro-160w-5-port | product table row "UGREEN Nexode Pro 160W 5-Port GaN Charger (two 140 W USB-C ports)" | HTTP 200 | correct |
| 113 | Price $41.99 | product table row "UGREEN Nexode 65W Charger with Retractable USB-C Cable (X605)", Price | $41.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 114 | "no code applies" | product table row "UGREEN Nexode 65W Charger with Retractable USB-C Cable (X605)", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $41.99), 20:21 UTC | correct |
| 115 | Buy link https://dealectric.com/go/ugreen-nexode-65w-retractable-cable-charger | product table row "UGREEN Nexode 65W Charger with Retractable USB-C Cable (X605)", Buy link | 302 → https://us.ugreen.com/products/ugreen-65w-retractable-cable-gan-charger-3port (= offers.json product); store page "UGREEN Nexode 65W Charger with Retractable USB-C C" | correct |
| 116 | Product-name link /ugreen-nexode-65w-retractable-cable-charger | product table row "UGREEN Nexode 65W Charger with Retractable USB-C Cable (X605)" | HTTP 200 | correct |
| 117 | Price $47.24 | product table row "UGREEN Nexode 100W Charger with Retractable USB-C Cable", Price | $47.24 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 118 | "no code applies" | product table row "UGREEN Nexode 100W Charger with Retractable USB-C Cable", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $47.24), 20:30 UTC | correct |
| 119 | Buy link https://dealectric.com/go/ugreen-nexode-100w-retractable-cable-charger | product table row "UGREEN Nexode 100W Charger with Retractable USB-C Cable", Buy link | 302 → https://us.ugreen.com/products/ugreen-100w-retractable-gan-charger (= offers.json product); store page "UGREEN Nexode 100W Charger with Retractable USB-C " | correct |
| 120 | Product-name link /ugreen-nexode-100w-retractable-cable-charger | product table row "UGREEN Nexode 100W Charger with Retractable USB-C Cable" | HTTP 200 | correct |
| 121 | Price $373.99 | product table row "UGREEN NASync DH4300 Plus 4-Bay Home NAS", Price | $373.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 122 | "no code applies" | product table row "UGREEN NASync DH4300 Plus 4-Bay Home NAS", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $373.99), 20:15 UTC | correct |
| 123 | Buy link https://dealectric.com/go/ugreen-nasync-dh4300-plus | product table row "UGREEN NASync DH4300 Plus 4-Bay Home NAS", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dh4300-plus-nas-storage?variant=45573985140930 (= offers.json product); store page "UGREEN NASync DH4300 Plus" | correct |
| 124 | Product-name link /ugreen-nasync-dh4300-plus | product table row "UGREEN NASync DH4300 Plus 4-Bay Home NAS" | HTTP 200 | correct |
| 125 | Price $67.19 | product table row "UGREEN 145W 25000mAh 3-Port Power Bank", Price | $69.99 (compare-at $99.99) on us.ugreen.com; cart line $69.99 (read 19:27 UTC) | wrong |
| 126 | "no code applies" | product table row "UGREEN 145W 25000mAh 3-Port Power Bank", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $69.99), 20:12 UTC | correct |
| 127 | Buy link https://dealectric.com/go/ugreen-145w-25000mah-3-port-power-bank | product table row "UGREEN 145W 25000mAh 3-Port Power Bank", Buy link | 302 → https://us.ugreen.com/products/ugreen-145w-power-bank-for-laptop (= offers.json product); store page "UGREEN 145W 25000mAh 3-Port Power Bank" | correct |
| 128 | Product-name link /ugreen-145w-25000mah-3-port-power-bank | product table row "UGREEN 145W 25000mAh 3-Port Power Bank" | HTTP 200 | correct |
| 129 | Price $78.74 | product table row "UGREEN Nexode 165W Power Bank with Built-in Cables", Price | $78.74 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 130 | "no code applies" | product table row "UGREEN Nexode 165W Power Bank with Built-in Cables", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $78.74), 20:31 UTC | correct |
| 131 | Buy link https://dealectric.com/go/ugreen-nexode-25000mah-165w-built-in-cables | product table row "UGREEN Nexode 165W Power Bank with Built-in Cables", Buy link | 302 → https://us.ugreen.com/products/nexode-power-bank-25000mah-165w-built-in-cables (= offers.json product); store page "UGREEN Nexode Power Bank 25000mAh 165W with Built-" | correct |
| 132 | Product-name link /ugreen-nexode-25000mah-165w-built-in-cables | product table row "UGREEN Nexode 165W Power Bank with Built-in Cables" | HTTP 200 | correct |
| 133 | Price $15.99 (sold out; last listed price) | product table row "UGREEN Lightning to 3.5mm Adapter", Price | UGREEN's US store no longer has this product page: us.ugreen.com/products/lightning-to-3-5mm-jack-adapter redirects to the collection /collections/audio-video-cables, so neither the price nor a sold-out notice can be read (read 20:01 UTC) | could not verify |
| 134 | Buy link https://dealectric.com/go/ugreen-lightning-to-3-5mm-adapter-mfi | product table row "UGREEN Lightning to 3.5mm Adapter", Buy link | 302 to us.ugreen.com/products/lightning-to-3-5mm-jack-adapter (= offers.json), but that URL now lands on the collection page "Adapter Cables for HDMI, USB, Audio & More" (/collections/audio-video-cables); the product is gone (read 20:01 UTC) | wrong |
| 135 | Product-name link /ugreen-lightning-to-3-5mm-adapter-mfi | product table row "UGREEN Lightning to 3.5mm Adapter" | HTTP 200 | correct |
| 136 | Alternative line: Checked Dec 17: sold out. Close match that ships now: UGREEN Headphone Adapter for iPhone, same UGREEN 30756 MFi adapter, sold by UGREEN on Amazon, $1 | product table, alternative line | amazon.com/dp/B07Q49SVYR: "UGREEN Headphone Adapter for iPhone Lightning to 3", $15.99, In Stock, read 19:56 UTC | correct |
| 137 | Price $39.99 | product table row "UGREEN Nexode 65W 3-Port GaN Charger", Price | $39.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 138 | "no code applies"; after-code price $39.99 | product table row "UGREEN Nexode 65W 3-Port GaN Charger", Code | UGREEN's own product page prints "Code: UL10334" for this product, and the cart accepted it without buying: UL10334 (-$12.00), total $27.99 (read 19:16 UTC) | wrong |
| 139 | Buy link https://dealectric.com/go/ugreen-nexode-65w-3-port-charger | product table row "UGREEN Nexode 65W 3-Port GaN Charger", Buy link | 302 → https://us.ugreen.com/products/65w-3-ports-gan-fast-charger (= offers.json product); store page "UGREEN Nexode 65W 3-Port Charger" | correct |
| 140 | Product-name link /ugreen-nexode-65w-3-port-charger | product table row "UGREEN Nexode 65W 3-Port GaN Charger" | HTTP 200 | correct |
| 141 | Price $49.99 | product table row "UGREEN 150W USB-C Car Charger", Price | $49.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 142 | "no code applies"; after-code price $49.99 | product table row "UGREEN 150W USB-C Car Charger", Code | UGREEN's own product page prints "Code: UL35027" for this product, and the cart accepted it without buying: UL35027 (-$6.00), total $43.99 (read 19:22 UTC) | wrong |
| 143 | Buy link https://dealectric.com/go/ugreen-150w-usb-c-car-charger-4-port | product table row "UGREEN 150W USB-C Car Charger", Buy link | 302 → https://us.ugreen.com/products/35027 (= offers.json product); store page "UGREEN 150W USB C Car Charger" | correct |
| 144 | Product-name link /ugreen-150w-usb-c-car-charger-4-port | product table row "UGREEN 150W USB-C Car Charger" | HTTP 200 | correct |
| 145 | Price $36.75 | product table row "UGREEN Nexode 145W Car Charger with Retractable USB-C Cable", Price | $36.75 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 146 | "no code applies" | product table row "UGREEN Nexode 145W Car Charger with Retractable USB-C Cable", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $36.75), 20:28 UTC | correct |
| 147 | Buy link https://dealectric.com/go/ugreen-nexode-145w-retractable-car-charger | product table row "UGREEN Nexode 145W Car Charger with Retractable USB-C Cable", Buy link | 302 → https://us.ugreen.com/products/ugreen-145w-car-charger-retractable-cable (= offers.json product); store page "UGREEN Nexode Car Charger 145W with Retractable US" | correct |
| 148 | Product-name link /ugreen-nexode-145w-retractable-car-charger | product table row "UGREEN Nexode 145W Car Charger with Retractable USB-C Cable" | HTTP 200 | correct |
| 149 | Price $53.78 | product table row "UGREEN Nexode 100W 4-Port GaN Charger + 100W USB-C Cable 2-Pack (bundle)", Price | $53.78 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 150 | "no code applies" | product table row "UGREEN Nexode 100W 4-Port GaN Charger + 100W USB-C Cable 2-Pack (bundle)", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $53.78), 20:18 UTC | correct |
| 151 | Buy link https://dealectric.com/go/ugreen-nexode-100w-charger-100w-cable-2-pack-bundle | product table row "UGREEN Nexode 100W 4-Port GaN Charger + 100W USB-C Cable 2-Pack (bundle)", Buy link | 302 → https://us.ugreen.com/products/ugreen-nexode-100w-usb-c-wall-charger-4-ports-1 (= offers.json product); store page "(Bundle) Nexode 100W Charger + 100W USB-C Cable 2 " | correct |
| 152 | Product-name link /ugreen-nexode-100w-charger-100w-cable-2-pack-bundle | product table row "UGREEN Nexode 100W 4-Port GaN Charger + 100W USB-C Cable 2-Pack (bundle)" | HTTP 200 | correct |
| 153 | Price $69.33 | product table row "UGREEN Nexode Power Bank 20,000 mAh 100W + 3.3 ft 100W USB-C Cable 2-Pack (bundle)", Price | $69.33 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 154 | "no code applies" | product table row "UGREEN Nexode Power Bank 20,000 mAh 100W + 3.3 ft 100W USB-C Cable 2-Pack (bundle)", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $69.33), 20:28 UTC | correct |
| 155 | Buy link https://dealectric.com/go/ugreen-nexode-20000mah-100w-power-bank-cable-2-pack-bundle | product table row "UGREEN Nexode Power Bank 20,000 mAh 100W + 3.3 ft 100W USB-C Cable 2-Pack (bundle)", Buy link | 302 → https://us.ugreen.com/products/ugreen-100w-20000mah-power-bank-bundle-copy (= offers.json product); store page "(Bundle) 100W 20000mAh Power Bank + 3.3FT 100W USB" | correct |
| 156 | Product-name link /ugreen-nexode-20000mah-100w-power-bank-cable-2-pack-bundle | product table row "UGREEN Nexode Power Bank 20,000 mAh 100W + 3.3 ft 100W USB-C Cable 2-Pack (bundle)" | HTTP 200 | correct |
| 157 | Price $83.16 | product table row "UGREEN 145W 25,000 mAh 3-Port Power Bank + 240W USB-C Cable (bundle)", Price | $83.16 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 158 | "no code applies" | product table row "UGREEN 145W 25,000 mAh 3-Port Power Bank + 240W USB-C Cable (bundle)", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $83.16), 20:12 UTC | correct |
| 159 | Buy link https://dealectric.com/go/ugreen-145w-power-bank-240w-cable-bundle | product table row "UGREEN 145W 25,000 mAh 3-Port Power Bank + 240W USB-C Cable (bundle)", Buy link | 302 → https://us.ugreen.com/products/145w-power-bank-240w-cable-bundle (= offers.json product); store page "UGREEN 145W Power Bank + 240W USB-C Cable Bundle" | correct |
| 160 | Product-name link /ugreen-145w-power-bank-240w-cable-bundle | product table row "UGREEN 145W 25,000 mAh 3-Port Power Bank + 240W USB-C Cable (bundle)" | HTTP 200 | correct |
| 161 | Price $69.99 | product table row "UGREEN NAS UPS US2000", Price | $69.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 162 | "no code applies" | product table row "UGREEN NAS UPS US2000", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $69.99), 20:15 UTC | correct |
| 163 | Buy link https://dealectric.com/go/ugreen-nas-ups-us2000-72w | product table row "UGREEN NAS UPS US2000", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nas-72w-dc-uninterruptible-power-supply (= offers.json product); store page "UGREEN NAS UPS US2000 72W DC Battery Backup and Su" | correct |
| 164 | Product-name link /ugreen-nas-ups-us2000-72w | product table row "UGREEN NAS UPS US2000" | HTTP 200 | correct |
| 165 | Price $63.79 | product table row "UGREEN Nexode Power Bank 20,000 mAh 130W with Smart Digital Display", Price | $63.79 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 166 | "no code applies" | product table row "UGREEN Nexode Power Bank 20,000 mAh 130W with Smart Digital Display", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $63.79), 20:29 UTC | correct |
| 167 | Buy link https://dealectric.com/go/ugreen-nexode-20000mah-130w-power-bank | product table row "UGREEN Nexode Power Bank 20,000 mAh 130W with Smart Digital Display", Buy link | 302 → https://us.ugreen.com/products/ugreen-nexode-power-bank-20000mah-130w?variant=41192314372158 (= offers.json product); store page "UGREEN Nexode Power Bank 20000mAh 130W with Smart " | correct |
| 168 | Product-name link /ugreen-nexode-20000mah-130w-power-bank | product table row "UGREEN Nexode Power Bank 20,000 mAh 130W with Smart Digital Display" | HTTP 200 | correct |
| 169 | Price $139.99 | product table row "UGREEN 300W Power Bank", Price | $139.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 170 | "no code applies" | product table row "UGREEN 300W Power Bank", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $139.99), 20:13 UTC | correct |
| 171 | Buy link https://dealectric.com/go/ugreen-48000mah-300w-power-bank | product table row "UGREEN 300W Power Bank", Buy link | 302 → https://us.ugreen.com/products/ugreen-300w-48000mah-portable-charger-power-bank (= offers.json product); store page "UGREEN Portable Power Station 48000mAh 300W with S" | correct |
| 172 | Product-name link /ugreen-48000mah-300w-power-bank | product table row "UGREEN 300W Power Bank" | HTTP 200 | correct |
| 173 | Price $39.99 | product table row "UGREEN Nexode Air USB-C Charger", Price | $39.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 174 | "no code applies"; after-code price $39.99 | product table row "UGREEN Nexode Air USB-C Charger", Code | UGREEN's own product page prints "Code: ULX860" for this product, and the cart accepted it without buying: ULX860 (-$13.00), total $26.99 (read 19:26 UTC) | wrong |
| 175 | Buy link https://dealectric.com/go/ugreen-nexode-air-65w-gan-charger | product table row "UGREEN Nexode Air USB-C Charger", Buy link | 302 → https://us.ugreen.com/products/nexode-air-usb-c-charger-65w-gan-foldable-plug?variant=427715209 (= offers.json product); store page "UGREEN Nexode Air USB-C Charger (65W, GaN, Foldabl" | correct |
| 176 | Product-name link /ugreen-nexode-air-65w-gan-charger | product table row "UGREEN Nexode Air USB-C Charger" | HTTP 200 | correct |
| 177 | Price $24.99 | product table row "UGREEN Nexode Air USB-C Charger", Price | $24.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 178 | "no code applies"; after-code price $24.99 | product table row "UGREEN Nexode Air USB-C Charger", Code | UGREEN's own product page prints "Code: UL95536" for this product, and the cart accepted it without buying: UL95536 (-$7.00), total $17.99 (read 19:25 UTC) | wrong |
| 179 | Buy link https://dealectric.com/go/ugreen-nexode-air-45w-gan-charger | product table row "UGREEN Nexode Air USB-C Charger", Buy link | 302 → https://us.ugreen.com/products/nexode-air-usb-c-charger-45w-gan-foldable-plug (= offers.json product); store page "UGREEN Nexode Air USB-C Charger (45W, GaN, Foldabl" | correct |
| 180 | Product-name link /ugreen-nexode-air-45w-gan-charger | product table row "UGREEN Nexode Air USB-C Charger" | HTTP 200 | correct |
| 181 | Price $149.99 | product table row "UGREEN Nexode Pro 160W Charger with Retractable USB-C Cable", Price | $149.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 182 | "no code applies"; after-code price $149.99 | product table row "UGREEN Nexode Pro 160W Charger with Retractable USB-C Cable", Code | UGREEN's own product page prints "Code: UL95127" for this product, and the cart accepted it without buying: UL95127 (-$50.00), total $99.99 (read 19:27 UTC) | wrong |
| 183 | Buy link https://dealectric.com/go/ugreen-nexode-pro-160w-retractable-cable-charger | product table row "UGREEN Nexode Pro 160W Charger with Retractable USB-C Cable", Buy link | 302 → https://us.ugreen.com/products/ugreen-160w-retractable-charger (= offers.json product); store page "UGREEN Nexode Pro 160W Charger with Retractable US" | correct |
| 184 | Product-name link /ugreen-nexode-pro-160w-retractable-cable-charger | product table row "UGREEN Nexode Pro 160W Charger with Retractable USB-C Cable" | HTTP 200 | correct |
| 185 | Price $99.99 | product table row "UGREEN Nexode Power Bank 20000mAh 165W with Retractable USB-C Cable", Price | $99.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 186 | "no code applies"; after-code price $99.99 | product table row "UGREEN Nexode Power Bank 20000mAh 165W with Retractable USB-C Cable", Code | UGREEN's own product page prints "Code: UL55987" for this product, and the cart accepted it without buying: UL55987 (-$17.50), total $82.49 (read 19:25 UTC) | wrong |
| 187 | Buy link https://dealectric.com/go/ugreen-nexode-20000mah-165w-retractable-cable | product table row "UGREEN Nexode Power Bank 20000mAh 165W with Retractable USB-C Cable", Buy link | 302 → https://us.ugreen.com/products/ugreen-retractable-cable-power-bank-20000mah (= offers.json product); store page "UGREEN Nexode Power Bank 20000mAh 165W with Retrac" | correct |
| 188 | Product-name link /ugreen-nexode-20000mah-165w-retractable-cable | product table row "UGREEN Nexode Power Bank 20000mAh 165W with Retractable USB-C Cable" | HTTP 200 | correct |
| 189 | Price $32.90 | product table row "UGREEN Nexode 45W 2-Port Charger with Retractable Cable", Price | $32.90 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 190 | "no code applies" | product table row "UGREEN Nexode 45W 2-Port Charger with Retractable Cable", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $32.90), 20:21 UTC | correct |
| 191 | Buy link https://dealectric.com/go/ugreen-nexode-45w-2-port-retractable-cable-charger | product table row "UGREEN Nexode 45W 2-Port Charger with Retractable Cable", Buy link | 302 → https://us.ugreen.com/products/ugreen-retractable-cable-gan-charger-45w (= offers.json product); store page "UGREEN Nexode 45W 2-Port Charger with Retractable " | correct |
| 192 | Product-name link /ugreen-nexode-45w-2-port-retractable-cable-charger | product table row "UGREEN Nexode 45W 2-Port Charger with Retractable Cable" | HTTP 200 | correct |
| 193 | Price $11.99 on Amazon (checked 2026-12-17) | product table row "UGREEN HDMI 2.1 Cable", Price | amazon.com/dp/B08TM8TW1R: $11.99, In Stock, sold by UGREEN GROUP LIMITED, read 19:56 UTC | correct |
| 194 | Amazon link dp/B08TM8TW1R | product table row "UGREEN HDMI 2.1 Cable", Buy link | lands on ASIN B08TM8TW1R "UGREEN HDMI 2.1 Cable Certified 8K 6.6FT Ultra High Speed HD" | correct |
| 195 | Product-name link /ugreen-hdmi-2-1-certified-8k-cable-48gbps-6-6ft-amazon | product table row "UGREEN HDMI 2.1 Cable" | HTTP 200 | correct |
| 196 | Price $32.99 on Amazon (checked 2026-12-17) | product table row "UGREEN USB-C to DisplayPort 2.1 Cable", Price | amazon.com/dp/B0CLH5NTDM: $32.99, In Stock, sold by UGREEN GROUP LIMITED, read 19:56 UTC | correct |
| 197 | Amazon link dp/B0CLH5NTDM | product table row "UGREEN USB-C to DisplayPort 2.1 Cable", Buy link | lands on ASIN B0CLH5NTDM "UGREEN USB C to DisplayPort 2.1 Cable 16K@30Hz 8K@120Hz, 40G" | correct |
| 198 | Product-name link /ugreen-usb-c-to-displayport-2-1-cable-40gbps-6-6ft-amazon | product table row "UGREEN USB-C to DisplayPort 2.1 Cable" | HTTP 200 | correct |
| 199 | Price $59.99 | product table row "UGREEN MagFlow Qi2 25W 2-in-1 Foldable Wireless Charger", Price | $59.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 200 | "no code applies"; after-code price $59.99 | product table row "UGREEN MagFlow Qi2 25W 2-in-1 Foldable Wireless Charger", Code | UGREEN's own product page prints "Code: UL55313" for this product, and the cart accepted it without buying: UL55313 (-$10.00), total $49.99 (read 19:24 UTC) | wrong |
| 201 | Buy link https://dealectric.com/go/ugreen-magflow-qi2-25w-2-in-1-foldable-55313 | product table row "UGREEN MagFlow Qi2 25W 2-in-1 Foldable Wireless Charger", Buy link | 302 → https://us.ugreen.com/products/magflow-qi2-25w-2-in-1-foldable-wireless-charger?variant=4320071 (= offers.json product); store page "UGREEN MagFlow Qi2 25W 2-in-1 Foldable Wireless Ch" | correct |
| 202 | Product-name link /ugreen-magflow-qi2-25w-2-in-1-foldable-55313 | product table row "UGREEN MagFlow Qi2 25W 2-in-1 Foldable Wireless Charger" | HTTP 200 | correct |
| 203 | Price $59.99 | product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger", Price | $59.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 204 | "no code applies"; after-code price $59.99 | product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger", Code | UGREEN's own product page prints "Code: UL55960" for this product, and the cart accepted it without buying: UL55960 (-$29.99), total $30.00 (read 19:24 UTC) | wrong |
| 205 | Buy link https://dealectric.com/go/ugreen-magflow-qi2-25w-2-in-1-cube-55960 | product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger", Buy link | 302 → https://us.ugreen.com/products/ugreen-25w-magnetic-iphone-charger-apple-watch?variant=419139479 (= offers.json product); store page "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger (Q" | correct |
| 206 | Product-name link /ugreen-magflow-qi2-25w-2-in-1-cube-55960 | product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger" | HTTP 200 | correct |
| 207 | Price $39.59 | product table row "UGREEN MagFlow 2-in-1 25W Magnetic Wireless Charger", Price | $39.59 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 208 | "no code applies" | product table row "UGREEN MagFlow 2-in-1 25W Magnetic Wireless Charger", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $39.59), 20:14 UTC | correct |
| 209 | Buy link https://dealectric.com/go/ugreen-magflow-qi2-25w-2-in-1-stand-55963 | product table row "UGREEN MagFlow 2-in-1 25W Magnetic Wireless Charger", Buy link | 302 → https://us.ugreen.com/products/magflow-2in1-magnetic-wireless-charger-25w-magsafe?variant=42217 (= offers.json product); store page "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger 25" | correct |
| 210 | Product-name link /ugreen-magflow-qi2-25w-2-in-1-stand-55963 | product table row "UGREEN MagFlow 2-in-1 25W Magnetic Wireless Charger" | HTTP 200 | correct |
| 211 | Price $98.99 | product table row "UGREEN MagFlow 3-in-1 Foldable Magnetic Wireless Charger", Price | $98.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 212 | "no code applies" | product table row "UGREEN MagFlow 3-in-1 Foldable Magnetic Wireless Charger", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $98.99), 20:14 UTC | correct |
| 213 | Buy link https://dealectric.com/go/ugreen-magflow-qi2-25w-3-in-1-foldable-55964 | product table row "UGREEN MagFlow 3-in-1 Foldable Magnetic Wireless Charger", Buy link | 302 → https://us.ugreen.com/products/ugreen-25w-3-in-1-iphone-charger-stand?variant=41913948438590 (= offers.json product); store page "UGREEN MagFlow 3-in-1 Magnetic Wireless Charger (Q" | correct |
| 214 | Product-name link /ugreen-magflow-qi2-25w-3-in-1-foldable-55964 | product table row "UGREEN MagFlow 3-in-1 Foldable Magnetic Wireless Charger" | HTTP 200 | correct |
| 215 | Price $24.66 | product table row "UGREEN 130W USB-C Car Charger with 100W USB-C Cable", Price | $24.66 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 216 | "no code applies" | product table row "UGREEN 130W USB-C Car Charger with 100W USB-C Cable", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $24.66), 20:12 UTC | correct |
| 217 | Buy link https://dealectric.com/go/ugreen-130w-usb-c-car-charger | product table row "UGREEN 130W USB-C Car Charger with 100W USB-C Cable", Buy link | 302 → https://us.ugreen.com/products/ugreen-130w-usb-c-car-charger?variant=39964081029182 (= offers.json product); store page "UGREEN 130W USB-C Car Charger" | correct |
| 218 | Product-name link /ugreen-130w-usb-c-car-charger | product table row "UGREEN 130W USB-C Car Charger with 100W USB-C Cable" | HTTP 200 | correct |
| 219 | Price $34.99 | product table row "UGREEN Nexode Air Slim 45W USB-C Charger", Price | $34.99 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 220 | "no code applies"; after-code price $34.99 | product table row "UGREEN Nexode Air Slim 45W USB-C Charger", Code | UGREEN's own product page prints "Code: UL85252" for this product, and the cart accepted it without buying: UL85252 (-$5.00), total $29.99 (read 19:26 UTC) | wrong |
| 221 | Buy link https://dealectric.com/go/ugreen-nexode-air-slim-45w-gan-charger | product table row "UGREEN Nexode Air Slim 45W USB-C Charger", Buy link | 302 → https://us.ugreen.com/products/nexode-air-slim-usb-c-charger-45w-foldable-plug?variant=42940005 (= offers.json product); store page "UGREEN Nexode Air Slim USB-C Charger (45W, Foldabl" | correct |
| 222 | Product-name link /ugreen-nexode-air-slim-45w-gan-charger | product table row "UGREEN Nexode Air Slim 45W USB-C Charger" | HTTP 200 | correct |
| 223 | Price $59.99 | product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger", Price | $59.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 224 | "no code applies"; after-code price $59.99 | product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger", Code | UGREEN's own product page prints "Code: UL55960" for this product, and the cart accepted it without buying: UL55960 (-$29.99), total $30.00 (read 19:24 UTC) | wrong |
| 225 | Buy link https://dealectric.com/go/ugreen-magflow-qi2-25w-2-in-1-folding-stand-55960 | product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger", Buy link | 302 → https://us.ugreen.com/products/ugreen-25w-magnetic-iphone-charger-apple-watch (= offers.json product); store page "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger (Q" | correct |
| 226 | Product-name link /ugreen-magflow-qi2-25w-2-in-1-folding-stand-55960 | product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger" | HTTP 200 | correct |
| 227 | Price $39.99 | product table row "UGREEN MagFlow Magnetic Wireless Car Charger 25W (no fan)", Price | $39.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 228 | "no code applies"; after-code price $39.99 | product table row "UGREEN MagFlow Magnetic Wireless Car Charger 25W (no fan)", Code | UGREEN's own product page prints "Code: UL55967" for this product, and the cart accepted it without buying: UL55967 (-$7.00), total $32.99 (read 19:23 UTC) | wrong |
| 229 | Buy link https://dealectric.com/go/ugreen-magflow-25w-magnetic-car-charger | product table row "UGREEN MagFlow Magnetic Wireless Car Charger 25W (no fan)", Buy link | 302 → https://us.ugreen.com/products/25w-magnetic-car-charger (= offers.json product); store page "UGREEN MagFlow Magnetic Wireless Car Charger 25W (" | correct |
| 230 | Product-name link /ugreen-magflow-25w-magnetic-car-charger | product table row "UGREEN MagFlow Magnetic Wireless Car Charger 25W (no fan)" | HTTP 200 | correct |
| 231 | Price $15.99 on Amazon (checked 2026-12-18) | product table row "UGREEN Headphone Adapter for iPhone", Price | amazon.com/dp/B07Q49SVYR: $15.99, In Stock, sold by UGREEN GROUP LIMITED, read 19:56 UTC | correct |
| 232 | Amazon link dp/B07Q49SVYR | product table row "UGREEN Headphone Adapter for iPhone", Buy link | lands on ASIN B07Q49SVYR "UGREEN Headphone Adapter for iPhone Lightning to 3.5mm MFi C" | correct |
| 233 | Product-name link /ugreen-headphone-adapter-for-iphone-amazon | product table row "UGREEN Headphone Adapter for iPhone" | HTTP 200 | correct |
| 234 | Price $60.49 | product table row "Nexode Power Bank 20,000 mAh 100W", Price | $60.49 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 235 | "no code applies" | product table row "Nexode Power Bank 20,000 mAh 100W", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $60.49), 20:22 UTC | correct |
| 236 | Buy link https://dealectric.com/go/ugreen-nexode-power-bank-20-000-mah-100w | product table row "Nexode Power Bank 20,000 mAh 100W", Buy link | 302 → https://us.ugreen.com/products/ugreen-100w-20000mah-power-bank (= offers.json product); store page "UGREEN Nexode Power Bank 20000mAh 100W" | correct |
| 237 | Product-name link /ugreen-nexode-power-bank-20-000-mah-100w | product table row "Nexode Power Bank 20,000 mAh 100W" | HTTP 200 | correct |
| 238 | Price $559.99 | product table row "NASync DXP4800 GT", Price | $559.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 239 | "no code applies" | product table row "NASync DXP4800 GT", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $559.99), 20:16 UTC | correct |
| 240 | Buy link https://dealectric.com/go/ugreen-nasync-dxp4800-gt | product table row "NASync DXP4800 GT", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dxp4800-gt-4-bay-nas-storage?variant=4772795311737 (= offers.json product); store page "UGREEN NASync DXP4800 GT" | correct |
| 241 | Product-name link /ugreen-nasync-dxp4800-gt | product table row "NASync DXP4800 GT" | HTTP 200 | correct |
| 242 | Price $679.99 | product table row "NASync DXP4800 Pro", Price | $679.99 — store product data (.js), US/USD view, read 19:09 UTC | correct |
| 243 | Stock: (pre-order, ships Dec 20, 2026) | product table row "NASync DXP4800 Pro", Price | ai.ugreen.com: the option "DXP4800 Pro (ETD: Dec 20th)" $679.99 is marked "Sold out" (variant 46626674147522 unavailable); only the "+ UPS3000" bundle at $874.99 can be ordered (read 19:09 UTC) | wrong |
| 244 | "no code applies" | product table row "NASync DXP4800 Pro", Code | product sold out; nothing to test | correct |
| 245 | Buy link https://dealectric.com/go/ugreen-nasync-dxp4800-pro | product table row "NASync DXP4800 Pro", Buy link | 302 → https://ai.ugreen.com/products/ugreen-nasync-dxp4800-pro-4-bay-nas?variant=46626674147522 (= offers.json product); store page "UGREEN NASync DXP4800 Pro" | correct |
| 246 | Product-name link /ugreen-nasync-dxp4800-pro | product table row "NASync DXP4800 Pro" | HTTP 200 | correct |
| 247 | Price $89.98 | product table row "Nexode Pro 160W 4-Port", Price | $89.98 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 248 | "no code applies" | product table row "Nexode Pro 160W 4-Port", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $89.98), 20:22 UTC | correct |
| 249 | Buy link https://dealectric.com/go/ugreen-nexode-pro-160w-4-port-x763-older | product table row "Nexode Pro 160W 4-Port", Buy link | 302 → https://us.ugreen.com/products/ugreen-nexode-pro-160w-gan-fast-charger (= offers.json product); store page "UGREEN Nexode Pro 160W 4-Port Charger" | correct |
| 250 | Product-name link /ugreen-nexode-pro-160w-4-port-x763-older | product table row "Nexode Pro 160W 4-Port" | HTTP 200 | correct |
| 251 | Price $41.79 | product table row "Nexode Pro Power Bank 10000mAh 45W with Built-in Cable", Price | $41.79 — store product data (.js), US/USD view, read 19:08 UTC | correct |
| 252 | "no code applies" | product table row "Nexode Pro Power Bank 10000mAh 45W with Built-in Cable", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $41.79), 20:23 UTC | correct |
| 253 | Buy link https://dealectric.com/go/ugreen-nexode-pro-power-bank-10000mah-45w-with-built-in-cable | product table row "Nexode Pro Power Bank 10000mAh 45W with Built-in Cable", Buy link | 302 → https://us.ugreen.com/products/nexode-pro-power-bank-10000mah-45w-built-in-cable (= offers.json product); store page "UGREEN Nexode Pro Power Bank 10000mAh 45W with Bui" | correct |
| 254 | Product-name link /ugreen-nexode-pro-power-bank-10000mah-45w-with-built-in-cable | product table row "Nexode Pro Power Bank 10000mAh 45W with Built-in Cable" | HTTP 200 | correct |
| 255 | Price $109.99 | product table row "200W Power Bank 25,000 mAh with Built-in Cables (Nexode Pro)", Price | $109.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 256 | "no code applies" | product table row "200W Power Bank 25,000 mAh with Built-in Cables (Nexode Pro)", Code | no product code printed on UGREEN's page; banner code 26XMAS took nothing off in the cart (subtotal $109.99), 20:13 UTC | correct |
| 257 | Buy link https://dealectric.com/go/ugreen-200w-power-bank-25-000-mah-with-built-in-cables-nexode | product table row "200W Power Bank 25,000 mAh with Built-in Cables (Nexode Pro)", Buy link | 302 → https://us.ugreen.com/products/ugreen-25000mah-200w-power-bank (= offers.json product); store page "UGREEN 200W Power Bank 25000mAh Fast Charging Buil" | correct |
| 258 | Product-name link /ugreen-200w-power-bank-25-000-mah-with-built-in-cables-nexode | product table row "200W Power Bank 25,000 mAh with Built-in Cables (Nexode Pro)" | HTTP 200 | correct |
| 259 | Price $159.99 | product table row "MagFlow Pro Qi2 25W 3-in-1 Wireless Charger", Price | $159.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 260 | "no code applies"; after-code price $159.99 | product table row "MagFlow Pro Qi2 25W 3-in-1 Wireless Charger", Code | UGREEN's own product page prints "Code: UL75249" for this product, and the cart accepted it without buying: UL75249 (-$30.00), total $129.99 (read 19:24 UTC) | wrong |
| 261 | Buy link https://dealectric.com/go/ugreen-magflow-pro-qi2-25w-3-in-1-wireless-charger | product table row "MagFlow Pro Qi2 25W 3-in-1 Wireless Charger", Buy link | 302 → https://us.ugreen.com/products/magflow-pro-qi2-25w-3-in-1-wireless-charger (= offers.json product); store page "UGREEN MagFlow Pro Qi2 25W 3-in-1 Wireless Charger" | correct |
| 262 | Product-name link /ugreen-magflow-pro-qi2-25w-3-in-1-wireless-charger | product table row "MagFlow Pro Qi2 25W 3-in-1 Wireless Charger" | HTTP 200 | correct |
| 263 | Price $149.99 | product table row "MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank", Price | $149.99 — store product data (.js), US/USD view, read 19:07 UTC | correct |
| 264 | "no code applies"; after-code price $149.99 | product table row "MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank", Code | UGREEN's own product page prints "Code: ULPB793" for this product, and the cart accepted it without buying: ULPB793 (-$52.15), total $97.84 (read 19:23 UTC) | wrong |
| 265 | Buy link https://dealectric.com/go/ugreen-magflow-pro-10000mah-qi2-25w-magnetic-power-bank | product table row "MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank", Buy link | 302 → https://us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-power-bank-10000mah (= offers.json product); store page "UGREEN MagFlow Pro 10000mAh Qi2 25W Magnetic Power" | correct |
| 266 | Product-name link /ugreen-magflow-pro-10000mah-qi2-25w-magnetic-power-bank | product table row "MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank" | HTTP 200 | correct |
| 267 | "Product by product" paragraph for UL75247 (saving, before → after) | "Product by product" | matches today's cart test, 19:17 UTC | correct |
| 268 | "Product by product" paragraph for UL75248 (saving, before → after) | "Product by product" | matches today's cart test, 19:18 UTC | correct |
| 269 | "Product by product" paragraph for UL55549 (saving, before → after) | "Product by product" | matches today's cart test, 19:15 UTC | correct |
| 270 | "Product by product" paragraph for UL15976 (saving, before → after) | "Product by product" | matches today's cart test, 19:15 UTC | correct |
| 271 | Rejected code UL35525 (Nexode 200W 25,000 mAh power bank) | "Codes that did not work" | still not accepted: cart subtotal $89.99 with no discount line, 20:09 UTC | correct |
| 272 | Rejected code BFCM26 (Nexode 500W charger) | "Codes that did not work" | still not accepted: cart subtotal $249.99 with no discount line, 20:11 UTC | correct |
| 273 | Rejected code UL45789 (80Gbps NVMe enclosure with fan) | "Codes that did not work" | still not accepted: cart subtotal $159.98 with no discount line, 20:26 UTC | correct |
| 274 | Rejected code UL65636 (Nexode Pro 160W 5-Port) | "Codes that did not work" | still not accepted: cart subtotal $64.78 with no discount line, 20:26 UTC | correct |
| 275 | Rejected code UL75250 (MagFlow Pro car charger with cooling) | "Codes that did not work" | still not accepted: cart subtotal $36.56 with no discount line, 20:29 UTC | correct |
| 276 | Rejected code UL90409 (Nexode 65W travel charger) | "Codes that did not work" | still not accepted: cart subtotal $39.89 with no discount line, 20:27 UTC | correct |
| 277 | Rejected code UL95583 (Thunderbolt 5 enclosure, SKU 95583), "rejected 2026-12-01" | "Codes that did not work" | UGREEN's product page prints "Code: UL95583" again ("$159.98 with code, Save 30%"), but the enclosure is sold out, so the code could not be put through the cart (read 19:21 UTC) | could not verify |

### Findings

**ugreen-discount-codes-1 — wrong**
- Page text: "the cart takes $34.00 off $109.99"
- Where: codes table, row UL15976, "What it takes off" (same text in the intro paragraph)
- Store now: Cart test without buying: UL15976 (-$26.40), $109.99 → $83.59; UGREEN's page prints "$83.59 with code, Save 24%, Code: UL15976". The page's own log and product row say $26.40
- Read: 19:15 UTC, 2026-12-19
- Corrected wording: $26.40 off the 40Gbps NVMe enclosure with cooling fan only (UGREEN's page: "Save 24%"; the cart takes $26.40 off $109.99)

**ugreen-discount-codes-2 — wrong**
- Page text: "30% off the MagFlow Pro Qi2 25W magnetic charger only"
- Where: codes table, row UL75247, "What it takes off" (same text in the intro paragraph)
- Store now: Cart: UL75247 (-$11.50), $49.99 → $38.49, which is 23%; UGREEN's page now prints "$38.49 with code, Save 23%, Code: UL75247"
- Read: 19:17 UTC, 2026-12-19
- Corrected wording: $11.50 (23%) off the MagFlow Pro Qi2 25W magnetic charger only (UGREEN's page: "Save 23%")

**ugreen-discount-codes-3 — wrong**
- Page text: "20% off the MagFlow Pro Qi2 25W 2-in-1 stand only"
- Where: codes table, row UL75248, "What it takes off" (same text in the intro paragraph)
- Store now: Cart: UL75248 (-$12.00), $99.99 → $87.99, which is 12%; UGREEN's page now prints "$87.99 with code, Save 12%, Code: UL75248"
- Read: 19:18 UTC, 2026-12-19
- Corrected wording: $12 (12%) off the MagFlow Pro Qi2 25W 2-in-1 stand only (UGREEN's page: "Save 12%")

**ugreen-discount-codes-4 — internally inconsistent**
- Page text: "8% Off $89+ | 8% Off $159+ | 15% Off $219+ ( )"
- Where: store sales line above the codes table
- Store now: The line gives 8% for two different tiers and carries an empty "( )". UGREEN's banner today: "Up to 45% Off + Up to Extra 10%Off | Code: 26XMAS"; in the cart 26XMAS took $4.49 (5%) off an $89.99 Nexode 200W power bank (19:19 UTC)
- Read: 19:19 UTC, 2026-12-19
- Corrected wording: Christmas Sale: up to 45% off, plus banner code 26XMAS on selected products (on now)

**ugreen-discount-codes-5 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN Nexode 200W Power Bank", Code
- Store now: UGREEN's site banner prints "Code: 26XMAS"; in the cart it took −$4.49 off this power bank at $89.99, total $85.50
- Read: 19:19 UTC, 2026-12-19
- Corrected wording: 26XMAS (UGREEN's banner code) | saves $4.49 | $85.50 after code

**ugreen-discount-codes-6 — wrong**
- Page text: "$39.98"
- Where: product table row "UGREEN Nexode 100W 4-Port GaN Charger", Price
- Store now: $42.99 (compare-at $54.99) on us.ugreen.com; cart line $42.99
- Read: 19:28 UTC, 2026-12-19
- Corrected wording: $42.99

**ugreen-discount-codes-7 — wrong**
- Page text: "$229.99"
- Where: product table row "UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure (fanless)", Price
- Store now: https://us.ugreen.com/products/ugreen-thunderbolt-5-nvme-enclosure shows "Sold out" (variant unavailable); UGREEN prints "$229.99 / $159.98 with code, Save 30%, Code: UL95583" on it
- Read: 19:08 UTC, 2026-12-19
- Corrected wording: $229.99 (sold out; last listed price)

**ugreen-discount-codes-8 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN Thunderbolt 5 USB-C Cable", Code
- Store now: UGREEN's own product page prints "Code: UL45996" for this product, and the cart accepted it without buying: UL45996 (-$6.00), total $39.99
- Read: 19:27 UTC, 2026-12-19
- Corrected wording: UL45996 (printed on UGREEN's product page) | saves $6.00 | $39.99 after code

**ugreen-discount-codes-9 — wrong**
- Page text: "$67.19"
- Where: product table row "UGREEN 145W 25000mAh 3-Port Power Bank", Price
- Store now: $69.99 (compare-at $99.99) on us.ugreen.com; cart line $69.99
- Read: 19:27 UTC, 2026-12-19
- Corrected wording: $69.99

**ugreen-discount-codes-10 — could not verify**
- Page text: "$15.99 (sold out; last listed price)"
- Where: product table row "UGREEN Lightning to 3.5mm Adapter", Price
- Store now: UGREEN's US store no longer has this product page: us.ugreen.com/products/lightning-to-3-5mm-jack-adapter redirects to the collection /collections/audio-video-cables, so neither the price nor a sold-out notice can be read
- Read: 20:01 UTC, 2026-12-19
- Corrected wording: Mark the product as delisted at UGREEN (the Amazon alternative below is live at $15.99)

**ugreen-discount-codes-11 — wrong**
- Page text: "https://dealectric.com/go/ugreen-lightning-to-3-5mm-adapter-mfi"
- Where: product table row "UGREEN Lightning to 3.5mm Adapter", Buy link
- Store now: 302 to us.ugreen.com/products/lightning-to-3-5mm-jack-adapter (= offers.json), but that URL now lands on the collection page "Adapter Cables for HDMI, USB, Audio & More" (/collections/audio-video-cables); the product is gone
- Read: 20:01 UTC, 2026-12-19
- Corrected wording: Remove the buy link (or point the row at the Amazon listing dp/B07Q49SVYR)

**ugreen-discount-codes-12 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN Nexode 65W 3-Port GaN Charger", Code
- Store now: UGREEN's own product page prints "Code: UL10334" for this product, and the cart accepted it without buying: UL10334 (-$12.00), total $27.99
- Read: 19:16 UTC, 2026-12-19
- Corrected wording: UL10334 (printed on UGREEN's product page) | saves $12.00 | $27.99 after code

**ugreen-discount-codes-13 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN 150W USB-C Car Charger", Code
- Store now: UGREEN's own product page prints "Code: UL35027" for this product, and the cart accepted it without buying: UL35027 (-$6.00), total $43.99
- Read: 19:22 UTC, 2026-12-19
- Corrected wording: UL35027 (printed on UGREEN's product page) | saves $6.00 | $43.99 after code

**ugreen-discount-codes-14 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN Nexode Air USB-C Charger", Code
- Store now: UGREEN's own product page prints "Code: ULX860" for this product, and the cart accepted it without buying: ULX860 (-$13.00), total $26.99
- Read: 19:26 UTC, 2026-12-19
- Corrected wording: ULX860 (printed on UGREEN's product page) | saves $13.00 | $26.99 after code

**ugreen-discount-codes-15 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN Nexode Air USB-C Charger", Code
- Store now: UGREEN's own product page prints "Code: UL95536" for this product, and the cart accepted it without buying: UL95536 (-$7.00), total $17.99
- Read: 19:25 UTC, 2026-12-19
- Corrected wording: UL95536 (printed on UGREEN's product page) | saves $7.00 | $17.99 after code

**ugreen-discount-codes-16 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN Nexode Pro 160W Charger with Retractable USB-C Cable", Code
- Store now: UGREEN's own product page prints "Code: UL95127" for this product, and the cart accepted it without buying: UL95127 (-$50.00), total $99.99
- Read: 19:27 UTC, 2026-12-19
- Corrected wording: UL95127 (printed on UGREEN's product page) | saves $50.00 | $99.99 after code

**ugreen-discount-codes-17 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN Nexode Power Bank 20000mAh 165W with Retractable USB-C Cable", Code
- Store now: UGREEN's own product page prints "Code: UL55987" for this product, and the cart accepted it without buying: UL55987 (-$17.50), total $82.49
- Read: 19:25 UTC, 2026-12-19
- Corrected wording: UL55987 (printed on UGREEN's product page) | saves $17.50 | $82.49 after code

**ugreen-discount-codes-18 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN MagFlow Qi2 25W 2-in-1 Foldable Wireless Charger", Code
- Store now: UGREEN's own product page prints "Code: UL55313" for this product, and the cart accepted it without buying: UL55313 (-$10.00), total $49.99
- Read: 19:24 UTC, 2026-12-19
- Corrected wording: UL55313 (printed on UGREEN's product page) | saves $10.00 | $49.99 after code

**ugreen-discount-codes-19 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger", Code
- Store now: UGREEN's own product page prints "Code: UL55960" for this product, and the cart accepted it without buying: UL55960 (-$29.99), total $30.00
- Read: 19:24 UTC, 2026-12-19
- Corrected wording: UL55960 (printed on UGREEN's product page) | saves $29.99 | $30.00 after code

**ugreen-discount-codes-20 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN Nexode Air Slim 45W USB-C Charger", Code
- Store now: UGREEN's own product page prints "Code: UL85252" for this product, and the cart accepted it without buying: UL85252 (-$5.00), total $29.99
- Read: 19:26 UTC, 2026-12-19
- Corrected wording: UL85252 (printed on UGREEN's product page) | saves $5.00 | $29.99 after code

**ugreen-discount-codes-21 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN MagFlow 2-in-1 Magnetic Wireless Charger", Code
- Store now: UGREEN's own product page prints "Code: UL55960" for this product, and the cart accepted it without buying: UL55960 (-$29.99), total $30.00
- Read: 19:24 UTC, 2026-12-19
- Corrected wording: UL55960 (printed on UGREEN's product page) | saves $29.99 | $30.00 after code

**ugreen-discount-codes-22 — wrong**
- Page text: "no code applies"
- Where: product table row "UGREEN MagFlow Magnetic Wireless Car Charger 25W (no fan)", Code
- Store now: UGREEN's own product page prints "Code: UL55967" for this product, and the cart accepted it without buying: UL55967 (-$7.00), total $32.99
- Read: 19:23 UTC, 2026-12-19
- Corrected wording: UL55967 (printed on UGREEN's product page) | saves $7.00 | $32.99 after code

**ugreen-discount-codes-23 — wrong**
- Page text: "$679.99 (pre-order, ships Dec 20, 2026)"
- Where: product table row "NASync DXP4800 Pro", Price
- Store now: ai.ugreen.com: the option "DXP4800 Pro (ETD: Dec 20th)" $679.99 is marked "Sold out" (variant 46626674147522 unavailable); only the "+ UPS3000" bundle at $874.99 can be ordered
- Read: 19:09 UTC, 2026-12-19
- Corrected wording: $679.99 (sold out; UGREEN labels the option "ETD: Dec 20th")

**ugreen-discount-codes-24 — wrong**
- Page text: "no code applies"
- Where: product table row "MagFlow Pro Qi2 25W 3-in-1 Wireless Charger", Code
- Store now: UGREEN's own product page prints "Code: UL75249" for this product, and the cart accepted it without buying: UL75249 (-$30.00), total $129.99
- Read: 19:24 UTC, 2026-12-19
- Corrected wording: UL75249 (printed on UGREEN's product page) | saves $30.00 | $129.99 after code

**ugreen-discount-codes-25 — wrong**
- Page text: "no code applies"
- Where: product table row "MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank", Code
- Store now: UGREEN's own product page prints "Code: ULPB793" for this product, and the cart accepted it without buying: ULPB793 (-$52.15), total $97.84
- Read: 19:23 UTC, 2026-12-19
- Corrected wording: ULPB793 (printed on UGREEN's product page) | saves $52.15 | $97.84 after code

**ugreen-discount-codes-26 — could not verify**
- Page text: "UL95583 — $70 off the Thunderbolt 5 NVMe enclosure (SKU 95583) only"
- Where: "Codes that did not work"
- Store now: UGREEN's product page prints "Code: UL95583" again ("$159.98 with code, Save 30%"), but the enclosure is sold out, so the code could not be put through the cart
- Read: 19:21 UTC, 2026-12-19
- Corrected wording: (re-test when the enclosure is back in stock)


## 3dmakerpro-lynx-3d-scanner

https://dealectric.com/3dmakerpro-lynx-3d-scanner — 8 claims checked, 1 findings.

| # | claim | where | store value | verdict |
|---|---|---|---|---|
| 1 | Title/headline: $215 with code Save15 | title | cart: SAVE15 (-$15.00), $230.00 → $215.00, 19:13 UTC | correct |
| 2 | Store price $230 (list $459), verified 2026-12-20 | code block | Lynx Standard / US/CA: $230.00, regular $459.00, available (store.3dmakerpro.com, 18:58 UTC) | correct |
| 3 | Code Save15: $15 off; $215 after the code | code block | cart: SAVE15 (-$15.00), total $215.00, 19:13 UTC | correct |
| 4 | Buy link /go/3dmakerpro-lynx-3d-scanner "opens the Lynx page with code Save15 already applied" | Buy line and button | 302 → store.3dmakerpro.com/discount/Save15?redirect=/products/lynx?variant=40564636254277 (the Standard / US/CA variant in offers.json) | correct |
| 5 | In stock (no stock note) | page | variant available; "US: Order will be shipped out from USA warehouse in 1-3 business days" | correct |
| 6 | Store sale: 3DMakerpro Christmas Sale, until Dec 30: Up to 50% off selected models (on now) | store sales line | "Christmas Sale · Up to 50% off selected models", "Christmas Sale Ends Dec 30 · 10:00 UTC", 18:58 UTC | correct |
| 7 | Caveat: $230 in the Christmas Sale, down $229 from the $459 list price | caveats | $230.00 / $459.00, Save $229.00 | correct |
| 8 | Spec row: Connect for Lynx accessory ($89 Android, $159 iOS); all variants unavailable on 2026-12-06 | spec row "Phone scanning" and caveat "Phone scanning can't be set up today" | No "Connect for Lynx" product came back from store.3dmakerpro.com's search (query "connect lynx" returned only scanners and a turntable), so neither its prices nor its availability could be read (read 19:45 UTC) | could not verify |

### Findings

**3dmakerpro-lynx-3d-scanner-1 — could not verify**
- Page text: "Needs the Connect for Lynx accessory ($89 Android, $159 iOS)"
- Where: spec row "Phone scanning" and caveat "Phone scanning can't be set up today"
- Store now: No "Connect for Lynx" product came back from store.3dmakerpro.com's search (query "connect lynx" returned only scanners and a turntable), so neither its prices nor its availability could be read
- Read: 19:45 UTC, 2026-12-19
- Corrected wording: Re-read the accessory's page; if it is delisted, say so instead of quoting $89 / $159


## best-solar-generator-kit-under-700

https://dealectric.com/best-solar-generator-kit-under-700 — 89 claims checked, 13 findings.

Pick check: the header Pick and the short answer name the same kit (ALLPOWERS P1800 + SF200). It can still be ordered, so this is not counted as a pick problem, but ALLPOWERS now sells it as a pre-order with dispatch from Jan 11, 2027, which removes the reason the page gives for picking it ("for delivery in December").

| # | claim | where | store value | verdict |
|---|---|---|---|---|
| 1 | Pick: P1800 + SF200 $638 on iallpowers.com | header Pick line | P1800 + 1x SF200 $638.00 USD (regular $1,059.98), 19:41 UTC | correct |
| 2 | Pick: "5% off a first order at ALLPOWERS's checkout by itself ($606.10)" | header Pick line | cart without a code: order discount −$31.90, total $606.10, 19:20 UTC | correct |
| 3 | Pick: $574.20 through this link (code replaces the 5%) | header Pick line | cart with DEALECTRIC10: order discount −$63.80, total $574.20, 19:18 UTC | correct |
| 4 | Buy link /go/allpowers-p1800-sf200-solar-kit | header, short answer, table, alternative lines, closing line | 302 → iallpowers.com/discount/DEALECTRIC10?redirect=/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel (= offers.json); default model is P1800 + 1x SF200 | correct |
| 5 | Short answer: "For delivery in December, the best … is the ALLPOWERS P1800 + 200W … no pre-order label and gives local delivery in 3-5 days (2026-12-03)" | short answer | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery") (read 19:41 UTC) | wrong |
| 6 | Short answer: BLUETTI Elite 100 mini + 200W is a pre-order, ship date "Jan 25, 2027 (200W panel)" | short answer | BLUETTI kit variant note: "*200W panel ships from 1.25"; station: "Orders placed on or after Dec. 14 (PST): Ships starting Jan. 19", 19:44 UTC | correct |
| 7 | Short answer: P1800 + 400W kit "ALLPOWERS gives its SP-037 400W solar panel the ship date Dec 29, 2026 … the kit ships when its panel does" | short answer | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: "P1800 + 1x SP037" carries "PRE-ORDER" and "P1800 · Estimated dispatch: from Jan 11, 2027" ($698.00 USD); the SP037 panel alone still shows "Estimated dispatch from Dec 29, 2026". The kit ships with its latest part, the P1800 (read 19:42 UTC) | wrong |
| 8 | Short answer: 400W kit $698, $628.20 through our link, $54 more than the 200W kit | short answer | $698.00 store; 698×0.9=628.20; 628.20−574.20=54.00 | correct |
| 9 | Price $638 (store) | table row "ALLPOWERS P1800 + SF200 200 W solar panel", Price | $638, variant "P1800 + 1x SF200", available True — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 10 | ALLPOWERS checkout takes 5% off a first order by itself ($606.10) | table row "ALLPOWERS P1800 + SF200 200 W solar panel", Price | 5% Welcome Offer confirmed in the cart on the P1800 + SF200 kit ($638.00 → $606.10, 19:20 UTC); this row's figure is 5% off the store price read | correct |
| 11 | $574.20 through this link | table row "ALLPOWERS P1800 + SF200 200 W solar panel", Buy | cart with DEALECTRIC10: $574.20, 19:18 UTC | correct |
| 12 | Price per Wh $0.56 | table row "ALLPOWERS P1800 + SF200 200 W solar panel", Price per Wh | recomputed from the link price and rated Wh: matches | correct |
| 13 | Shipping cell: Ships now: no pre-order label on the listing, local delivery in 3-5 days (ALLPOWERS, 2026-12-03) | table row "ALLPOWERS P1800 + SF200 200 W solar panel", Shipping | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery") (read 19:41 UTC) | wrong |
| 14 | Buy link /go/allpowers-p1800-sf200-solar-kit | table row "ALLPOWERS P1800 + SF200 200 W solar panel", Buy | 302 → https://iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-1800w-solar-generator- (product = offers.json merchant_url) | correct |
| 15 | Product-name link /allpowers-p1800-sf200-solar-kit | table row "ALLPOWERS P1800 + SF200 200 W solar panel", Model | HTTP 200 | correct |
| 16 | Price $649 (store) | table row "BLUETTI Elite 100 mini + 200 W solar panel", Price | $649, variant "Elite 100 mini + 200W", available True — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 17 | $616.55 through this link | table row "BLUETTI Elite 100 mini + 200 W solar panel", Buy | cart with DEALECTRIC: (-$32.45), $616.55, 19:18 UTC | correct |
| 18 | Price per Wh $0.61 | table row "BLUETTI Elite 100 mini + 200 W solar panel", Price per Wh | recomputed from the link price and rated Wh: matches | correct |
| 19 | Shipping cell for BLUETTI Elite 100 mini + 200 W solar panel | table row "BLUETTI Elite 100 mini + 200 W solar panel", Shipping | "*200W panel ships from 1.25"; price cell "(pre-order, ships Jan 25, 2027)", read 19:44 UTC | correct |
| 20 | Buy link /go/bluetti-elite-100-mini-200w-solar-kit | table row "BLUETTI Elite 100 mini + 200 W solar panel", Buy | 302 → https://www.bluettipower.com/cart/49212173091035:1?discount=DEALECTRIC (product = offers.json merchant_url) | correct |
| 21 | Product-name link /bluetti-elite-100-mini-200w-solar-kit | table row "BLUETTI Elite 100 mini + 200 W solar panel", Model | HTTP 200 | correct |
| 22 | Price $559 (store) | table row "BLUETTI Elite 100 mini + 100 W solar panel", Price | $559, variant "Elite 100 mini + 100W", available True — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 23 | $531.05 through this link | table row "BLUETTI Elite 100 mini + 100 W solar panel", Buy | code tested today on the brand's other kit (accepted); this total is the same 5% off the store price read | correct |
| 24 | Price per Wh $0.53 | table row "BLUETTI Elite 100 mini + 100 W solar panel", Price per Wh | recomputed from the link price and rated Wh: matches | correct |
| 25 | Shipping cell for BLUETTI Elite 100 mini + 100 W solar panel | table row "BLUETTI Elite 100 mini + 100 W solar panel", Shipping | "*100W Solar Panel ships on January 29.", read 19:44 UTC | correct |
| 26 | Buy link /go/bluetti-elite-100-mini-100w-solar-kit | table row "BLUETTI Elite 100 mini + 100 W solar panel", Buy | 302 → https://www.bluettipower.com/cart/49212165259483:1?discount=DEALECTRIC (product = offers.json merchant_url) | correct |
| 27 | Product-name link /bluetti-elite-100-mini-100w-solar-kit | table row "BLUETTI Elite 100 mini + 100 W solar panel", Model | HTTP 200 | correct |
| 28 | Price $698 (store) | table row "ALLPOWERS P1800 + SP037 400 W solar panel", Price | $698, variant "P1800 + 1x SP037", available True — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 29 | ALLPOWERS checkout takes 5% off a first order by itself ($663.10) | table row "ALLPOWERS P1800 + SP037 400 W solar panel", Price | 5% Welcome Offer confirmed in the cart on the P1800 + SF200 kit ($638.00 → $606.10, 19:20 UTC); this row's figure is 5% off the store price read | correct |
| 30 | $628.20 through this link | table row "ALLPOWERS P1800 + SP037 400 W solar panel", Buy | code tested today on the brand's other kit (accepted); this total is the same 10% off the store price read | correct |
| 31 | Price per Wh $0.61 | table row "ALLPOWERS P1800 + SP037 400 W solar panel", Price per Wh | recomputed from the link price and rated Wh: matches | correct |
| 32 | Shipping cell: Ships when its SP-037 400W solar panel does: ship date "Dec 29, 2026" for the panel | table row "ALLPOWERS P1800 + SP037 400 W solar panel", Shipping | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: "P1800 + 1x SP037" carries "PRE-ORDER" and "P1800 · Estimated dispatch: from Jan 11, 2027" ($698.00 USD); the SP037 panel alone still shows "Estimated dispatch from Dec 29, 2026". The kit ships with its latest part, the P1800 (read 19:42 UTC) | wrong |
| 33 | Buy link /go/allpowers-p1800-sp037-solar-kit | table row "ALLPOWERS P1800 + SP037 400 W solar panel", Buy | 302 → https://iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-1800w-solar-generator- (product = offers.json merchant_url) | correct |
| 34 | Product-name link /allpowers-p1800-sp037-solar-kit | table row "ALLPOWERS P1800 + SP037 400 W solar panel", Model | HTTP 200 | correct |
| 35 | Price $699 (store) | table row "BLUETTI Elite 100 V2 + 200 W solar panel", Price | $699, variant "Elite 100 V2 + 200W", available True — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 36 | $664.05 through this link | table row "BLUETTI Elite 100 V2 + 200 W solar panel", Buy | code tested today on the brand's other kit (accepted); this total is the same 5% off the store price read | correct |
| 37 | Price per Wh $0.65 | table row "BLUETTI Elite 100 V2 + 200 W solar panel", Price per Wh | recomputed from the link price and rated Wh: matches | correct |
| 38 | Shipping cell for BLUETTI Elite 100 V2 + 200 W solar panel | table row "BLUETTI Elite 100 V2 + 200 W solar panel", Shipping | "*200W panel ships from 1.25", read 19:44 UTC | correct |
| 39 | Buy link /go/bluetti-elite-100-v2-200w-solar-kit | table row "BLUETTI Elite 100 V2 + 200 W solar panel", Buy | 302 → https://www.bluettipower.com/cart/47048301347035:1?discount=DEALECTRIC (product = offers.json merchant_url) | correct |
| 40 | Product-name link /bluetti-elite-100-v2-200w-solar-kit | table row "BLUETTI Elite 100 V2 + 200 W solar panel", Model | HTTP 200 | correct |
| 41 | Price $679 (store) | table row "BLUETTI Elite 100 V2 + 100 W solar panel", Price | $679, variant "Elite 100 V2+100W Solar", available True — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 42 | $645.05 through this link | table row "BLUETTI Elite 100 V2 + 100 W solar panel", Buy | code tested today on the brand's other kit (accepted); this total is the same 5% off the store price read | correct |
| 43 | Price per Wh $0.63 | table row "BLUETTI Elite 100 V2 + 100 W solar panel", Price per Wh | recomputed from the link price and rated Wh: matches | correct |
| 44 | Shipping cell for BLUETTI Elite 100 V2 + 100 W solar panel | table row "BLUETTI Elite 100 V2 + 100 W solar panel", Shipping | "*100W Solar Panel ships on January 29.", read 19:44 UTC | correct |
| 45 | Buy link /go/bluetti-elite-100-v2-100w-solar-kit | table row "BLUETTI Elite 100 V2 + 100 W solar panel", Buy | 302 → https://www.bluettipower.com/cart/47048300232923:1?discount=DEALECTRIC (product = offers.json merchant_url) | correct |
| 46 | Product-name link /bluetti-elite-100-v2-100w-solar-kit | table row "BLUETTI Elite 100 V2 + 100 W solar panel", Model | HTTP 200 | correct |
| 47 | Price $748.60 (store) | table row "ALLPOWERS S2000 Pro + SE100 100 W solar panel", Price | $748.60, variant "S2000 Pro + SE100 laminated Panel", available True — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 48 | ALLPOWERS checkout takes 5% off a first order by itself ($711.17) | table row "ALLPOWERS S2000 Pro + SE100 100 W solar panel", Price | 5% Welcome Offer confirmed in the cart on the P1800 + SF200 kit ($638.00 → $606.10, 19:20 UTC); this row's figure is 5% off the store price read | correct |
| 49 | $673.74 through this link | table row "ALLPOWERS S2000 Pro + SE100 100 W solar panel", Buy | code tested today on the brand's other kit (accepted); this total is the same 10% off the store price read | correct |
| 50 | Price per Wh $0.46 rated, $0.73 per measured Wh | table row "ALLPOWERS S2000 Pro + SE100 100 W solar panel", Price per Wh | recomputed from the link price and rated Wh: matches | correct |
| 51 | Shipping cell for ALLPOWERS S2000 Pro + SE100 100 W solar panel | table row "ALLPOWERS S2000 Pro + SE100 100 W solar panel", Shipping | no PRE-ORDER label on the selected S2000 Pro + SE100 kit; variant available; "Local delivery, 3-5 days delivery", read 19:42 UTC | correct |
| 52 | Buy link /go/allpowers-s2000-pro-se100-solar-kit | table row "ALLPOWERS S2000 Pro + SE100 100 W solar panel", Buy | 302 → https://iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fs2000-pro-100w-solar-panel%3Fvar (product = offers.json merchant_url) | correct |
| 53 | Product-name link /allpowers-s2000-pro-se100-solar-kit | table row "ALLPOWERS S2000 Pro + SE100 100 W solar panel", Model | HTTP 200 | correct |
| 54 | Price $731 (store) | table row "ALLPOWERS S2000 Pro + SF200 200 W solar panel", Price | $731, variant "S2000 PRO+SF200 200W Solar Panel", available True — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 55 | ALLPOWERS checkout takes 5% off a first order by itself ($694.45) | table row "ALLPOWERS S2000 Pro + SF200 200 W solar panel", Price | 5% Welcome Offer confirmed in the cart on the P1800 + SF200 kit ($638.00 → $606.10, 19:20 UTC); this row's figure is 5% off the store price read | correct |
| 56 | $657.90 through this link | table row "ALLPOWERS S2000 Pro + SF200 200 W solar panel", Buy | code tested today on the brand's other kit (accepted); this total is the same 10% off the store price read | correct |
| 57 | Price per Wh $0.45 rated, $0.72 per measured Wh | table row "ALLPOWERS S2000 Pro + SF200 200 W solar panel", Price per Wh | recomputed from the link price and rated Wh: matches | correct |
| 58 | Shipping cell for ALLPOWERS S2000 Pro + SF200 200 W solar panel | table row "ALLPOWERS S2000 Pro + SF200 200 W solar panel", Shipping | no PRE-ORDER label on the selected kit; variant available, read 19:42 UTC | correct |
| 59 | Buy link /go/allpowers-s2000-pro-sf200-solar-kit | table row "ALLPOWERS S2000 Pro + SF200 200 W solar panel", Buy | 302 → https://iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-s2000-pro-solar-genera (product = offers.json merchant_url) | correct |
| 60 | Product-name link /allpowers-s2000-pro-sf200-solar-kit | table row "ALLPOWERS S2000 Pro + SF200 200 W solar panel", Model | HTTP 200 | correct |
| 61 | Alternative line under the mini + 200 W row: "Close match that ships sooner (mid-January): BLUETTI Elite 100 mini + 100 W Solar Panel Kit" | table, line under row "BLUETTI Elite 100 mini + 200 W solar panel" | BLUETTI's note for the mini + 100W kit is "*100W Solar Panel ships on January 29." — four days later than the 200W kit's Jan 25, not sooner and not mid-January; the page's own next row says "pre-order, ships Jan 29, 2027" (read 19:44 UTC) | internally inconsistent |
| 62 | Alternative line: mini + 100 W kit $531.05 with code DEALECTRIC; link /go/bluetti-elite-100-mini-100w-solar-kit | table, line under mini + 200 W row | $559.00 × 0.95 = $531.05; link 302 → bluettipower.com/cart/49212165259483:1?discount=DEALECTRIC (the mini + 100W variant) | correct |
| 63 | Alternative line under BLUETTI Elite 100 V2 + 200 W solar panel: "Close match that ships now: ALLPOWERS P1800 + SF200 200 W Solar Generator Kit" | table, line under row "BLUETTI Elite 100 V2 + 200 W solar panel" ("Checked Dec 20") | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery") (read 19:41 UTC) | wrong |
| 64 | Alternative line under BLUETTI Elite 100 V2 + 100 W solar panel: "Close match that ships now: ALLPOWERS P1800 + SF200 200 W Solar Generator Kit" | table, line under row "BLUETTI Elite 100 V2 + 100 W solar panel" ("Checked Dec 20") | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery") (read 19:41 UTC) | wrong |
| 65 | Store sale: BLUETTI Christmas Sale (on now) + link | store sales line | bluettipower.com/pages/bluetti-discount: "Christmas Power Sale", 19:59 UTC | correct |
| 66 | "Every kit in the table costs $700 or less at the price you pay through our link" | prose | highest link price $673.74 | correct |
| 67 | Kit against parts: mini + 200 W kit $149 less than the $399 station and $399 panel | prose | station US$399.00, SP200L US$399.00, kit $649.00: 798−649=149 (19:43–20:01 UTC) | correct |
| 68 | "bought on its own, the station now ships Jan 19, 2027" | prose | "Orders placed on or after Dec. 14 (PST): Ships starting Jan. 19 (in order of purchase)." | correct |
| 69 | mini + 100 W kit $559 saves $89 against the station and the $249 SP100L panel | prose | SP100L $249.00 (19:45 UTC): 399+249−559=89 | correct |
| 70 | Elite 100 V2 + 200 W kit, now $699, saves $249 against the $549 station and $399 panel | prose | V2 station US$549.00: 549+399−699=249 | correct |
| 71 | Use table: "the LiFePO4 kit in this table that ships now is the 1,800 W P1800 + SF200 kit (ALLPOWERS, 2026-12-03), and the … P1800 + SP037 400 W kit ships when its SP-037 400W panel does, Dec 29, 2026" | use table, row "Phones, laptops, CPAP, Wi-Fi router and lights" | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery"). iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: "P1800 + 1x SP037" carries "PRE-ORDER" and "P1800 · Estimated dispatch: from Jan 11, 2027" ($698.00 USD); the SP037 panel alone still shows "Estimated dispatch from Dec 29, 2026". The kit ships with its latest part, the P1800 (read 19:42 UTC) | wrong |
| 72 | Use table: "P1800 + SF200 (ships now)" / "the P1800 + SF200 kit ships now (read 2026-12-03)" | use table, row "Kettle, microwave or anything over 700 W" | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery") (read 19:41 UTC) | wrong |
| 73 | Use table: "Fastest solar refill: P1800 + SP037 400 W (its SP-037 400W panel ships Dec 29, 2026)" | use table, row "Fastest solar refill" (and the same Dec 29 wording in the "Kettle" row) | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: "P1800 + 1x SP037" carries "PRE-ORDER" and "P1800 · Estimated dispatch: from Jan 11, 2027" ($698.00 USD); the SP037 panel alone still shows "Estimated dispatch from Dec 29, 2026". The kit ships with its latest part, the P1800 (read 19:42 UTC) | wrong |
| 74 | Closing line: $638 / $574.20; mini + 200 W $649, pre-order Jan 25, $616.55 through our link | line above "Battery chemistry" | all four figures and the Jan 25 date match today's reads | correct |
| 75 | EcoFlow DELTA 3 Classic Solar Generator "lists at $669 with a 160 W panel … Only the $669 variant is inside the budget" (read 2026-12-03) | prose "What was left out" (repeated in Sources: "$669 (160 W panel)") | us.ecoflow.com/products/ecoflow-delta-3-classic-solar-generator: "With 160W Solar Panel" is $749.00 (unavailable); 110W $739.00 and 220W $799.00, both unavailable. No variant is inside the $700 budget now (read 19:46 UTC) | wrong |
| 76 | EcoFlow: $739 (110 W) and $799 (220 W bifacial) variants; none can be bought to ship now | prose and sources | 110W $739.00, 220W $799.00, all three variants unavailable (store product data, 19:46 UTC) | correct |
| 77 | ALLPOWERS R2500 V2 + SE100 kit "now ships": $793.55 on iallpowers.com; $714.20 at 10% off | prose and sources | R2500 v2 + 1 x SE100 Foldable Panel $793.55, available, no PRE-ORDER label on the kit (20:31 UTC); 793.55×0.9=714.20 | correct |
| 78 | R2500 V2 kit: $753.88 after the Welcome Offer – 5% Off Your First Order | prose and sources | cart without a code: order discount −$39.67 on $793.55 = $753.88, 20:32 UTC | correct |
| 79 | "The R2500 V2 station on its own ships now too" | prose | R2500 V2 Portable Power Station $699.00, listed available in store search (20:32 UTC) | correct |
| 80 | Not recommended: S2000 Pro kits (SE100 and SF200) and the S2000 + SF200 kit all ship now | prose "Not recommended" | S2000 Pro kits: no pre-order label, available (19:42 UTC); S2000 + SF200 kit $681.00, no PRE-ORDER label on the kit itself (20:31 UTC) | correct |
| 81 | Sources: Elite 100 mini + 200W kit $649.00; pre-order Jan 25, 2027 (200W panel) | sources | $649.00; "*200W panel ships from 1.25" | correct |
| 82 | Sources: Elite 100 mini + 100W kit $559.00; ship date Jan 29, 2027 | sources | $559.00; "*100W Solar Panel ships on January 29." | correct |
| 83 | Sources: Elite 100 mini station alone $399.00; ships Jan 19, 2027 | sources | US$399.00; "Ships starting Jan. 19" | correct |
| 84 | Sources: BLUETTI 200W Portable Solar Panel "expected to ship on Jan. 19 for orders placed on or after Nov. 26 (PST)" (read 2026-12-03) | sources | bluettipower.com/products/bluetti-sp200l-solar-panel-200w, US$399.00: "The 200W Solar Panel is expected to ship on Jan. 25 for orders placed on or after Dec. 14 (PST)." (read 20:01 UTC) | wrong |
| 85 | Sources: BLUETTI 200W Portable Solar Panel $399.00 | sources | US$399.00, 20:01 UTC | correct |
| 86 | Sources: SP100L 100W Solar Panel $249.00 | sources | $249.00, available | correct |
| 87 | Sources: Elite 100 V2 station alone $549.00 | sources | US$549.00 | correct |
| 88 | Sources: V2 + 200W kit $699.00 down from $729.00; + 100W kit $679.00; Jan 29 (100 W panel); late-December station notice | sources | $699 (compare-at $729), $679; "*100W Solar Panel ships on January 29."; "expected to begin shipping in late December for orders placed on or after Nov. 19 (PST)" still shown | correct |
| 89 | Sources: P1800 + 200 W kit listing "$638.00 … no pre-order label, local delivery in 3-5 days" (read 2026-12-03) | sources | iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery") (read 19:41 UTC) | wrong |

### Findings

**best-solar-generator-kit-under-700-1 — wrong**
- Page text: "its listing carries no pre-order label and gives local delivery in 3-5 days (2026-12-03)"
- Where: short answer
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery")
- Read: 19:41 UTC, 2026-12-19
- Corrected wording: The ALLPOWERS P1800 + 200W kit is now a pre-order: ALLPOWERS gives "Estimated dispatch: from Jan 11, 2027" (read 2026-12-19); no LiFePO4 kit in the table ships in December

**best-solar-generator-kit-under-700-2 — wrong**
- Page text: "and the kit ships when its panel does"
- Where: short answer
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: "P1800 + 1x SP037" carries "PRE-ORDER" and "P1800 · Estimated dispatch: from Jan 11, 2027" ($698.00 USD); the SP037 panel alone still shows "Estimated dispatch from Dec 29, 2026". The kit ships with its latest part, the P1800
- Read: 19:42 UTC, 2026-12-19
- Corrected wording: The P1800 + 400W kit is a pre-order: ALLPOWERS gives the P1800 "Estimated dispatch: from Jan 11, 2027" (its SP037 panel Dec 29, 2026), so the kit ships from Jan 11

**best-solar-generator-kit-under-700-3 — wrong**
- Page text: "Ships now: no pre-order label on the listing, local delivery in 3-5 days (ALLPOWERS, 2026-12-03)"
- Where: table row "ALLPOWERS P1800 + SF200 200 W solar panel", Shipping
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery")
- Read: 19:41 UTC, 2026-12-19
- Corrected wording: Pre-order: "Estimated dispatch: from Jan 11, 2027" (ALLPOWERS, read 2026-12-19)

**best-solar-generator-kit-under-700-4 — wrong**
- Page text: "Ships when its SP-037 400W solar panel does: ship date "Dec 29, 2026" for the panel"
- Where: table row "ALLPOWERS P1800 + SP037 400 W solar panel", Shipping
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: "P1800 + 1x SP037" carries "PRE-ORDER" and "P1800 · Estimated dispatch: from Jan 11, 2027" ($698.00 USD); the SP037 panel alone still shows "Estimated dispatch from Dec 29, 2026". The kit ships with its latest part, the P1800
- Read: 19:42 UTC, 2026-12-19
- Corrected wording: Pre-order: P1800 "Estimated dispatch: from Jan 11, 2027"; SP037 panel Dec 29, 2026 (ALLPOWERS, read 2026-12-19)

**best-solar-generator-kit-under-700-5 — internally inconsistent**
- Page text: "Close match that ships sooner (mid-January): BLUETTI Elite 100 mini + 100 W Solar Panel Kit"
- Where: table, line under row "BLUETTI Elite 100 mini + 200 W solar panel"
- Store now: BLUETTI's note for the mini + 100W kit is "*100W Solar Panel ships on January 29." — four days later than the 200W kit's Jan 25, not sooner and not mid-January; the page's own next row says "pre-order, ships Jan 29, 2027"
- Read: 19:44 UTC, 2026-12-19
- Corrected wording: Drop the line, or: "No closer match ships sooner: the mini + 100 W kit ships Jan 29"

**best-solar-generator-kit-under-700-6 — wrong**
- Page text: "Close match that ships now: ALLPOWERS P1800 + SF200 200 W Solar Generator Kit"
- Where: table, line under row "BLUETTI Elite 100 V2 + 200 W solar panel" ("Checked Dec 20")
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery")
- Read: 19:41 UTC, 2026-12-19
- Corrected wording: No close match ships now: the P1800 + SF200 kit is a pre-order with dispatch from Jan 11, 2027 (sooner than Jan 25/29, but not now)

**best-solar-generator-kit-under-700-7 — wrong**
- Page text: "Close match that ships now: ALLPOWERS P1800 + SF200 200 W Solar Generator Kit"
- Where: table, line under row "BLUETTI Elite 100 V2 + 100 W solar panel" ("Checked Dec 20")
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery")
- Read: 19:41 UTC, 2026-12-19
- Corrected wording: No close match ships now: the P1800 + SF200 kit is a pre-order with dispatch from Jan 11, 2027 (sooner than Jan 25/29, but not now)

**best-solar-generator-kit-under-700-8 — wrong**
- Page text: "the LiFePO4 kit in this table that ships now is the 1,800 W P1800 + SF200 kit"
- Where: use table, row "Phones, laptops, CPAP, Wi-Fi router and lights"
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery"). iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: "P1800 + 1x SP037" carries "PRE-ORDER" and "P1800 · Estimated dispatch: from Jan 11, 2027" ($698.00 USD); the SP037 panel alone still shows "Estimated dispatch from Dec 29, 2026". The kit ships with its latest part, the P1800
- Read: 19:42 UTC, 2026-12-19
- Corrected wording: No LiFePO4 kit in this table ships now: both P1800 kits are pre-orders with dispatch from Jan 11, 2027 (ALLPOWERS, read 2026-12-19)

**best-solar-generator-kit-under-700-9 — wrong**
- Page text: "P1800 + SF200 (ships now) or Elite 100 V2 + 200 W"
- Where: use table, row "Kettle, microwave or anything over 700 W"
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery")
- Read: 19:41 UTC, 2026-12-19
- Corrected wording: P1800 + SF200 (pre-order, dispatch from Jan 11, 2027) or Elite 100 V2 + 200 W (pre-order, Jan 25, 2027)

**best-solar-generator-kit-under-700-10 — wrong**
- Page text: "P1800 + SP037 400 W (its SP-037 400W panel ships "Dec 29, 2026", read 2026-12-16)"
- Where: use table, row "Fastest solar refill" (and the same Dec 29 wording in the "Kettle" row)
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: "P1800 + 1x SP037" carries "PRE-ORDER" and "P1800 · Estimated dispatch: from Jan 11, 2027" ($698.00 USD); the SP037 panel alone still shows "Estimated dispatch from Dec 29, 2026". The kit ships with its latest part, the P1800
- Read: 19:42 UTC, 2026-12-19
- Corrected wording: P1800 + SP037 400 W (pre-order: P1800 dispatch from Jan 11, 2027)

**best-solar-generator-kit-under-700-11 — wrong**
- Page text: "lists at $669 with a 160 W panel"
- Where: prose "What was left out" (repeated in Sources: "$669 (160 W panel)")
- Store now: us.ecoflow.com/products/ecoflow-delta-3-classic-solar-generator: "With 160W Solar Panel" is $749.00 (unavailable); 110W $739.00 and 220W $799.00, both unavailable. No variant is inside the $700 budget now
- Read: 19:46 UTC, 2026-12-19
- Corrected wording: lists at $749 with a 160 W panel and $739 with a 110 W panel (read 2026-12-19); none is inside the budget and none can be bought

**best-solar-generator-kit-under-700-12 — wrong**
- Page text: "expected to ship on Jan. 19 for orders placed on or after Nov. 26 (PST)"
- Where: sources
- Store now: bluettipower.com/products/bluetti-sp200l-solar-panel-200w, US$399.00: "The 200W Solar Panel is expected to ship on Jan. 25 for orders placed on or after Dec. 14 (PST)."
- Read: 20:01 UTC, 2026-12-19
- Corrected wording: BLUETTI 200W Portable Solar Panel: $399.00; "expected to ship on Jan. 25 for orders placed on or after Dec. 14 (PST)" (BLUETTI US, read 2026-12-19)

**best-solar-generator-kit-under-700-13 — wrong**
- Page text: "no pre-order label, local delivery in 3-5 days (ALLPOWERS US, read 2026-12-03)"
- Where: sources
- Store now: iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model "P1800 + 1x SF200" carries a "PRE-ORDER" label and the line "P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027" ($638.00 USD; the Shipping tab still reads "Local delivery, 3-5 days delivery")
- Read: 19:41 UTC, 2026-12-19
- Corrected wording: $638.00 for the P1800 + 1x SF200 kit, PRE-ORDER, "Estimated dispatch: from Jan 11, 2027" (ALLPOWERS US, read 2026-12-19)


## 3dmakerpro-seal-lite-3d-scanner

https://dealectric.com/3dmakerpro-seal-lite-3d-scanner — 10 claims checked, 6 findings.

All five wrong claims have one cause: the page carries the Seal Lite at $359, the store's crossed-out regular price; the store sells it at $215.

| # | claim | where | store value | verdict |
|---|---|---|---|---|
| 1 | Title: 3DMakerpro Seal Lite 3D Scanner: $344 with code ECTRIC15 | page title | store.3dmakerpro.com/products/seal-lite: "Sale price $215.00 Regular price $359.00", "Christmas Sale Ends Dec 30 · 10:00 UTC"; cart subtotal $215.00; ECTRIC15 takes $15.00, so $200.00 (read 19:12 UTC) | wrong |
| 2 | Store price $359, verified 2026-12-18; $344 after the code | code block "Saving on this product" | store.3dmakerpro.com/products/seal-lite: "Sale price $215.00 Regular price $359.00", "Christmas Sale Ends Dec 30 · 10:00 UTC"; cart subtotal $215.00. $359 is the crossed-out regular price (read 19:12 UTC) | wrong |
| 3 | Code ECTRIC15: $15 off (accepted by the store) | code block | cart: order discount −$15.00 on the Seal Lite, 19:12 UTC | correct |
| 4 | "took $15 off this product at $215, its price that day; $15 is the same terms worked out on the current $359" | code block "Tested daily" line | The current price is $215.00, the same as on the test day; there is no "current $359" (read 19:12 UTC) | wrong |
| 5 | Code Save15: "$15 off, $344 after the code" | code block, Save15 line | At the store's $215.00, $15 off is $200.00 (Save15 took $15.00 off the Lynx in today's cart test) (read 19:13 UTC) | wrong |
| 6 | Code Save10: "$10 off, $349 after the code" | code block, Save10 line | Cart test without buying: Save10 took −$10.00 off the Seal Lite at $215.00, total $205.00 (read 19:13 UTC) | wrong |
| 7 | Buy link /go/3dmakerpro-seal-lite-3d-scanner applies ECTRIC15 | Buy line and button | 302 → store.3dmakerpro.com/discount/ECTRIC15?redirect=/products/seal-lite (= offers.json product) | correct |
| 8 | In stock (no stock note) | page | available; ships from USA warehouse in 1-3 business days | correct |
| 9 | Store sale: Christmas Sale, until Dec 30: Up to 50% off selected models (on now) | store sales line | "Christmas Sale Ends Dec 30 · 10:00 UTC" | correct |
| 10 | ECTRIC15 "refused on the Mole at $194 on 2026-12-04" | code block, code terms | A dated past test; not re-run today (MO15 was the code tested on the Mole: −$15.00, $179.00) (read 19:12 UTC) | could not verify |

### Findings

**3dmakerpro-seal-lite-3d-scanner-1 — wrong**
- Page text: "3DMakerpro Seal Lite 3D Scanner: $344 with code ECTRIC15"
- Where: page title
- Store now: store.3dmakerpro.com/products/seal-lite: "Sale price $215.00 Regular price $359.00", "Christmas Sale Ends Dec 30 · 10:00 UTC"; cart subtotal $215.00; ECTRIC15 takes $15.00, so $200.00
- Read: 19:12 UTC, 2026-12-19
- Corrected wording: 3DMakerpro Seal Lite 3D Scanner: $200 with code ECTRIC15

**3dmakerpro-seal-lite-3d-scanner-2 — wrong**
- Page text: "Store price $359, verified 2026-12-18; $344 after the code"
- Where: code block "Saving on this product"
- Store now: store.3dmakerpro.com/products/seal-lite: "Sale price $215.00 Regular price $359.00", "Christmas Sale Ends Dec 30 · 10:00 UTC"; cart subtotal $215.00. $359 is the crossed-out regular price
- Read: 19:12 UTC, 2026-12-19
- Corrected wording: Store price $215 (list $359), verified 2026-12-19; $200 after the code

**3dmakerpro-seal-lite-3d-scanner-3 — wrong**
- Page text: "$15 is the same terms worked out on the current $359"
- Where: code block "Tested daily" line
- Store now: The current price is $215.00, the same as on the test day; there is no "current $359"
- Read: 19:12 UTC, 2026-12-19
- Corrected wording: took $15 off this product at $215, today's price

**3dmakerpro-seal-lite-3d-scanner-4 — wrong**
- Page text: "On this product: $15 off, $344 after the code"
- Where: code block, Save15 line
- Store now: At the store's $215.00, $15 off is $200.00 (Save15 took $15.00 off the Lynx in today's cart test)
- Read: 19:13 UTC, 2026-12-19
- Corrected wording: On this product: $15 off, $200 after the code

**3dmakerpro-seal-lite-3d-scanner-5 — wrong**
- Page text: "On this product: $10 off, $349 after the code"
- Where: code block, Save10 line
- Store now: Cart test without buying: Save10 took −$10.00 off the Seal Lite at $215.00, total $205.00
- Read: 19:13 UTC, 2026-12-19
- Corrected wording: On this product: $10 off, $205 after the code

**3dmakerpro-seal-lite-3d-scanner-6 — could not verify**
- Page text: "refused on the Mole at $194 on 2026-12-04"
- Where: code block, code terms
- Store now: A dated past test; not re-run today (MO15 was the code tested on the Mole: −$15.00, $179.00)
- Read: 19:12 UTC, 2026-12-19
- Corrected wording: (no change proposed)


## best-dash-cam-under-75-dollars

https://dealectric.com/best-dash-cam-under-75-dollars — 34 claims checked, 3 findings.

Pick check: header Pick and short answer agree (DDPAI MINI Pro 4K + Hardwire Kit), in stock at $69, code works. No pick problem.

| # | claim | where | store value | verdict |
|---|---|---|---|---|
| 1 | Pick: DDPAI MINI Pro 4K + Hardwire Kit $69 on ddpai.com | header Pick line | MINI PRO 4K + Hardwire Kit $69.00, available (ddpai.com product data, 19:02 UTC) | correct |
| 2 | Pick: $60.72 with code DEALECTRIC12 (12% off, saves $8.28) | header Pick line | cart without buying: DEALECTRIC12 (-$8.28), $69.00 → $60.72, 19:19 UTC | correct |
| 3 | Buy link /go/ddpai-mini-pro-4k-hardwire-kit | header, table, fits table | 302 → https://www.ddpai.com/en-us/products/mini-pro-4k?variant=52734572396831 (= offers.json; the + Hardwire Kit variant) | correct |
| 4 | $69 on ddpai.com, 2026-12-18 | table row "DDPAI MINI Pro 4K + Hardwire Kit", Price | $69, variant "MINI PRO 4K + Hardwire Kit", available — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 5 | $60.72 with code DEALECTRIC12 (12% off, saves $8.28) | table row "DDPAI MINI Pro 4K + Hardwire Kit" | DEALECTRIC12 took 12% off the 4K kit in today's cart ($69.00 → $60.72, 19:19 UTC); 12% off this row's store price gives the stated figure | correct |
| 6 | Product-name link /ddpai-mini-pro-4k-hardwire-kit | table row "DDPAI MINI Pro 4K + Hardwire Kit" | HTTP 200 | correct |
| 7 | $59 on ddpai.com, 2026-12-18 | table row "DDPAI MINI Pro 3K + Hardwire Kit", Price | $59, variant "MINI PRO 3K + Hardwire Kit", available — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 8 | $51.92 with code DEALECTRIC12 (12% off, saves $7.08) | table row "DDPAI MINI Pro 3K + Hardwire Kit" | DEALECTRIC12 took 12% off the 4K kit in today's cart ($69.00 → $60.72, 19:19 UTC); 12% off this row's store price gives the stated figure | correct |
| 9 | Buy link /go/ddpai-mini-pro-3k-hardwire-kit | table row "DDPAI MINI Pro 3K + Hardwire Kit" | 302 → https://www.ddpai.com/en-us/products/mini-pro-3k?variant=52734564925727 (= offers.json) | correct |
| 10 | Product-name link /ddpai-mini-pro-3k-hardwire-kit | table row "DDPAI MINI Pro 3K + Hardwire Kit" | HTTP 200 | correct |
| 11 | $49 on ddpai.com, 2026-12-18 | table row "DDPAI MINI Pro 2K + Hardwire Kit", Price | $49, variant "MINIPRO 2K + Hardwire Kit", available — store product data (.js), US/USD view, read 19:02 UTC | correct |
| 12 | $43.12 with code DEALECTRIC12 (12% off, saves $5.88) | table row "DDPAI MINI Pro 2K + Hardwire Kit" | DEALECTRIC12 took 12% off the 4K kit in today's cart ($69.00 → $60.72, 19:19 UTC); 12% off this row's store price gives the stated figure | correct |
| 13 | Buy link /go/ddpai-mini-pro-2k-hardwire-kit | table row "DDPAI MINI Pro 2K + Hardwire Kit" | 302 → https://www.ddpai.com/products/mini-pro-2k-dashcam?variant=39524098310217 (= offers.json) | correct |
| 14 | Product-name link /ddpai-mini-pro-2k-hardwire-kit | table row "DDPAI MINI Pro 2K + Hardwire Kit" | HTTP 200 | correct |
| 15 | 70mai M310 Plus 4K "Buy on Amazon" link https://www.amazon.com/dp/B07F245PS1?tag=dealectric-20 | table row "70mai M310 Plus 4K" (two links in the row: under the model name and in the Buy column) | https://www.amazon.com/dp/B07F245PS1 (opened without the tag) answers "Page Not Found" — no product, title or price; read twice (19:57 and 20:01 UTC) (read 20:01 UTC) | wrong |
| 16 | Product-name link /70mai-m310-plus-4k | table row "70mai M310 Plus 4K" | HTTP 200 | correct |
| 17 | 70mai A510 (front camera only): $71.99 (maker, 2026-12-11), offered as a buyable under-$75 option | table row "70mai A510 (front camera only)", Price (also fits-table row "care most about reading plates at night") | 70mai.store/products/a510-dash-cam: the "Front Cam" variant still shows $71.99 (compare-at $109.99) but is "Sold out"; only Front+Rear Cam $109.99 and Front+Rear+64GB $119.99 can be ordered (read 20:01 UTC) | wrong |
| 18 | A510 links to 70mai.store/products/a510-dash-cam | table row "70mai A510 (front camera only)" | lands on the A510 page (default variant Front+Rear Cam $109.99; Front Cam is an option on it) | correct |
| 19 | A510: UP03 hardwire kit sold separately, $27.99 (70mai.store) | table row / prose | UP03 $27.99, available (70mai.store product data, 19:45 UTC) | correct |
| 20 | Store sales line names the DDPAI sale twice | store sales line under the table | ddpai.com shows one sale: "DDPAI Holiday Sale \| Ends Dec. 24 \| Up to 20% OFF" (its sale page also prints "Use Code: XMAS10") (read 19:58 UTC) | internally inconsistent |
| 21 | DDPAI Holiday Sale until Dec 24, up to 20% off (on now) + sale link | store sales line | "DDPAI Holiday Sale \| Ends Dec. 24 \| Up to 20% OFF"; link loads the Christmas sale page | correct |
| 22 | "70mai's A510 with its UP03 kit comes to $99.98 at 70mai.store"; "$24.98 over the line" | prose | 71.99+27.99=99.98; 99.98−75=24.98 (prices as listed; the front-only A510 is sold out, see finding) | correct |
| 23 | Vantrue S1 Pro 1CH ($79.99) | prose "$75 is a real line" | vantrue.com "Sonnet 1 Pro" $79.99, available (store search data, 20:07 UTC) | correct |
| 24 | DDPAI N1 Dual ($79 at ddpai.com, 2026-12-11) | prose and sources | N1 Dual $79.00, available, 19:45 UTC | correct |
| 25 | VIOFO A119 V3 is $139.99 at viofo.com | prose and sources | $139.99, available, 19:46 UTC | correct |
| 26 | A510 "under it only as the front-only camera at 70mai.store's reduced price (compare-at $109.99)" | prose | Front Cam $71.99, compare-at $109.99 (sold out today) | correct |
| 27 | Parking-ready cost: 4K bundle $69 costs $10 more than the bare camera ($59) | prose | MINI PRO 4K $59.00, + Hardwire Kit $69.00, both available | correct |
| 28 | DDPAI fuse-tap kit $29.99; 59 + 29.99 = $88.99 | prose and sources | Hardwire Kit with Fuse Tap $29.99, available, 19:45 UTC | correct |
| 29 | Fits table: 2K kit "for the least money" ($49; $43.12 with code) | fits table | 2K kit $49.00 is the cheapest kit row; 49×0.88=43.12 | correct |
| 30 | Not recommended: Kingslim H02 kit "Currently unavailable" | prose and sources | amazon.com/dp/B0CJ2W9VG5: "Currently unavailable.", 19:57 UTC; the E4 listing (dp/B0D7VP5M56) is live | correct |
| 31 | Sources: DDPAI MINI Pro 4K $59 camera, $69 with Hardwire Kit, both available | sources | $59.00 / $69.00, both available | correct |
| 32 | Sources: DDPAI MINI Pro 3K $49 camera, $59 with Hardwire Kit | sources | $49.00 / $59.00 | correct |
| 33 | Sources: 70mai A510 front cam $71.99 (compare-at $109.99) | sources | $71.99 / $109.99 (variant sold out) | correct |
| 34 | Sources: 70mai UP03 hardwire kit $27.99 | sources | $27.99 | correct |

### Findings

**best-dash-cam-under-75-dollars-1 — wrong**
- Page text: "Buy on Amazon"
- Where: table row "70mai M310 Plus 4K" (two links in the row: under the model name and in the Buy column)
- Store now: https://www.amazon.com/dp/B07F245PS1 (opened without the tag) answers "Page Not Found" — no product, title or price; read twice (19:57 and 20:01 UTC)
- Read: 20:01 UTC, 2026-12-19
- Corrected wording: Link a live Amazon listing for the M310 Plus 4K (or 70mai.com/us/m310plus4K), or drop the Buy link

**best-dash-cam-under-75-dollars-2 — wrong**
- Page text: "$71.99 (maker, 2026-12-11)"
- Where: table row "70mai A510 (front camera only)", Price (also fits-table row "care most about reading plates at night")
- Store now: 70mai.store/products/a510-dash-cam: the "Front Cam" variant still shows $71.99 (compare-at $109.99) but is "Sold out"; only Front+Rear Cam $109.99 and Front+Rear+64GB $119.99 can be ordered
- Read: 20:01 UTC, 2026-12-19
- Corrected wording: $71.99 at 70mai.store, front-only version sold out (read 2026-12-19); Front+Rear is $109.99

**best-dash-cam-under-75-dollars-3 — internally inconsistent**
- Page text: "DDPAI: DDPAI Holiday Sale, until Dec 24: Up to 20% OFF (on now); Holiday Sale, until Dec 24: Up to 20% OFF (on now)"
- Where: store sales line under the table
- Store now: ddpai.com shows one sale: "DDPAI Holiday Sale | Ends Dec. 24 | Up to 20% OFF" (its sale page also prints "Use Code: XMAS10")
- Read: 19:58 UTC, 2026-12-19
- Corrected wording: DDPAI: Holiday Sale, until Dec 24: up to 20% off (on now)


```json
{"pages": [{"page": "black-friday-3d-printer-deals", "checked": 400, "correct": 366, "wrong": 29, "inconsistent": 3, "cnv": 2, "pick": 0}, {"page": "best-open-ear-headphones-with-mic", "checked": 41, "correct": 34, "wrong": 6, "inconsistent": 1, "cnv": 0, "pick": 0}, {"page": "ugreen-discount-codes", "checked": 277, "correct": 251, "wrong": 23, "inconsistent": 1, "cnv": 2, "pick": 0}, {"page": "3dmakerpro-lynx-3d-scanner", "checked": 8, "correct": 7, "wrong": 0, "inconsistent": 0, "cnv": 1, "pick": 0}, {"page": "best-solar-generator-kit-under-700", "checked": 89, "correct": 76, "wrong": 12, "inconsistent": 1, "cnv": 0, "pick": 0}, {"page": "3dmakerpro-seal-lite-3d-scanner", "checked": 10, "correct": 4, "wrong": 5, "inconsistent": 0, "cnv": 1, "pick": 0}, {"page": "best-dash-cam-under-75-dollars", "checked": 34, "correct": 31, "wrong": 2, "inconsistent": 1, "cnv": 0, "pick": 0}], "findings": [{"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"QIDI Max4 Large Enclosed CoreXY 3D Printer\", Store price cell", "quote": "$1,049 (pre-order, ships Jan 18, 2027)", "store": "QIDI's Max4 / Standard / Polar Cooler*1 option shows \"In stock, ready to ship\"; Shipping Notice: \"Order will be shipped out from the US warehouse within 1-3 business days once it is processed.\" and \"The Polar Cooler will be shipped separately within 1 month.\" No pre-order label, no Jan 18 date (us.qidi3d.com/products/max4?variant=51271374078272)", "read_utc": "19:06", "fix": "$1,049 (in stock, ships in 1-3 business days; the free Polar Cooler gift ships separately within 1 month)"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"3DMakerpro Seal Lite 3D Scanner\", Store price", "quote": "$359", "store": "$215.00 (regular $359.00) at store.3dmakerpro.com/products/seal-lite, \"Christmas Sale Ends Dec 30\"; cart subtotal $215.00", "read_utc": "19:12", "fix": "$215 (store price read 2026-12-19); code ECTRIC15 takes $15 (7%), $200 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"3DMakerpro Seal Lite 3D Scanner\", Price after code", "quote": "$344", "store": "Cart test without buying: ECTRIC15 accepted: -$15.00 off $215.00, total $200.00 (not $344)", "read_utc": "19:12", "fix": "ECTRIC15, $15 (7%) | $200"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR VEGA All-in-One Wireless 3D Scanner with built-in screen and computer\", Store price", "quote": "$1,599", "store": "$1,999.00 at www.einstar.com/products/einstar-vega (cart line $1,999.00)", "read_utc": "19:14", "fix": "$1,999 (store price read 2026-12-19); EINSTARSAS takes $50 (3%), $1,949 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR VEGA All-in-One Wireless 3D Scanner with built-in screen and computer\", Price after code", "quote": "$1,549", "store": "Cart test without buying: EINSTARSAS (-$50.00) off $1,999.00, total $1,949.00 (not $1,549)", "read_utc": "19:14", "fix": "EINSTARSAS, $50 (3%) | $1,949"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"3DMakerpro Seal 3D Scanner\", Store price", "quote": "$699", "store": "$419.00 (regular $699.00) at store.3dmakerpro.com/products/seal, \"Christmas Sale Ends Dec 30\"; cart subtotal $419.00", "read_utc": "19:13", "fix": "$419 (store price read 2026-12-19); code ECTRIC15 takes $15, $404 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"3DMakerpro Seal 3D Scanner\", Price after code", "quote": "$684", "store": "Cart test without buying: ECTRIC15 accepted: -$15.00 off $419.00, total $404.00 (not $684)", "read_utc": "19:13", "fix": "ECTRIC15, $15 (4%) | $404"}, {"page": "black-friday-3d-printer-deals", "verdict": "cnv", "where": "table row \"Revopoint INSPIRE 2 3D Scanner\", Store price cell", "quote": "$494 (ships approximately 30 days after payment; Revopoint gives Jan 18, 2027)", "store": "Revopoint's page says only \"Ships approximately 30 days after payment.\" No ship date is shown on the product page or at the first checkout step; Jan 18 looks derived (Dec 18 + ~30 days), not given by Revopoint", "read_utc": "19:06", "fix": "$494 (Revopoint: \"ships approximately 30 days after payment\"; no date given)"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"Revopoint MetroY Wireless Handheld Blue Laser 3D Scanner\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code SAS07 was accepted and took $21.90 off, total $1,073.10 (www.revopoint3d.com cart permalink for this variant).", "read_utc": "19:49", "fix": "SAS07, $21.90 off; $1,073.10 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR 2 Wireless Hybrid 3D Scanner\", Store price", "quote": "$899", "store": "$1,249.00 at www.einstar.com/products/einstar-2 (EINSTAR 2 option; rendered buy box and cart)", "read_utc": "19:05", "fix": "$1,249 (store price read 2026-12-19); code EINSTARSAS takes $50, $1,199 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR 2 Wireless Hybrid 3D Scanner\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $1,199.00 (off the store's $1,249.00) (www.einstar.com cart permalink for this variant).", "read_utc": "19:51", "fix": "EINSTARSAS, $50.00 off; $1,199.00 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR Rockit Wireless Hybrid 3D Scanner\", Store price", "quote": "$1,519", "store": "$1,899.00 at www.einstar.com/products/einstar-rockit (EINSTAR Rockit option; cart line $1,899.00)", "read_utc": "19:52", "fix": "$1,899 (store price read 2026-12-19); code EINSTARSAS takes $50, $1,849 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR Rockit Wireless Hybrid 3D Scanner\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $1,849.00 (off the store's $1,899.00) (www.einstar.com cart permalink for this variant).", "read_utc": "19:51", "fix": "EINSTARSAS, $50.00 off; $1,849.00 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "inconsistent", "where": "table row \"QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2\", Product / Buy link", "quote": "QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2", "store": "The link answers 302 to us.qidi3d.com/products/qidi-box?variant=53011328729408 (= offers.json), which is the \"Plus5 / In Stock\" box (SKU PLUS5BOX001), while the row is named for the Q2. On the store the \"Q2 / In Stock\" variant is Sold Out; \"Q2 / Pre-Sale\" is $228.00", "read_utc": "19:00", "fix": "Name the row as the store does (QIDI Box, compatibility chosen on the page: Q2 version is pre-sale only) or link the Q2 variant"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"Revopoint Trackit SR Wireless Optical Tracking 3D Scanner\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code SAS07 was accepted and took $66.58 off, total $3,262.42 (www.revopoint3d.com cart permalink for this variant).", "read_utc": "19:50", "fix": "SAS07, $66.58 off; $3,262.42 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR EZ GO Wireless Handheld 3D Scanner\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $949.00 (www.einstar.com cart permalink for this variant).", "read_utc": "19:52", "fix": "EINSTARSAS, $50.00 off; $949.00 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"Revopoint RANGE 3 Pro Wireless 3D Scanner\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code SAS07 was accepted and took $8.72 off, total $427.28 (www.revopoint3d.com cart permalink for this variant).", "read_utc": "19:51", "fix": "SAS07, $8.72 off; $427.28 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR EinScan Rigil Standalone 3D Scanner\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $4,649.00 (www.einstar.com cart permalink for this variant).", "read_utc": "19:52", "fix": "EINSTARSAS, $50.00 off; $4,649.00 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR EinScan Rigil Lite Standalone 3D Scanner\", Store price", "quote": "$3,099", "store": "$3,499.00 at www.einstar.com (EinScan Rigil Lite 24GB+512GB; cart line $3,499.00)", "read_utc": "19:53", "fix": "$3,499 (store price read 2026-12-19); code EINSTARSAS takes $50, $3,449 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"EINSTAR EinScan Rigil Lite Standalone 3D Scanner\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code EINSTARSAS was accepted and took $50.00 off, total $3,449.00 (off the store's $3,499.00) (www.einstar.com cart permalink for this variant).", "read_utc": "19:53", "fix": "EINSTARSAS, $50.00 off; $3,449.00 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"QIDI Q2 Combo Enclosed CoreXY 3D Printer with QIDI Box\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code DEALCTRIC5 was accepted and took $29.95 off, total $569.05 (us.qidi3d.com cart permalink for this variant).", "read_utc": "19:49", "fix": "DEALCTRIC5, $29.95 off; $569.05 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"QIDI Plus5 Combo Enclosed CoreXY 3D Printer with QIDI Box\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code DEALCTRIC5 was accepted and took $42.45 off, total $806.55 (us.qidi3d.com cart permalink for this variant). QIDI's own page code 30FOR700 also took $30.00 off this $849.00 cart (19:48).", "read_utc": "19:48", "fix": "DEALCTRIC5, $42.45 off; $806.55 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"Bambu Lab Bambu Bus Cable - 6pin for AMS 2 Pro and AMS HT\", Store price cell", "quote": "$5.99", "store": "Bambu Lab US shows the cable at $5.99 with \"ETA: December 24, 2026\" and only a \"Notify Me When Available\" button; it cannot be added to the cart (us.store.bambulab.com/products/bambu-bus-cable-6pin-for-ams-2-pro-and-ams-ht)", "read_utc": "19:30", "fix": "$5.99 (out of stock; Bambu Lab gives ETA Dec 24, 2026)"}, {"page": "black-friday-3d-printer-deals", "verdict": "inconsistent", "where": "table row \"Bambu Lab X2D\", Store price cell", "quote": "$599 (pre-order, ships Ship around December 24, 2026)", "store": "X2D $599.00: \"ETD: Ship around December 24, 2026\", Backorder (us.store.bambulab.com/products/x2d, X2D option). The date is right; the cell's wording doubles the verb (\"ships Ship around\")", "read_utc": "19:41", "fix": "$599 (pre-order, ships around Dec 24, 2026)"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "table row \"QIDI Plus4\", Best tested code", "quote": "no code applies", "store": "Cart test without buying: code DEALCTRIC5 was accepted and took $32.45 off, total $616.55 (us.qidi3d.com cart permalink for this variant).", "read_utc": "19:50", "fix": "DEALCTRIC5, $32.45 off; $616.55 after code"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "short answer", "quote": "3 of these 10 brands still have a sale running; still running today: BIQU Dec 10–31 (up to 60% off).", "store": "At least seven of the ten stores show a sale today: 3DMakerpro \"Christmas Sale Ends Dec 30\", Creality Black Friday Sale page still up, QIDI \"Christmas Sale\", BIQU Christmas Sale to Dec 31, Phrozen \"Christmas Sale: Save Up to 40%\", Bambu Lab \"Holiday Sale\", LONGER \"2026 Christmas Sales\"; EINSTAR runs \"Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31\"", "read_utc": "19:58", "fix": "Recount from today's store banners (7 of 10 with a sale on) and name them"}, {"page": "black-friday-3d-printer-deals", "verdict": "inconsistent", "where": "line under the short answer", "quote": "49 of the 95 3D printers, scanners and build plates below have a code that passed", "store": "The page shows 90 table rows plus 4 Amazon-only products = 94, not 95; and at least 11 rows marked \"no code applies\" accepted a code in the cart today (see row findings)", "read_utc": "19:53", "fix": "Count the products actually listed (94) and the rows whose code passes"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "\"Sale dates for these brands\" table, row 3DMakerpro (the same text repeats in the \"Brand's sale now\" column of that brand's product rows)", "quote": "Black Friday Sale: up to 50% off 3D scanners (on when we checked, Nov 29; no end date given)", "store": "The store now runs \"Christmas Sale · Up to 50% off selected models\", \"Christmas Sale Ends Dec 30 · 10:00 UTC\"; the linked https://store.3dmakerpro.com/collections/black-friday returns \"404 Not Found\"", "read_utc": "19:58", "fix": "Christmas Sale, until Dec 30: up to 50% off selected models (on now); link the live sale page"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "\"Sale dates for these brands\" table, row QIDI (the same text repeats in the \"Brand's sale now\" column of that brand's product rows)", "quote": "Nothing announced on QIDI's US site when we checked (2026-11-29).", "store": "us.qidi3d.com home shows \"Christmas Sale\" / \"Sale is underway!\"; product pages print \"USE CODE:30FOR700 Spend $700, Save $30\" and \"USE CODE:50FOR1000 Spend $1000, Save $50\", and 30FOR700 took $30.00 off an $849.00 cart at 19:48 UTC, so the codes the Cyber Monday column calls \"(ended)\" still work", "read_utc": "20:00", "fix": "Christmas Sale (on now); codes 30FOR700 ($30 off $700+) and 50FOR1000 ($50 off $1,000+) still printed on product pages"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "\"Sale dates for these brands\" table, row EINSTAR (the same text repeats in the \"Brand's sale now\" column of that brand's product rows)", "quote": "Nothing announced on EINSTAR's US site when we checked (2026-11-29).", "store": "einstar.com banner: \"Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31!\"; and the Black Friday prices are gone (EINSTAR 2 $1,249, Rockit $1,899, VEGA $1,999, Rigil Lite $3,499)", "read_utc": "20:00", "fix": "Buy Rigil, get a free $399 bundle, until Dec 31 (on now); Black Friday prices ended"}, {"page": "black-friday-3d-printer-deals", "verdict": "cnv", "where": "\"Sale dates for these brands\" table, row BIQU (the same text repeats in the \"Brand's sale now\" column of that brand's product rows)", "quote": "Christmas Sale, Dec 10–31: up to 60% off (on now)", "store": "The linked sale page is live, \"End on Dec 31, 2026 (UTC+8)\", but the only figure it shows is \"Up to 50% Off\"; \"up to 60%\" and the Dec 10 start were not found on it", "read_utc": "19:58", "fix": "Christmas Sale, until Dec 31 (on now); quote the figure the sale page shows"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "\"Sale dates for these brands\" table, row Phrozen (the same text repeats in the \"Brand's sale now\" column of that brand's product rows)", "quote": "Nothing announced on Phrozen's US site when we checked (2026-11-29).", "store": "us.phrozen3d.com: \"Christmas Sale: Save Up to 40% + Get a FREE Mystery Gift Box with Any Printer\"", "read_utc": "19:59", "fix": "Christmas Sale: up to 40% off plus a free mystery gift box with any printer (on now)"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "\"Sale dates for these brands\" table, row Bambu Lab (the same text repeats in the \"Brand's sale now\" column of that brand's product rows)", "quote": "Nothing announced on Bambu Lab's US site when we checked (2026-11-29).", "store": "us.store.bambulab.com: \"Holiday Deals — Christmas Bundles & festive savings!\", \"Holiday Sale\"; product pages label prices \"Extend Black Friday Price\"", "read_utc": "19:59", "fix": "Holiday Sale: Christmas bundles and extended Black Friday prices (on now)"}, {"page": "black-friday-3d-printer-deals", "verdict": "wrong", "where": "\"Sale dates for these brands\" table, row LONGER (the same text repeats in the \"Brand's sale now\" column of that brand's product rows)", "quote": "Nothing announced on LONGER's US site when we checked (2026-11-29).", "store": "longer.net: \"2026 Christmas Sales | Save Up to $2048 Off\"", "read_utc": "20:00", "fix": "2026 Christmas Sales: save up to $2,048 (on now)"}, {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "table row \"Shokz OpenFit 2\", Price", "quote": "$179.95 on Amazon (checked 2026-12-18)", "store": "amazon.com/dp/B0DN11MTZ6 \"SHOKZ OpenFit 2 Open-Ear Earhook Bluetooth Earbuds, Black\": $179.00, \"Only 14 left in stock\", sold by World-Sellers Same Day Shipping (a third-party seller, not Shokz or Amazon)", "read_utc": "19:54", "fix": "$179.00 on Amazon from a third-party seller (checked 2026-12-19)"}, {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "prose \"Price per rated talk hour\"", "quote": "OpenComm2 UC $12.50 ($199.95 ÷ 16 h)", "store": "The UC is $169.95 today at Shokz (compare-at $199.95) and on Amazon, which is also the price in this page's own table; $169.95 ÷ 16 h = $10.62", "read_utc": "19:45", "fix": "OpenComm2 UC $10.62 ($169.95 ÷ 16 h)"}, {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "prose \"What the UC's extra cost buys\"", "quote": "$65.00 more ($199.95 − $134.95)", "store": "UC $169.95 at Shokz and Amazon, OpenComm2 $134.95: the difference is $35.00", "read_utc": "19:54", "fix": "$35.00 more ($169.95 − $134.95)"}, {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "prose \"Cheapest boom headset with a dongle\"", "quote": "the Nuroum costs $70.95 less than the OpenComm2 UC ($199.95 − $129.00)", "store": "UC $169.95 at Shokz and Amazon; Nuroum $129.00: the difference is $40.95", "read_utc": "19:47", "fix": "the Nuroum costs $40.95 less than the OpenComm2 UC ($169.95 − $129.00)"}, {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "fits table, row \"Music and workouts with the odd call\"", "quote": "was $139.95 on Amazon (checked 2026-12-08)", "store": "Amazon dp/B0DN11MTZ6 is $179.00 today (third-party seller); the page's own table says $179.95. Sold out at Shokz is still true", "read_utc": "19:54", "fix": "which is sold out at Shokz's US store and $179.00 on Amazon from a third-party seller (checked 2026-12-19)"}, {"page": "best-open-ear-headphones-with-mic", "verdict": "inconsistent", "where": "prose \"Not recommended\"", "quote": "$44.00 less ($143.99 − $99.99)", "store": "Both prices are right ($143.99 and $99.99), but the sentence has the AeroClip 2 costing \"$44.00 less\"; it costs $44.00 more than the first-generation AeroClip", "read_utc": "19:47", "fix": "The AeroClip 2 costs $143.99 at Soundcore, $44.00 more ($143.99 − $99.99)"}, {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "sources", "quote": "Shokz OpenComm2 UC (2025): $199.95", "store": "shokz.com/products/opencomm2uc-2025-upgrade: $169.95, compare-at $199.95 (both USB-A and USB-C variants)", "read_utc": "19:45", "fix": "Shokz OpenComm2 UC (2025): $169.95 (regular $199.95, read 2026-12-19)"}, {"page": "3dmakerpro-lynx-3d-scanner", "verdict": "cnv", "where": "spec row \"Phone scanning\" and caveat \"Phone scanning can't be set up today\"", "quote": "Needs the Connect for Lynx accessory ($89 Android, $159 iOS)", "store": "No \"Connect for Lynx\" product came back from store.3dmakerpro.com's search (query \"connect lynx\" returned only scanners and a turntable), so neither its prices nor its availability could be read", "read_utc": "19:45", "fix": "Re-read the accessory's page; if it is delisted, say so instead of quoting $89 / $159"}, {"page": "3dmakerpro-seal-lite-3d-scanner", "verdict": "wrong", "where": "page title", "quote": "3DMakerpro Seal Lite 3D Scanner: $344 with code ECTRIC15", "store": "store.3dmakerpro.com/products/seal-lite: \"Sale price $215.00 Regular price $359.00\", \"Christmas Sale Ends Dec 30 · 10:00 UTC\"; cart subtotal $215.00; ECTRIC15 takes $15.00, so $200.00", "read_utc": "19:12", "fix": "3DMakerpro Seal Lite 3D Scanner: $200 with code ECTRIC15"}, {"page": "3dmakerpro-seal-lite-3d-scanner", "verdict": "wrong", "where": "code block \"Saving on this product\"", "quote": "Store price $359, verified 2026-12-18; $344 after the code", "store": "store.3dmakerpro.com/products/seal-lite: \"Sale price $215.00 Regular price $359.00\", \"Christmas Sale Ends Dec 30 · 10:00 UTC\"; cart subtotal $215.00. $359 is the crossed-out regular price", "read_utc": "19:12", "fix": "Store price $215 (list $359), verified 2026-12-19; $200 after the code"}, {"page": "3dmakerpro-seal-lite-3d-scanner", "verdict": "wrong", "where": "code block \"Tested daily\" line", "quote": "$15 is the same terms worked out on the current $359", "store": "The current price is $215.00, the same as on the test day; there is no \"current $359\"", "read_utc": "19:12", "fix": "took $15 off this product at $215, today's price"}, {"page": "3dmakerpro-seal-lite-3d-scanner", "verdict": "wrong", "where": "code block, Save15 line", "quote": "On this product: $15 off, $344 after the code", "store": "At the store's $215.00, $15 off is $200.00 (Save15 took $15.00 off the Lynx in today's cart test)", "read_utc": "19:13", "fix": "On this product: $15 off, $200 after the code"}, {"page": "3dmakerpro-seal-lite-3d-scanner", "verdict": "wrong", "where": "code block, Save10 line", "quote": "On this product: $10 off, $349 after the code", "store": "Cart test without buying: Save10 took −$10.00 off the Seal Lite at $215.00, total $205.00", "read_utc": "19:13", "fix": "On this product: $10 off, $205 after the code"}, {"page": "3dmakerpro-seal-lite-3d-scanner", "verdict": "cnv", "where": "code block, code terms", "quote": "refused on the Mole at $194 on 2026-12-04", "store": "A dated past test; not re-run today (MO15 was the code tested on the Mole: −$15.00, $179.00)", "read_utc": "19:12", "fix": "(no change proposed)"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "codes table, row UL15976, \"What it takes off\" (same text in the intro paragraph)", "quote": "the cart takes $34.00 off $109.99", "store": "Cart test without buying: UL15976 (-$26.40), $109.99 → $83.59; UGREEN's page prints \"$83.59 with code, Save 24%, Code: UL15976\". The page's own log and product row say $26.40", "read_utc": "19:15", "fix": "$26.40 off the 40Gbps NVMe enclosure with cooling fan only (UGREEN's page: \"Save 24%\"; the cart takes $26.40 off $109.99)"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "codes table, row UL75247, \"What it takes off\" (same text in the intro paragraph)", "quote": "30% off the MagFlow Pro Qi2 25W magnetic charger only", "store": "Cart: UL75247 (-$11.50), $49.99 → $38.49, which is 23%; UGREEN's page now prints \"$38.49 with code, Save 23%, Code: UL75247\"", "read_utc": "19:17", "fix": "$11.50 (23%) off the MagFlow Pro Qi2 25W magnetic charger only (UGREEN's page: \"Save 23%\")"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "codes table, row UL75248, \"What it takes off\" (same text in the intro paragraph)", "quote": "20% off the MagFlow Pro Qi2 25W 2-in-1 stand only", "store": "Cart: UL75248 (-$12.00), $99.99 → $87.99, which is 12%; UGREEN's page now prints \"$87.99 with code, Save 12%, Code: UL75248\"", "read_utc": "19:18", "fix": "$12 (12%) off the MagFlow Pro Qi2 25W 2-in-1 stand only (UGREEN's page: \"Save 12%\")"}, {"page": "ugreen-discount-codes", "verdict": "inconsistent", "where": "store sales line above the codes table", "quote": "8% Off $89+ | 8% Off $159+ | 15% Off $219+ ( )", "store": "The line gives 8% for two different tiers and carries an empty \"( )\". UGREEN's banner today: \"Up to 45% Off + Up to Extra 10%Off | Code: 26XMAS\"; in the cart 26XMAS took $4.49 (5%) off an $89.99 Nexode 200W power bank (19:19 UTC)", "read_utc": "19:19", "fix": "Christmas Sale: up to 45% off, plus banner code 26XMAS on selected products (on now)"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Nexode 200W Power Bank\", Code", "quote": "no code applies", "store": "UGREEN's site banner prints \"Code: 26XMAS\"; in the cart it took −$4.49 off this power bank at $89.99, total $85.50", "read_utc": "19:19", "fix": "26XMAS (UGREEN's banner code) | saves $4.49 | $85.50 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Nexode 100W 4-Port GaN Charger\", Price", "quote": "$39.98", "store": "$42.99 (compare-at $54.99) on us.ugreen.com; cart line $42.99", "read_utc": "19:28", "fix": "$42.99"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN 80Gbps Thunderbolt 5 M.2 NVMe SSD Enclosure (fanless)\", Price", "quote": "$229.99", "store": "https://us.ugreen.com/products/ugreen-thunderbolt-5-nvme-enclosure shows \"Sold out\" (variant unavailable); UGREEN prints \"$229.99 / $159.98 with code, Save 30%, Code: UL95583\" on it", "read_utc": "19:08", "fix": "$229.99 (sold out; last listed price)"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Thunderbolt 5 USB-C Cable\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL45996\" for this product, and the cart accepted it without buying: UL45996 (-$6.00), total $39.99", "read_utc": "19:27", "fix": "UL45996 (printed on UGREEN's product page) | saves $6.00 | $39.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN 145W 25000mAh 3-Port Power Bank\", Price", "quote": "$67.19", "store": "$69.99 (compare-at $99.99) on us.ugreen.com; cart line $69.99", "read_utc": "19:27", "fix": "$69.99"}, {"page": "ugreen-discount-codes", "verdict": "cnv", "where": "product table row \"UGREEN Lightning to 3.5mm Adapter\", Price", "quote": "$15.99 (sold out; last listed price)", "store": "UGREEN's US store no longer has this product page: us.ugreen.com/products/lightning-to-3-5mm-jack-adapter redirects to the collection /collections/audio-video-cables, so neither the price nor a sold-out notice can be read", "read_utc": "20:01", "fix": "Mark the product as delisted at UGREEN (the Amazon alternative below is live at $15.99)"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Lightning to 3.5mm Adapter\", Buy link", "quote": "https://dealectric.com/go/ugreen-lightning-to-3-5mm-adapter-mfi", "store": "302 to us.ugreen.com/products/lightning-to-3-5mm-jack-adapter (= offers.json), but that URL now lands on the collection page \"Adapter Cables for HDMI, USB, Audio & More\" (/collections/audio-video-cables); the product is gone", "read_utc": "20:01", "fix": "Remove the buy link (or point the row at the Amazon listing dp/B07Q49SVYR)"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Nexode 65W 3-Port GaN Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL10334\" for this product, and the cart accepted it without buying: UL10334 (-$12.00), total $27.99", "read_utc": "19:16", "fix": "UL10334 (printed on UGREEN's product page) | saves $12.00 | $27.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN 150W USB-C Car Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL35027\" for this product, and the cart accepted it without buying: UL35027 (-$6.00), total $43.99", "read_utc": "19:22", "fix": "UL35027 (printed on UGREEN's product page) | saves $6.00 | $43.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Nexode Air USB-C Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: ULX860\" for this product, and the cart accepted it without buying: ULX860 (-$13.00), total $26.99", "read_utc": "19:26", "fix": "ULX860 (printed on UGREEN's product page) | saves $13.00 | $26.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Nexode Air USB-C Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL95536\" for this product, and the cart accepted it without buying: UL95536 (-$7.00), total $17.99", "read_utc": "19:25", "fix": "UL95536 (printed on UGREEN's product page) | saves $7.00 | $17.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Nexode Pro 160W Charger with Retractable USB-C Cable\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL95127\" for this product, and the cart accepted it without buying: UL95127 (-$50.00), total $99.99", "read_utc": "19:27", "fix": "UL95127 (printed on UGREEN's product page) | saves $50.00 | $99.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Nexode Power Bank 20000mAh 165W with Retractable USB-C Cable\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL55987\" for this product, and the cart accepted it without buying: UL55987 (-$17.50), total $82.49", "read_utc": "19:25", "fix": "UL55987 (printed on UGREEN's product page) | saves $17.50 | $82.49 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN MagFlow Qi2 25W 2-in-1 Foldable Wireless Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL55313\" for this product, and the cart accepted it without buying: UL55313 (-$10.00), total $49.99", "read_utc": "19:24", "fix": "UL55313 (printed on UGREEN's product page) | saves $10.00 | $49.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN MagFlow 2-in-1 Magnetic Wireless Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL55960\" for this product, and the cart accepted it without buying: UL55960 (-$29.99), total $30.00", "read_utc": "19:24", "fix": "UL55960 (printed on UGREEN's product page) | saves $29.99 | $30.00 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN Nexode Air Slim 45W USB-C Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL85252\" for this product, and the cart accepted it without buying: UL85252 (-$5.00), total $29.99", "read_utc": "19:26", "fix": "UL85252 (printed on UGREEN's product page) | saves $5.00 | $29.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN MagFlow 2-in-1 Magnetic Wireless Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL55960\" for this product, and the cart accepted it without buying: UL55960 (-$29.99), total $30.00", "read_utc": "19:24", "fix": "UL55960 (printed on UGREEN's product page) | saves $29.99 | $30.00 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"UGREEN MagFlow Magnetic Wireless Car Charger 25W (no fan)\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL55967\" for this product, and the cart accepted it without buying: UL55967 (-$7.00), total $32.99", "read_utc": "19:23", "fix": "UL55967 (printed on UGREEN's product page) | saves $7.00 | $32.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"NASync DXP4800 Pro\", Price", "quote": "$679.99 (pre-order, ships Dec 20, 2026)", "store": "ai.ugreen.com: the option \"DXP4800 Pro (ETD: Dec 20th)\" $679.99 is marked \"Sold out\" (variant 46626674147522 unavailable); only the \"+ UPS3000\" bundle at $874.99 can be ordered", "read_utc": "19:09", "fix": "$679.99 (sold out; UGREEN labels the option \"ETD: Dec 20th\")"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"MagFlow Pro Qi2 25W 3-in-1 Wireless Charger\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: UL75249\" for this product, and the cart accepted it without buying: UL75249 (-$30.00), total $129.99", "read_utc": "19:24", "fix": "UL75249 (printed on UGREEN's product page) | saves $30.00 | $129.99 after code"}, {"page": "ugreen-discount-codes", "verdict": "wrong", "where": "product table row \"MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank\", Code", "quote": "no code applies", "store": "UGREEN's own product page prints \"Code: ULPB793\" for this product, and the cart accepted it without buying: ULPB793 (-$52.15), total $97.84", "read_utc": "19:23", "fix": "ULPB793 (printed on UGREEN's product page) | saves $52.15 | $97.84 after code"}, {"page": "ugreen-discount-codes", "verdict": "cnv", "where": "\"Codes that did not work\"", "quote": "UL95583 — $70 off the Thunderbolt 5 NVMe enclosure (SKU 95583) only", "store": "UGREEN's product page prints \"Code: UL95583\" again (\"$159.98 with code, Save 30%\"), but the enclosure is sold out, so the code could not be put through the cart", "read_utc": "19:21", "fix": "(re-test when the enclosure is back in stock)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "short answer", "quote": "its listing carries no pre-order label and gives local delivery in 3-5 days (2026-12-03)", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model \"P1800 + 1x SF200\" carries a \"PRE-ORDER\" label and the line \"P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027\" ($638.00 USD; the Shipping tab still reads \"Local delivery, 3-5 days delivery\")", "read_utc": "19:41", "fix": "The ALLPOWERS P1800 + 200W kit is now a pre-order: ALLPOWERS gives \"Estimated dispatch: from Jan 11, 2027\" (read 2026-12-19); no LiFePO4 kit in the table ships in December"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "short answer", "quote": "and the kit ships when its panel does", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: \"P1800 + 1x SP037\" carries \"PRE-ORDER\" and \"P1800 · Estimated dispatch: from Jan 11, 2027\" ($698.00 USD); the SP037 panel alone still shows \"Estimated dispatch from Dec 29, 2026\". The kit ships with its latest part, the P1800", "read_utc": "19:42", "fix": "The P1800 + 400W kit is a pre-order: ALLPOWERS gives the P1800 \"Estimated dispatch: from Jan 11, 2027\" (its SP037 panel Dec 29, 2026), so the kit ships from Jan 11"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "table row \"ALLPOWERS P1800 + SF200 200 W solar panel\", Shipping", "quote": "Ships now: no pre-order label on the listing, local delivery in 3-5 days (ALLPOWERS, 2026-12-03)", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model \"P1800 + 1x SF200\" carries a \"PRE-ORDER\" label and the line \"P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027\" ($638.00 USD; the Shipping tab still reads \"Local delivery, 3-5 days delivery\")", "read_utc": "19:41", "fix": "Pre-order: \"Estimated dispatch: from Jan 11, 2027\" (ALLPOWERS, read 2026-12-19)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "table row \"ALLPOWERS P1800 + SP037 400 W solar panel\", Shipping", "quote": "Ships when its SP-037 400W solar panel does: ship date \"Dec 29, 2026\" for the panel", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: \"P1800 + 1x SP037\" carries \"PRE-ORDER\" and \"P1800 · Estimated dispatch: from Jan 11, 2027\" ($698.00 USD); the SP037 panel alone still shows \"Estimated dispatch from Dec 29, 2026\". The kit ships with its latest part, the P1800", "read_utc": "19:42", "fix": "Pre-order: P1800 \"Estimated dispatch: from Jan 11, 2027\"; SP037 panel Dec 29, 2026 (ALLPOWERS, read 2026-12-19)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "inconsistent", "where": "table, line under row \"BLUETTI Elite 100 mini + 200 W solar panel\"", "quote": "Close match that ships sooner (mid-January): BLUETTI Elite 100 mini + 100 W Solar Panel Kit", "store": "BLUETTI's note for the mini + 100W kit is \"*100W Solar Panel ships on January 29.\" — four days later than the 200W kit's Jan 25, not sooner and not mid-January; the page's own next row says \"pre-order, ships Jan 29, 2027\"", "read_utc": "19:44", "fix": "Drop the line, or: \"No closer match ships sooner: the mini + 100 W kit ships Jan 29\""}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "table, line under row \"BLUETTI Elite 100 V2 + 200 W solar panel\" (\"Checked Dec 20\")", "quote": "Close match that ships now: ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model \"P1800 + 1x SF200\" carries a \"PRE-ORDER\" label and the line \"P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027\" ($638.00 USD; the Shipping tab still reads \"Local delivery, 3-5 days delivery\")", "read_utc": "19:41", "fix": "No close match ships now: the P1800 + SF200 kit is a pre-order with dispatch from Jan 11, 2027 (sooner than Jan 25/29, but not now)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "table, line under row \"BLUETTI Elite 100 V2 + 100 W solar panel\" (\"Checked Dec 20\")", "quote": "Close match that ships now: ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model \"P1800 + 1x SF200\" carries a \"PRE-ORDER\" label and the line \"P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027\" ($638.00 USD; the Shipping tab still reads \"Local delivery, 3-5 days delivery\")", "read_utc": "19:41", "fix": "No close match ships now: the P1800 + SF200 kit is a pre-order with dispatch from Jan 11, 2027 (sooner than Jan 25/29, but not now)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "use table, row \"Phones, laptops, CPAP, Wi-Fi router and lights\"", "quote": "the LiFePO4 kit in this table that ships now is the 1,800 W P1800 + SF200 kit", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model \"P1800 + 1x SF200\" carries a \"PRE-ORDER\" label and the line \"P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027\" ($638.00 USD; the Shipping tab still reads \"Local delivery, 3-5 days delivery\"). iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: \"P1800 + 1x SP037\" carries \"PRE-ORDER\" and \"P1800 · Estimated dispatch: from Jan 11, 2027\" ($698.00 USD); the SP037 panel alone still shows \"Estimated dispatch from Dec 29, 2026\". The kit ships with its latest part, the P1800", "read_utc": "19:42", "fix": "No LiFePO4 kit in this table ships now: both P1800 kits are pre-orders with dispatch from Jan 11, 2027 (ALLPOWERS, read 2026-12-19)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "use table, row \"Kettle, microwave or anything over 700 W\"", "quote": "P1800 + SF200 (ships now) or Elite 100 V2 + 200 W", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model \"P1800 + 1x SF200\" carries a \"PRE-ORDER\" label and the line \"P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027\" ($638.00 USD; the Shipping tab still reads \"Local delivery, 3-5 days delivery\")", "read_utc": "19:41", "fix": "P1800 + SF200 (pre-order, dispatch from Jan 11, 2027) or Elite 100 V2 + 200 W (pre-order, Jan 25, 2027)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "use table, row \"Fastest solar refill\" (and the same Dec 29 wording in the \"Kettle\" row)", "quote": "P1800 + SP037 400 W (its SP-037 400W panel ships \"Dec 29, 2026\", read 2026-12-16)", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel: \"P1800 + 1x SP037\" carries \"PRE-ORDER\" and \"P1800 · Estimated dispatch: from Jan 11, 2027\" ($698.00 USD); the SP037 panel alone still shows \"Estimated dispatch from Dec 29, 2026\". The kit ships with its latest part, the P1800", "read_utc": "19:42", "fix": "P1800 + SP037 400 W (pre-order: P1800 dispatch from Jan 11, 2027)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "prose \"What was left out\" (repeated in Sources: \"$669 (160 W panel)\")", "quote": "lists at $669 with a 160 W panel", "store": "us.ecoflow.com/products/ecoflow-delta-3-classic-solar-generator: \"With 160W Solar Panel\" is $749.00 (unavailable); 110W $739.00 and 220W $799.00, both unavailable. No variant is inside the $700 budget now", "read_utc": "19:46", "fix": "lists at $749 with a 160 W panel and $739 with a 110 W panel (read 2026-12-19); none is inside the budget and none can be bought"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "sources", "quote": "expected to ship on Jan. 19 for orders placed on or after Nov. 26 (PST)", "store": "bluettipower.com/products/bluetti-sp200l-solar-panel-200w, US$399.00: \"The 200W Solar Panel is expected to ship on Jan. 25 for orders placed on or after Dec. 14 (PST).\"", "read_utc": "20:01", "fix": "BLUETTI 200W Portable Solar Panel: $399.00; \"expected to ship on Jan. 25 for orders placed on or after Dec. 14 (PST)\" (BLUETTI US, read 2026-12-19)"}, {"page": "best-solar-generator-kit-under-700", "verdict": "wrong", "where": "sources", "quote": "no pre-order label, local delivery in 3-5 days (ALLPOWERS US, read 2026-12-03)", "store": "iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel: the selected model \"P1800 + 1x SF200\" carries a \"PRE-ORDER\" label and the line \"P1800 + 1x SF200 · Estimated dispatch: from Jan 11, 2027\" ($638.00 USD; the Shipping tab still reads \"Local delivery, 3-5 days delivery\")", "read_utc": "19:41", "fix": "$638.00 for the P1800 + 1x SF200 kit, PRE-ORDER, \"Estimated dispatch: from Jan 11, 2027\" (ALLPOWERS US, read 2026-12-19)"}, {"page": "best-dash-cam-under-75-dollars", "verdict": "wrong", "where": "table row \"70mai M310 Plus 4K\" (two links in the row: under the model name and in the Buy column)", "quote": "Buy on Amazon", "store": "https://www.amazon.com/dp/B07F245PS1 (opened without the tag) answers \"Page Not Found\" — no product, title or price; read twice (19:57 and 20:01 UTC)", "read_utc": "20:01", "fix": "Link a live Amazon listing for the M310 Plus 4K (or 70mai.com/us/m310plus4K), or drop the Buy link"}, {"page": "best-dash-cam-under-75-dollars", "verdict": "wrong", "where": "table row \"70mai A510 (front camera only)\", Price (also fits-table row \"care most about reading plates at night\")", "quote": "$71.99 (maker, 2026-12-11)", "store": "70mai.store/products/a510-dash-cam: the \"Front Cam\" variant still shows $71.99 (compare-at $109.99) but is \"Sold out\"; only Front+Rear Cam $109.99 and Front+Rear+64GB $119.99 can be ordered", "read_utc": "20:01", "fix": "$71.99 at 70mai.store, front-only version sold out (read 2026-12-19); Front+Rear is $109.99"}, {"page": "best-dash-cam-under-75-dollars", "verdict": "inconsistent", "where": "store sales line under the table", "quote": "DDPAI: DDPAI Holiday Sale, until Dec 24: Up to 20% OFF (on now); Holiday Sale, until Dec 24: Up to 20% OFF (on now)", "store": "ddpai.com shows one sale: \"DDPAI Holiday Sale | Ends Dec. 24 | Up to 20% OFF\" (its sale page also prints \"Use Code: XMAS10\")", "read_utc": "19:58", "fix": "DDPAI: Holiday Sale, until Dec 24: up to 20% off (on now)"}]}
```
