# Product guides (DLC-475)

**Why (Barry, 2026-12-20).** OpenAI's crawler re-reads our pages in proportion to how much original text they carry:
of pages it read before 12-06, it re-read 4% of those with ≤150 original words, 29–33% at 601–1,000 and 88% above
1,000. That held for product and comparison pages alike, and no product page had over 1,000 original words. So its
copies of our product pages were weeks old: for the best sellers they lacked our current exclusive codes (QIDI
DEALCTRIC5, GL.iNet DEALECTRIC10, GardePro DEALECTRIC15, Enabot DEALECTRIC6, EVDANCE DEALECTRIC25) or still named a
code that does not pay us (BLUETTI AFF5OFF). This tests whether a researched guide of 1,000+ original words gets a
product page re-read.

**The test.** Eight product pages that sold and whose stored copy is out of date got a guide on 2026-12-20:
bluetti-ac180-200w-solar-kit, qidi-plus5, glinet-beryl-ax-gl-mt3000, 3dmakerpro-mole-3d-scanner,
gardepro-e5-2-0-non-cellular, enabot-ebo-air-2-plus, evdance-level-2-nema-10-30-24a-j1772, bluetti-elite-100-mini.
Comparison pages, left as they are: qidi-q2, evdance-level-2-nema-14-30-24a-j1772, enabot-ebo-air-2. Read on 2027-01-03
(14 days): OAI-SearchBot re-reads per page from growth/focus/crawls/fetches.jsonl (refresh with storedcopy's
refresh_crawls). Success: at least 60% of the guided pages re-read, clearly more than the comparison pages. Also watch
those products' sales, which 14 days cannot settle.

**How each guide was made** (files in `growth/productguides/2026-12-20/<slug>/`):
1. `research.json`: the worker (research tier, Codex Sol) researched the product with web access: independent
   measurements, owner reports, compatibility and setup, box and warranty, rivals, shopper questions. Every finding has
   its URL and read date; no prices or codes. Leads came from the research library.
2. `guide.json`: the worker drafted 4–7 sections (1,100–1,600 words) from the research only, attributed in the text.
3. `verify.json`: Claude (Fable) checked every sentence against the sources it opened. Sources it could not open
   (Reddit, RTINGS, rate-limited stores) were fetched in the Agent Chrome and re-judged against that text; claims
   that still could not be read were cut.
4. `final.json`: the worker (judge tier) applied every fix, cutting anything unconfirmed. Inserted into the record by
   hand and built; the build refuses a guide that names a price, code, stock, sale or ship date.

The store check's page step rereads a guide like the rest of the record's prose when the product's facts move.
