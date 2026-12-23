```json
{
  "items": [
    {
      "slug": "vevor-mcd40d1-42qt-40l",
      "page_product": "VEVOR MCD40D1 12 Volt Car Refrigerator, 42.3QT/40L",
      "identity": "match",
      "identity_note": "Opens on 42QT（40L）, model MCD40D1.",
      "price": 213.90,
      "list_price": null,
      "cart_total": 213.90,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "FREE Shipping Excludes remote areas.",
        "Delivery to 20149.  Get it as soon as Fri. Dec. 25"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “EN/USD”, “Item Model Number MCD40D1”, “Specification: 42QT（40L）”, “$213.90”, “In Stock” and “Get it as soon as Fri. Dec. 25”. Cart dropdown showed “Qty 1” for 42QT（40L）. Sidebar showed “Subtotal $213.90” and then “Your shopping cart is empty!” after removal. Full cart returned “Oops Error...” on both attempts.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s “In Stock” matched the loaded buy box and the cart accepted one. Haiku missed “Add to Cart”, which appeared after the specs and price had loaded.",
      "read_at": "2026-12-23T08:26:35Z"
    },
    {
      "slug": "vevor-portable-diesel-heater-8kw-5l",
      "page_product": "VEVOR XMZ-TB30 8KW DC 12V/24V all-in-one diesel heater with CO alarm, Suitcase Design, Orange, 5L",
      "identity": "match",
      "identity_note": "Opens on the 5L option. The heading says “1.1 Gal Fuel Tank” and the specification table says “1.1 GAL / 4 L”. The actual capacity is inconsistent across the page.",
      "price": 129.95,
      "list_price": 169.90,
      "cart_total": 129.95,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "FREE Shipping Excludes remote areas.",
        "Delivery to 20149.  Get it as soon as Sun. Dec. 27"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “EN/USD”, “XMZ-TB30”, “Structure: Suitcase Design”, “Color: Orange”, “Fuel Tank Capacity: 5L” and “upgraded with CO alarm”. “Deal ends Dec. 31” shows “$129.95” with “$169.90” struck through and “-24%”. Buy box shows “In Stock” and “Get it as soon as Sun. Dec. 27”. Full cart gave “Oops Error...”. Sidebar for SKU HWKCYJRQ25N19PQL1001V1 showed quantity “1”, “Subtotal $129.95” and then “Your shopping cart is empty!” after removal.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script matched the selected 5L option’s “In Stock” status, confirmed by adding one. Haiku quoted the conflicting 4 L specification and missed the loaded selector and “Add to Cart” button.",
      "read_at": "2026-12-23T08:27:38Z"
    },
    {
      "slug": "vevor-t53-12v-car-refrigerator-53-qt-dual-zone",
      "page_product": "VEVOR T53 12 Volt Refrigerator, 53 Qt Dual Zone Car Fridge Freezer with App Control & Wheels",
      "identity": "match",
      "identity_note": "The page is for model T53, 50L / 53 Quart. No alternate model was selected.",
      "price": 255.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unavailable",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "VEVOR US page shows “EN/USD”, “Model T53” and “Capacity 50L / 53 Quart”. The $255.99 buy box reads “Discontinue”, with no active cart control. Page structured data says “https://schema.org/Discontinued”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly identified that this T53 cannot be bought. The script left status unknown based on the missing shipping note, overlooking the buy box’s explicit “Discontinue” status.",
      "read_at": "2026-12-23T08:28:00Z"
    },
    {
      "slug": "viewsonic-vg1457-dual-14-inch-portable-monitor",
      "page_product": "ViewSonic 14\" WUXGA Dual Screen Portable Monitor with USB-C and Protective Case | VG1457",
      "identity": "match",
      "identity_note": "The US page opens directly on VG1457 with two 14-inch displays.",
      "price": 349.99,
      "list_price": null,
      "cart_total": 349.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “VG1457”, “Two foldable 14\\\" WUXGA displays”, “Availability: In Stock”, “$349.99 USD” and “Add to Cart”. Cart showed “Region : United States”, quantity “1” and “Subtotal $349.99” with no discount. The merchandise total excludes “Tax (Estimate) $52.50”, which brought “Order Total” to “$402.49” with shipping “Not yet calculated”. After removal the cart said “You have no items in your shopping cart.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s “Availability: In Stock” appears directly above VG1457, and the cart accepted one. Haiku saw a blank tab before the product loaded.",
      "read_at": "2026-12-23T08:29:35Z"
    },
    {
      "slug": "viofo-a329ww-3ch-15-m-plus-15-m-cables",
      "page_product": "VIOFO A329WW 3-Channel 4K Front and Dual 2K Waterproof Camera System, 15M+15M",
      "identity": "match",
      "identity_note": "The link opens on 8M+8M at $535.99. Selecting variant 41717487271999 shows 15M+15M at $549.99.",
      "price": 549.99,
      "list_price": null,
      "cart_total": 473.99,
      "auto_discounts": [
        {
          "label": "Christmas Sale: Automatic US$76 Off",
          "amount": 76.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Normally ships within 2 business days",
        "Free shipping with tracking number"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Save Up to $100 on 4K Dash Cams",
        "start": null,
        "end": "2026-12-25",
        "url": "https://www.viofo.com/pages/christmas-sale-2026",
        "announced": false,
        "evidence": "Christmas Sale: Save Up to $100 on 4K Dash Cams Through Dec 25 — Shop Deals →"
      },
      "evidence": "US/USD page shows “A329WW 3CH”, “Dual Waterproof Cable Length: 15M+15M”, “$549.99”, “Normally ships within 2 business days” and “Add To Cart”. Product .js for “15M+15M” shows “price”:54999, “compare_at_price”:null, “available”:true. Cart.js showed quantity 1, “Christmas Sale: Automatic US$76 Off”, “total_discount”:7600 and “total_price”:47399 in USD. After removal “item_count” was 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku matched the available 15M+15M variant, which shows normal dispatch within two business days and was accepted in the cart. The script quoted the default 8M+8M selection and left the requested variant’s stock unknown.",
      "read_at": "2026-12-23T08:30:44Z"
    }
  ]
}
```
