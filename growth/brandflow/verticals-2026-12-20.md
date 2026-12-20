# Beyond electronics: four verticals (Barry, 2026-12-20)

Barry 12-20: scope e-bikes, home fitness, standing desks and chairs, outdoor cooking and overlanding; "start by applying
to affiliate programs". This page holds the scope, the applications, and what is held. Brand research is from four
web-research passes on 12-20. Where a rate came from a third-party directory it is unverified; network listings are
the source of truth once we can read them.

## Why these four

The same five conditions that make our electronics pages earn hold in all four (LEARNINGS.md L-2, L-4, L-10): brands
selling from their own US stores on a network, codes the brands can issue, numeric breakpoints for numbered pages,
orders of $300 or more, and prices, stock and codes that move often enough for a daily check to matter.

## Pilot clusters (one per vertical first, numbered pages per L-4)

| Cluster | Breakpoints for numbered pages | Brands approved / applied 12-20 | Main blocker |
|---|---|---|---|
| `ebike` | price under $1,000 / $1,500 / $2,000; battery 500 / 720 / 960+ Wh; range 40 / 60 / 80 mi; payload 300 / 350 / 400 lb; class 2 vs 3 | **Himiway, Tenways approved (Awin, already in records)**; Addmotor (CJ), Specialized, Cannondale (Rakuten) pending | Impact: Lectric, Velotric, Heybike, Mokwheel, Super73 |
| `office-chair`, then `standing-desk` | chair capacity 250 / 300 / 350+ lb, under $300 / $500 / $1,000; desk height range by user height, lift 200 / 300+ lb, width 48 / 60 / 72 in | Branch, Steelcase, AndaSeat, LiberNovo, Skutchi (CJ) pending | Impact: Uplift, FlexiSpot, Vari, Humanscale, X-Chair, Hbada, Sihoo, Eureka |
| `home-gym` (adjustable dumbbells, racks), then `walking-pad` | dumbbells 50 / 70 / 90 lb; rack load 700 / 1,000 lb, height vs 8 ft ceiling; walking pad 3.8 vs 6 mph, 265 / 300 lb | Core Home Fitness, Total Gym, X3 (CJ), Marcy Pro (Rakuten) pending | Impact: Titan, Bowflex, Horizon, WalkingPad, Bells of Steel, Echelon; REP, Rogue and Force USA run their own portals |
| `outdoor-cooking` (pellet grills, pizza ovens, fire pits), `rooftop-tent` | grill area 450 / 700 / 1,000 sq in; pizza 12 vs 16 in; fire pit 15 / 19 / 24 / 30 in; tent sleeps 2 / 3 / 4 vs roof load | TOPOAK (CJ + Awin), TIKI (CJ), Monument Grills (Awin) pending | Impact: Recteq, Solo Stove, Blackstone, Z Grills, Grilla, Pit Boss, Weber; AvantLink: Breeo, iKamper, Roofnest, Camp Chef |

A cluster is created (in `growth/pageflow/clusters.json`, tier `new`) once 3 of its brands are approved, as the brand
flow does. The brand flow's gate counts only CJ and Rakuten supply, so these clusters are created by hand until it
reads Awin and Impact. Pages follow the usual flow; code asks go out on approval (code-ask playbook): own codes are
where the money is (L-2), and only Hbada, Sihoo, Titan, WalkingPad and Mokwheel say they issue affiliate codes.

## Applications 12-20 (ledger: `applications.jsonl`)

- **Applied, pending (15):** CJ Steelcase, Core Home Fitness, Total Gym, X3, TOPOAK Overland, TIKI, Branch, AndaSeat,
  LiberNovo, Skutchi Designs; Rakuten Marcy Pro, Specialized, Cannondale; Awin TopOak Overland, Monument Grills.
- **Already approved:** Awin Himiway, Tenways (US).
- **Held on terms, Barry's call** (judge verdicts in the ledger; texts in `terms/`):
  - Herman Miller (CJ): no disparagement ever, no linking to look-alike designs, uncapped indemnity, perpetual
    confidentiality. Blocks honest comparisons.
  - Secretlab (CJ): no negative portrayal during and 12 months after, no AI-generated product depictions, perpetual
    feedback licence; 7-day cookie, no affiliate codes.
  - Ooni US (Awin): excludes affiliates in 22 states plus DC, bans all coupons including in editorial content.
  - Gozney US (Awin): bans AI-generated content "in any capacity", requires a click every 60 days.
  - Concept2 US (Awin): content submitted before publication; detailed wording rules.
  - UREVO (Awin): bans comparisons that diminish UREVO, uncapped indemnity, custom content needs approval.
- **Not eligible:** Autonomous (Rakuten): "must have visits greater than 500", "country is excluded: US".

## Impact, 12-20 (after Barry cleared the Cloudflare check and signed in)

Each brand's Contract Terms (the link in the Apply dialog) were read before applying: the plain Impact template
(payout, schedule, last click, reversal, the Master Program Agreement) applied at once; anything with added clauses
went to the judge. Every applied brand's terms were checked against its own listed payout.

- **Approved at once:** Sihoo US Store (says it issues affiliate codes).
- **Pending (24):** e-bike Velotric, Lectric, Heybike, Mokwheel, Super73, Juiced, Hiboy US, JasionBike; home gym
  Titan Fitness, BowFlex, WalkingPad, Hydrow, Bells of Steel, Peloton, Merachfit; desks and chairs UPLIFT Desk, Vari,
  X-Chair, HBADA US; outdoor recteq, Solo Stove, Z Grills, Weber, Grilla Grills.
- **Declined at once:** FlexiSpot.
- **Held on terms:** Ergatta (non-disparagement, removal on demand).
- **Not applied, retry (8):** Blackstone, engwe-bikes.com, Horizon Fitness, Echelon, Sunny Health & Fitness,
  Humanscale, Eureka Ergonomic, TOPOAK (already applied on CJ and Awin). Their terms tabs were not read reliably:
  another process was opening Impact contract tabs at the same time, and the payout check held every mismatch.
- **recteq** was applied on a read that captured another tab; its real contract, read after, is the template plus
  payout rules (5% on grills, 1% for existing customers, nothing under $400 or via coupon sites): ordinary.

Mechanics: search `GET /secure/nositemesh/market/campaign/newAll.ihtml?joinState=all&q=<name>&...&pageSize=N`
(JSON; `_modalProperty.id/state`, `rowActionsCol_[0].url` is the `openApplyModal(...)` call); the terms open as a
new tab `/secure/mediapartner/directory/insertionorder/marketplace-bulk-apply-flow.ihtml`; an applied brand drops out
of `joinState=all` and reads `PENDING_CAMPAIGN_APPROVAL` in the `pending` list. Script: not yet in tools/brandflow.

## What blocks the rest

- **Impact retries (8 above).** Run one at a time with nothing else opening Impact tabs.
- **AvantLink** declined us 11-30; the 60-day re-apply opens 2027-01-29 (Aventon, Breeo, iKamper, Roofnest, Camp Chef,
  Sole).
- **Brand-run portals** (new platform accounts, Barry's yes): Ride1Up (TUNE, PayPal $500 minimum), REP Fitness
  (Superfiliate), Rogue (Post Affiliate Pro), Force USA (Everflow), Apollo and Sunny (UpPromote; our marketplace login
  fails in the vault).
- **No program:** Traeger (left Impact 8/2026), Rad Power (bankrupt), PowerBlock, Green Mountain, Masterbuilt,
  Kamado Joe.
