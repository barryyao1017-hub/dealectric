#!/usr/bin/env python3.12
"""Store reads by Haiku agents (Barry, 2026-12-06): every store product (not Amazon) is read by a Haiku 5.5 agent on
growth/storecheck/reader-brief.md, the brief and powers that scored 99% of fields right in the 12-05/06 test
(growth/storecheck/shopperview-test-2026-12-05-b/report.md): the rendered page, the variants (.js), the US view, and
one unit in a cart with no code, so an automatic discount the store takes only in the cart is seen.

Each agent gets its own isolated browser context in the Agent Chrome (codesweep.new_context, passed as
$DLC_BROWSER_CONTEXT): its own cookies, cart and region, so agents never share a cart or inherit another reader's code
or a store's foreign-region cookie. Amazon products are left to the script reader and tools/amzprice.py (Barry 12-06:
skip Amazon for now; he helps an agent read Amazon on weekends).

    python3.12 tools/storecheck/agentread.py run   [--day D] [--agents 10] [--batch 20] [--slugs a,b] [--model M]
        Read every store product; resumes a stopped run; one second pass for products a batch left out.
    python3.12 tools/storecheck/agentread.py merge [--day D]
        Results -> growth/stock/<day>/agent-reads.jsonl and agent-status.json (classify's status shape plus the agent's
        list price and automatic discount), which `run.py settle` uses in place of the script reader's status.
    python3.12 tools/storecheck/agentread.py diff  [--day D]
        Where the agents and the script reader disagree (the trial's blind audit picks from this list).

Files: growth/stock/<day>/agent/b<NNN>.json (a batch), b<NNN>-results.md (its answer), b<NNN>-run.json (exit, time,
tokens), usage.json (the day's totals).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "growth" / "evals"))
import codesweep as C  # noqa: E402
import evallib as E  # noqa: E402
sys.path.insert(0, str(ROOT / "tools" / "workerjobs"))
import worker as W  # noqa: E402   Barry 12-12: with DLX_WORKER=1 the reads run on the worker (Codex Terra, then Claude Haiku)

BRIEF = ROOT / "growth" / "storecheck" / "reader-brief.md"
MODEL = "claude-haiku-5-5"          # Barry 12-06: the store check reader is Haiku 5.5 agents
EFFORT = "high"
AGENT_TIMEOUT = 75 * 60             # a batch of 20 took 11-14 min in the test; a store that stalls gets room
LIMIT = re.compile(r"usage limit|limit reached|reached your \w+ limit|out of (extra )?usage|weekly limit|session limit", re.I)

PROMPT = """You read store pages for a shopping site. Read the brief at {brief} and follow it exactly.
<repo> in the brief is {root}. Today is {today}.
Your products are in {items}; work through them all, in the order listed.
Write your results to {out}. Do not open any other file under {root} except the ones the brief names."""


FABLE_PAUSE = ROOT / "growth" / "storecheck" / "fable-paused.json"


def fable_paused() -> str | None:
    """Barry 12-06: when Fable's usage limit is reached, the Fable audits are skipped (no fallback model) until the time in
    growth/storecheck/fable-paused.json; delete the file to resume early. Returns why, or None when Fable may run."""
    try:
        j = json.loads(FABLE_PAUSE.read_text())
        until = dt.datetime.fromisoformat(j["until"].replace("Z", "+00:00"))
    except (OSError, ValueError, KeyError):
        return None
    if dt.datetime.now(dt.timezone.utc) >= until:
        return None
    return f"skipped: Fable paused until {j['until']} ({j.get('why', '')[:120]})"


def opt(argv, k, default=None):
    return argv[argv.index(k) + 1] if k in argv else default


def day_dir(day: str) -> Path:
    return ROOT / "growth" / "stock" / day


def is_amazon(p: dict) -> bool:   # 12-07: rival records on Amazon carry no program, only an amazon.com url
    return str(p.get("program") or "").startswith("amazon") or "amazon.com/" in (p.get("url") or "")


def due(p: dict, day: dt.date | None = None) -> bool:
    """Barry 12-07: a record marked no_store (nowhere to buy it) is read once a week, on the weekday it was marked, in case
    it goes on sale again; every other record every day."""
    ns = p.get("no_store") or p.get("not_retail")   # not_retail (a service, a dealer quote, used) likewise
    if not ns:
        return True
    try:
        since = dt.date.fromisoformat(str(ns)[:10])
    except ValueError:
        return True
    return ((day or dt.date.today()) - since).days % 7 == 0


def target_url(p: dict) -> str:
    u = p.get("url") or ""
    if p.get("cart_variant") and "variant=" not in u:
        u += ("&" if "?" in u else "?") + f"variant={p['cart_variant']}"
    return u


def store_products(slugs: set | None = None) -> list[dict]:
    import importlib
    import products
    importlib.reload(products)
    return [p for p in getattr(products, "ALL_PRODUCTS", products.PRODUCTS) if p["slug"] not in products.RETIRED and not is_amazon(p) and p.get("url")
            and (not slugs or p["slug"] in slugs) and (slugs or due(p))]


def item(p: dict) -> dict:
    return {"slug": p["slug"], "product": f"{p.get('brand')} {p.get('name')}".strip() if p.get("brand") and p.get("brand") not in (p.get("name") or "") else p.get("name"),
            "variant": p.get("variant") or p.get("cart_variant_name"), "url": target_url(p)}


# ---------------------------------------------------------------- results

def parse_results(f: Path) -> list[dict]:
    try:
        t = f.read_text()
    except OSError:
        return []
    for m in reversed(re.findall(r"```json\s*(\{.*?\})\s*```", t, re.S) or [t]):
        try:
            return json.loads(m).get("items") or []
        except (ValueError, AttributeError):
            continue
    return []


def results(d: Path, slugs: set, sub: str = "agent") -> dict:
    """{slug: the agent's row}; a slug the agent copied with a word added or dropped is mapped back (12-05/06 test)."""
    import difflib
    out = {}
    for f in sorted((d / sub).glob("b*-results.md")):
        for r in parse_results(f):
            s = r.get("slug") or ""
            if s not in slugs:
                s = next((k for k in slugs if s.startswith(k)), None) or (difflib.get_close_matches(s, list(slugs), 1, 0.93) or [s])[0]
            if s in slugs:
                out[s] = {**r, "slug": s, "_batch": f.name}
    return out


# ---------------------------------------------------------------- run

def run_batch(d: Path, name: str, items: list[dict], model: str, sub: str = "agent", brief: Path = BRIEF,
              tier: str | None = None, engine: str = "auto") -> dict:
    a = d / sub
    lst, out = a / f"{name}.json", a / f"{name}-results.md"
    lst.write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n")
    exe = E.claude_cli()
    ctx = C.new_context()
    t0 = time.time()
    prompt = PROMPT.format(brief=brief, root=ROOT, today=dt.date.today().isoformat(), items=lst, out=out)
    cmd = [exe, "-p", prompt, "--model", model, "--effort", EFFORT, "--output-format", "json",
           "--tools", "Bash,Read,Write", "--allowedTools", "Bash", "Read", "Write", "--add-dir", str(ROOT), *E.CLI_ISOLATION]
    info = {"batch": name, "n": len(items), "model": model}
    try:
        p = W.run(cmd, tier=tier or W.tier_for(model), engine=engine, outputs={str(out): str(out)}, label=f"{sub}-{name}",
                  capture_output=True, text=True, timeout=AGENT_TIMEOUT, cwd=E.cli_cwd(),
                  env={**os.environ, "DLC_BROWSER_CONTEXT": ctx, "PYTHONDONTWRITEBYTECODE": "1"})
        try:
            j = json.loads(p.stdout)
        except ValueError:
            j = {"is_error": True, "result": (p.stderr or p.stdout)[-600:]}
        info.update(rc=p.returncode, is_error=bool(j.get("is_error")), result=str(j.get("result") or "")[-600:],
                    usage=j.get("usage") or {}, cost_usd_list=j.get("total_cost_usd"), turns=j.get("num_turns"),
                    engine=j.get("_engine", "claude"), worker_model=j.get("_model", model))
    except subprocess.TimeoutExpired:
        info.update(rc=124, is_error=True, result=f"timed out after {AGENT_TIMEOUT} s")
    finally:
        C.dispose_context(ctx)
    info["secs"] = round(time.time() - t0)
    info["answered"] = len(parse_results(out))
    (a / f"{name}-run.json").write_text(json.dumps(info, indent=1, ensure_ascii=False) + "\n")
    print(f"{name}: {info['answered']}/{len(items)} answered in {info['secs']} s"
          + (f" ({info.get('result', '')[:160]})" if info.get("is_error") else ""), flush=True)
    return info


def cmd_run(argv: list[str]) -> int:
    day = opt(argv, "--day") or dt.date.today().isoformat()
    d = day_dir(day)
    (d / "agent").mkdir(parents=True, exist_ok=True)
    slugs = set(opt(argv, "--slugs").split(",")) if opt(argv, "--slugs") else None
    n_agents, size, model = int(opt(argv, "--agents") or 10), int(opt(argv, "--batch") or 20), opt(argv, "--model") or MODEL
    if not C.browser_ok():
        raise SystemExit("no browser on localhost:9222; start it: uv --directory ~/Desktop/agent-vault run agent-vault browser")
    ps = store_products(slugs)
    allslugs = {p["slug"] for p in ps}
    t0 = time.time()
    for rnd in (1, 2):
        have = results(d, allslugs)
        todo = [item(p) for p in ps if p["slug"] not in have]
        if not todo:
            break
        k = size if rnd == 1 else max(5, size // 2)
        nums = len(list((d / "agent").glob("b[0-9][0-9][0-9].json")))
        batches = [(f"b{nums + i // k + 1:03d}", todo[i:i + k]) for i in range(0, len(todo), k)]
        print(f"round {rnd}: {len(todo)} store products in {len(batches)} batches, {n_agents} {model} agents at a time", flush=True)
        stop = False
        with ThreadPoolExecutor(max_workers=n_agents) as pool:
            futs = []
            for name, its in batches:
                futs.append(pool.submit(run_batch, d, name, its, model))
                time.sleep(3)   # stagger the starts
            for f in futs:
                info = f.result()
                if info.get("is_error") and LIMIT.search(info.get("result", "")):
                    stop = True
        if stop:
            print("usage limit reached; stopping (the rest stays for the script reader)", flush=True)
            break
    have = results(d, allslugs)
    tot = {"products": len(ps), "answered": len(have), "missing": sorted(allslugs - set(have)), "secs": round(time.time() - t0),
           "model": model, "agents": n_agents}
    for f in (d / "agent").glob("b*-run.json"):
        r = json.loads(f.read_text())
        u = r.get("usage") or {}
        for key in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"):
            tot[key] = tot.get(key, 0) + (u.get(key) or 0)
        tot["cost_usd_list"] = round(tot.get("cost_usd_list", 0) + (r.get("cost_usd_list") or 0), 2)
        tot["agent_secs"] = tot.get("agent_secs", 0) + r.get("secs", 0)
    (d / "agent" / "usage.json").write_text(json.dumps(tot, indent=1) + "\n")
    toks = sum(tot.get(k, 0) for k in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
    print(f"agent reads: {len(have)}/{len(ps)} store products in {tot['secs'] // 60} min; {toks:,} tokens "
          f"(~{toks // max(1, len(have)):,} per product; list-price value ${tot.get('cost_usd_list', 0)})", flush=True)
    return 0


# ---------------------------------------------------------------- merge

AFTER_ORDER = re.compile(r"\bafter (?:the |your |an )?(?:order|payment|full payment|purchase)", re.I)
STATUS = {"in_stock": "now", "ships_later": "pre", "preorder": "pre", "sold_out": "sold", "unavailable": "sold"}


def money(x):
    if x is None or isinstance(x, bool):
        return None
    if isinstance(x, (int, float)):
        return round(float(x), 2)
    m = re.search(r"([\d,]+(?:\.\d+)?)", str(x))
    return round(float(m.group(1).replace(",", "")), 2) if m else None


def to_status(r: dict) -> dict:
    """The agent's row in classify's status shape (tools/upkeep/classify.py), plus list_price and auto."""
    ident = r.get("identity")
    ev = str(r.get("evidence") or "")[:600]
    if ident != "match":
        why = f"{ident}: {r.get('identity_note') or r.get('page_product') or ''}".strip()
        if ident in ("blocked", "unclear"):   # 12-30: a page that did not load says nothing about the product; settle keeps the script's answer
            return {"status": "unknown", "evidence": ev or why, "how": "haiku-agent"}
        return {"status": "unknown", "evidence": ev or why, "how": "haiku-agent", "store_identity": why[:300]}
    st = STATUS.get(r.get("availability"), "unknown")
    usd = r.get("usd_us_store") is not False
    if not usd:   # 12-11 (Mac in Tokyo): a non-US store's stock and price are not US facts; settle drops it (nonus.py)
        return {"status": "unknown", "evidence": ev, "how": "haiku-agent", "non_us": True}
    price = money(r.get("price")) if usd else None
    x = {"status": st, "price": price, "evidence": ev, "how": "haiku-agent"}
    if st == "pre":
        wi = (r.get("waiting_item") or "").strip() or None
        if wi and not wi.lower().startswith("the "):   # the record's caveat reads "pre-order; the page says the ... ships"
            wi = "the " + wi
        x.update(ships_text=r.get("ships_text"), ships_date=r.get("ships_date"), waiting_item=wi)
        if AFTER_ORDER.search(str(x["ships_text"] or "")):
            x["ships_date"] = None   # audit 12-31: a wait counted from the shopper's own order is not a date (QIDI Q3D: it crept a day each day)
        if x["ships_date"]:
            try:
                sd = dt.date.fromisoformat(x["ships_date"])
            except ValueError:
                x["ships_date"] = sd = None
            # 12-06: a yearless month-day already past ("Cable ships late Nov", "ship around June 26", read in
            # December) came back as late Nov 2027 / Jun 26, 2027. A date over 180 days out whose year the store
            # never printed is a stale notice, not next year's: record it as a passed date.
            seen = f"{r.get('ships_text') or ''} {json.dumps(r.get('ship_words') or [])}"
            try:
                read = dt.date.fromisoformat(str(r.get("read_at") or "")[:10])
            except ValueError:
                read = dt.date.today()
            if sd and (sd - read).days > 180 and str(sd.year) not in seen:
                x.update(ships_date=None, ships_text="date passed, none given")
    if usd:
        x["list_price"] = money(r.get("list_price"))
        lp = x["list_price"]
        if lp is not None and price is not None and lp <= price:
            x["list_price"] = None
        cart = money(r.get("cart_total"))
        if cart is not None and price is not None:
            autos = [a for a in (r.get("auto_discounts") or []) if isinstance(a, dict) and a.get("applies_in_cart") is not False]
            if cart < price * 0.25:
                pass   # 12-31: a reservation deposit ($30 toward QIDI's $679 Q3D Combo) is not a discount; the record keeps what it had
            elif cart < price - 0.01:
                x["auto"] = {"label": (autos[0].get("label") if autos else None) or "automatic discount", "total": cart,
                             "first_order": any(a.get("first_order") for a in autos)}
            else:
                x["auto"] = None   # carted with no code and nothing came off
    return x


def cmd_merge(argv: list[str]) -> int:
    day = opt(argv, "--day") or dt.date.today().isoformat()
    d = day_dir(day)
    ps = store_products()
    have = results(d, {p["slug"] for p in ps})
    with (d / "agent-reads.jsonl").open("w") as f:
        for s, r in sorted(have.items()):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    st = {s: to_status(r) for s, r in have.items()}
    (d / "agent-status.json").write_text(json.dumps(st, indent=1, ensure_ascii=False) + "\n")
    from collections import Counter
    print(f"merged {len(st)} agent reads: " + ", ".join(f"{k} {v}" for k, v in Counter(x["status"] for x in st.values()).most_common())
          + f"; {sum(1 for x in st.values() if x.get('auto'))} with an automatic cart discount; "
          + f"{sum(1 for x in st.values() if x.get('store_identity'))} not the record's product", flush=True)
    return 0


def load_status(day: str) -> dict:
    f = day_dir(day) / "agent-status.json"
    return json.loads(f.read_text()) if f.exists() else {}


# ---------------------------------------------------------------- diff (trial)

def diff_rows(ag: dict, sc: dict) -> list[dict]:
    """Products where the agent's status and the script reader's (classify) disagree on stock, price or ship date."""
    rows = []
    for s, a in sorted(ag.items()):
        b = sc.get(s)
        if not b:
            continue
        diffs = []
        if a["status"] != b.get("status"):
            diffs.append(f"status agent {a['status']} / script {b.get('status')}")
        if a.get("price") is not None and b.get("price") is not None and abs(a["price"] - b["price"]) >= 0.01:
            diffs.append(f"price agent {a['price']} / script {b['price']}")
        if (a.get("ships_date") or None) != (b.get("ships_date") or None) and "pre" in (a["status"], b.get("status")):
            diffs.append(f"ships agent {a.get('ships_text')} / script {b.get('ships_text')}")
        if diffs:
            rows.append({"slug": s, "diffs": diffs})
    return rows


def diff_line(n: int, m: int, rows: list) -> str:
    """Barry 12-07: every run reports how often the agents and the script reader disagree."""
    from collections import Counter
    c = Counter(x.split(" ")[0] for r in rows for x in r["diffs"])
    pct = f"{100 * n / m:.1f}%" if m else "n/a"
    return f"agent vs script reader: {n} of {m} products disagree ({pct})" + (": " + ", ".join(f"{k} {v}" for k, v in c.most_common()) if c else "")


def cmd_diff(argv: list[str]) -> int:
    day = opt(argv, "--day") or dt.date.today().isoformat()
    d = day_dir(day)
    ag = load_status(day)
    f = d / "status-script.json" if (d / "status-script.json").exists() else d / "status.json"
    sc = json.loads(f.read_text()) if f.exists() else {}
    rows = diff_rows(ag, sc)
    (d / "agent-diff.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    print(diff_line(len(rows), sum(1 for s in ag if s in sc), rows) + f" -> {d / 'agent-diff.json'}")
    for r in rows[:40]:
        print(f"  {r['slug']}: {'; '.join(r['diffs'])}")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("run", "merge", "diff"):
        print(__doc__)
        sys.exit(2)
    sys.exit({"run": cmd_run, "merge": cmd_merge, "diff": cmd_diff}[sys.argv[1]](sys.argv[2:]))
