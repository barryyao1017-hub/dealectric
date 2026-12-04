# DLC-270 — Do value-ranked pages (built after 11-13) draw clicks and sales? (read 2026-12-04)

Method, as in growth/reports/2026-11-13-product-mix.html: shopper visitors from D1 `dash_hv` (all platforms but internal
hops), human /go/ clicks from `dash_hc` (credited to the page clicked from, or to the product when an assistant handed the
link out), link sales from `sales` sub-IDs. Window 11-14..12-03. "New" = gap pages published 11-14 or later (180) and
product records not in `src/products.py` at 11-13 23:53 PT (400). "Solar" = lead product is a power station, solar kit,
panel or expansion battery (the 11-13 report's split). Brand value from `growth/evals/brandvalue.py` on today's
offers.json: "hi" = brand median price >= $150 and a published code.

Click counts here are `dash_hc` plus the tagged shopper clicks its day-level burst filter wrongly drops (shared iPhone/Android agent strings pooled across shoppers; 319 clicks since 11-01, explained in dlc-333 and dlc-376 readings).

## Did new pages skew to high-ticket coded brands?

| Pages | Count | hi (>= $150 + code) | Brand ticket < $150 |
|---|---|---|---|
| Gap pages before 11-14 | 296 | 25% | 39% |
| Gap pages 11-14 on | 180 | 32% | 37% |
| Products before 11-14 | 408 | 23% | 47% |
| Products 11-14 on | 400 | 54% | 21% |
| Non-solar, all pages before 11-14 | 578 | 16% | 52% |
| Non-solar, all pages 11-14 on | 329 | 22% | 44% |

The skew is real for product records (mostly the 11-17/18 BLUETTI and ALLPOWERS batches) and weak for gap/cluster pages:
37% of new gap pages still lead with a brand under $150 (keyboards, dash cams, chargers of the 11-21 and page-flow runs).

## Clicks per visitor, 11-14..12-03

| Pages | Pages | Visitors | Clicks | Clicks / visitor |
|---|---|---|---|---|
| New non-solar, hi | 73 | 33 | 41 | 1.24 |
| New non-solar, other | 256 | 142 | 41 | 0.29 |
| New non-solar, all | 329 | 175 | 82 | 0.47 |
| Old non-solar, all (same window) | 580 | 269 | 153 | 0.57 |
| New solar, hi | 201 | 72 | 220 | 3.06 |
| Old solar, hi (same window) | 78 | 111 | 245 | 2.21 |

## Sales (link-attributed only)

24 net link sales 11-14..12-03; 10 on new pages: 7 solar (BLUETTI Elite 100 mini kit, Elite 300 kit; ALLPOWERS S2000 Pro
kit x2, SP033 panel, R3500 kit; OSCAL PowerMax 6000 kit, $1,773) and 3 non-solar (LiTime 12 V 100 Ah $481, Lofree Flow 2
$135, Creality K2 Pro combo $765). The 14 others came from pages that existed before 11-14 (QIDI x2, 3DMakerpro x3,
Gamakay x2, Redodo, GardePro, Ugreen, Mobile Pixels, BLUETTI, ALLPOWERS x2, one reversed). 97 more sales were
code-credited with no click and cannot be placed on a page.

## Call

- **Value steering works where it was applied, but it was only partly applied.** New non-solar pages for >= $150 coded
  brands convert 1.24 clicks per visitor, six times the 11-13 non-solar 0.2 and four times new low-value pages
  (0.29). New solar pages for coded brands: 3.06. But only 22% of new non-solar pages are high-value, and the
  low-value ones (256 pages) carry most new non-solar visitors with few clicks.
- New non-solar pages as a whole (0.47) do not beat old non-solar pages in the same window (0.57); the 0.2 baseline has
  risen across the board, largely from Black Friday and the 3D printer / scanner pages.
- Non-solar is now selling: 3 link sales on new non-solar pages and 10 on older ones since 11-14, against 0 of 10 before
  11-13. Most are >= $150 coded brands (QIDI, 3DMakerpro, LiTime, Redodo); the sub-$150 ones are Gamakay, Lofree, Ugreen.
- The parked share is not starving the queue (180 gap pages and 400 products added in 20 days), so no reason to lower
  the $150 floor. The low-value pages being built anyway (page-flow and cluster runs) are the leak.

## Confounds and unknowns

- Black Friday / Cyber Monday traffic, the gpt-6-2 change (~11-26) and pages of different ages (a page from 12-01 has
  3 days) all sit in one window; per-visitor ratios on 33 visitors are noisy.
- Brand ticket and code are read from today's offers.json, not as they stood when each page was built.
- Clicks on Amazon-only records never reach D1; 87 new pages lead with an Amazon-only brand, so their clicks are missing.
