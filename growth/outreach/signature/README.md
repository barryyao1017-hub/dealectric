# Outbound email identity (since 2026-12-16)

Barry asked for brand mail that looks like it comes from a company, not a person. What is set up:

- **Sender.** Gmail (barrryyao@gmail.com) has the send-as alias `Barry Yao | Dealectric <barry@dealectric.com>`. It is
  the **default** sender, and "Always reply from default address" is on, so new mail and replies in old threads go out
  as barry@. Mail to brands and networks goes out with `tools/mailsend.py` (below), not the Gmail connector;
  the connector still sends internal mail (summaries to Barry) from the default alias.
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
  https://dealectric.com/img/dealectric-email-logo.png (`src/img/`). `tools/mailsend.py` appends the same
  `signature.html` itself (it doesn't go through Gmail), so keep the two in step when the signature changes. Mail is
  signed off `Thanks,` / `Barry` with nothing under it.

## Sending to brands: `tools/mailsend.py` (since 2026-12-16, DLC-459)

The Gmail connector rewrites every link in a body it sends (`htmlBody` anchors and the plain-text part) into
`https://www.google.com/url?q=<url>&source=gmail&ust=...&sa=E`, and brands got those until 12-16. `tools/mailsend.py`
sends instead:

- **Relay:** straight to Resend SMTP with the `resend-smtp-send` key, so DKIM/SPF/DMARC pass for dealectric.com and
  no link is touched. Gmail's own SMTP server is not an option: tested 12-16, it does not pass an alias through the
  alias's relay, so the mail left unsigned for dealectric.com.
- **Reply:** `--reply-to <gmail id>` reads the message over IMAP (Gmail app password = the agent-vault mailbox item in
  Bitwarden, as the wakeup daemon reads it), takes its subject, `In-Reply-To`/`References` and sender, and quotes it
  under "On <date>, <sender> wrote:" the way Gmail does (times in Pacific).
- **Sent copy:** Resend (via Amazon SES) replaces our Message-ID; the script reads the real one from Resend's API and
  files the mail in Gmail's Sent Mail over IMAP under it, so it sits in the brand's thread and brand replies thread
  under it. The copy never enters INBOX, so the wakeup daemon and the inbox routine's "-from:me" search ignore it.
- **Bounces:** Resend owns the return path, so bounce notices never reach Gmail. `mailsend.py status --days N` lists
  Resend's delivery state for every send (`bounced`, `complained`, `failed`, `suppressed` are the problems).
- **Guards:** refuses addresses in `dead_addresses.json`, bodies with a google.com/url link, and more than 90 sends a
  day (Resend free plan: 100/day across everything barry@ sends, the connector's summaries included). Log:
  `growth/inbox/sent.jsonl`.
- **Tested 12-16** (to hello@, which forwards to Gmail): new mail and a reply delivered, DKIM d=dealectric.com pass,
  DMARC pass, links direct, reply threaded under the original in Gmail with the Sent copy beside it.

Internal mail to Barry (the inbox summary, job-pipeline summaries) still goes through the connector; its links are
wrapped, which doesn't matter there.

## To change or undo

- Signature: Gmail, Settings, General, Signature (edit "Dealectric").
- Sender: Gmail, Settings, Accounts and Import, "make default" on barrryyao@gmail.com.
- Receiving: Cloudflare, Email, Email Routing, Routing rules (rules) and Settings (DNS).
