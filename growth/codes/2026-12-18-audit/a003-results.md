# a003 code cart audit results (iaohi.com, US/USD), 2026-12-18 UTC

```json
{
 "items": [
  {
   "id": "c026",
   "verdict": "refused",
   "code_amount": 0,
   "subtotal": 179.0,
   "total": 152.15,
   "auto_total": 152.15,
   "lines": [
    {
     "title": "[Hot Sale $152]AOHi Starship 40000mAh 140W Power Bank - 40000mAh Power Bank",
     "qty": 1,
     "price": 179.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "Limited Time Deal 15%OFF",
     "amount": 26.85,
     "code": false
    }
   ],
   "matches_terms": "false: the code took nothing off; terms say 15% off",
   "message": "Cart API after /discount/15ALL: discount_codes [{\"code\":\"15ALL\",\"applicable\":false}]; the cart page shows no code line, only \"LIMITED TIME DEAL 15%OFF (-$26.85)\".",
   "evidence": "Fresh US/USD cart on iaohi.com with the only variant (40000mAh Power Bank, $179.00). /discount/15ALL then /cart.js: 15ALL applicable:false, total $152.15 with or without the code; the store's own automatic \"Limited Time Deal 15%OFF\" (-$26.85, 15%) is the only discount, shown on the cart page as \"LIMITED TIME DEAL 15%OFF Discount: -$26.85 Total: $152.15\". Cart emptied after.",
   "checked_at": "2026-12-18T21:52:01Z"
  },
  {
   "id": "c020",
   "verdict": "refused",
   "code_amount": 0,
   "subtotal": 49.99,
   "total": 42.5,
   "auto_total": 42.5,
   "lines": [
    {
     "title": "[NEW] AOHI THE FUTURE AI PD GAN+ 170W 3-Port LED Display Fast Car Charger - 170W",
     "qty": 1,
     "price": 49.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "170W Car Bundle",
     "amount": 7.49,
     "code": false
    }
   ],
   "matches_terms": "false: the code took nothing off; terms say 15% off",
   "message": "Cart API after /discount/15AOHI: discount_codes [{\"code\":\"15AOHI\",\"applicable\":false}]; the cart page shows no code line, only \"170W CAR BUNDLE (-$7.49)\".",
   "evidence": "Fresh US/USD cart with the only variant (170W, $49.99). 15AOHI applicable:false; total $42.50 with or without it, from the automatic \"170W Car Bundle\" (-$7.49, 15%) shown on the cart page as \"170W CAR BUNDLE Discount: -$7.49 Total: $42.50\". Cart emptied after.",
   "checked_at": "2026-12-18T21:53:01Z"
  },
  {
   "id": "c080",
   "verdict": "accepted",
   "code_amount": 8.99,
   "subtotal": 59.99,
   "total": 51.0,
   "auto_total": 59.99,
   "lines": [
    {
     "title": "AOHI The Youth 140W PD3.1 GaN 3-Port Fast Charger (US/EU/UK Plug Options) - 140W US YOUTH Charger",
     "qty": 1,
     "price": 59.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "15AOHI",
     "amount": 8.99,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "Cart API after /discount/15AOHI: discount_codes [{\"code\":\"15AOHI\",\"applicable\":true}]; cart page: \"15AOHI Discount: -$8.99 Total: $51.00\" (the store shows no other wording).",
   "evidence": "Fresh US/USD cart with variant \"140W US YOUTH Charger\" ($59.99; the listing also has EU, UK and a +cable variant). 15AOHI applicable:true, cart page \"15AOHI Discount: -$8.99 Total: $51.00\"; no automatic discount without the code ($59.99). Cart emptied after.",
   "checked_at": "2026-12-18T21:54:03Z"
  },
  {
   "id": "c018",
   "verdict": "refused",
   "code_amount": 0,
   "subtotal": 49.99,
   "total": 42.5,
   "auto_total": 42.5,
   "lines": [
    {
     "title": "[NEW] AOHI THE FUTURE AI PD GAN+ 170W 3-Port LED Display Fast Car Charger - 170W",
     "qty": 1,
     "price": 49.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "170W Car Bundle",
     "amount": 7.49,
     "code": false
    }
   ],
   "matches_terms": "false: the code took nothing off; terms say 15% off",
   "message": "Cart API after /discount/15DAD: discount_codes [{\"code\":\"15DAD\",\"applicable\":false}]; the cart page shows no code line, only \"170W CAR BUNDLE (-$7.49)\".",
   "evidence": "Fresh US/USD cart with the only variant (170W, $49.99). 15DAD applicable:false; total $42.50 with or without it, from the automatic \"170W Car Bundle\" (-$7.49, 15%) shown on the cart page. Cart emptied after.",
   "checked_at": "2026-12-18T21:55:03Z"
  },
  {
   "id": "c090",
   "verdict": "accepted",
   "code_amount": 8.99,
   "subtotal": 59.99,
   "total": 51.0,
   "auto_total": 59.99,
   "lines": [
    {
     "title": "AOHI The Youth 140W PD3.1 GaN 3-Port Fast Charger (US/EU/UK Plug Options) - 140W US YOUTH Charger",
     "qty": 1,
     "price": 59.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "15DAD",
     "amount": 8.99,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "Cart API after /discount/15DAD: discount_codes [{\"code\":\"15DAD\",\"applicable\":true}]; cart page: \"15DAD Discount: -$8.99 Total: $51.00\" (the store shows no other wording).",
   "evidence": "Fresh US/USD cart with variant \"140W US YOUTH Charger\" ($59.99). 15DAD applicable:true, cart page \"15DAD Discount: -$8.99 Total: $51.00\"; no automatic discount without the code ($59.99). Cart emptied after.",
   "checked_at": "2026-12-18T21:56:05Z"
  },
  {
   "id": "c019",
   "verdict": "refused",
   "code_amount": 0,
   "subtotal": 119.0,
   "total": 99.96,
   "auto_total": 99.96,
   "lines": [
    {
     "title": "[Discounted Price: $99] AOHI The Future Starship 240W 27,600mAh LED Display Power Bank with 240W C-C Cable - Starship 240W with C-C Cable",
     "qty": 1,
     "price": 119.0
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "Starship 27K Bundle",
     "amount": 19.04,
     "code": false
    }
   ],
   "matches_terms": "false: the code took nothing off; terms say 15% off",
   "message": "Cart API after /discount/15NEWYEAR: discount_codes [{\"code\":\"15NEWYEAR\",\"applicable\":false}]; the cart page shows no code line, only \"STARSHIP 27K BUNDLE (-$19.04)\".",
   "evidence": "Fresh US/USD cart with variant \"Starship 240W with C-C Cable\" ($119.00; the other variant is \"with Cotton Bag\" $122.00). 15NEWYEAR applicable:false; total $99.96 with or without it, from the automatic \"Starship 27K Bundle\" (-$19.04, 16%) shown on the cart page as \"STARSHIP 27K BUNDLE Discount: -$19.04 Total: $99.96\". Cart emptied after.",
   "checked_at": "2026-12-18T21:57:06Z"
  },
  {
   "id": "c024",
   "verdict": "refused",
   "code_amount": 0,
   "subtotal": 49.99,
   "total": 42.5,
   "auto_total": 42.5,
   "lines": [
    {
     "title": "[NEW] AOHI THE FUTURE AI PD GAN+ 170W 3-Port LED Display Fast Car Charger - 170W",
     "qty": 1,
     "price": 49.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "170W Car Bundle",
     "amount": 7.49,
     "code": false
    }
   ],
   "matches_terms": "false: the code took nothing off; terms say 15% off",
   "message": "Cart API after /discount/15WORLDCUP: discount_codes [{\"code\":\"15WORLDCUP\",\"applicable\":false}]; the cart page shows no code line, only \"170W CAR BUNDLE (-$7.49)\".",
   "evidence": "Fresh US/USD cart with the only variant (170W, $49.99). 15WORLDCUP applicable:false; total $42.50 with or without it, from the automatic \"170W Car Bundle\" (-$7.49, 15%) shown on the cart page. Cart emptied after.",
   "checked_at": "2026-12-18T21:58:08Z"
  },
  {
   "id": "c092",
   "verdict": "accepted",
   "code_amount": 8.99,
   "subtotal": 59.99,
   "total": 51.0,
   "auto_total": 59.99,
   "lines": [
    {
     "title": "AOHI The Youth 140W PD3.1 GaN 3-Port Fast Charger (US/EU/UK Plug Options) - 140W US YOUTH Charger",
     "qty": 1,
     "price": 59.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "15WORLDCUP",
     "amount": 8.99,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "Cart API after /discount/15WORLDCUP: discount_codes [{\"code\":\"15WORLDCUP\",\"applicable\":true}]; cart page: \"15WORLDCUP Discount: -$8.99 Total: $51.00\" (the store shows no other wording).",
   "evidence": "Fresh US/USD cart with variant \"140W US YOUTH Charger\" ($59.99). 15WORLDCUP applicable:true, cart page \"15WORLDCUP Discount: -$8.99 Total: $51.00\"; no automatic discount without the code ($59.99). Cart emptied after.",
   "checked_at": "2026-12-18T21:59:10Z"
  },
  {
   "id": "c027",
   "verdict": "refused",
   "code_amount": 0,
   "subtotal": 49.99,
   "total": 42.5,
   "auto_total": 42.5,
   "lines": [
    {
     "title": "[NEW] AOHI THE FUTURE AI PD GAN+ 170W 3-Port LED Display Fast Car Charger - 170W",
     "qty": 1,
     "price": 49.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "170W Car Bundle",
     "amount": 7.49,
     "code": false
    }
   ],
   "matches_terms": "false: the code took nothing off; terms say 15% off",
   "message": "Cart API after /discount/15XMAS: discount_codes [{\"code\":\"15XMAS\",\"applicable\":false}]; the cart page shows no code line, only \"170W CAR BUNDLE (-$7.49)\".",
   "evidence": "Fresh US/USD cart with the only variant (170W, $49.99). 15XMAS applicable:false; total $42.50 with or without it, from the automatic \"170W Car Bundle\" (-$7.49, 15%). Note: the store's own site-wide banner reads \"15% Off Sitewide | Code: XMAS15\" (countdown ending ~2026-12-21), a different spelling from 15XMAS; XMAS15 was not tested (not in this list). Cart emptied after.",
   "checked_at": "2026-12-18T22:00:11Z"
  },
  {
   "id": "c105",
   "verdict": "accepted",
   "code_amount": 11.99,
   "subtotal": 59.99,
   "total": 48.0,
   "auto_total": 59.99,
   "lines": [
    {
     "title": "AOHI The Youth 140W PD3.1 GaN 3-Port Fast Charger (US/EU/UK Plug Options) - 140W US YOUTH Charger",
     "qty": 1,
     "price": 59.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "20AUTUMN",
     "amount": 11.99,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "Cart API after /discount/20AUTUMN: discount_codes [{\"code\":\"20AUTUMN\",\"applicable\":true}]; cart page: \"20AUTUMN Discount: -$11.99 Total: $48.00\" (the store shows no other wording).",
   "evidence": "Fresh US/USD cart with variant \"140W US YOUTH Charger\" ($59.99). 20AUTUMN applicable:true, cart page \"20AUTUMN Discount: -$11.99 Total: $48.00\"; no automatic discount without the code ($59.99). Cart emptied after.",
   "checked_at": "2026-12-18T22:01:12Z"
  },
  {
   "id": "c108",
   "verdict": "accepted",
   "code_amount": 19.99,
   "subtotal": 99.99,
   "total": 80.0,
   "auto_total": 85.0,
   "lines": [
    {
     "title": "[NEW] AOHI The Future AI PD3.2 170W 3‑Port LED Display Wall Charger - US Plug",
     "qty": 1,
     "price": 99.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "20SPRING",
     "amount": 19.99,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "Cart API after /discount/20SPRING: discount_codes [{\"code\":\"20SPRING\",\"applicable\":true}]; cart page: \"20SPRING Discount: -$19.99 Total: $80.00\" (the store shows no other wording).",
   "evidence": "Fresh US/USD cart with variant \"US Plug\" ($99.99; the other variant is EU Plug). 20SPRING applicable:true, cart page \"20SPRING Discount: -$19.99 Total: $80.00\". Without the code the store applies an automatic \"170W Charger Bundle\" (-$14.99, 15%) for $85.00; the code replaces it, so the shopper's extra saving over the automatic price is $5.00. Cart emptied after.",
   "checked_at": "2026-12-18T22:02:13Z"
  },
  {
   "id": "c122",
   "verdict": "accepted",
   "code_amount": 11.99,
   "subtotal": 59.99,
   "total": 48.0,
   "auto_total": 59.99,
   "lines": [
    {
     "title": "AOHI The Youth 140W PD3.1 GaN 3-Port Fast Charger (US/EU/UK Plug Options) - 140W US YOUTH Charger",
     "qty": 1,
     "price": 59.99
    }
   ],
   "addons": [],
   "discounts": [
    {
     "title": "20SPRING",
     "amount": 11.99,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "Cart API after /discount/20SPRING: discount_codes [{\"code\":\"20SPRING\",\"applicable\":true}]; cart page: \"20SPRING Discount: -$11.99 Total: $48.00\" (the store shows no other wording).",
   "evidence": "Fresh US/USD cart with variant \"140W US YOUTH Charger\" ($59.99). 20SPRING applicable:true, cart page \"20SPRING Discount: -$11.99 Total: $48.00\". Without the code the same item in a fresh cart is $59.99 with no discount lines (read before the code at 22:03Z, and again at 22:16:54Z after a retry). The first post-code re-read at 22:04Z was answered 429 by Shopify's \"Verifying your connection\" bot check, which I did not attempt to pass; it lifted by itself and the cart was then emptied (0 items).",
   "checked_at": "2026-12-18T22:03:14Z"
  }
 ]
}
```
