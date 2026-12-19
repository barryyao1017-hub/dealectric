# Brand flow: new brands and new clusters, unattended (Barry, 2026-12-19)

Barry, 2026-12-19: "this workflow should autonomously look for new brands and create new clusters"; the domain name
means anything electronics is in scope; "applications can go without my okay. Build the workflow, and we can run it.
And we're going to iterate the workflow based on the results." It is the missing first step of North Star 2 (new
partners → codes → products → pages): finding and applying to programs, and adding clusters, were hand work.

It starts from supply. A category is worth a cluster only when brands that sell it will pay us, so the flow reads who
is on the affiliate networks first and lets the clusters follow.

## One run (`python3.12 tools/brandflow/run.py weekly`)

| Step | What happens | Who |
|---|---|---|
| supply | Every advertiser each network lists, with our status (joined, pending, declined, open) → `supply/<network>.json` | script, Agent Chrome, reads only |
| classify | Which US advertisers are electronics brands, what they sell (category slugs), a typical price → `classified.json`. Advertisers the model does not know are read on the web in a second pass. Each is asked once per 180 days | worker, gather tier |
| propose | Categories outside our clusters with two or more brands → candidate clusters: slugs merged, each brand's US store checked, typical price, demand evidence with sources, three seed prompts → `candidates.json` | worker, research tier |
| gate | Sets each candidate's state (below) | script |
| apply | Standard-terms applications: existing clusters first (proven, adjacent, new), then candidates that passed the gate → `applications.jsonl` | script, Agent Chrome |
| create | A candidate with 3 approved brands becomes a page-flow cluster in `growth/pageflow/clusters.json` (tier `new`), two a week at most | script |
| tag | `clusters` on the `src/links.json` entries of sorted brands, so the page flow finds a program that has no record yet | script |
| report | `runs/<day>.md` and `.json` | script |

Then the routine's agent (`dealectric-brand-flow`, Mondays) reads the report and does what needs judgement: checks the
new clusters and candidates make sense, writes the `links.json` entry for an approval the inbox routine has not
onboarded, nudges old pending applications, commits, pushes and tells Barry what is held for him. From a cluster's
creation on, the existing routines carry it: the page flow builds its map and pages, the inbox onboards codes and
products, the store check keeps them true.

## Gate

A candidate passes when all hold (constants in `tools/brandflow/common.py`; proposed 12-19, to be tuned on results):

- **3 linkable brands** (`MIN_BRANDS`): joined, pending or open to us. A brand with several programs counts once.
- **Typical commission of $5 or more** (`MIN_COMMISSION`): typical price × the brands' median rate.
- **A considered purchase**: shoppers compare models before buying.
- **Demand evidence with a source**: a review roundup, an Amazon best-seller category, forum threads.
- Not an excluded line (`EXCLUDED`: vapes, weapons-adjacent, adult, gambling).

States: `candidate` (fails) → `applying` (passes; its brands are applied to) → `ready` (3 approved, `MIN_APPROVED`) →
`created`. `held` is set by hand in `candidates.json` and the flow never changes it. At most 2 clusters are created in
any 7 days (`MAX_NEW_CLUSTERS_7D`), best commission × approved brands first: every cluster adds daily load to the
store check and research to the page flow.

## What it may do (Barry 12-19) and what stays his

May, unseen: apply to a program on a network we already hold an account on when the terms are the network's or the
advertiser's standard ones; re-apply to a program that declined us when 60 days have passed since our last
application; nudge a pending application; create a cluster that passed the gate.

Held for Barry, always, and listed in the report:
- **Terms beyond the standard ones.** CJ `hasSpecialTerms`, Rakuten `defaultTerms: false`. The script reads the terms,
  the judge tier says whether anything is out of the ordinary (exclusivity, fees, indemnities, minimums), and the
  verdict goes in the report. Nothing held is accepted by the flow.
- Bot checks and CAPTCHAs, tax forms, payout settings, fees, contracts, an account on a platform we are not on.
- Negotiating terms.

Mail to brands follows the inbox rules: `tools/mailsend.py`, sourced addresses only, `pitch.md`
(`growth/inbox/README.md`, memory `code-ask-playbook`).

## Networks

| Network | Read | Apply | Note |
|---|---|---|---|
| CJ | yes | yes | `advertiserSearch.json`; join URL applies at once when there are no special terms |
| Rakuten | yes | yes | `POST /api/search` (cursor), `POST /api/partnerships/<mid>` |
| Awin | **no** | **no** | 12-19: sign-in host `id.awin.com` fails through the US-exit relay (every attempt since 12-12), so the directory could not be explored. Add `pull_awin` (the `notJoined` directory tab; `tools/brandnet.py` has the paging) and `apply_awin` (the join modal, memory `network-apply-mechanics`) once it signs in |
| Impact | **no** | **no** | 12-19: signed out behind a Cloudflare bot check (Barry's step). Marketplace listing and apply still to explore |
| GoAffPro, Partnerize, in-house | no | no | not started |

Adding a network: a `pull_<net>` in `supply.py` returning rows in the common shape, an `apply_<net>` in `apply.py`
with its own standard-terms test, and a line here.

## Files (`growth/brandflow/`)

`supply/<net>.json` the directories as last read · `classified.json` verdict per advertiser · `candidates.json`
candidate clusters with brands, evidence, gate and state · `applications.jsonl` every application attempt ·
`terms/` the text of terms that were held · `runs/<day>.md` reports · `log.jsonl` runs and clusters created.

## By hand

    python3.12 tools/brandflow/run.py weekly --no-apply     # everything but applications
    python3.12 tools/brandflow/apply.py plan                # who would be applied to
    python3.12 tools/brandflow/clusters.py show             # candidates and why each fails or passes
    python3.12 tools/brandflow/classify.py show             # electronics brands by category

Model jobs run on the worker (`.dlx-worker` at the checkout root, `tools/workerjobs/README.md`).

## Not built yet

- Awin and Impact (above): the two networks most of our partners are on.
- Demand from our own data (Amazon sales outside the clusters, MCP queries) as a gate input; today demand is the
  research job's sourced evidence only.
- The brand coverage dashboard (`growth/brands/`, untracked) still has its own brand lists; the flow does not feed it.
- A hold for a created cluster that draws no visits (proposed: 45 days).
