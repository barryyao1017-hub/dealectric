#!/usr/bin/env python3.12
"""Cart test for WooCommerce stores (Zowietek, AV Access), the counterpart of codecheck_browser.py for Shopify: from a
background tab of the Agent Chrome (localhost:9222) on the product page, through the store's own Store API
(/wp-json/wc/store/v1): empty the cart, add one unit, apply each code, read the totals, remove it, empty the cart.
Never checks out. The control ZZNOTACODE7Q runs first and must be refused.

    python3.12 tools/codecheck_woo.py <product_url> CODE [CODE ...]
    VARIATION=<variation id> python3.12 tools/codecheck_woo.py <product_url> CODE     # a variable product's exact variant

"auto discount" is what the store takes off with no code (Zowietek's sale comes off in the cart); a code's own saving
is its discount minus that. Not wired into the daily store check yet (2026-11-30): codes checked with this carry
"hand_checked": true in src/coupons.json until it is."""
import sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "growth/evals"))
import ui
import os
url, codes = sys.argv[1], ["ZZNOTACODE7Q"] + sys.argv[2:]
WANT = os.environ.get("VARIATION", "")
JS = r"""
(async (codes, WANT) => {
  const base = '/wp-json/wc/store/v1';
  let nonce = null;
  const call = async (path, method, body) => {
    const r = await fetch(base + path, {method: method || 'GET', credentials: 'include', headers: Object.assign({'Content-Type': 'application/json'}, nonce ? {Nonce: nonce} : {}), body: body ? JSON.stringify(body) : undefined});
    nonce = r.headers.get('Nonce') || r.headers.get('X-WC-Store-API-Nonce') || nonce;
    let j = null; try { j = await r.json(); } catch (e) {}
    return {status: r.status, j};
  };
  const money = (c, v) => Number(v) / Math.pow(10, c.totals.currency_minor_unit);
  const out = {};
  let c = await call('/cart');
  if (c.status !== 200) return JSON.stringify({error: 'store api ' + c.status});
  for (const it of c.j.items || []) await call('/cart/remove-item', 'POST', {key: it.key});
  for (const cp of c.j.coupons || []) await call('/cart/remove-coupon', 'POST', {code: cp.code});
  // product id: simple product button value, or the first purchasable in-stock variation
  const form = document.querySelector('form.cart');
  let id = null, variation = null;
  const vars = form && form.dataset.product_variations ? JSON.parse(form.dataset.product_variations) : null;
  if (vars && vars.length) { const v = vars.find(x => String(x.variation_id) === WANT) || vars.find(x => x.is_purchasable && x.is_in_stock) || vars[0]; id = v.variation_id; variation = {attrs: v.attributes, price: v.display_price}; }
  else id = Number((document.querySelector('[name=add-to-cart]') || {}).value);
  out.product = {id, variation, title: document.title.slice(0, 60)};
  const add = await call('/cart/add-item', 'POST', {id, quantity: 1});
  if (add.status >= 300) return JSON.stringify({error: 'add-item ' + add.status + ' ' + JSON.stringify(add.j).slice(0, 200), out});
  out.cart = {items: add.j.items.map(i => i.name + ' x' + i.quantity), subtotal: money(add.j, add.j.totals.total_items), total: money(add.j, add.j.totals.total_price), auto_discount: money(add.j, add.j.totals.total_discount), currency: add.j.totals.currency_code};
  await call('/cart');   // refresh the nonce: the first add-item starts the session
  out.codes = [];
  for (const code of codes) {
    const r = await call('/cart/apply-coupon', 'POST', {code});
    if (r.status >= 300) { out.codes.push({code, applies: false, msg: ((r.j || {}).message || '').replace(/<[^>]+>/g, '').slice(0, 120)}); continue; }
    out.codes.push({code, applies: true, subtotal: money(r.j, r.j.totals.total_items), discount: money(r.j, r.j.totals.total_discount), total: money(r.j, r.j.totals.total_price), shipping: money(r.j, r.j.totals.total_shipping || 0)});
    await call('/cart/remove-coupon', 'POST', {code});
  }
  c = await call('/cart');
  for (const it of c.j.items || []) await call('/cart/remove-item', 'POST', {key: it.key});
  out.emptied = ((await call('/cart')).j.items || []).length === 0;
  return JSON.stringify(out);
})(%s, %s)
"""
t = ui.Tab(url)
try:
    time.sleep(9)
    d = json.loads(t.eval(JS % (json.dumps(codes), json.dumps(WANT))))
finally:
    t.close()
try:   # flywheel recording (tools/recorder.py, DLC-517): the raw answer; a no-op without the .dlx-record marker
    if (Path(__file__).resolve().parents[1] / ".dlx-record").exists():
        import evallib
        evallib._rec("cart-tests", {"url": url, "codes": codes, "variation": WANT, "woo": True, "result": d})
except Exception:  # noqa: BLE001
    pass
if d.get("error"): print("  ERROR", d)
else:
    c=d["cart"]; print("  item:", c["items"][0][:70].replace("&amp;","&"), "| subtotal", c["subtotal"], "| auto discount", c["auto_discount"], "| total", c["total"], "| variation", d["product"]["variation"])
    for x in d["codes"]: print("   %-14s applies=%-5s %s" % (x["code"], x["applies"], x.get("msg") or f"discount={x['discount']} total={x['total']} shipping={x['shipping']}"))
    print("   cart emptied:", d["emptied"])
