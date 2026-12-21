# The learning loop's harvest

The page flow asks each of its questions in two ChatGPT chats, too few to tell an open search from a closed one.
For its experiments, the learning loop runs its own harvest (Barry 2026-12-21; experiments H-14 and H-15 in
`../watch.json`, the search change behind them in H-5).

1. **Context.** The review reads `CONTEXT.md` (the change, what works now, how to write candidates and orders), the
   steering notes in `../STEERING.md`, and the week's `leads.md` and `demand.md`.
2. **Targets.** `harvest.py lost` (searches we lost, H-14) and `harvest.py dark` (unseen brands and products, H-15).
3. **Candidates.** `harvest.py draft --exp H-15 --targets <json>` has the worker (research tier) draft questions. The
   agent curates the drafts, writes its own, and adds the keepers with `harvest.py add --file`. Each candidate carries
   `question`, `exp`, `cluster`, `products` (our slugs) and `why_ours`.
4. **Chats.** `harvest.py start --chats 4 --until 22:30` asks every candidate in 4 plain chats, one at a time in the
   Agent Chrome. The chats run detached, in the batch's own worktree (`.claude/worktrees/loopharvest-<batch>`), and
   never while the page flow holds its lock. A stop by the clock or the quota resumes on the next `start`.
5. **Score.** `harvest.py score` judges every search whose chats are done and copies the data back. For each search
   it records:
   - our presence;
   - ChatGPT's own search words;
   - the site kinds in the slots, labelled in `domain-class.json`;
   - the worker judge's count of exact answers and what is missing.

   Output: `<batch>/scores.json` and `report.md`.
6. **Orders.** For each open search the agent keeps, `harvest.py order <qid>` prints a draft `search` order. The agent
   finishes it with the brief `CONTEXT.md` describes and queues it with `tools/pageflow/orders.py add --file`. The
   page flow builds it directly, ahead of its own queue, with its gates still deciding.
7. **Re-check.** At each review, for each experiment, `harvest.py recheck --exp H-14` re-asks the searches of the
   pages built from its orders (3 chats each). Then `harvest.py rescore --exp H-14` writes whether each page is in its
   own search's results to the experiment's `recheck` list in `watch.json`. That is the "in ChatGPT's results"
   measure the experiments' pass bars use.
8. **Close.** `harvest.py close --batch <b>` removes a finished batch's worktree after collecting its data, including
   the footprint lines its chats logged.

Every chat is logged in `growth/evals/footprint.jsonl`, so our own ChatGPT use is never counted as outside traffic.

## Files

| Path | What |
|---|---|
| `CONTEXT.md` | What the review and the drafting worker need to know; sections are quoted into prompts and briefs |
| `domain-class.json` | Site kind per domain (maker, retailer, major_pub, independent, community, reference, other), cached |
| `<batch>/dark.json`, `lost.json` | Targets |
| `<batch>/drafts-<exp>.json`, `no-honest-question.jsonl` | Worker drafts; products with no honest precise question (an H-15 finding) |
| `<batch>/candidates.json` | The searches asked |
| `<batch>/status.json` | Progress of the chats, the stop reason, the worktree, the footprint lines collected |
| `<batch>/scores.json`, `report.md` | Per search: chats, searched words, ours in, kinds, exact answers, verdict, missing, open |
| `growth/evals/runs/<batch>-loopharvest/` | The chats (visibility scan format) |
| `check-<exp>-<day>/`, `growth/evals/runs/check-<exp>-<day>-loopcheck/` | Re-checks |
