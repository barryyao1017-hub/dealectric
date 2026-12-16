# Outbound email identity (since 2026-12-16)

Barry asked for brand mail that looks like it comes from a company, not a person. What is set up:

- **Sender.** Gmail (barrryyao@gmail.com) has the send-as alias `Barry Yao | Dealectric <barry@dealectric.com>`. It is
  the **default** sender, and "Always reply from default address" is on, so new mail and replies in old threads go out
  as barry@. The Gmail connector sends from the default alias, so the routines need no From field. Checked 12-16:
  `send_message` and `create_draft` then `send_message(draftId)` both left as barry@.
- **Relay.** The alias sends through Resend SMTP (`smtp.resend.com`, port 587 TLS, user `resend`; the password is the
  send-only key in keychain `resend-smtp-send`). Resend account: barrryyao@gmail.com (agent-vault login). The admin
  key (domain and key management via api.resend.com) is in keychain `resend-api-admin`. Free plan: 3,000 mails a
  month, 100 a day. That is about 3x our volume (about 30 a day in Dec 2026); past 100 a day, Resend Pro costs $20/mo.
- **DNS (Cloudflare zone dealectric.com).** DKIM TXT `resend._domainkey`, SPF/bounce CNAMEs `send` and `rsend` to
  `*.forge.rmta.net` (DNS only), and DMARC `_dmarc` = `v=DMARC1; p=none;` (monitor only). Test mail 12-16: DKIM pass
  (d=dealectric.com), SPF pass, DMARC pass at both Cloudflare and Gmail.
- **Receiving.** Cloudflare Email Routing forwards `hello@` and `barry@` to barrryyao@gmail.com. MX moved from
  Porkbun forwarding to route1-3.mx.cloudflare.net on 12-16, because Porkbun's login needs a robot check. Any other
  address at the domain bounces (the catch-all is Drop and disabled).
- **Signature.** The Gmail signature "Dealectric" (`signature.html`; mock-up in `preview.html`) is the default for
  both addresses, for new mail and replies, placed above the quoted text. The logo is served from
  https://dealectric.com/img/dealectric-email-logo.png (`src/img/`). Routines pass `includeSignature: true` and sign
  off `Thanks,` / `Barry` with nothing under it.

## Known issue: body links go through google.com/url

The Gmail connector rewrites every link in a message body, including `htmlBody` anchors and the plain-text part, into
`https://www.google.com/url?q=<url>&source=gmail&ust=...&sa=E`. Recipients get those redirect links (confirmed in
the received copy, 12-16). Links in the Gmail signature are not rewritten, because Gmail adds the signature itself.
Fixing body links needs a different send path; that is Barry's call.

## To change or undo

- Signature: Gmail, Settings, General, Signature (edit "Dealectric").
- Sender: Gmail, Settings, Accounts and Import, "make default" on barrryyao@gmail.com.
- Receiving: Cloudflare, Email, Email Routing, Routing rules (rules) and Settings (DNS).
