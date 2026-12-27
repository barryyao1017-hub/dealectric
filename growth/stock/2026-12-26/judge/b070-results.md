```json
{
  "items": [
    {
      "slug": "xencelabs-pen-tablet-medium-bundle",
      "page_product": "Xencelabs Pen Tablet Medium Bundle with Quick Keys (Medium Bundle)",
      "identity": "match",
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "identity_note": "Opens on Medium Bundle. Medium Bundle v2 is a separate option.",
      "price": 212.79,
      "list_price": 329.99,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "U.S. Sales Temporarily Unavailable Due to Low Stock | Restock Date TBA | Canada Only",
        "Free Shipping"
      ],
      "store_sale": null,
      "evidence": "US page shows “English/USD”, “Xencelabs Pen Tablet Medium Bundle with Quick Keys” and “Version:Medium Bundle”. The buy box shows “US$212.79” with “US$329.99” crossed out, “Save 36%” and “Free Shipping”. The banner says “U.S. Sales Temporarily Unavailable Due to Low Stock | Restock Date TBA | Canada Only”.",
      "why": "The US page still shows “Add to Cart”, but the banner explicitly limits sales to Canada due to low stock, so I skipped the cart for the US sold-out item. Haiku saw that notice but left status unknown when the product body failed to load.",
      "read_at": "2026-12-27T14:02:31Z"
    },
    {
      "slug": "zowietek-zowiebox-4k-hdmi-ndi-encoder-decoder",
      "page_product": "ZowieBox 4K HDMI to NDI Video Encoder Decoder - HDMI NDI, Black",
      "identity": "match",
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "identity_note": "Opens with no model or color selected. I selected HDMI NDI in Black, the only in-stock HDMI NDI color.",
      "price": 199.00,
      "list_price": null,
      "cart_total": 179.10,
      "auto_discounts": [
        {
          "label": "TFU8UWE5 (10% OFF)",
          "amount": 19.90,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "FREE SHIPPING · TAXES NOT INCLUDED",
        "Ships from our US warehouse.",
        "Estimated delivery: 3–5 business days"
      ],
      "store_sale": {
        "name": "CHRISTMAS SALE",
        "headline": "Exclusive Holiday Deals",
        "start": null,
        "end": null,
        "url": "https://zowietek.com/store/",
        "announced": false,
        "evidence": "🎄 CHRISTMAS SALE  ❄  Exclusive Holiday Deals 🎁 Shop Now"
      },
      "evidence": "Page shows “Model: HDMI NDI”, “Color: Black”, “$199”, “SKU: 30621-102”, “Add to cart” and “FREE SHIPPING · TAXES NOT INCLUDED”. Page currency is “USD”. The “10% OFF IN CART” offer says “No coupon code required.” and “Offer ends December 31, 2026.” The Christmas Sale banner gives no dates. Cart quantity 1 for “ZowieBox 4K HDMI to NDI Video Encoder Decoder - HDMI NDI, Black” shows “TFU8UWE5 (10% OFF)”, “You save $19.90” and total “$179.10”. Cart says “Ships from our US warehouse.” and “Estimated delivery: 3–5 business days”.",
      "why": "The cart accepted one HDMI NDI unit and confirmed US warehouse delivery in 3–5 business days, consistent with the script’s in-stock status. Haiku only saw navigation and the footer, missing the working buy box.",
      "read_at": "2026-12-27T14:04:09Z"
    }
  ]
}
```
