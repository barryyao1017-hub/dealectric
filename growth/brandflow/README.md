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
onboarded, nudges old pending applications, commits, pushes and tells Barry what is held for him.

**From approval to code (since 2026-12-20, Barry).** An approval no longer waits for an email. The daily inbox routine
runs `tools/brandflow/approvals.py --pull`, which reads the joined lists on all four networks and puts every joined
program in one stage: code to onboard, onboard (no `links.json` entry), ask (no Dealectric code, never asked), follow
up (7 days after the last touch, 30 after the second follow-up), in thread, waiting, has code, skipped
(`pipeline_skip.json`, with the reason). The inbox works the list with no cap, onboards, and sends the code ask the same
run: mail to a sourced address, or an Impact message (`tools/impactmsg.py`) when the brand lists none. This report
shows the same pipeline (`pipeline.json`). Since 2026-12-25 has code is not the end: a brand that holds a code moves to
`renew` (a Dealectric code ends within 21 days and no renewal mail went out in the last 10), `match_follow_up` (a match
request 7+ days old with no reply and no later send) or `needs_records` (a linked program with 0 own records; the inbox
queues a page-flow order or writes a skip line), and the inbox works those three lists every run
(`growth/inbox/README.md`, step 4). From a cluster's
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
| Awin | yes | yes, when the terms judge finds the program's terms ordinary (Barry 12-20) | `merchant-directory/xhr-directory/` with US and eight electronics sectors as GET parameters; each brand's website and description from its profile page (new brands only). The endpoint saves its parameters as the account's directory filter, so the pull puts the earlier filter back. Join modal: promotional space dealectric.com, a one-line note (`apply.NOTE`), "accepted" ticked |
| Impact | yes | yes, when the terms judge finds the brand's contract ordinary (Barry 12-20); clicking Apply accepts the contract | Marketplace listing `market/campaign/newAll.ihtml` (US, categories 39,38,40,42, table id `t4892`), in a relay-bypass context. Contract read at `marketplace-bulk-apply-flow.ihtml?c=<eid>`; `PRE_QUALIFIED` brands approve at once |
| GoAffPro, Partnerize, in-house | no | no | not started. Their `links.json` programs are in the pipeline since 12-25, only as `has_code`, `renew`, `match_follow_up` or `needs_records`, never as ask or follow up (portal-form asks are in no log, so a blind ask could repeat one) |

Adding a network: a `pull_<net>` in `supply.py` returning rows in the common shape, an `apply_<net>` in `apply.py`
with its own standard-terms test, and a line here.

## Sign-ins and the relay (Japan trip, until the relay is removed)

The Agent Chrome sends everything through the US-exit relay (`tools/usproxy`). Two hosts fail that way: `id.awin.com`
never answers through it, and `app.impact.com` puts a Cloudflare bot check in front of a proxy address. Neither needs
the relay changed (Barry 12-20: the store check uses it and must not be disturbed):

- A browser context with its own proxy rule does it: `Target.createBrowserContext(proxyServer=<relay>,
  proxyBypassList=<hosts>)`. `supply.bypass_tab` does this for Impact on every pull, copying the impact.com cookies in
  from the main profile and back out, and is an ordinary tab once the relay is off.
- **Awin sign-in:** open `https://ui.awin.com/idp/us/` in a context with `proxyBypassList="id.awin.com"`, agent-vault
  `login` (awin.com), then copy the awin.com cookies to the main profile (`supply._copy_cookies("awin", ctx, None)`).
  `ui.awin.com` itself works through the relay, so reads need no bypass.
- **Impact sign-in:** in a context with `IMPACT_HOSTS` bypassed, copy the main profile's google.com cookies in, open
  `app.impact.com/login.user`, "Sign in with Google", choose barrryyao@gmail.com, Continue; then copy the impact.com
  cookies to the main profile.
- A bot check that still shows off the proxy is Barry's.

## Open with Barry

- **Awin and Impact (decided, Barry 2026-12-20):** apply when the judge finds the terms ordinary; hold the rest for
  Barry with the judge's flags. Verdicts are cached per distinct text (`terms/verdicts.json`), since most programs reuse
  one template with only the name changed. Short Awin terms pages (a commission note) count as Awin's own terms.
- Whether home appliances (blenders, air purifiers) count as electronics.

## Files (`growth/brandflow/`)

`supply/<net>.json` the directories as last read · `classified.json` verdict per advertiser · `candidates.json`
candidate clusters with brands, evidence, gate and state · `applications.jsonl` every application attempt ·
`terms/` the text of terms that were held · `runs/<day>.md` reports · `log.jsonl` runs and clusters created ·
`pipeline.json` the approval-to-code stage of every joined program · `pipeline_skip.json` programs left alone, why.

## By hand

    python3.12 tools/brandflow/run.py weekly --no-apply     # everything but applications
    python3.12 tools/brandflow/apply.py plan                # who would be applied to
    python3.12 tools/brandflow/clusters.py show             # candidates and why each fails or passes
    python3.12 tools/brandflow/classify.py show             # electronics brands by category
    python3.12 tools/brandflow/approvals.py [--pull]        # approval-to-code pipeline: onboard, ask, follow up

Model jobs run on the worker (`.dlx-worker` at the checkout root, `tools/workerjobs/README.md`).

## Not built yet

- Demand from our own data (Amazon sales outside the clusters, MCP queries) as a gate input; today demand is the
  research job's sourced evidence only.
- The brand coverage dashboard (`growth/brands/`, untracked) still has its own brand lists; the flow does not feed it.
- A hold for a created cluster that draws no visits (proposed: 45 days).
