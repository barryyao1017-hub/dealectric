# Rival records: find a US page where each product can be bought

Dealectric's comparison tables name rival products. Each has a record that the daily store check reads at its url for
price and stock. For the products in your list, that url has nothing to buy: a spec page, a help article, a dealer
locator, a 404, a blocked store, or another product. (Barry 12-07: every rival record must be buyable or marked "no
store".) Your list is a JSON file of {slug, product, variant, url (the current, unbuyable one), found (what today's
reader saw there)}.

## For every product
1. Find a US page where this exact product (model, size, variant, pack, kit) can be bought new today:
   - the maker's own US store first (often a different host: QNAP → qnap.com shop or its official store, Synology →
     its store, Jackery → jackery.com/products/...);
   - else a major US retailer that sells it itself: B&H Photo, Newegg, Adorama, Best Buy, Walmart (sold by Walmart),
     Target, Home Depot, Lowe's, REI, Micro Center;
   - Amazon only as a last resort, and never open amazon.com: if a search result shows the product's Amazon listing,
     give its amazon.com/dp/<ASIN> url and set where "amazon".
   Search with a search engine in a background tab (https://duckduckgo.com/html/?q=...) or the store's own search.
2. Open the page you found and read it as the reader brief (`<repo>/growth/storecheck/reader-brief.md`) says: the
   rendered page and `<path>.js` on Shopify stores, the US view, the buy box. Confirm it is this exact product and
   that it can be put in a cart (do not add it unless you need to; never check out, log in or type a code). Its reading
   rules apply in full: background tabs, one at a time, close every tab, never solve a bot check.
3. If there is nowhere to buy it new in the US: give no_store_why, short and factual: "discontinued; no US store lists
   it new", "sold only through dealers (QNAP where-to-buy lists resellers, none with a price)", "a service bought in the
   app, not a product", "only at Best Buy, which blocks our reader", "a vehicle option, not sold separately".

## Output
Write your results file: ONE ```json block:
{"items": [{"slug": <copied exactly>, "url": <the buyable page, with ?variant=<id> on Shopify when the product is a
variant> or null, "where": "maker" | "<retailer name>" | "amazon" | null, "page_product": "<what the page sells,
variant selected>", "identity": "match" | "different_variant" | "different_product" | null, "price": <USD, to the cent>,
"usd_us_store": true/false, "availability": "in_stock" | "ships_later" | "preorder" | "sold_out" | "unclear",
"no_store_why": null or "...", "evidence": "<quotes: the price and buy button, where>", "read_at": "<UTC time>"}]}
A sold-out product at its own store page still counts as buyable there (the store check tracks when it comes back).
