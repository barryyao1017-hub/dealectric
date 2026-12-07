# Rival products: find the exact item's Amazon US listing

Dealectric's comparison tables show rival products. Barry (12-07): a rival row links the exact same item on Amazon US
through our Associates tag when Amazon sells it; otherwise the seller's own page. Your list is a JSON file of
{slug, product, variant, url (the seller's page that sells it), price (the seller's price)}. For each, find the ASIN of
the Amazon US listing of the exact same item.

## Rules
- Never open amazon.com (it blocks readers). Search with a search engine in a BACKGROUND tab of the agent's Chrome:
  `https://html.duckduckgo.com/html/?q=<brand> <model> amazon.com` (try the model number alone too), and read the
  result titles and URLs. An Amazon listing URL holds the ASIN: `/dp/B0XXXXXXXX` or `/gp/product/B0XXXXXXXX`
  (10 characters, usually starting B0). Ignore amazon.ca / .co.uk / .de and other countries.
- The exact item: same model number, same capacity/size/wattage, same pack count, same kit contents (a station alone is
  not the station + panel kit; a 2-pack is not a single). A colour variant of the same model counts. If the result
  title does not let you tell, give it with exact "unsure".
- Use the reading helper as the reader brief shows (`<repo>/tools/codesweep.py`, `C.Tab(url)`, `t.eval(...)`,
  `t.close()`); one tab at a time, close every tab, never solve a bot check. Read nothing else in <repo>.

## Output
Write your results file: ONE ```json block:
{"items": [{"slug": <copied exactly>, "asin": "B0..." or null, "exact": "yes" | "unsure" | "no",
"amazon_title": "<the result's title as shown>", "why": "<what matched or differed>"}]}
