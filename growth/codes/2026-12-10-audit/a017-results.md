```json
{"items": [
 {
  "id": "c136",
  "verdict": "accepted",
  "code_amount": 9.89,
  "subtotal": 98.99,
  "total": 89.10,
  "auto_total": 98.99,
  "lines": [{"title": "Beryl AX (GL-MT3000) Pocket-sized AX3000 Wi-Fi 6 Travel Router - US warehouse - US+EU+UK plug", "qty": 1, "price": 98.99}],
  "addons": [],
  "discounts": [{"title": "DEALECTRIC10", "amount": 9.89, "code": true}],
  "matches_terms": true,
  "message": "Cart page shows \"DEALECTRIC10 (-$9.89)\" under the item, Original price $98.99, Current price $89.10, Subtotal $89.10; /en-us/cart.js discount_codes: DEALECTRIC10 applicable true",
  "evidence": "The URL opened in the store's ja-jp view from here (variants there: CN warehouse, which is what the script's line shows); switched to /en-us/ (Shopify country US, USD), where the only variant is 45270848929975 \"US warehouse - US+EU+UK plug\" at $98.99. One unit in an empty cart: no discount without the code ($98.99); with the code a line-level 10% takes $9.89, total $89.10. The cart page also offers \"Shipping & Delivery Protection $2.05\", which is not a line in /en-us/cart.js. Cart emptied.",
  "checked_at": "2026-12-11T05:56:10Z"
 },
 {
  "id": "c118",
  "verdict": "accepted",
  "code_amount": 14.99,
  "subtotal": 149.99,
  "total": 135.00,
  "auto_total": 142.50,
  "lines": [{"title": "TC2S Diesel Heater Toolbox Compact 2S, 5L Higher Fuel Efficient - Black / US Plug+Smart Control", "qty": 1, "price": 149.99}],
  "addons": [],
  "discounts": [{"title": "HCALORY-SAS2", "amount": 14.99, "code": true}],
  "auto_discounts": [{"title": "2026 Christmas Sale 5%OFF", "amount": 7.49, "code": false}],
  "matches_terms": true,
  "message": "Cart page, under \"Coupon:\": \"HCALORY-SAS2(-$14.99)\", SUBTOTAL $149.99 -$14.99 $135.00; /cart.js discount_codes: HCALORY-SAS2 applicable true",
  "evidence": "hcalory.com (www redirects to the bare host; United States / USD). The page's default selection, Black / US Plug+Smart Control (variant 42120326610987, $149.99, was $229.99), one unit in an empty cart. Without a code the store takes an automatic line discount \"2026 Christmas Sale 5%OFF\" of $7.49 (total $142.50). The code is a cart-level 10% ($14.99) that replaces the automatic discount, it does not stack: total $135.00, $7.50 less than with no code. Cart emptied.",
  "checked_at": "2026-12-11T05:57:04Z"
 },
 {
  "id": "c091",
  "verdict": "inconclusive",
  "code_amount": null,
  "subtotal": null,
  "total": null,
  "auto_total": null,
  "lines": [],
  "addons": [],
  "discounts": [],
  "matches_terms": null,
  "message": "Add to cart refused: \"The product 'soundcore C40i | Flexible and Comfortable Clip-On Earbuds - Desert Bronze' is already sold out.\" (the same for Midnight Black and Clarity Black); the product page shows \"Notify Me\" in place of Add to Cart",
  "evidence": "www.soundcore.com product page (soundcore US) offers one colour, Desert Bronze, with only a \"Notify Me\" button. us.soundcore.com/products/a3331-c40i-clip-earbuds.js lists three variants, all available false, $119.99 each; /cart/add.js answered 422 sold out for each of the three, and the cart stayed empty. The code could not be tested on this item, so matches_terms has no answer.",
  "checked_at": "2026-12-11T05:58:04Z"
 },
 {
  "id": "c098",
  "verdict": "accepted",
  "code_amount": 6.39,
  "subtotal": 63.99,
  "total": 57.60,
  "auto_total": 63.99,
  "lines": [{"title": "WUBEN X5 3-in-1 1300 Lumens EDC Rechargeable  Bright Flashlight(Class 1 Version) - Grey", "qty": 1, "price": 63.99}],
  "addons": [],
  "discounts": [{"title": "DEALECTRIC10", "amount": 6.39, "code": true}],
  "matches_terms": true,
  "message": "/cart.js discount_codes: DEALECTRIC10 applicable true; line discount \"DEALECTRIC10\" -$6.39 (the rendered cart page was not read, see evidence)",
  "evidence": "No 429 today. Opening the product URL from here sends the tab to the Japanese store (wubenjp.com, JPY), so the test ran in a tab on https://www.wubenlight.com/cart.js, where the cart is USD; the product page HTML fetched from that tab reads \"WUBEN X5 ... (Class 1 Version)\", USD 63.99. Variant 49960590377200 (Grey, the one the URL names; $63.99, was $99.99), one unit in an empty cart: no discount without the code ($63.99); after /discount/DEALECTRIC10 a line-level 10% takes $6.39, total $57.60. Cart emptied.",
  "checked_at": "2026-12-11T05:59:08Z"
 }
]}
```
