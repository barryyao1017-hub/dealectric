```json
{
  "items": [
    {
      "slug": "vyncs-basic-4g-plus",
      "page_product": "Vyncs Basic 4G+",
      "identity": "match",
      "identity_note": "The US pricing page lists Basic alongside Pro, Premium and Fleet. Basic includes a device and one year of service. A separate $45.99 activation fee applies in the first year.",
      "price": 99.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Ships Same Business Day."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page shows “Vyncs Basic 4G+”, “$99.99*”, “Plus One-time $45.99 activation fee” and “Ships Same Business Day.” The Basic “Buy Now” link goes directly to /Checkout/Checkout.aspx?p=basic&q=1, so I did not open it. No separate cart was available.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The pricing page says “Ships Same Business Day” above the plans and offers Buy Now for Basic, confirming the script’s in-stock status. Haiku reported a blank page, but the pricing cards rendered on retry.",
      "read_at": "2026-12-13T12:29:04Z"
    },
    {
      "slug": "wecreat-vision-20w-rotary",
      "page_product": "WeCreat Vision 20W Diode Laser Cutter Engraver — Vision 20W Rotary Pack",
      "identity": "match",
      "identity_note": "The US link opens on Vision 20W Rotary Pack (48316208120105). The Basic Pack is a separate variant.",
      "price": 1290.00,
      "list_price": 1790.00,
      "cart_total": 1290.00,
      "auto_discounts": [
        {
          "label": "Saved $500",
          "amount": 500.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast & Free Shipping",
        "Free shipping for all orders on wecreat.com.",
        "Normally we ship out the goods within 48 hours, and the avarage transit time depends on the logistics.(Note: The delivery time of pre-sale products is subject to the arrival time.)",
        "Dispatch in 1 Business Day"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “Vision 20W Rotary Pack”, “$1,290.00”, “MSRP” $1,790, “Saved $500”, “Only 2 remaining at this price!” and “Add to Cart”. The card advertises “Creator Gift Pack” with no separate dispatch notice. Product .js shows “available”:true, “price”:129000 and “compare_at_price”:179000. The USD cart showed one Rotary Pack, “total_price”:129000 and “total_discount”:0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s “within 48 hours” line appears under Fast & Free Shipping, and the available Rotary Pack went into the cart with no pre-order notice. Haiku encountered an empty page body before the product loaded.",
      "read_at": "2026-12-13T12:32:43Z"
    },
    {
      "slug": "wecreat-vista-10w",
      "page_product": "WeCreat Vista 10W / 20W Diode Laser Engraver — Vista 10W Basic Pack - White",
      "identity": "match",
      "identity_note": "The US link opens on 10W, Classic White, Basic Pack (53375391596841).",
      "price": 490.00,
      "list_price": 1090.00,
      "cart_total": 490.00,
      "auto_discounts": [
        {
          "label": "Saved $600",
          "amount": 600.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast & Free Shipping",
        "Free shipping for all orders on wecreat.com.",
        "Normally we ship out the goods within 48 hours, and the avarage transit time depends on the logistics.(Note: The delivery time of pre-sale products is subject to the arrival time.)",
        "Dispatch in 1 Business Day"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “Vista 10W Basic Pack - White”, “$490.00”, “MSRP” $1,090, “Saved $600” and “Add to Cart”. Product .js shows “available”:true, “price”:49000 and “compare_at_price”:109000. The USD cart showed one white Basic Pack, “total_price”:49000 and “total_discount”:0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The white 10W Basic Pack was available in .js and the cart accepted one. The page confirms the script’s normal “within 48 hours” shipping wording with no pre-sale label on this pack, while Haiku’s read failed on a missing page body.",
      "read_at": "2026-12-13T12:34:20Z"
    },
    {
      "slug": "windsoleil-600-watt-off-grid-solar-plus-wind-hybrid-kit",
      "page_product": "WindSoleil 600-Watt Off-Grid Solar + Wind Hybrid Kit",
      "identity": "match",
      "identity_note": "The page opens on the 600-watt kit with battery included. There is no variant picker.",
      "price": 1950.00,
      "list_price": 2100.00,
      "cart_total": 1950.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page shows “WindSoleil 600-Watt Off-Grid Solar + Wind Hybrid Kit”, “Sale Price: $1,950.00”, “Original Price: $2,100.00” and “Add To Cart”. Page metadata says “USD” and “instock”. The cart showed quantity 1 for the 600-watt kit and “Subtotal” $1,950.00.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock status matches the enabled Add To Cart button and successful one-kit cart. No kit or component had a delayed shipping notice on the rendered page, which Haiku could not load after a connection error.",
      "read_at": "2026-12-13T12:38:18Z"
    },
    {
      "slug": "wolfbox-megavolt-24air",
      "page_product": "WOLFBOX MegaVolt 24Air Jump Starter with Air Compressor — MegaVolt 24Air",
      "identity": "match",
      "identity_note": "The US page opens on MegaVolt 24Air (52394566811937), the sole .js variant. MegaVolt 27Air is a separate recommendation.",
      "price": 278.25,
      "list_price": null,
      "cart_total": 139.13,
      "auto_discounts": [
        {
          "label": "WBMegaVolt24Air",
          "amount": 139.12,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “MEGAVOLT 24AIR”, “Regular price” $278.25, “CHRISTMAS SALE” 50% OFF, “Auto discount at checkout” and “ADD TO CART”. Product .js shows “price”:27825, “compare_at_price”:null and “available”:true. The one-unit USD cart applied “WBMegaVolt24Air” automatically, with “total_discount”:13912 and “total_price”:13913.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock status matches the available MegaVolt 24Air variant and the accepted cart line, with no delayed shipping notice on the page. Haiku’s proxy error prevented it from seeing the buy box.",
      "read_at": "2026-12-13T12:39:21Z"
    }
  ]
}
```
