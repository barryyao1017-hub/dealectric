---
name: brand-flow
description: How Dealectric finds new brands on the affiliate networks, applies to their programs without asking Barry, and creates new clusters for the page flow (tools/brandflow, growth/brandflow). Use when running or debugging the brand flow routine, reading its report, candidates or applications, deciding whether a category is worth a cluster, applying to a program, adding a network reader, or changing the gate or the limits on what it may accept.
---

# Brand flow

Written up in `growth/brandflow/README.md`. Read it before acting. In short:

- **Supply first.** A cluster is created only when brands that sell the category run programs we can join. The flow
  reads the network directories (`supply.py`), sorts advertisers into electronics brands and what they sell
  (`classify.py`, worker gather tier), and groups the categories we do not cover into candidates (`clusters.py
  propose`, worker research tier).
- **The gate decides, not a hunch**: 3 linkable brands, about $5 commission on a typical sale, a considered purchase,
  demand evidence with a source. A candidate becomes a cluster at 3 approved brands, two clusters a week at most.
  Change the constants in `tools/brandflow/common.py` and the README together, with Barry.
- **Applications go out unseen (Barry 12-19) only on standard terms.** Special or custom terms are read, judged and
  listed for Barry; never accept them, pass a bot check, pay a fee, fill a tax form or open an account on a new
  platform. Every attempt is a line in `growth/brandflow/applications.jsonl`.
- **Creating a cluster is a small write**: an entry in `growth/pageflow/clusters.json` (tier `new`) and `clusters` on
  the brands' `src/links.json` entries. The page flow builds the map and pages from there (skill `page-flow`); the
  inbox routine onboards approvals and codes.
- **Approval to code (Barry 2026-12-20)**: `tools/brandflow/approvals.py --pull` reads every network's joined list and
  stages each program (code to onboard, onboard, ask, follow up, in thread, waiting, has code, skipped). The daily
  inbox works it with no cap and sends the code ask in the run that onboards; a brand with no sourced address on
  Impact is asked by Impact message (`tools/impactmsg.py send`, plain text, one chat message per paragraph). A brand
  that says no goes in `growth/brandflow/pipeline_skip.json`.
- **The script stage never commits.** The routine commits `growth/brandflow/`, `growth/pageflow/clusters.json` and
  `src/links.json`. When `src/links.json` changed, build under the repo lock and commit `docs/` and `worker/src/` with it.
- Browser work is in minimized background windows of the Agent Chrome (`codesweep.Tab`); sign-ins through agent-vault.
- Awin and Impact are applied to when the terms judge finds the program's own terms ordinary (Barry 12-20); held ones
  go to Barry with the flags. While the US-exit relay is on, both sign in through a relay-bypass browser context
  (README "Sign-ins and the relay"); never change the relay for it.