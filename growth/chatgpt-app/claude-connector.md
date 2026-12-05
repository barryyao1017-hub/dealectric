# Dealectric connector for Claude's directory: submission sheet (2026-12-05, DLC-422)

The same server as the ChatGPT app: `https://dealectric.com/mcp` (worker/src/mcp.js 2.0.0), no sign-in, five read-only
tools, each with a `title` and `readOnlyHint: true`. Portal: claude.ai/directory/manage → Submit new → MCP connector.
Anyone on a paid Claude plan (Pro, Max, Ultra; on Team/Enterprise, an Owner) submits. The listing belongs to the
submitting account. After an automatic policy scan it is listed as a Community connector by default.

Read 2026-12-05: [review criteria](https://claude.com/docs/connectors/building/review-criteria.md),
[submission](https://claude.com/docs/connectors/building/submission.md),
[Software Directory Policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy),
[Directory Terms](https://support.claude.com/en/articles/13145338-anthropic-software-directory-terms).

## Field values

- **Server name** (≤100): Dealectric
- **One-liner** (≤200): Researched buying help for electronics: what matters for your need, which models fit, and each
  brand's US store price and stock.
- **Description** (≤2,000): use the ChatGPT `longDescription` in `plugin/plugin.json`, with "ChatGPT" replaced by "Claude".
- **Categories:** Shopping; Research (pick the closest titles the portal offers).
- **Connection URL:** https://dealectric.com/mcp. **Authentication:** none (public data).
- **Reads or writes:** reads only.
- **What users need before connecting:** nothing; no account.
- **Documentation URL:** https://dealectric.com/agents. **Privacy policy:** https://dealectric.com/privacy.
  **Support contact:** hello@dealectric.com (https://dealectric.com/contact).
- **Company:** Agentify LLC (or Barry as an individual, his call), website https://dealectric.com.
- **Icon:** `plugin/assets/logo.png`.
- **Example prompts** (policy 3E asks for at least three):
  1. Help me choose a portable power station for a CPAP and a fridge during outages.
  2. Which dash cam records front, rear and cabin for under $200?
  3. Is $429 a normal price for the BLUETTI Elite 100 mini?
- **Test account** (policy 3D): not applicable, the server needs no sign-in. Say so in the form.

## Data handling and compliance answers

- **Sponsored content:** answer **yes**, and describe it: "Some store links in results are affiliate links: the store
  pays a commission on purchases through them. Results also include products and plain store links the developer earns
  nothing on, and each result marks whether its link is an affiliate link. No brand pays for placement or ranking."
  Answering no would break the Terms' accuracy warranty.
- **Health data:** no.
- **Logging:** tool name, arguments (minus recommend's free-text `situation`), result count, client name, user agent,
  country; no IP, no conversation. Disclosed at /privacy.
- **API ownership:** the server is Dealectric's own; its data is Dealectric's own research and store reads
  (`/offers.json`, `/price-history.json`, `/decision-maps.json`).

## The risk to weigh before submitting

Policy 4C excludes software that serves "sponsored content" or "paid product placements", or "exists primarily as an
advertising or promotional vehicle". It doesn't name affiliate links. Our case that it doesn't apply: the ranking is the
research's (rivals included, cheapest first among fits), nobody pays for placement, and most of the value (what
matters, cut-offs, traps, dated prices) has no link at all. A reviewer may still read affiliate links as sponsored
content. Only a submission answers that, and a rejection costs nothing but the listing.

## Steps (Barry)

1. Your yes on submitting, and on answering "sponsored content: yes" as worded above.
2. Submit in the portal from your paid Claude account with the values above; the form's seven acknowledgments are yours.
3. Before or after: add `https://dealectric.com/mcp` as a custom connector in Claude (Settings → Connectors) and try the
   three example prompts; the portal asks that every tool was tested.
