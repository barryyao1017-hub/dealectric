```json
{
  "items": [
    {
      "id": "c050",
      "verdict": "inconclusive",
      "code_amount": null,
      "subtotal": null,
      "total": null,
      "auto_total": null,
      "lines": [],
      "addons": [],
      "discounts": [],
      "matches_terms": null,
      "message": null,
      "evidence": "The US M03 page redirected to Fosi’s homepage, its .js returned 404 and store search found no M03. The 32 V model could not be added.",
      "checked_at": "2026-12-20T19:21:30Z"
    },
    {
      "id": "c177",
      "verdict": "accepted",
      "code_amount": 11.24,
      "subtotal": 112.48,
      "total": 101.24,
      "auto_total": 112.48,
      "lines": [
        {
          "title": "Worry-Free Purchase - USD2.49 / This purchase is backed by Seel’s worry-free protection.",
          "qty": 1,
          "price": 2.49
        },
        {
          "title": "Fosi Audio BT30D Pro 2.1 Channel Bluetooth Amp - BT30D PRO+32V/5A",
          "qty": 1,
          "price": 109.99
        }
      ],
      "addons": [
        {
          "title": "Worry-Free Purchase - USD2.49 / This purchase is backed by Seel’s worry-free protection.",
          "qty": 1,
          "price": 2.49
        }
      ],
      "discounts": [
        {
          "title": "AWDE10",
          "amount": 11.24,
          "code": true
        }
      ],
      "matches_terms": true,
      "message": "{\"code\":\"AWDE10\",\"applicable\":true}",
      "evidence": "Fosi added protection and dropped the initial code. Reapplying AWDE10 in the two-line cart took $10.99 off the amp and $0.25 off protection. No automatic discount.",
      "checked_at": "2026-12-20T19:23:39Z"
    },
    {
      "id": "c156",
      "verdict": "refused",
      "code_amount": 0,
      "subtotal": 249.99,
      "total": 249.99,
      "auto_total": 249.99,
      "lines": [
        {
          "title": "Grandfalls Retractable Pressure Washer G20 - Ordinary Hose",
          "qty": 1,
          "price": 249.99
        }
      ],
      "addons": [],
      "discounts": [],
      "matches_terms": false,
      "message": "\"discount_codes\":[]",
      "evidence": "After /discount/DEALECTRIC5, /cart.js stayed at $249.99 (0% off instead of 5%). No rejection text. HTTP 429 and connection verification blocked a repeat test.",
      "checked_at": "2026-12-20T19:24:16Z"
    },
    {
      "id": "c162",
      "verdict": "accepted",
      "code_amount": 12.49,
      "subtotal": 249.99,
      "total": 237.5,
      "auto_total": 249.99,
      "lines": [
        {
          "title": "Grandfalls Retractable Pressure Washer G20 - Ordinary Hose",
          "qty": 1,
          "price": 249.99
        }
      ],
      "addons": [],
      "discounts": [
        {
          "title": "GTAW40IC",
          "amount": 12.49,
          "code": true
        }
      ],
      "matches_terms": true,
      "message": "{\"code\":\"GTAW40IC\",\"applicable\":true}",
      "evidence": "The US cart showed GTAW40IC at −$12.49 on the rotating G20 with Ordinary Hose. Removing it restored $249.99 with no automatic discount.",
      "checked_at": "2026-12-20T19:24:51Z"
    },
    {
      "id": "c190",
      "verdict": "accepted",
      "code_amount": 18.9,
      "subtotal": 315,
      "total": 296.1,
      "auto_total": 315,
      "lines": [
        {
          "title": "425W N-Type Bifacial Solar Panels Updated Packaging - 425Wx1",
          "qty": 1,
          "price": 315
        }
      ],
      "addons": [],
      "discounts": [
        {
          "title": "BS7HMBHPDPYF",
          "amount": 18.9,
          "code": true
        }
      ],
      "matches_terms": true,
      "message": "{\"code\":\"BS7HMBHPDPYF\",\"applicable\":true}",
      "evidence": "JJNSOLAR’s cart showed −$18.90 on one 425Wx1 panel, reducing the line subtotal to $296.10. No automatic discount after removal.",
      "checked_at": "2026-12-20T19:26:00Z"
    },
    {
      "id": "c198",
      "verdict": "accepted",
      "code_amount": 8.94,
      "subtotal": 149,
      "total": 140.06,
      "auto_total": 149,
      "lines": [
        {
          "title": "200W N-Type Bifacial Solar Panels - 200Wx1",
          "qty": 1,
          "price": 149
        }
      ],
      "addons": [],
      "discounts": [
        {
          "title": "BS7HMBHPDPYF",
          "amount": 8.94,
          "code": true
        }
      ],
      "matches_terms": true,
      "message": "{\"code\":\"BS7HMBHPDPYF\",\"applicable\":true}",
      "evidence": "The link left the price unchanged, but the cart’s Apply button took $8.94 off one 200Wx1 panel. Removing the code restored $149 with no automatic discount.",
      "checked_at": "2026-12-20T19:27:25Z"
    },
    {
      "id": "c161",
      "verdict": "accepted",
      "code_amount": 44.85,
      "subtotal": 299,
      "total": 254.15,
      "auto_total": 299,
      "lines": [
        {
          "title": "Feiyu SCORP 3 - SCORP 3+Free Camera Control Cable Kit",
          "qty": 1,
          "price": 299
        }
      ],
      "addons": [],
      "discounts": [
        {
          "title": "DEALECTRIC15",
          "amount": 44.85,
          "code": true
        }
      ],
      "matches_terms": true,
      "message": "{\"code\":\"DEALECTRIC15\",\"applicable\":true}",
      "evidence": "FeiyuTech’s US cart showed $44.85 off variant 52100959994131. Removing the code restored $299 with no automatic discount.",
      "checked_at": "2026-12-20T19:28:02Z"
    },
    {
      "id": "c174",
      "verdict": "accepted",
      "code_amount": 35.88,
      "subtotal": 299,
      "total": 263.12,
      "auto_total": 299,
      "lines": [
        {
          "title": "Feiyu SCORP 3 - SCORP 3+Free Camera Control Cable Kit",
          "qty": 1,
          "price": 299
        }
      ],
      "addons": [],
      "discounts": [
        {
          "title": "FYAWIN12",
          "amount": 35.88,
          "code": true
        }
      ],
      "matches_terms": true,
      "message": "{\"code\":\"FYAWIN12\",\"applicable\":true}",
      "evidence": "FeiyuTech’s US cart listed FYAWIN12 at $35.88 off the $299 SCORP 3 with free cable kit. No automatic discount after removal.",
      "checked_at": "2026-12-20T19:28:35Z"
    }
  ]
}
```
