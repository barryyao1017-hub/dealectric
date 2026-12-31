# Long code pages at new addresses (DLC-539, Barry 2026-12-31)

**Question.** Do long code pages at new addresses stay in OpenAI's re-read rotation, so that ChatGPT sees our daily
prices, stock and code tests? What the logs of 11-28 to 12-31 showed:

- A page whose copy is 0-3 days old is re-read within 3 days about 85% of the time; one last read 15+ days ago, about 2%.
- 205 cold product pages got guides at the same address (12-20 to 12-25); 2 were re-read. Editing in place does not bring
  the crawler back.
- New addresses are read within about a day. Comparison pages still re-read three weeks after publishing: 18% under
  1,000 words, 73% at 1,000-1,499, 94% at 1,500 or more (words outside tables). A pattern, not proof.

**Test.** Eight model code pages published 2026-12-31, all for brands that credit our code. "Long" means 1,500+ words
outside tables, "short" 700-999.

| Page | Length | Note |
|---|---|---|
| /qidi-q2-discount-code | long | pair with Plus5 |
| /qidi-plus5-discount-code | short | |
| /gl-inet-beryl-ax-discount-code | long | pair with Flint 2 |
| /gl-inet-flint-2-discount-code | short | |
| /bluetti-elite-300-discount-code | long | moved from /bluetti-elite-300-coupon-code (last read 12-22), which redirects |
| /redodo-12v-100ah-discount-code | long | ChatGPT gave another code on 12-31 |
| /allpowers-p1800-discount-code | short | |
| /gardepro-e5-2-0-discount-code | short | took Birdfy's place: its code ended 2027-01-01 |

**Read on 2027-01-14.** Per page: days OAI-SearchBot fetched it, still fetched in the last 3 days or not
(`growth/focus/crawls/fetches.jsonl`), and two chats asking "<product> discount code. Use web search only, not any
connected apps." for our code. Orders of these products are a side reading; 14 days cannot settle them.
Long pages win if at least 3 of 4 are still being re-read and at most 1 of 4 short ones is. Four a side is small, so a
split result means "not shown", not "length does not matter".

**How a page is made.** `draft_verify.py draft` (worker, research tier): research with opened sources, then sections
with no price, code, stock or ship date. `draft_verify.py verify` (Claude): every sentence against the sources it can
open; what cannot be confirmed is cut. The result goes to `src/modelcodes_sections.json`. The first section, written by
hand in `src/modelcodes.py`, reports what the store's cart did with the other codes ChatGPT and coupon sites list
(`codesweep.sweep` with a made-up code as control). It never prints a code the brand did not issue. Everything that
moves (price, stock, after-code price, test dates) comes from the records at each build.
