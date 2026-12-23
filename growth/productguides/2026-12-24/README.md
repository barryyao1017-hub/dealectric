# Guide test, wave 3 (Barry 2026-12-24: "do 100 more", never-sold pages only)

Same question and method as `../2026-12-22/README.md` (waves 1 and 2, 100 pairs). `pairs-wave3.json` was fixed before
any wave-3 guide was written: 100 more pairs from never-sold, in-stock product pages (no kits or bundles), read by
OAI-SearchBot on at most one day since 11-24. The strict pool of waves 1-2 had only ~32 pairs left, so pages first
crawled up to 12-10 are allowed (before: 11-22); a pair never mixes a page first crawled before 11-22 with a newer one.
Pairs within category, same program type, ChatGPT-User opens within 2, closest page length; up to 6 pairs per
category; coin flip `random.Random(20261224)`. Selection code: `pickpairs.py`.

Balance: median page words 429 guided / 429 unguided; ChatGPT-User opens since 11-24 50 / 47; 79 newer pages in each
arm; 4 Amazon pairs. Models as before (Codex Sol 6.2 for everything, Codex Astra 6.3 re-checks 20 random guides,
Claude Opus 5.6 only if Codex is out). Read 14 and 28 days after go-live, pooled with waves 1-2 by pair, and also
reported apart (newer pages may be crawled differently).
