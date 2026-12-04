# Network dashboards, inbox and code-leak reading — 2026-12-04

Read-only. Agent Chrome (CDP 9222), signed in through agent-vault (Rakuten, Awin); Gmail connector (reads
barrryyao@gmail.com). Nothing applied, accepted, sent or changed on any account. Only repo edit: 30 entries added to
`growth/brands/programs.json` (item 7).

## 1. DLC-300 (1b) — Anker SOLIX Rakuten offer, pending approvals

- **The offer was extended, not ended.** `/api/partnerships/53552` (site 613226): offer 2103603 "Baseline 5%",
  type public-baseline, 5% min and max, start 2026-08-20, **end 2027-03-12** (was 2026-11-30). Our links keep paying 5%.
- Partnership active since 2026-11-05. Advertiser policy: coupons "provideCustomCouponCode": true, "publicUseAllowed":
  false (Anker SOLIX issues custom codes to publishers; contact on the profile is Elaine Wang, anker.solix@anker.com).
  Available in US and CA. `lastTransactionProcessed` 2026-12-04 08:50Z (their feed is live).
- **No new Rakuten approvals.** Active: Anker SOLIX only. Pending 18, unchanged since 11-17: US 5 (Anker Innovations
  43469, Cobra Electronics US 53731, CPO Power Tools 50212, GEARit 47227, Sony Electronics USA 54328) plus 13 UK/EU
  (Teufel x9, Panasonic UK, Roberts Radio, Technics EU, Technics UK). Temp-decline: Mous (US) 54153, Sennheiser 42592.
  Rakuten's notification feed (`/api/notifications`) is empty.

## 2. DLC-397 — Rakuten's own click count for Anker SOLIX

Source: publisher dashboard → Reports → "Revenue Report by Day" (reporting UI at rapi.rakutenmarketing.com), US
network, transaction date, GMT. Anker SOLIX is our only active advertiser; a by-advertiser run for 11-22..12-03 returns
one row: **Anker SOLIX 53552, 229 clicks, 0 orders, $0 sales, $0 commission.** No test click was made.

| Day (GMT) | Rakuten clicks | D1 `/go/` redirects, all (bot_like any) | D1 redirects, bot_like=0 |
|---|---|---|---|
| 11-22 | 5 | 12 | 3 |
| 11-23 | 11 | 13 | 4 |
| 11-24 | 19 | 19 | 4 |
| 11-25 | 8 | 14 | 1 |
| 11-26 | 2 | 4 | 2 |
| 11-27 | 16 | 19 | 5 |
| 11-28 | 55 | 26 | 9 |
| 11-29 | 48 | 51 | 15 |
| 11-30 | 28 | 55 | 3 |
| 12-01 | 17 | 46 | 3 |
| 12-02 | 7 | 8 | 0 |
| 12-03 | 13 | 23 | 10 |
| **Total** | **229** | **290** | **59** |

D1: `clicks` where slug LIKE 'anker-solix%' and kind='redirect', grouped by substr(ts,1,10) (UTC). The shopper
figure here is raw bot_like=0, wider than `dash_hc`'s 30 in `dlc-397-anker-solix-rakuten.md` (same folder).

Rakuten clicks 11-01..12-04 (whole month): 11-07 10, 11-09 1, 11-11 5, 11-12 7, 11-13 2, 11-14 6, 11-15 3, 11-16 4,
11-17 6, 11-18 7, 11-19 2, 11-20 24, 11-21 4, then the table, 12-04 11 (part day). Zero orders on every day.

**Read:** Rakuten is receiving our click hops (its daily counts follow D1's all-redirect counts, bots included, not the
shopper subset), so the tracking chain /go/ → click.linksynergy.com works and the gap is orders, not lost clicks. One
day doesn't fit: 11-28 Rakuten 55 vs D1 26 (more at Rakuten than we sent; something other than our Worker hit our
linksynergy links that day, or a day-boundary shift). Whether `u1` arrives can only be seen on an order (the reporting
columns put member ID under transaction details), so it stays unverified without a test click or a sale.

## 3. DLC-381 — Awin Link status of the three offline programs

Signed-in profile pages, `ui.awin.com/awin/affiliate/3120687/merchant-profile/<mid>`, no tracking links clicked:

| Program | mid | Link status 12-04 | Our relationship |
|---|---|---|---|
| ARCCAPTAIN | 41632 | **Online** | Joined |
| Spytec GPS | 74072 | **Online** | Joined |
| Syncwire | 97563 | **Offline** | Joined |

ARCCAPTAIN and Spytec are back: their `"offline": "2026-11-29"` flags in `src/links.json` can come off (rebuild, deploy)
once someone confirms one tracked link lands on the store. Syncwire stays flagged.

## 4. DLC-133 — leak check for our exclusive codes

**No leak of any exclusive code.** Codes checked: DEALECTRIC (BLUETTI), DEALECTRIC10 (ALLPOWERS, K&F Concept, Eonon),
DEALCTRIC5 (QIDI), DEALECTRIC18 (ESR), DLECT / DLECT10 (Redodo), DEALECTRIC5 (Nature's Generator), MO15 (3DMakerpro).
Pattern searched in each page's full text: DEALECT, DLECT, DEALCTRIC, ECTRIC18, MO15.

- Web search (each code in quotes, alone and with the brand): no coupon-site, forum or brand-banner listing for any
  DEALECTRIC* / DLECT* / DEALCTRIC5 code.
- **Wethrift** (prints codes in full), Agent Chrome: `wethrift.com/codes/<domain>` for bluettipower.com,
  iallpowers.com, kentfaith.com, eonon.com, qidi3d.com, esrtech.com, redodopower.com, naturesgenerator.com,
  3dmakerpro.com: all nine read, none lists our codes.
- **Honey** (full codes; WebFetch): bluetti-power, bluetti-ca, allpowers, k-and-f-concept, eonon, qidi-tech,
  redodo-power, natures-generator: none of ours. No ESR page found. 3dmakerpro: lists **MO15** ($15 off), see below.
- **SimplyCodes** (partial, reveal clicks), Agent Chrome `/store/<domain>`: read for all brands except 3DMakerpro (no
  page); none of ours in the page text.
- **RetailMeNot** (partial), `/view/<domain>`: read for BLUETTI, ALLPOWERS, K&F, Eonon, ESR, 3DMakerpro; no store
  page for QIDI, Redodo, Nature's Generator; none of ours.
- **CouponFollow** (partial): page only for BLUETTI (none of ours; partial code endings don't match ours); "Page not
  found" for the other eight domains.
- Also seen: DealDrop ESR page and ESR's own coupon page (FLC20, FLC25): none of ours.

**MO15 is not a leak.** `src/coupons.json` records MO15 as "3DMakerpro's affiliate code (Awin)", not exclusive; Honey
(joinhoney.com/shop/3dmakerpro) and Makers101 (makers101.com/coupon-codes) list it alongside Save10/Save15/Save120.
Nothing to change. If it is meant to be ours, it isn't: other affiliates publish it.

Not in this week's list but flagged exclusive in coupons.json: AOHi DEALECTRIC15, FeiyuTech DEALECTRIC15, Fosi Audio
AWDE10, Giraffe Tools DEALECTRIC5, Wuben DEALECTRIC10, Zowietek YK8SNYCD, ESR ECTRIC18 (expired 11-30). The
DEALECT* pattern searches above would have caught the DEALECTRIC ones on the pages read, but those brands' store pages
were not opened.

## 5. Approval inbox since 2026-11-25 (Gmail barrryyao@gmail.com)

The Gmail connector reads barrryyao@gmail.com (`viewUrl` authuser). Network and brand mail read; no sign-in code mail
opened. CJ sent no approval/decline mail in the window (only a UGREEN promo).

**Approvals / joins**
| Date | Network | Program | In `src/links.json`? |
|---|---|---|---|
| 11-25 | Awin | eufy welcome ("10%-15% CPA, 30-day cookie"; program not named; Eufy FR 103269 shows Joined) | No |
| 11-26 | Awin | Eufy FR (103269) | No (EU) |
| 11-26 | Awin | Lenz Charging (US) 108258 | No |
| 11-27 | Awin | meross / Meross Smarthome 107077 | No |
| 11-27 | Awin | Refoss (Refoss DE 123182 shows Joined) | No (EU) |
| 12-01 | Awin | WILDGUARDER 126831 (15%, 30-day) | No |
| 12-01 | GoAffPro | ATTACK SHARK (account approved for referrals) | No |
| 12-02 | Awin | Rexing Inc 104895 (15%, 90-day) | **Yes** (already linked) |
| 12-03 | Awin | AKKO DE 60241 (EU; AKKO FR 69050 also Joined, AKKO ES 128421 pending) | No |
| (12-03 mail) | Awin | Acer Gadget Partner-Newease 128141 shows Joined (nudge mail "you've already joined") | No |

**Declines**
| Date | Network | Program | Reason given |
|---|---|---|---|
| 11-25 | Awin | LiTime (France) 115709 | not stated |
| 11-25 | Awin | Vasco FR 23973 | advertiser doesn't work with this site type |
| 11-27 | Awin | XPPen DE 44051 | site not live/under construction |
| 11-30 | Awin | Kaabo USA 46107 | site does not complement brand |
| 11-30 | AvantLink | network application 1690785 (dealectric.com) | site denied |
| 12-01 | Awin | Zens Shop BNL 129191 | URL irrelevant to brand |
| 12-02 | Awin | LG PRM ES 31267 | dead URL |
| 12-03 | Impact | Flashforge Affiliate Program 38200 | (decline notice) |
| 12-04 | Impact | ELEGOO 19663 | brand alignment mismatch |

**Invitations (Awin, not acted on)**: Goally (11-25), Imperia Caviar (11-26), Tsarbomba (11-27), XQUANT (11-30),
Simbye 107814 reminder (11-30), Big Horn Outdoors 117809 (11-26 and 12-04, "up to 20%"). None fits our clusters
except possibly Big Horn Outdoors (outdoor gear).

**Other network notices**: Phrozen will close its Global (120355) and EU (120353) Awin programs on 12-09 (US 120357
stays). Commission-rate changes: Mibro 131533 (11-25), Anthbot US 127129 (11-27). Redodo (12-04): new permanent
affiliate code AW8, 8% off, no expiry, 5% commission (generic Awin code, not ours). Accounts created: Refersion
Marketplace (11-29/11-30), Partnerize (11-29).

**Code replies from brands (DLC-373 round)**
| Date | Brand | Reply |
|---|---|---|
| 11-27 | QIDI (Jessica) | DEALCTRIC5 is a US-store code, valid only on the US store |
| 11-29 | Gamakay | interested, but no code for now (offer stated in mail) |
| 11-30 | Wuben (Alan) | DEALECTRIC10 created for the X5; E7 headlamp still being confirmed |
| 11-30 | K&F Concept (Patty) | DEALECTRIC10 raised to 15% off sitewide, same expiry and Awin tracking |
| 11-30 | FeiyuTech | DEALECTRIC15 valid to 2027-06-30 |
| 11-30 | Fosi Audio | WETHRIFT15 deleted; only our own code counts for us |
| 11-30 | VEVOR (Shelly Chen) | shopper must sign in at checkout to enter the code |
| 11-30 | BIQU (Gloria) | no code until our links show sales |
| 12-01 | Zowietek (Haley Tai) | code exclusive, voucher attribution on, assigned to 3120687 |
| 12-01 | Giraffe Tools | keeping the current offer level for now |
| 12-02 | ESR (Bella Chen) | DEALECTRIC18 valid only to 12-31; may drop to 15% in 2027 |
| 12-02 | AV Access (Sylvia) | code now active |
| 12-02 | Eonon (Zoe) | thanks/ack |
| 12-03 | AOHi | DEALECTRIC15 exclusively assigned to 3120687 as an Awin voucher |
| 12-03 | VIVIDSTORM (Coco) | thanks/ack |
| 12-04 | Flashforge (Scarlett Shi) | cannot find our Impact account 7945788; asks us to check Partner ID/status with Impact support. Note: Impact sent a Flashforge decline the day before. |

Bounces: partners@ecoflow.com (11-29), affiliate@oukitelpower.com, lixianglin1@mova-tech.com,
marketing@fopomonitor.com (11-28), NA_affiliate@lenovo.com (blocked), hyper@nymo.co (12-01).
A 3DMakerpro reply (Eunice Yang) exists per a 12-03 "[wakeup] Reply drafted" note but was not found in this mailbox.

## 6. DLC-329 — Awin directory search, screen-extender brands

Directory "All Programs" tab, search box filled per brand, then cleared (box empty, 10 default rows after).

| Brand | On Awin? | Program ID | Notes | Our status |
|---|---|---|---|---|
| UPERFECT | No match (search returns only "Perfect …" programs) | | UpPromote 10% per programs.json | not on Awin |
| KEFEYA | No match | | | not on Awin |
| Cevaton | No match | | | not on Awin |
| Aura Displays | No match ("Aura", "Aura Displays") | | | not on Awin |
| INVZI | No match | | | not on Awin |
| Arzopa | **Yes**: ARZOPA | 72861 | 30-day cookie, conversion 8.93%, approval rate 97.93%, EPC USD 0.96, link status Online | **Rejected** (also Impact 10-12% per programs.json) |

## 7. DLC-385 (2) — brands with 1%+ share and no program looked up

30 brands researched (the 22 named in the to-do plus 8 from the 12-01 coverage-only clusters). Written to
`growth/brands/programs.json` (the hand-corrections file that wins over the universe research; tagged
"DLC-385 research 2026-12-04"), so the next `brandcoverage.py` run shows them. Web research only, no logins.

| Brand (cluster) | Program | Evidence / note | Confidence |
|---|---|---|---|
| MNN, ZUMWALT, Orfibz, APILDELLA, ForHelp, Vixtan, WGK, Anyking, Redalf, Synnov, Anyuse (monitors) | Amazon only | no brand store or program; marketplace listings only | low-medium |
| ViewSonic (monitors) | none | reseller portal + ViewSonic Rewards only | medium |
| AOC (monitors) | none | retailers + Margins+ reseller program | medium |
| Philips (monitors) | none | TPV-licensed, retail/B2B only | low |
| Akko (keyboards) | FlexOffers (Amazon storefront, 4%) | flexoffers.com/affiliate-programs/akko-amazon-storefront-affiliate-program; no US store program | low |
| 8BitDo, Ducky (keyboards) | none | retailers only | medium |
| Rich Solar (solar kits) | in-house | richsolar.com footer → partners.richsolar.com "Affiliate Portal" (JS-only, terms unread); also Brand Ambassador | medium |
| Newpowa (solar kits) | unknown | only a Cuelinks CPC aggregator listing | low |
| EGO (power stations) | none | retailers (Lowe's, Ace, Amazon) | low |
| Google (USB-C chargers) | none | Partnerize program covers Play content, not Store hardware | medium |
| IIWEY (dash cams), KJK (trail cams) | Amazon only | | medium |
| RELiON (LiFePO4) | none | relionbattery.com/referral-program = Trailblazers ambassador | medium |
| Shining 3D EinScan (3D scanners) | none | pro line via dealers; consumer Einstar line is on Awin 105805 (6% base, tiers 8-10%, 90-day cookie) | medium |
| Peel 3D, Artec 3D (3D scanners) | none | reseller networks only | medium |
| Exodus, Cuddeback, Reconyx (trail cams) | none | pro/dealer programs only | medium |

Worth a look: Rich Solar's own portal (read its terms in the Agent Chrome) and Einstar on Awin 105805 (already in the
universe as its own brand). Everything else is Amazon links or retailer programs.
