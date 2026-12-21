# Index shift check, 2026-12-21

Did ChatGPT's search results move away from small independent review sites around 12-17?

- `app/` + `baseline.json`: 40 page-flow harvest queries from 12-10..16 (natural chats), re-run pinned on 12-21.
- `pinned-now/` + `pinned-then.json`: 66 pinned chats from 11-01..11-22, re-run with the identical prompt on 12-21 (the clean comparison).
- `api/`: the 30 queries of runs/2026-10-30-queryreplay replayed on the Responses API web_search (gpt-6-luna), 3 reps.
- `domain-class.json`: each result domain labelled maker / retailer / major_pub / independent / community / reference / other (worker gather tier, model knowledge, no browsing).
- Scripts: app_rerun.py, pin_rerun.py, api_rerun.py, classify.py, analyze.py. Numbers: results.txt.

Finding (pinned vs pinned, 66 queries): independent 50% -> 23% of results (51 queries down, 8 up); major publications 12% -> 8%;
reference (papers, government, PDF manuals, file hosts) 2% -> 25% (56 up, 1 down); makers 19% -> 25%; retailers 10% -> 13%;
results per search 21 -> 32; dealectric.com present 25/66 -> 13/66. The API showed no such shift (independent 27% -> 34%, Oct 30 vs 12-21).

This run is the evidence and the re-test for LEARNINGS.md L-15. To re-test (one chat at a time, Agent Chrome, ~66 chats):
`python3.12 pin_rerun.py pinned-<YYYY-MM-DD>`, then `python3.12 classify.py` (labels new domains), then `python3.12 analyze.py pinned-<YYYY-MM-DD>`.
