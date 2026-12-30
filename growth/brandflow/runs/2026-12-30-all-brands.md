# Brand flow, extra run on Barry's request, 2026-12-30 to 12-31

Barry (12-30): look at all the platforms, apply to every relevant brand, at least 50.

**249 submitted: 223 pending when sent, 26 approved.** 321 programs tried, plus GoAffPro, where none was joined.
Each attempt is a line in `applications.jsonl` (days 2026-12-30 and 12-31).

| Network | Submitted | Approved | Held on terms | Declined | Not possible |
|---|---|---|---|---|---|
| Impact | 160 | 18 | 17 | 0 | 5 |
| Awin | 66 | 7 | 41 | 5 | 0 |
| CJ | 13 | 1 | 3 | 0 | 0 |
| Rakuten | 5 | 0 | 1 | 0 | 0 |
| Partnerize | 5 | 0 | 0 | 0 | 0 |

How the list was picked: open US electronics programs with their own store, minus brands joined, pending or held;
minus vapes, sex toys, medical and beauty devices, phone cases and bags, ink, pirate-TV boxes, non-US stores and
Amazon-seller programs (DLC-479). Most of the brands sit outside today's clusters: their `clusters` field is empty.

- **Partnerize** (first time): GoPro, Polk Audio, Marantz, Definitive Technology, BISSELL. Joined in the console; terms
  open only after the campaign is ticked. Denon and Bowers & Wilkins show an earlier rejection.
- **GoAffPro**: none joined. Its Google hand-off returns to the last store used, not the one being joined: joining
  Yeelight signed us in to Kuxiu (affiliate.kuxiu.com). Setting the return address answers "Unable to log you in".
  Relevant and open: SONOFF, Yeelight, Anycubic US, ATK, AOOSTAR, Speras, Barrina, SoreinPower, POWOXI, HJS, Ecomobl,
  Eahora, SkyBell. The directory reads without a sign-in: `api.goaffpro.com/v1/public/sites?limit=100&offset=N`.
- **Not possible on Impact** (listing shows no Apply action): ACEBEAM, TAO Clean, Petivity, Mount-It!, Hatch.
- **Slow network**: the fixed waits in `apply.py` and `supply.py` fail on a slow line; this run waited for the page's
  own scripts instead (Impact needs `window.uicc.renderVueComponent`). Awin's `ui.awin.com` needed the relay bypass.
