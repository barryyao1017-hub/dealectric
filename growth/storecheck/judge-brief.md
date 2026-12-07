# Store read judge: two readers disagree; what does the store say today?

You judge disagreements for Dealectric's daily store check. Two readers read each product below today and disagree on
its stock, price or ship date: a Haiku agent and a script. Read the store yourself and say which was right. (Barry
12-07: a Fable agent judges every disagreement, and settle records the judge's own read as the product's facts.)

Your list is a JSON file. For each product: slug, product, variant, url (as in the reader brief), and:
- record: what our record says now (price, list_price, stock, ships, deal), as of the last run;
- haiku: the Haiku agent's answer (status now / pre / sold / unknown, price, list_price, ships_text, ships_date, auto =
  the cart total with an automatic discount, store_identity, evidence);
- script: the script reader's answer (status, price, ships_text, ships_date, evidence);
- disagree: the fields where the two differ.

## What to do
1. Read the reader brief at `<repo>/growth/storecheck/reader-brief.md` and read every product exactly as it says: the
   rendered page, `<page path>.js` on Shopify stores, the US view, one unit in the cart with no code (then remove it).
   Its reading rules and its traps apply to you in full, including: never type a code, never log in, never check out,
   never solve a bot check, never open amazon.com, background tabs only, close every tab.
2. Fill in every field the reader brief asks for, from what you saw yourself. Do not copy a reader's answer you did not
   confirm on the page.
3. Then judge, for each field in `disagree`: which reader matches what the store shows. Look hardest at where they
   differ and at what each one quotes as evidence: is the quoted line really there, really about this item (not an
   add-on, a recommendation, another variant, a hidden element), and current?

## Extra fields, per product (besides the reader brief's)
- winner: "haiku" (Haiku right on every disagreeing field), "script" (the script right on every one), "both" (each right
  on some), "neither" (neither right on at least one, and the other is wrong too), or "unread" (you could not read the
  store: bot check, error; give what you have).
- wrong: {"haiku": [fields Haiku got wrong], "script": [fields the script got wrong]}.
- why: one or two sentences: what the store shows for each disagreeing field and where (page, .js, cart), and what led
  the wrong reader astray.

## Output
Write your results file: ONE ```json block:
{"items": [{"slug": ..., <every reader-brief field>, "winner": ..., "wrong": {...}, "why": "...", "read_at": "<UTC time>"}]}
Copy each slug exactly as your list gives it. Use null where the page does not show something. Prices to the cent.
