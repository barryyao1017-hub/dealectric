# a004 code cart audit results (DDPAI, DEALECTRIC12) — checked 2026-12-18 22:19–22:50 UTC

All 10 pairs tested in order in the agent's Chrome (own browser context, US/USD). The code was accepted on every item at exactly 12% of the line price; no store-added lines, no automatic discounts without the code. Notes: (1) c078 N5 Pro Dual is now $299.00 (script saw $179.00) and c121 N5 Dual 2026 + Radar is now $269.00 (script saw $189.00); the code still takes 12%. (2) The three root-path URLs (c103, c137, c138) open with Shopify.country "BM" but USD pricing; re-run on /en-us/ (country US) gave identical prices, discounts and totals. (3) After the first two pairs the store served Shopify's "Verifying your connection" bot-check page (HTTP 429) to in-page fetches; I did not interact with it, waited ~4 min, slowed the calls, and every later pair answered normally. Each cart was emptied afterwards (item_count 0).

```json
{
 "items": [
  {
   "id": "c078",
   "verdict": "accepted",
   "code_amount": 35.88,
   "subtotal": 299.0,
   "total": 263.12,
   "auto_total": 299.0,
   "lines": [
    {
     "title": "N5 Pro - N5 Pro Dual",
     "qty": 1,
     "price": 299.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 35.88,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $35.88; cart page prints \"Subtotal $263.12 Total $263.12 USD\" with no discount label",
   "evidence": "n5-pro-dash-cam variant 51618548220191 'N5 Pro Dual' $299.00 (USD, region US); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/en-us/cart; /cart.js: 1 line, DEALECTRIC12 line discount $35.88 (12.0% percentage), total $263.12; fresh cart without code total $299.00, no automatic discount; cart emptied (item_count 0). Price differs from the script's run: store now $299.00, script saw $179.00.",
   "checked_at": "2026-12-18T22:19:18Z"
  },
  {
   "id": "c097",
   "verdict": "accepted",
   "code_amount": 23.88,
   "subtotal": 199.0,
   "total": 175.12,
   "auto_total": 199.0,
   "lines": [
    {
     "title": "Z90 Pro - Z90 Pro 2CH",
     "qty": 1,
     "price": 199.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 23.88,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $23.88; cart page prints \"Subtotal $175.12 Total $175.12 USD\" with no discount label",
   "evidence": "z90-pro variant 51360070074655 'Z90 Pro 2CH' $199.00 (USD, region US); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/en-us/cart; /cart.js: 1 line, DEALECTRIC12 line discount $23.88 (12.0% percentage), total $175.12; fresh cart without code total $199.00, no automatic discount; cart emptied (item_count 0).",
   "checked_at": "2026-12-18T22:20:13Z"
  },
  {
   "id": "c103",
   "verdict": "accepted",
   "code_amount": 5.88,
   "subtotal": 49.0,
   "total": 43.12,
   "auto_total": 49.0,
   "lines": [
    {
     "title": "MINI Pro 2K - MINIPRO 2K + Hardwire Kit",
     "qty": 1,
     "price": 49.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 5.88,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $5.88; cart page prints \"Subtotal $43.12 Total $43.12 USD\" with no discount label",
   "evidence": "mini-pro-2k-dashcam variant 39524098310217 'MINIPRO 2K + Hardwire Kit' $49.00 (USD, region BM); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/cart; /cart.js: 1 line, DEALECTRIC12 line discount $5.88 (12.0% percentage), total $43.12; fresh cart without code total $49.00, no automatic discount; cart emptied (item_count 0). Re-run on /en-us/ (region US): same $49.00 line, DEALECTRIC12 $5.88, total $43.12, no-code total $49.00.",
   "checked_at": "2026-12-18T22:31:10Z"
  },
  {
   "id": "c116",
   "verdict": "accepted",
   "code_amount": 8.28,
   "subtotal": 69.0,
   "total": 60.72,
   "auto_total": 69.0,
   "lines": [
    {
     "title": "MINI Pro 4K - MINI PRO 4K + Hardwire Kit",
     "qty": 1,
     "price": 69.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 8.28,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $8.28; cart page prints \"Subtotal $60.72 Total $60.72 USD\" with no discount label",
   "evidence": "mini-pro-4k variant 52734572396831 'MINI PRO 4K + Hardwire Kit' $69.00 (USD, region US); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/en-us/cart; /cart.js: 1 line, DEALECTRIC12 line discount $8.28 (12.0% percentage), total $60.72; fresh cart without code total $69.00, no automatic discount; cart emptied (item_count 0).",
   "checked_at": "2026-12-18T22:34:40Z"
  },
  {
   "id": "c117",
   "verdict": "accepted",
   "code_amount": 7.08,
   "subtotal": 59.0,
   "total": 51.92,
   "auto_total": 59.0,
   "lines": [
    {
     "title": "MINI Pro 3K - MINI PRO 3K + Hardwire Kit",
     "qty": 1,
     "price": 59.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 7.08,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $7.08; cart page prints \"Subtotal $51.92 Total $51.92 USD\" with no discount label",
   "evidence": "mini-pro-3k variant 52734564925727 'MINI PRO 3K + Hardwire Kit' $59.00 (USD, region US); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/en-us/cart; /cart.js: 1 line, DEALECTRIC12 line discount $7.08 (12.0% percentage), total $51.92; fresh cart without code total $59.00, no automatic discount; cart emptied (item_count 0).",
   "checked_at": "2026-12-18T22:36:19Z"
  },
  {
   "id": "c121",
   "verdict": "accepted",
   "code_amount": 32.28,
   "subtotal": 269.0,
   "total": 236.72,
   "auto_total": 269.0,
   "lines": [
    {
     "title": "N5 Dual 2026 - N5 Dual 2026 + Radar Accessory (Radar+ OBD & hardwire Kit)",
     "qty": 1,
     "price": 269.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 32.28,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $32.28; cart page prints \"Subtotal $236.72 Total $236.72 USD\" with no discount label",
   "evidence": "n5-dual variant 47948271911199 'N5 Dual 2026 + Radar Accessory (Radar+ OBD & hardwire Kit)' $269.00 (USD, region US); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/en-us/cart; /cart.js: 1 line, DEALECTRIC12 line discount $32.28 (12.0% percentage), total $236.72; fresh cart without code total $269.00, no automatic discount; cart emptied (item_count 0). Price differs from the script's run: store now $269.00, script saw $189.00.",
   "checked_at": "2026-12-18T22:38:00Z"
  },
  {
   "id": "c124",
   "verdict": "accepted",
   "code_amount": 25.08,
   "subtotal": 209.0,
   "total": 183.92,
   "auto_total": 209.0,
   "lines": [
    {
     "title": "Z90 Pro - Z90 Pro 2CH + Hardwire Kit",
     "qty": 1,
     "price": 209.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 25.08,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $25.08; cart page prints \"Subtotal $183.92 Total $183.92 USD\" with no discount label",
   "evidence": "z90-pro variant 51360070172959 'Z90 Pro 2CH + Hardwire Kit' $209.00 (USD, region US); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/en-us/cart; /cart.js: 1 line, DEALECTRIC12 line discount $25.08 (12.0% percentage), total $183.92; fresh cart without code total $209.00, no automatic discount; cart emptied (item_count 0).",
   "checked_at": "2026-12-18T22:39:40Z"
  },
  {
   "id": "c133",
   "verdict": "accepted",
   "code_amount": 22.68,
   "subtotal": 189.0,
   "total": 166.32,
   "auto_total": 189.0,
   "lines": [
    {
     "title": "Z60 Pro - Z60 Pro Dual-Channel Set",
     "qty": 1,
     "price": 189.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 22.68,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $22.68; cart page prints \"Subtotal $166.32 Total $166.32 USD\" with no discount label",
   "evidence": "z60-pro-4k-dash-cam variant 50616198529311 'Z60 Pro Dual-Channel Set' $189.00 (USD, region US); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/en-us/cart; /cart.js: 1 line, DEALECTRIC12 line discount $22.68 (12.0% percentage), total $166.32; fresh cart without code total $189.00, no automatic discount; cart emptied (item_count 0).",
   "checked_at": "2026-12-18T22:41:21Z"
  },
  {
   "id": "c137",
   "verdict": "accepted",
   "code_amount": 7.08,
   "subtotal": 59.0,
   "total": 51.92,
   "auto_total": 59.0,
   "lines": [
    {
     "title": "N2 Dual - N2 Front + Hardwire Kit",
     "qty": 1,
     "price": 59.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 7.08,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $7.08; cart page prints \"Subtotal $51.92 Total $51.92 USD\" with no discount label",
   "evidence": "n2-2k-dash-cam variant 50972026896671 'N2 Front + Hardwire Kit' $59.00 (USD, region BM); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/cart; /cart.js: 1 line, DEALECTRIC12 line discount $7.08 (12.0% percentage), total $51.92; fresh cart without code total $59.00, no automatic discount; cart emptied (item_count 0). Re-run on /en-us/ (region US): same $59.00 line, DEALECTRIC12 $7.08, total $51.92, no-code total $59.00.",
   "checked_at": "2026-12-18T22:43:00Z"
  },
  {
   "id": "c138",
   "verdict": "accepted",
   "code_amount": 20.28,
   "subtotal": 169.0,
   "total": 148.72,
   "auto_total": 169.0,
   "lines": [
    {
     "title": "Z100 - Z100 Front & Rear",
     "qty": 1,
     "price": 169.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 20.28,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "/cart.js discount_codes: [{\"code\":\"DEALECTRIC12\",\"applicable\":true}]; line discount titled \"DEALECTRIC12\" $20.28; cart page prints \"Subtotal $148.72 Total $148.72 USD\" with no discount label",
   "evidence": "z100 variant 53154653372703 'Z100 Front & Rear' $169.00 (USD, region BM); /cart/add.js x1 then /discount/DEALECTRIC12 -> https://www.ddpai.com/cart; /cart.js: 1 line, DEALECTRIC12 line discount $20.28 (12.0% percentage), total $148.72; fresh cart without code total $169.00, no automatic discount; cart emptied (item_count 0). Re-run on /en-us/ (region US): same $169.00 line, DEALECTRIC12 $20.28, total $148.72, no-code total $169.00.",
   "checked_at": "2026-12-18T22:44:41Z"
  }
 ]
}
```
