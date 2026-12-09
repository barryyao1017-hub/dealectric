```json
{
 "items": [
  {
   "slug": "vyncs-basic-4g-plus",
   "page_product": "Vyncs Basic 4G+ on the pricing page: $99.99 yearly plus one-time $45.99 activation fee (Buy Now leads to the checkout flow)",
   "identity": "match",
   "identity_note": "Pricing page card for Vyncs Basic 4G+ (no variant picker); Buy Now opens vyncs.poweredbyagnik.com Checkout with Vyncs Basic 4G+ preselected",
   "price": 99.99,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Ships Same Business Day"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "pricing.aspx: \"$ 99.99* Plus One-time $45.99 activation fee\"; \"No Monthly Fee, 30-Day No-Risk Trial. Ships Same Business Day\"; checkout Shipping Type note: \"Ships same business day for all orders when you place the order before 7pm EST.\" Cart not read: Buy Now goes straight into the checkout flow (I loaded its first step once by curl, entered no details, did not proceed); the store has no separate cart step, so cart_total null.",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "wooting-80he",
   "page_product": "Wooting 80HE, Prebuilt path (pre-assembled with Lekker L60 v2 switches), configurator opened from Configure and order",
   "identity": "match",
   "identity_note": "product page sells the 80HE; the configurator opens on the Pre-assembled/Prebuilt card, which shows Sold out; the Module path was not read (my click did not change the selection)",
   "price": 249.99,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Prebuilt: \"$249.99 Sold out\""
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "product page: \"Price range $249.99 Configure and order\"; \"We ship from the US! State sales tax applies.\"; configurator: \"Pre-assembled ... From $249.99 Sold out Module\"; not carted (sold out)",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "nuphy-air75-he",
   "page_product": "NuPhy Air75 HE, Low-Profile Magnetic Jade Pro switch (default), no add-ons",
   "identity": "match",
   "identity_note": "page opens on Switch - Low-Profile Magnetic Jade Pro, the default choice; the Air75 HE is the item",
   "price": 149.95,
   "list_price": null,
   "cart_total": 127.46,
   "auto_discounts": [
    {
     "label": "Holiday Sale 2026 - Auto Discount 15% OFF",
     "amount": 22.49,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "In stock and ships in 1-2 business days",
    "Shipping calculated at checkout."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "page: \"$149.95 USD SAVE $22 Holiday Sale Discount automatically applied. Ends in 26 Days\"; \"In stock and ships in 1-2 business days\"; cart drawer: \"NuPhy Air75 HE Low-Profile Magnetic Jade Pro / None / None Holiday Sale 2026 - Auto Discount 15% OFF (-$22.49) ... Total price: $127.46 $149.95\"; also a free \"Free NuFolio for Air75 HE\" gift line at $0.00 (struck $29.00) that the cart added; no ship notice on the gift. Note: my first clicks added extra units to the cart by accident; I removed every line and read the one-unit cart after; the cart ended at 0 items. Price 149.95 is the on-page figure; the 15% is in the cart only and the page's SAVE $22 badge is the same amount",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "a2z-ev-stellar-nacs-to-j1772",
   "page_product": "NACS Charger to J1772 Vehicle | AC | 80A | Certified to UL 2252 - CAN/CSA C22.2 | The Stellar Adapter (default variant)",
   "identity": "match",
   "identity_note": "single Default Title variant, selected by default",
   "price": 103.2,
   "list_price": 129.0,
   "cart_total": 103.2,
   "auto_discounts": [
    {
     "label": "Holiday Deals 2026 - 20% off",
     "amount": 25.8,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Ships from our US and Canadian warehouses",
    "No customs or duties"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"Regular price $129.00 USD Sale price $103.20 USD Cyber Week: you save $25.80 USD ... 20% off No code needed Sale price applied automatically at checkout\"; .js variant 42163686113480 price 12900 compare_at null available true; cart.js after add: \"Holiday Deals 2026 - 20% off\" 2580, total 10320; cleared after",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "teslatap-mini-60a",
   "page_product": "TeslaTap MINI 60 AMP (J1772 adapter, 60 A version), page opened on the product",
   "identity": "match",
   "identity_note": "single product on the page (the 80 A version is a separate link, not read)",
   "price": 194.96,
   "list_price": null,
   "cart_total": 194.96,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Availability: In Stock"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "page: \"Availability: In Stock $194.96 Qty Add to Cart\"; cart after add: \"Sub-Total $194.96 CA-Tax $15.60 Total $210.56\" (tax appears in the cart before any address; the cart line itself is $194.96, no discount line); cart emptied after. The page's ADDCASE coupon is a code, not read as automatic",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "lectron-tesla-nacs-to-j1772-48a-older-model",
   "page_product": "Lectron Tesla (NACS) to J1772 EV Adapter | 240V | 48 Amp, Black colour (page opens on Black)",
   "identity": "match",
   "identity_note": "the page opens on the Black variant (White is sold out); the page never says 'older model', so I cannot tell whether this is the older-model listing the slug names",
   "price": 112.99,
   "list_price": 159.99,
   "cart_total": 112.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free shipping · In stock — ready to ship Ships in1-2 days",
    "SHIPS WITHIN 1 - 2 WORKING DAYS"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"Original price $159.99 Current price $112.99 With Free Shipping Save 29%\" and \"Color: Black ... Free shipping · In stock — ready to ship Ships in1-2 days\"; variants.js: Black 11299 available, White 11299 unavailable; cart.js after add: total 11299, no discount lines; \"CODE LEC20 20% off\" is a code, not read as automatic; cart cleared after",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "alorair-sentinel-hdi65s-black-wifi",
   "page_product": "AlorAir Sentinel HDi65S Black Wi-Fi Crawl Space Dehumidifier with Pump (Model Sentinel HDi65S WIFI)",
   "identity": "match",
   "identity_note": "the page sells the Black Wi-Fi HDi65S with no variant picker; the cart added it alongside free and paid add-ons (see evidence)",
   "price": 634.93,
   "list_price": 793.66,
   "cart_total": 634.93,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free shipping (buy box)",
    "Free shipping; Shipping to CA. (cart)"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"$793.66 Original price was: $793.66. $634.93 Current price is: $634.93. 20% Off\"; \"Free shipping\"; \"Special Offer Unlocked\" with an AlorAir 1 Pack MERV-8 filter ($19.99 Free), ALORAIR Accessories Package ($39.99 Free) and TooVem Remote Controller $100.00 -> $50.00 (50% OFF), Total Price $684.93; cart page: HDi65S line $634.93; filter $0.00 and package $0.00 gift lines; TooVem Remote $50.00 line; Subtotal $684.93; \"Your order is protected for $13.69\" shipping protection not counted. Cart cleared after (one clear attempt hung on a dialog; the Remove link cleared the rest)",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "abestorm-guardian-sns90",
   "page_product": "Abestorm 198 PPD Crawl Space Dehumidifier with Pump and Drain Hose | Guardian SNS90 (Default Title, single variant)",
   "identity": "match",
   "identity_note": "single Default Title variant on the page",
   "price": 802.98,
   "list_price": 1147.11,
   "cart_total": 752.98,
   "auto_discounts": [
    {
     "label": "$50 OFF $699+",
     "amount": 50.0,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free Local Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"Sale price $802.98 USD Regular price $1,147.11 SAVE 30%\"; \"Free Local Shipping\"; .js variant 40340961722451 price 80298 compare 114711 available true; cart.js after add: line 80298, discount \"$50 OFF $699+\" 5000, total 75298 (so 752.98 with the $50 off); the opt-in \"Click to Add Your Free Gift\" fan line was left unticked (checkbox false) and not carted; cart cleared after",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "alorair-sentinel-hdi90-built-in-pump",
   "page_product": "AlorAir WiFi 198 PPD Crawl Space Dehumidifier with Condensate Pump | Sentinel HDi90 Wifi | Size for 2600 sq.ft (Default Title)",
   "identity": "match",
   "identity_note": "single Default Title variant; the title names the built-in condensate pump",
   "price": 1279.11,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Sold Out",
    "Local delivery in the US",
    "Notify Me When Available"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"Regular price $1,279.11 Local delivery in the US ... Sold Out ... Notify Me When Available\"; .js: Default Title 127911 available false inventory 0; not carted (sold out)",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "vatrer-vatrer-24v-200ah-heated",
   "page_product": "Vatrer 24V 200Ah Heated Lithium Battery, 1 PACK (page opens on 1 PACK)",
   "identity": "match",
   "identity_note": "the page's variant picker has 1 PACK / 2 PACK / 4 PACK / 10 PACK; 1 PACK is the selected option and the single battery",
   "price": 899.99,
   "list_price": 1999.99,
   "cart_total": 889.99,
   "auto_discounts": [
    {
     "label": "Get $10 off your first order",
     "amount": 10.0,
     "applies_in_cart": true,
     "first_order": true
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free Shipping",
    "Shipping from US Warehouse",
    "Estimated delivery between Dec 11 and Dec 16. Order within ."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"Select options 1 PACK $899.99 $1,999.99 ... Add to cart\"; \"Shipping from US Warehouse ... Estimated delivery between Dec 11 and Dec 16. Order within .\"; .js 43013029527710 price 89999 compare 199999 available true; cart.js: line 89999, \"Get $10 off your first order\" 1000, total 88999 (i.e. 889.99); cleared after",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "redodo-redodo-24v-200ah",
   "page_product": "Redodo 24V 200Ah LiFePO4 Lithium Battery, 1 Pack, Style 24V 200Ah | No Bluetooth (default)",
   "identity": "match",
   "identity_note": "1 Pack is the default selected option; Style 24V 200Ah | No Bluetooth is the default style",
   "price": 889.99,
   "list_price": 1669.99,
   "cart_total": 889.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free Shipping, expected to be delivered on Dec 12 - Dec 16",
    "Only 7 item(s) left in stock!",
    "Free & Fast Delivery in 2-5 Days"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"Free Shipping, expected to be delivered onDec 12 - Dec 16 ... Only 7 item(s) left in stock! ... $889.99 $1,669.99 1 Pack ... Add to cart\"; .js 40128115671130 1 Pack 88999 compare 166999 available true; cart.js after add: line 88999, no discount lines, total 88999; cleared after",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "litime-24v-100ah-bluetooth-low-temp-cut-off",
   "page_product": "LiTime 24V 100Ah Bluetooth Lithium Battery with Low-Temp Cut-Off Protection, 1 Pack 24V 100Ah Bluetooth (variant 45212468576476)",
   "identity": "match",
   "identity_note": "the URL variant is the 1 Pack 24V 100Ah Bluetooth; the page also sells 2 Pack, 3 Pack and a 1 Pack + charger bundle, not read as this item",
   "price": 539.99,
   "list_price": 639.99,
   "cart_total": 539.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "US: Fast & Free Shipping | 2nd Day Delivery Available",
    "Free & Fast Shipping from Local Warehouses",
    "Local Warehouse Free Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"$539.99 $639.99 15 % OFF\" and \"Free & Fast Shipping from Local Warehouses\"; .js variant 45212468576476 \"1 Pack 24V 100Ah Bluetooth\" 53999 compare 63999 available true; cart.js after add: line 53999, no discount lines; cleared after",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "epoch-24v-100ah-heated-bluetooth-b24100a-c",
   "page_product": "24V 100Ah LiFePO4 Battery (2.56kWh), 24V 100Ah marine lithium, heated + Bluetooth, SKU B24100A-C",
   "identity": "match",
   "identity_note": "the page sells the 24V 100Ah heated Bluetooth battery with SKU B24100A-C; Capacity 100Ah is the only size selected",
   "price": 1199.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Out of Stock",
    "Sold out. Get an email when it's back in stock."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "page: \"24V 100Ah battery, IP67. $1,199 USD, out of stock.\"; \"Out of Stock SKU B24100A-C $1,199\"; \"Sold out. Get an email when it's back in stock. Notify me\"; not carted (sold out); the page's \"CHRISTMAS BUNDLE SAVINGS 5% off bundled kits\" banner is for bundles, not this item; .js 404 so no variant JSON",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "ckl-622dp-4",
   "page_product": "CKL 2-Port KVM Switch 2 Monitors DisplayPort 1.4 8K@30Hz 4K@144Hz | 622DP-4 (Default Title)",
   "identity": "match",
   "identity_note": "single Default Title variant",
   "price": 149.99,
   "list_price": null,
   "cart_total": 149.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"SALE PRICE $149.99 ... ADD TO CART\"; .js Default Title 14999 available true; cart.js after add: line 14999, no discount lines, total 14999; cleared after; the page's Shipping heading has no dispatch wording",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "ckl-622dp-5",
   "page_product": "CKL 2 Port KVM Switch Dual Monitor DisplayPort 1.4 8K@60Hz with Emulated EDID 622DP-5 (Default Title)",
   "identity": "match",
   "identity_note": "single Default Title variant",
   "price": 379.0,
   "list_price": null,
   "cart_total": 379.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"SALE PRICE $379.00 ... ADD TO CART\"; .js Default Title 37900 compare null available true; cart.js after add: line 37900, no discount lines, total 37900; cleared after; no dispatch wording on the page beyond a Shipping heading",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "level1techs-1-4-displayport-kvm-dual-monitor-two-computer",
   "page_product": "1.4 Display Port KVM Switch - Dual Monitor - Two Computer (USB Interface: 5 Gigabit (USB 3.2 Gen 1) selected)",
   "identity": "match",
   "identity_note": "the page opens on 'Select USB Interface' with no default; I selected 5 Gigabit (USB 3.2 Gen 1), the only option not marked Sold Out; 10 Gigabit is Sold Out",
   "price": 520.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [
    "International orders suspended",
    "Product out of stock? Sign up for the waiting list on the product page."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "option select: \"5 Gigabit (USB 3.2 Gen 1)\" / \"10 Gigabit (USB 3.2 Gen 2) (Sold Out)\"; after selecting 5 Gigabit the only product price on the page is \"$520.00\" (\"from $520.00\" banner appears before selection); cart not confirmed: Add To Cart clicked twice, /cart still reads \"You have nothing in your shopping cart.\" so cart_total null and availability unclear rather than in_stock; the 'Holiday Merchandise Sale 15%' excludes hardware",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "schumacher-sc1353-wheeled-200-a-engine-start",
   "page_product": "Schumacher Electric Wheeled Automatic 6A Car Battery Charger/200A Engine Start, 40A Boost, 6V/12V, Model SC1353 (Internet # 337814664)",
   "identity": "match",
   "identity_note": "single product page, no variant picker",
   "price": 168.98,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Pickup at San Jose (Ge)",
    "Ship to Store Dec 11 - Dec 16 | 12 ready to ship",
    "Delivery Tomorrow | 12 available | FREE",
    "Add to Cart"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"$ 168 . 98 ... Pickup at San Jose (Ge) Delivering to 95125 ... Ship to Store Dec 11 - Dec 16 | 12 ready to ship FREE ... Delivery Tomorrow | 12 available | FREE ... Add to Cart\"; cart not confirmed: Add to Cart clicked once, /cart then reads \"There's Nothing in Here Yet\", so cart_total null (store may need a store or delivery choice first); the \"Pay $143.98 after $25 OFF\" line is a new-card offer, not automatic",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "schumacher-sc1281l-100-a-engine-start",
   "page_product": "blocked: Summit Racing page not read",
   "identity": "blocked",
   "identity_note": "Summit Racing served an Incapsula block page (bot check) to the browser tab; no product text was readable",
   "price": null,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "blocked",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": null,
   "evidence": "tab text: \"Request unsuccessful. Incapsula incident ID: 2108000620593093231-924413366103707537\" (bot check); not carted; no bot check solved",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "ulanzi-zero-y-travel-tripod",
   "page_product": "Ulanzi Zero Y Lightweight Travel Tripod with Arca-Swiss Ball Head 3028 (Zero Y Lightweight Travel Tripod 3028, selected)",
   "identity": "match",
   "identity_note": "the page opens on Zero Y Lightweight Travel Tripod 3028 (not Kit 1-4)",
   "price": 279.95,
   "list_price": null,
   "cart_total": 223.96,
   "auto_discounts": [
    {
     "label": "Tripod 20%",
     "amount": 55.99,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free Shipping $79+ (VIP $49+)"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "buy box: \"Regular price $279.95\" with the Zero Y Lightweight Travel Tripod 3028 option selected; \"Free Shipping $79+ (VIP $49+)\"; .js variant 45827126657245 27995 available true; cart.js after add: line 27995, \"Tripod 20%\" 5599, total 22396; cleared after",
   "read_at": "2026-12-09T00:41:43Z"
  },
  {
   "slug": "eufy-video-doorbell-e340-plus-smart-display-e10",
   "page_product": "eufy Smart Display E10 + Video Doorbell E340 bundle, Color: White (the variant the page opens on)",
   "identity": "match",
   "identity_note": "the URL redirects to variant 44920338055354 (Color: White); the bundle is the item",
   "price": 419.99,
   "list_price": 599.98,
   "cart_total": 419.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Standard Shipping: Order by 12 PM for: 3-7 Business Days",
    "Next-Day Shipping: Order by 12 PM for: 1-2 Business Days ($19.99; Plus Member only)",
    "Express Shipping: Order by 12 PM for: 1-3 Business Days ($9.99; Plus Member only)",
    "Fast, Free Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "evidence": "page: \"$599.98 $419.99 Save $84.00 with Coupon ... Copy Code\" (WS248214-87A0 is a code, not read as automatic); \"Save $16.79 Extra as Plus Member\" is a membership benefit, not automatic; cart drawer: \"eufy Smart Display E10 + Video Doorbell E340 | Color:White | $419.99 | Shipping Calculated at checkout | Total: $419.99\"; cart emptied after (two adds happened, both removed)",
   "read_at": "2026-12-09T00:41:43Z"
  }
 ]
}
```
