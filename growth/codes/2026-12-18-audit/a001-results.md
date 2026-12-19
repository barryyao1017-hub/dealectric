# a001 code cart audit results (2026-12-18/19 UTC)

Store: iallpowers.com (Shopify), US / USD view, fresh browser context. Each pair: product page opened, exact variant added to an empty cart, code applied via /discount/<CODE>, cart read from /cart.js and the cart page, then the same cart read without the code, then emptied.

```json
{
 "items": [
  {
   "id": "c032",
   "verdict": "accepted",
   "code_amount": 104.21,
   "subtotal": 1042.19,
   "total": 937.98,
   "auto_total": 967.1,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD24.19 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 24.19
    },
    {
     "title": "ALLPOWERS R2500 V2 + SP037 400W Solar Panel | 2500W Solar Generator Kit - R2500 V2 + SP037 Solar Panel 400W",
     "qty": 1,
     "price": 1018.0
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD24.19 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 24.19
    }
   ],
   "discounts": [
    {
     "title": "ALLPOWERS26",
     "amount": 104.21,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"ALLPOWERS26 -$104.21 USD\"",
   "evidence": "R2500 V2 + SP037 Solar Panel 400W @ $1018.0 (variant 67800818614425), US/USD; /discount/ALLPOWERS26 then /cart.js: applicable True, ALLPOWERS26 -$104.21 on $1042.19 (item $1018.00 + Seel add-on $24.19; item's share of the code ≈ $101.79), total $937.98. No code: Welcome Offer – 5% Off Your First Order -$50.90, total $967.10. No-code cart lines: ALLPOWERS R2500 V2 + SP037 400W Solar Pa x1 $1018.00. Cart emptied after the test.",
   "checked_at": "2026-12-18T20:39:20Z"
  },
  {
   "id": "c040",
   "verdict": "accepted",
   "code_amount": 99.54,
   "subtotal": 995.49,
   "total": 895.95,
   "auto_total": 947.34,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD22.49 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 22.49
    },
    {
     "title": "ALLPOWERS Solar Generator Kit 2400W (S2000 Pro + SP037 400W Solar Panel) - S2000 Pro+SP037 400W Solar Panel",
     "qty": 1,
     "price": 973.0
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD22.49 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 22.49
    }
   ],
   "discounts": [
    {
     "title": "ALLPOWERS26",
     "amount": 99.54,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"ALLPOWERS26 -$99.54 USD\"",
   "evidence": "S2000 Pro+SP037 400W Solar Panel @ $973.0 (variant 44977510056089), US/USD; /discount/ALLPOWERS26 then /cart.js: applicable True, ALLPOWERS26 -$99.54 on $995.49 (item $973.00 + Seel add-on $22.49; item's share of the code ≈ $97.29), total $895.95. No code: Welcome Offer – 5% Off Your First Order -$49.85, total $947.34. No-code cart lines: Worry-Free Purchase - USD24.19 / This pu x1 $24.19; ALLPOWERS Solar Generator Kit 2400W (S20 x1 $973.00. Cart emptied after the test.",
   "checked_at": "2026-12-18T20:42:37Z"
  },
  {
   "id": "c041",
   "verdict": "accepted",
   "code_amount": 81.59,
   "subtotal": 815.99,
   "total": 734.4,
   "auto_total": 758.1,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD17.99 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 17.99
    },
    {
     "title": "ALLPOWERS 1800W Solar Generator P1800 1024Wh with 600W Solar Panel - P1800 + 1x SP039",
     "qty": 1,
     "price": 798.0
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD17.99 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 17.99
    }
   ],
   "discounts": [
    {
     "title": "ALLPOWERS26",
     "amount": 81.59,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"ALLPOWERS26 -$81.59 USD\"",
   "evidence": "P1800 + 1x SP039 @ $798.0 (variant 48279314006169), US/USD; /discount/ALLPOWERS26 then /cart.js: applicable True, ALLPOWERS26 -$81.59 on $815.99 (item $798.00 + Seel add-on $17.99; item's share of the code ≈ $79.79), total $734.40. No code: Welcome Offer – 5% Off Your First Order -$39.90, total $758.10. No-code cart lines: ALLPOWERS 1800W Solar Generator P1800 10 x1 $798.00. Cart emptied after the test.",
   "checked_at": "2026-12-18T20:45:54Z"
  },
  {
   "id": "c049",
   "verdict": "accepted",
   "code_amount": 130.68,
   "subtotal": 1306.84,
   "total": 1176.16,
   "auto_total": 1243.4,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD28.79 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 28.79
    },
    {
     "title": "ALLPOWERS R2500 V2 + 600W Solar Panel | 2500W Solar Generator Kit",
     "qty": 1,
     "price": 1278.05
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD28.79 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 28.79
    }
   ],
   "discounts": [
    {
     "title": "ALLPOWERS26",
     "amount": 130.68,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"ALLPOWERS26 -$130.68 USD\"",
   "evidence": "Default Title @ $1278.05 (variant 48908323750041), US/USD; /discount/ALLPOWERS26 then /cart.js: applicable True, ALLPOWERS26 -$130.68 on $1306.84 (item $1278.05 + Seel add-on $28.79; item's share of the code ≈ $127.80), total $1176.16. No code: Welcome Offer – 5% Off Your First Order -$65.44, total $1243.40. No-code cart lines: Worry-Free Purchase - USD30.79 / This pu x1 $30.79; ALLPOWERS R2500 V2 + 600W Solar Panel |  x1 $1278.05. Cart emptied after the test.",
   "checked_at": "2026-12-18T20:49:12Z"
  },
  {
   "id": "c030",
   "verdict": "accepted",
   "code_amount": 79.5,
   "subtotal": 795.09,
   "total": 715.59,
   "auto_total": 756.39,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD17.99 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 17.99
    },
    {
     "title": "ALLPOWERS S2000 Pro + 100W Solar Panel | 2400W Solar Generator Kit - S2000 Pro + SF100 Flexible Panel",
     "qty": 1,
     "price": 777.1
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD17.99 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 17.99
    }
   ],
   "discounts": [
    {
     "title": "DEALECTRIC10",
     "amount": 79.5,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"DEALECTRIC10 -$79.50 USD\"",
   "evidence": "S2000 Pro + SF100 Flexible Panel @ $777.1 (variant 46377155330201), US/USD; /discount/DEALECTRIC10 then /cart.js: applicable True, DEALECTRIC10 -$79.50 on $795.09 (item $777.10 + Seel add-on $17.99; item's share of the code ≈ $77.70), total $715.59. No code: Welcome Offer – 5% Off Your First Order -$39.80, total $756.39. No-code cart lines: Worry-Free Purchase - USD19.09 / This pu x1 $19.09; ALLPOWERS S2000 Pro + 100W Solar Panel | x1 $777.10. Cart emptied after the test.",
   "checked_at": "2026-12-18T20:52:28Z"
  },
  {
   "id": "c031",
   "verdict": "accepted",
   "code_amount": 65.28,
   "subtotal": 652.89,
   "total": 587.61,
   "auto_total": 621.2,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD14.89 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 14.89
    },
    {
     "title": "ALLPOWERS 1800W Solar Generator P1800 1024Wh with 200W Solar Panel - P1800 + 1x SF200",
     "qty": 1,
     "price": 638.0
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD14.89 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 14.89
    }
   ],
   "discounts": [
    {
     "title": "DEALECTRIC10",
     "amount": 65.28,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"DEALECTRIC10 -$65.28 USD\"",
   "evidence": "P1800 + 1x SF200 @ $638.0 (variant 48279218028697), US/USD; /discount/DEALECTRIC10 then /cart.js: applicable True, DEALECTRIC10 -$65.28 on $652.89 (item $638.00 + Seel add-on $14.89; item's share of the code ≈ $63.79), total $587.61. No code: Welcome Offer – 5% Off Your First Order -$32.69, total $621.20. No-code cart lines: Worry-Free Purchase - USD15.89 / This pu x1 $15.89; ALLPOWERS 1800W Solar Generator P1800 10 x1 $638.00. Cart emptied after the test.",
   "checked_at": "2026-12-18T20:55:46Z"
  },
  {
   "id": "c033",
   "verdict": "accepted",
   "code_amount": 91.93,
   "subtotal": 919.34,
   "total": 827.41,
   "auto_total": 874.52,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD21.29 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 21.29
    },
    {
     "title": "ALLPOWERS R2500 V2 + 200W Solar Panel | 2500W Solar Generator Kit - R2500 v2 + 1 x SF200 Foldable Panel",
     "qty": 1,
     "price": 898.05
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD21.29 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 21.29
    }
   ],
   "discounts": [
    {
     "title": "DEALECTRIC10",
     "amount": 91.93,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"DEALECTRIC10 -$91.93 USD\"",
   "evidence": "R2500 v2 + 1 x SF200 Foldable Panel @ $898.05 (variant 48908282364057), US/USD; /discount/DEALECTRIC10 then /cart.js: applicable True, DEALECTRIC10 -$91.93 on $919.34 (item $898.05 + Seel add-on $21.29; item's share of the code ≈ $89.80), total $827.41. No code: Welcome Offer – 5% Off Your First Order -$46.02, total $874.52. No-code cart lines: Worry-Free Purchase - USD22.49 / This pu x1 $22.49; ALLPOWERS R2500 V2 + 200W Solar Panel |  x1 $898.05. Cart emptied after the test.",
   "checked_at": "2026-12-18T20:59:03Z"
  },
  {
   "id": "c034",
   "verdict": "accepted",
   "code_amount": 71.38,
   "subtotal": 713.89,
   "total": 642.51,
   "auto_total": 679.25,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD15.89 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 15.89
    },
    {
     "title": "ALLPOWERS 1800W Solar Generator P1800 1024Wh with 400W Solar Panel - P1800 + 1x SP037",
     "qty": 1,
     "price": 698.0
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD15.89 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 15.89
    }
   ],
   "discounts": [
    {
     "title": "DEALECTRIC10",
     "amount": 71.38,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"DEALECTRIC10 -$71.38 USD\"",
   "evidence": "P1800 + 1x SP037 @ $698.0 (variant 48279304044697), US/USD; /discount/DEALECTRIC10 then /cart.js: applicable True, DEALECTRIC10 -$71.38 on $713.89 (item $698.00 + Seel add-on $15.89; item's share of the code ≈ $69.79), total $642.51. No code: Welcome Offer – 5% Off Your First Order -$35.74, total $679.25. No-code cart lines: Worry-Free Purchase - USD16.99 / This pu x1 $16.99; ALLPOWERS 1800W Solar Generator P1800 10 x1 $698.00. Cart emptied after the test.",
   "checked_at": "2026-12-18T21:02:20Z"
  },
  {
   "id": "c036",
   "verdict": "accepted",
   "code_amount": 135.96,
   "subtotal": 1359.69,
   "total": 1223.73,
   "auto_total": 1260.65,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD32.69 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 32.69
    },
    {
     "title": "ALLPOWERS R2500 V2 + SP037 400W Solar Panel | 2500W Solar Generator Kit - R2500 V2+ 2PCS SP037 Solar Panel 400W",
     "qty": 1,
     "price": 1327.0
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD32.69 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 32.69
    }
   ],
   "discounts": [
    {
     "title": "DEALECTRIC10",
     "amount": 135.96,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"DEALECTRIC10 -$135.77 USD\"",
   "evidence": "R2500 V2+ 2PCS SP037 Solar Panel 400W @ $1327.0 (variant 67800818647193), US/USD; /discount/DEALECTRIC10 then /cart.js: applicable True, DEALECTRIC10 -$135.96 on $1359.69 (item $1327.00 + Seel add-on $32.69; item's share of the code ≈ $132.69), total $1223.73. No code: Welcome Offer – 5% Off Your First Order -$66.35, total $1260.65. No-code cart lines: ALLPOWERS R2500 V2 + SP037 400W Solar Pa x1 $1327.00. A few seconds later the cart page re-quoted the Seel add-on and showed DEALECTRIC10 -$135.77, total $1,222.02; the item's own 10% ($132.70) is unchanged. Cart emptied after the test.",
   "checked_at": "2026-12-18T21:05:38Z"
  },
  {
   "id": "c038",
   "verdict": "accepted",
   "code_amount": 81.59,
   "subtotal": 815.99,
   "total": 734.4,
   "auto_total": 776.24,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD17.99 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 17.99
    },
    {
     "title": "ALLPOWERS 1800W Solar Generator P1800 1024Wh with 600W Solar Panel - P1800 + 1x SP039",
     "qty": 1,
     "price": 798.0
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD17.99 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 17.99
    }
   ],
   "discounts": [
    {
     "title": "DEALECTRIC10",
     "amount": 81.59,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"DEALECTRIC10 -$81.59 USD\"",
   "evidence": "P1800 + 1x SP039 @ $798.0 (variant 48279314006169), US/USD; /discount/DEALECTRIC10 then /cart.js: applicable True, DEALECTRIC10 -$81.59 on $815.99 (item $798.00 + Seel add-on $17.99; item's share of the code ≈ $79.79), total $734.40. No code: Welcome Offer – 5% Off Your First Order -$40.85, total $776.24. No-code cart lines: Worry-Free Purchase - USD19.09 / This pu x1 $19.09; ALLPOWERS 1800W Solar Generator P1800 10 x1 $798.00. Cart emptied after the test.",
   "checked_at": "2026-12-18T21:08:53Z"
  },
  {
   "id": "c047",
   "verdict": "accepted",
   "code_amount": 23.12,
   "subtotal": 231.29,
   "total": 208.17,
   "auto_total": 231.79,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD5.19 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 5.19
    },
    {
     "title": "ALLPOWERS VOLIX P300 + 100W Solar Panel - P300 + SE100 Laminated Panel",
     "qty": 1,
     "price": 226.1
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD5.19 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 5.19
    }
   ],
   "discounts": [
    {
     "title": "DEALECTRIC10",
     "amount": 23.12,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"DEALECTRIC10 -$23.12 USD\"",
   "evidence": "P300 + SE100 Laminated Panel @ $226.1 (variant 46146600599705), US/USD; /discount/DEALECTRIC10 then /cart.js: applicable True, DEALECTRIC10 -$23.12 on $231.29 (item $226.10 + Seel add-on $5.19; item's share of the code ≈ $22.60), total $208.17. No code: no automatic discount, total $231.79. No-code cart lines: Worry-Free Purchase - USD5.69 / This pur x1 $5.69; ALLPOWERS VOLIX P300 + 100W Solar Panel  x1 $226.10. The no-code cart already held the Seel line ($5.69), so auto_total includes it; no Welcome Offer appeared on this item. Cart emptied after the test.",
   "checked_at": "2026-12-18T21:12:12Z"
  },
  {
   "id": "c048",
   "verdict": "accepted",
   "code_amount": 131.07,
   "subtotal": 1092.29,
   "total": 961.22,
   "auto_total": 1038.92,
   "lines": [
    {
     "title": "Worry-Free Purchase - USD24.19 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 24.19
    },
    {
     "title": "ALLPOWERS R2500 V2 + 200W Solar Panel | 2500W Solar Generator Kit - R2500 v2 + 2 x SE200 Foldable Panel",
     "qty": 1,
     "price": 1068.1
    }
   ],
   "addons": [
    {
     "title": "Worry-Free Purchase - USD24.19 / This purchase is backed by Seel’s worry-free protection.",
     "qty": 1,
     "price": 24.19
    }
   ],
   "discounts": [
    {
     "title": "DEALECTRIC12",
     "amount": 131.07,
     "code": true
    }
   ],
   "matches_terms": true,
   "message": "cart page shows \"DEALECTRIC12 -$131.07 USD\"",
   "evidence": "R2500 v2 + 2 x SE200 Foldable Panel @ $1068.1 (variant 48908282331289), US/USD; /discount/DEALECTRIC12 then /cart.js: applicable True, DEALECTRIC12 -$131.07 on $1092.29 (item $1068.10 + Seel add-on $24.19; item's share of the code ≈ $128.17), total $961.22. No code: Welcome Offer – 5% Off Your First Order -$54.67, total $1038.92. No-code cart lines: Worry-Free Purchase - USD25.49 / This pu x1 $25.49; ALLPOWERS R2500 V2 + 200W Solar Panel |  x1 $1068.10. Cart emptied after the test.",
   "checked_at": "2026-12-18T21:15:28Z"
  }
 ]
}
```
