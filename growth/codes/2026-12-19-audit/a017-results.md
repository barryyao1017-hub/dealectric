```json
{
  "items": [
    {
      "id": "c008",
      "verdict": "accepted",
      "code_amount": 6.99,
      "subtotal": 34.99,
      "total": 28,
      "auto_total": 34.99,
      "lines": [
        {
          "title": "soundcore Select 4 Go | Waterproof Bluetooth Shower Speaker by Anker - Minty Green / 1",
          "qty": 1,
          "price": 34.99
        }
      ],
      "addons": [],
      "discounts": [
        {
          "title": "AFSC20",
          "amount": 6.99,
          "code": true
        }
      ],
      "matches_terms": true,
      "message": "{\"code\":\"AFSC20\",\"applicable\":true}",
      "evidence": "US /cart.js took $6.99 off one Minty Green speaker (first available single), with $0 automatic savings. The $69.98 Pearl Blue option was a two-pack.",
      "checked_at": "2026-12-20T18:48:04Z"
    },
    {
      "id": "c042",
      "verdict": "refused",
      "code_amount": 0,
      "subtotal": 99.99,
      "total": 99.99,
      "auto_total": 99.99,
      "lines": [
        {
          "title": "Liberty 4 NC (Refurbished) - Velvet Black",
          "qty": 1,
          "price": 99.99
        }
      ],
      "addons": [],
      "discounts": [],
      "matches_terms": false,
      "message": "{\"code\":\"AFSC20\",\"applicable\":false}",
      "evidence": "US /cart.js showed $99.99 with and without AFSC20, so the 20% discount did not apply. The page advertised $50 off with a separate code, WS24A3947F0.",
      "checked_at": "2026-12-20T18:48:43Z"
    },
    {
      "id": "c046",
      "verdict": "inconclusive",
      "code_amount": null,
      "subtotal": null,
      "total": null,
      "auto_total": null,
      "lines": [],
      "addons": [],
      "discounts": [],
      "matches_terms": null,
      "message": "Verifying your connection...",
      "evidence": "US product JSON marked Mist Lilac Special / Solo (45742504116414) unavailable. /cart/add.js returned HTTP 429 before AFSC20 could be tested.",
      "checked_at": "2026-12-20T18:49:08Z"
    },
    {
      "id": "c061",
      "verdict": "inconclusive",
      "code_amount": null,
      "subtotal": null,
      "total": null,
      "auto_total": null,
      "lines": [],
      "addons": [],
      "discounts": [],
      "matches_terms": null,
      "message": "The product 'P40i (Refurbished) - Navy Blue' is already sold out.",
      "evidence": "US /cart/add.js returned HTTP 422 for Navy Blue (46379175149758). The cart stayed empty, so AFSC20 could not be tested.",
      "checked_at": "2026-12-20T18:50:36Z"
    },
    {
      "id": "c062",
      "verdict": "inconclusive",
      "code_amount": null,
      "subtotal": null,
      "total": null,
      "auto_total": null,
      "lines": [],
      "addons": [],
      "discounts": [],
      "matches_terms": null,
      "message": "The product 'soundcore C40i | Flexible and Comfortable Clip-On Earbuds - Desert Bronze' is already sold out.",
      "evidence": "All three colors were unavailable in US product JSON. /cart/add.js returned HTTP 422 for the default Desert Bronze (44790413590718) before code entry.",
      "checked_at": "2026-12-20T18:51:09Z"
    }
  ]
}
```
