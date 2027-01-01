#!/usr/bin/env python3.12
"""Orders: how the learning loop asks the page flow for work (Barry 2026-12-20).

One job, one owner. The learning loop (growth/learnings/README.md) decides what the site should build next from the
week's traffic and sales; the page flow is the only workflow that builds, reworks and publishes pages, creates their
product records and maps clusters. The loop never edits a page, a record, clusters.json or the queue: it writes an
order here, and the next page flow run takes it in. Every order still passes the flow's own gates (sourced, one of ours
honestly top three, not covered): an order says where to look and what shape to try, never what to rank first.

    python3.12 tools/pageflow/orders.py add '<json>' | add --file order.json   # the loop's review writes an order
    python3.12 tools/pageflow/orders.py list [--all]                           # open orders and what became of each
    python3.12 tools/pageflow/orders.py show <id>
    python3.12 tools/pageflow/orders.py cancel <id> --why "..."
    python3.12 tools/pageflow/orders.py progress                               # recount every order from the queue

Kinds (the "kind" field):
  more      exploit: more pages for products or brands that sold or pages that drew. {cluster, leads: [{product|brand|page,
            weight, evidence}], shape: numbered|finder|product|<a shape tried before>, brief}
  shape     explore: a page shape the maps do not hold. {cluster, shape: {name, brief, example}, min_pages (>= 10 by
            Barry's rule; no upper limit)}
  coverage  explore: products we do not list from a brand that sells. {cluster, brand, brief}
  cluster   explore: a category to map and build. {cluster: <new id>, def: {name, noun, categories, tier, seeds}}
  rework    a copy change or paired test on a live page. {page: <slug>, brief}
  search    one exact search the loop's own harvest found open (tools/learnloop/harvest.py, Barry 2026-12-21; experiments
            H-14/H-15). {cluster, question, search_words: [ChatGPT's own searches], ptype: numbered|finder|shape (+ shape:
            {name, brief}), ours: [our slugs or store/Amazon URLs], ours_rank 1-3, top3, sources: [http], evidence: {the
            harvest's numbers}, exemplar, brief, experiment}
Common fields: mode (exploit|explore), why, data (the numbers behind it), hypothesis (the watch.json id that judges it).
The daily inbox also writes coverage orders, and cluster orders with an extra `brand` field, for a linked program or a
held code with no product record (growth/inbox/README.md steps 3-4; tools/brandflow/approvals.py reads them back).

What the page flow does with them (run.py sense, every run):
  cluster   added to growth/pageflow/clusters.json; its map is built like any cluster with no map;
  more, shape, coverage   the cluster's map is rebuilt with the open orders in its prompt (maps.py); the lines the map
            agent adds for an order carry its id, go through the gates (propose.py), score ahead of the flow's own
            lines and are picked first; the order's brief reaches the researchers and the page writer (driver.py);
  rework    queued as a rework of the page on its own map line, same URL (the retire rule's rework path), with the brief.
  search    gated as a line of its cluster (sourced, ours honestly top three, not covered; no demand gate: the harvest is its
            evidence) and queued at the top with the line inside the queue item (no map rebuild can drop it); the build
            runs the six angles on the question and writes the page on it directly (no probe list), the brief carried to
            the researchers and the writer.
States: open -> taken (cluster added / map rebuilt / rework queued) -> done (every line built or settled) or failed
(nothing honest to build: the reason says why). `result` counts lines, queued, built pages and what the gates refused,
which is what the loop's next review reads.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import propose as P  # noqa: E402

ORDERS = C.DATA / "orders.json"
KINDS = ("more", "shape", "coverage", "cluster", "rework", "search")
SEARCH_PTYPES = ("numbered", "finder", "shape")
MAP_KINDS = ("more", "shape", "coverage")
MIN_SHAPE_PAGES = 10      # Barry 12-20: a new shape is tried on at least ten pages; there is no upper limit


def order_maps() -> int:
    """How many ordered clusters one run may map before the clusters that are merely due (a map is one research agent)."""
    return int(os.environ.get("DLX_PF_ORDER_MAPS", "4"))


def load() -> dict:
    return C.jload(ORDERS) or {"seq": 0, "orders": []}


def save(d: dict) -> None:
    C.jsave(ORDERS, d)


def get(oid: str) -> dict | None:
    return next((o for o in load()["orders"] if o["id"] == oid), None)


def open_orders(cid: str | None = None, kinds: tuple = KINDS, states: tuple = ("open",)) -> list[dict]:
    return [o for o in load()["orders"] if o["status"] in states and o["kind"] in kinds and (cid is None or o.get("cluster") == cid)]


def validate(o: dict) -> list[str]:
    err = []
    if o.get("kind") not in KINDS:
        return [f"kind must be one of {KINDS}"]
    if o.get("mode") not in ("exploit", "explore"):
        err.append("mode must be exploit or explore")
    if not str(o.get("why") or "").strip():
        err.append("why is missing: the evidence in one or two sentences")
    cl = C.clusters()
    k = o["kind"]
    coming = {x["cluster"] for x in open_orders(kinds=("cluster",))}   # sense adds these before it maps, so an order may name one
    if k in MAP_KINDS + ("search",) and o.get("cluster") not in cl and o.get("cluster") not in coming:
        err.append(f"cluster {o.get('cluster')!r} is not in clusters.json (order kind 'cluster' adds one)")
    if k == "more":
        if not o.get("leads"):
            err.append("leads is empty: [{product|brand|page, weight, evidence}]")
        for l in o.get("leads") or []:
            if not (l.get("product") or l.get("brand") or l.get("page")):
                err.append(f"a lead names no product, brand or page: {l}")
    if k == "shape":
        s = o.get("shape") or {}
        if not (isinstance(s, dict) and s.get("name") and s.get("brief")):
            err.append("shape needs {name, brief, example}")
        elif not re.fullmatch(r"[a-z0-9-]{3,40}", s["name"]):
            err.append("shape.name is a short key: lowercase letters, digits and hyphens")
        if int(o.get("min_pages") or MIN_SHAPE_PAGES) < MIN_SHAPE_PAGES:
            err.append(f"min_pages is at least {MIN_SHAPE_PAGES} (Barry 12-20); there is no upper limit")
    if k == "coverage" and not o.get("brand"):
        err.append("coverage needs a brand")
    if k == "cluster":
        d = o.get("def") or {}
        cid = str(o.get("cluster") or "")
        if not re.fullmatch(r"[a-z0-9-]{3,40}", cid):
            err.append("cluster is the new cluster's id: lowercase letters, digits and hyphens")
        elif cid in cl:
            err.append(f"cluster {cid} already exists")
        for f in ("name", "noun", "categories", "seeds"):
            if not d.get(f):
                err.append(f"def.{f} is missing (see 'Adding a cluster' in growth/pageflow/README.md)")
        if d.get("tier", "new") not in P.TIER_SHARE:
            err.append(f"def.tier is one of {tuple(P.TIER_SHARE)}")
        if isinstance(d.get("seeds"), list) and len(d["seeds"]) != 3:
            err.append("def.seeds is three broad shopper prompts")
    if k == "rework":
        led = (C.jload(C.LEDGER) or {"pages": {}})["pages"]
        pg = led.get(str(o.get("page") or "").strip("/"))
        if not pg:
            err.append(f"page {o.get('page')!r} is not in the ledger")
        elif pg.get("kind") == "product":
            err.append("a product page is not reworked through the flow: its facts are the record's (tools/setfact.py)")
        if not str(o.get("brief") or "").strip():
            err.append("brief is missing: what to change and what the test compares")
    if k == "search":
        if not str(o.get("question") or "").strip():
            err.append("question is missing: the exact shopper question the harvest found open")
        if not isinstance(o.get("search_words"), list) or not o.get("search_words"):
            err.append("search_words is ChatGPT's own searches for the question (harvest.py order fills it)")
        if o.get("ptype") not in SEARCH_PTYPES:
            err.append(f"ptype is one of {SEARCH_PTYPES}")
        if o.get("ptype") == "shape" and not (isinstance(o.get("shape"), dict) and o["shape"].get("name") and o["shape"].get("brief")):
            err.append("a shape search order needs shape {name, brief}")
        if not o.get("ours"):
            err.append("ours is empty: our product slugs (or store / Amazon URLs) that honestly answer it")
        if not 1 <= int(o.get("ours_rank") or 0) <= 3:
            err.append("ours_rank is 1-3: where ours honestly places")
        if not isinstance(o.get("top3"), list) or not o["top3"]:
            err.append("top3: the honest top three, [{product, why}], ours among them")
        if not [x for x in o.get("sources") or [] if str(x).startswith("http")]:
            err.append("sources: at least one http source for the deciding fact")
        if len(str(o.get("brief") or "")) < 120:
            err.append("brief is the page writer's whole context: the gap, what the slot holders get wrong, the exemplar, what not to do (growth/learnings/harvest/CONTEXT.md)")
        if not isinstance(o.get("evidence"), dict) or "chats" not in o["evidence"]:
            err.append("evidence carries the harvest's numbers (chats, ours_in, exact, kinds, missing)")
    return err


def add(o: dict) -> dict:
    err = validate(o)
    if err:
        raise SystemExit("order refused:\n- " + "\n- ".join(err))
    with P.queue_lock():
        d = load()
        d["seq"] += 1
        o = {"id": f"O-{d['seq']}", "day": C.today(), **o, "status": "open", "result": {}}
        if o["kind"] == "shape":
            o["min_pages"] = int(o.get("min_pages") or MIN_SHAPE_PAGES)
        if o["kind"] == "rework":
            o["page"] = o["page"].strip("/")
            o["cluster"] = (C.jload(C.LEDGER) or {"pages": {}})["pages"][o["page"]].get("cluster") or ""
        d["orders"].append(o)
        save(d)
    return o


def update(oid: str, **kv) -> None:
    with P.queue_lock():
        d = load()
        for o in d["orders"]:
            if o["id"] == oid:
                res = kv.pop("result", None)
                o.update(kv)
                if res:
                    o["result"] = {**(o.get("result") or {}), **res}
        save(d)


# ---------------------------------------------------------------- the page flow's side (run.py sense)

def apply_clusters() -> list[str]:
    """Open cluster orders become entries of clusters.json. The page flow is the one writer of that file for the loop."""
    added = []
    path = C.DATA / "clusters.json"
    for o in open_orders(kinds=("cluster",)):
        doc = C.jload(path)
        cid, d = o["cluster"], o["def"]
        if cid in doc["clusters"]:
            update(o["id"], status="failed", result={"reason": "the cluster already exists"})
            continue
        doc["clusters"][cid] = {"name": d["name"], "noun": d["noun"], "categories": list(d["categories"]), "tier": d.get("tier", "new"),
                                "seeds": list(d["seeds"]), "order": o["id"]}
        C.jsave(path, doc)
        update(o["id"], status="taken", taken=C.today(), result={"note": "added to clusters.json; its map is built by the runs that follow"})
        added.append(cid)
    return added


def ordered_clusters() -> list[str]:
    """Clusters with an open map order, oldest order first: they are due whatever their map's age."""
    seen = []
    for o in open_orders(kinds=MAP_KINDS):
        if o["cluster"] in C.clusters() and o["cluster"] not in seen:
            seen.append(o["cluster"])
    return seen


def prompt_block(cid: str) -> str:
    """The section of the map prompt that carries the loop's open orders for this cluster."""
    ords = open_orders(cid, MAP_KINDS)
    if not ords:
        return ""
    recs = {p["slug"]: p for p in C.records()}
    out = ["""## Orders from the learning loop for this cluster (our own traffic and sales say where to look)
The learning loop reads what shoppers did each week and orders work here. Treat every order as a strong lead, never as a
verdict: each line you add for it still needs its sources and an honest top three, and a line we cannot honestly place
on is not added. For every line that answers an order, set "order" to the order's id. Rules for ordered lines:
- they are added on top of the lines you would list anyway, and an ordered line may rest on our own sales as its
  "asked" evidence (say so: "our sales: <what the order says>");
- several ordered lines may share a product, as long as each is a different question a shopper would search;
- when you cannot find as many honest lines as an order asks for, add the ones that hold and say under "unsourced"
  what stopped the rest, naming the order id."""]
    for o in ords:
        head = f"### {o['id']} ({o['mode']}, {o['kind']}; ordered {o['day']})\nWhy: {o['why']}"
        if o["kind"] == "more":
            rows = []
            for l in sorted(o["leads"], key=lambda l: -float(l.get("weight") or 0)):
                what = l.get("product") or l.get("brand") or ("/" + l["page"])
                name = f" ({recs[l['product']]['name']})" if l.get("product") in recs else ""
                rows.append(f"- {what}{name} | weight {l.get('weight', '?')} | {l.get('evidence', '')}")
            out.append(head + "\nLeads, strongest first (a product that sold, a brand whose order could not be tied to one "
                       "product, a page that drew shoppers):\n" + "\n".join(rows)
                       + f"\nWanted: more lines these products honestly win or place on, in the shape that worked: {o.get('shape') or 'numbered or finder'}."
                       " For a product lead: the other questions its buyers ask (its other deciding figures and breakpoints), and"
                       " the same question for its sibling models. For a brand lead: lines its best products place on, and"
                       " product lines for its models we do not list. For a page lead: the neighbouring breakpoints and"
                       " features of the question that page answers." + (f"\nBrief: {o['brief']}" if o.get("brief") else ""))
        elif o["kind"] == "shape":
            s = o["shape"]
            out.append(head + f"\nA page shape the maps do not hold yet: \"{s['name']}\". {s['brief']}"
                       + (f"\nExample question: {s['example']}" if s.get("example") else "")
                       + f"\nWanted: at least {o['min_pages']} lines of this shape, each a different question (there is no upper limit;"
                       " add every one that holds). Give each \"ptype\": \"shape\" and \"shape\": \"" + s["name"] + "\". Where the brief"
                       " says so, the question may name a brand or a model (the no-brand rule below is for the three standard types).")
        elif o["kind"] == "coverage":
            out.append(head + f"\nWanted: product lines (ptype \"product\") for {o['brand']} models sold on its approved program's store that"
                       " we do not list, and the lines those models place on. Check the store itself for the current range."
                       + (f"\nBrief: {o['brief']}" if o.get("brief") else ""))
    return "\n\n".join(out)


def brief_for(o: dict) -> str:
    """What the researchers and the page writer are told about the order behind a line."""
    if o["kind"] == "shape":
        s = o["shape"]
        return (f"Page shape \"{s['name']}\" (learning loop order {o['id']}, an experiment): {s['brief']}"
                + (f" Example question: {s['example']}" if s.get("example") else ""))
    if o["kind"] == "rework":
        return f"Rework ordered by the learning loop ({o['id']}): {o['brief']}"
    if o["kind"] == "search":
        ev = o.get("evidence") or {}
        kinds = ", ".join(f"{k} {v:.0%}" for k, v in list((ev.get("kinds") or {}).items())[:4] if isinstance(v, (int, float)))
        return (f"Search order {o['id']} from the learning loop's harvest (experiment {o.get('experiment', '-')}). This page answers exactly one "
                f"question: \"{o['question']}\". ChatGPT searched it as: {'; '.join(o['search_words'][:3])}. Use those words in the title, "
                f"the H1 and the first sentence as far as they read naturally, and answer the question directly in that first sentence.\n"
                f"What the harvest saw ({ev.get('chats', '?')} chats): our pages in {ev.get('ours_in', '?')}; {ev.get('exact', '?')} results answer it "
                f"exactly{(' (' + '; '.join(ev.get('exact_pages', [])[:3]) + ')') if ev.get('exact_pages') else ''}; slots held by {kinds or 'n/a'}"
                f"{(' - ' + ', '.join(ev.get('top', [])[:5])) if ev.get('top') else ''}. Missing for the shopper: {ev.get('missing', '')}\n"
                f"Honest picks: {'; '.join((t.get('product', '') + (' (' + t['why'] + ')' if t.get('why') else '')) if isinstance(t, dict) else str(t) for t in o.get('top3') or [])}; ours ({', '.join(map(str, o['ours']))}) place #{o['ours_rank']}.\n"
                + (f"Model it on: {o['exemplar']}\n" if o.get("exemplar") else "")
                + f"Brief: {o['brief']}\nWhat works under ChatGPT's current search (H-5): a precise question answered in the first sentence, the "
                "deciding figure from a primary or measured source, named and linked; never a broad roundup, nothing before the answer.")
    lead = "; ".join(str(l.get("product") or l.get("brand") or l.get("page")) for l in (o.get("leads") or [])[:6]) or o.get("brand", "")
    return (f"Ordered by the learning loop ({o['id']}, {o['mode']}): {o['why']}" + (f" Leads: {lead}." if lead else "")
            + (f" {o['brief']}" if o.get("brief") else ""))


def stamp_lines(cid: str, m: dict) -> None:
    """After a map build: every line the agent tied to an open order gets the order's brief (so the build needs no look-up
    later); an id that is not an open order of this cluster is dropped."""
    live = {o["id"]: o for o in open_orders(cid, MAP_KINDS, states=("open", "taken"))}
    for l in m.get("lines", []):
        oid = str(l.get("order") or "").strip()
        if not oid:
            l.pop("order", None)
            continue
        if oid not in live:
            if not l.get("order_brief"):      # a line an earlier map tied to an order since closed keeps its brief
                l.pop("order", None)
            continue
        l["order"], l["order_brief"] = oid, brief_for(live[oid])
        if live[oid]["kind"] == "shape":
            l["ptype"], l["shape"] = "shape", live[oid]["shape"]["name"]


def after_gate(cid: str, m: dict, items: list[dict]) -> list[dict]:
    """Record on each order of the cluster what the rebuilt map and the gates made of it."""
    out = []
    by = {i["line"]: i for i in items}
    for o in open_orders(cid, MAP_KINDS):
        lines = [l for l in m.get("lines", []) if l.get("order") == o["id"]]
        st = [by[l["id"]]["status"] if l["id"] in by else str(l.get("status") or "?") for l in lines]
        res = {"map_built": m.get("built"), "lines": len(lines), "queued": sum(1 for s in st if s == "queued"),
               "refused": sorted({f"{s}: {by[l['id']].get('reason', '')[:120]}" for l, s in zip(lines, st) if s.startswith("failed") and l["id"] in by})[:8],
               "note": next((u for u in m.get("unsourced", []) if o["id"] in str(u)), "")}
        short = o["kind"] == "shape" and res["lines"] < o["min_pages"]
        if short:
            res["short"] = f"{res['lines']} lines against a floor of {o['min_pages']}"
        update(o["id"], status="taken" if lines else "failed", taken=C.today(),
               result=res if lines else {**res, "reason": res["note"] or "the map agent found no honest line for it"})
        out.append({"order": o["id"], **res})
    return out


def queue_reworks() -> list[str]:
    """Open rework orders become queue items on the page's own map line (same URL), ahead of everything else."""
    queued = []
    led = (C.jload(C.LEDGER) or {"pages": {}})["pages"]
    for o in open_orders(kinds=("rework",)):
        pg = led.get(o["page"]) or {}
        m = C.jload(C.MAPS / f"{pg.get('cluster')}.json") or {}
        line = next((l for l in m.get("lines", []) if l["id"] == pg.get("line") or l.get("covered_by") == o["page"]), None)
        if not line or line.get("ptype") == "product":
            update(o["id"], status="failed", result={"reason": "the page answers no line on its cluster's map, so the flow has nothing to rebuild it on"})
            continue
        iid = f"{pg['cluster']}:rework:{o['page']}"
        with P.queue_lock():
            q = C.jload(C.QUEUE) or {"items": []}
            q["items"] = [i for i in q["items"] if i["id"] != iid]
            top = max((i.get("score", 0) for i in q["items"] if i["status"] == "queued"), default=1.0)
            q["items"].insert(0, {"id": iid, "cluster": pg["cluster"], "line": line["id"], "ptype": line["ptype"], "question": line["question"],
                                  "status": "queued", "reason": f"rework ({o['id']}): {o['brief'][:160]}", "score": round(top + 0.02, 3),
                                  "rework_of": o["page"], "order": o["id"], "order_brief": brief_for(o), "added": C.today(), "hunch": False})
            C.jsave(C.QUEUE, q)
        update(o["id"], status="taken", taken=C.today(), result={"queue_id": iid})
        queued.append(o["page"])
    return queued


def queue_searches() -> list[str]:
    """Open search orders become gated queue items at the top, each carrying its line (a map rebuild cannot drop it)."""
    queued = []
    led = C.jload(C.LEDGER) or {"pages": {}}
    for o in open_orders(kinds=("search",)):
        cid = o["cluster"]
        line = {"id": f"ord-{o['id'].lower()}", "question": o["question"], "ptype": o["ptype"], "why": o["why"], "sources": o["sources"],
                "asked": f"ChatGPT harvest {(o.get('evidence') or {}).get('batch', '')}: searched in {(o.get('evidence') or {}).get('chats', '?')} chats",
                "top3": [t if isinstance(t, dict) else {"product": str(t), "why": ""} for t in o.get("top3") or []], "ours": o["ours"], "ours_rank": int(o["ours_rank"]), "order": o["id"],
                "order_brief": brief_for(o), "fixed": True, "search_words": o["search_words"],
                **({"shape": o["shape"]["name"]} if o["ptype"] == "shape" else {})}
        g = P.gate_line(line, cid, led, with_demand=False)
        if not g["passed"]:
            update(o["id"], status="failed", taken=C.today(), result={"reason": f"gate {g['failed']}: {g.get('reason', '')}"})
            continue
        iid = f"{cid}:{line['id']}"
        with P.queue_lock():
            q = C.jload(C.QUEUE) or {"items": []}
            if any(i["id"] == iid for i in q["items"]):
                continue
            top = max((i.get("score", 0) for i in q["items"] if i["status"] == "queued"), default=1.0)
            q["items"].insert(0, {"id": iid, "cluster": cid, "line": line["id"], "ptype": line["ptype"], "question": line["question"],
                                  "status": "queued", "reason": f"search order {o['id']} ({o.get('experiment', '')})", "score": round(top + 0.01, 3),
                                  "order": o["id"], "order_brief": line["order_brief"], "line_data": line, "added": C.today(), "hunch": False,
                                  "gate": {k: v for k, v in g.items() if k != "depth"}})
            C.jsave(C.QUEUE, q)
        update(o["id"], status="taken", taken=C.today(), result={"queue_id": iid})
        queued.append(o["id"])
    return queued


def progress() -> list[dict]:
    """Recount every taken order from the queue: what is still queued, what was built (with the pages), what the build
    refused. An order with nothing left to build is done. Called at the end of every run, and by the loop's pack."""
    q = (C.jload(C.QUEUE) or {"items": []})["items"]
    led = (C.jload(C.LEDGER) or {"pages": {}})["pages"]
    pages_of = {}
    for slug, p in led.items():
        if p.get("order"):
            pages_of.setdefault(p["order"], []).append(slug)
    out = []
    for o in load()["orders"]:
        if o["status"] not in ("taken", "done") or o["kind"] == "cluster":
            continue
        mine = [i for i in q if i.get("order") == o["id"]]
        st = lambda p: sum(1 for i in mine if i["status"].startswith(p))  # noqa: E731
        pages = sorted(set(pages_of.get(o["id"], [])) | {i["page"] for i in mine if i.get("page") and i["status"] == "built"})
        res = {"queued": st("queued") + st("held"), "building": st("building"), "built": st("built"), "skipped": st("skipped"),
               "failed": st("failed"), "pages": pages}
        left = res["queued"] + res["building"]
        if o["kind"] == "shape":
            res["short"] = f"{len(pages)} pages against a floor of {o['min_pages']}" if not left and len(pages) < o["min_pages"] else ""
        status = "done" if mine and not left else o["status"]
        update(o["id"], status=status, result=res, **({"done": C.today()} if status == "done" and o["status"] != "done" else {}))
        out.append({"order": o["id"], "status": status, **res})
    return out


def summary(states: tuple = ("open", "taken")) -> str:
    rows = []
    for o in load()["orders"]:
        if o["status"] not in states:
            continue
        r = o.get("result") or {}
        what = {"more": lambda: "leads " + ", ".join(str(l.get("product") or l.get("brand") or l.get("page")) for l in o["leads"][:4]),
                "shape": lambda: f"shape {o['shape']['name']} (floor {o['min_pages']})", "coverage": lambda: f"brand {o['brand']}",
                "cluster": lambda: f"new cluster {o['cluster']}", "rework": lambda: f"/{o['page']}",
                "search": lambda: f"search ({o.get('experiment', '')}): {o['question'][:80]}"}[o["kind"]]()
        got = ", ".join(f"{k} {r[k]}" for k in ("lines", "queued", "built", "skipped", "failed") if r.get(k)) or r.get("reason") or r.get("note") or "not taken yet"
        rows.append(f"{o['id']} | {o['status']} | {o['mode']} {o['kind']} | {o.get('cluster', '')} | {what} | {got}"
                    + (f" | pages: {', '.join(r['pages'][:12])}" if r.get("pages") else "") + (f" | SHORT: {r['short']}" if r.get("short") else ""))
    return "\n".join(rows) or "(none)"


def main() -> int:
    a = sys.argv[1:]
    cmd = a[0] if a else "list"
    if cmd == "add":
        raw = Path(a[a.index("--file") + 1]).read_text() if "--file" in a else a[1]
        docs = json.loads(raw)
        for o in docs if isinstance(docs, list) else [docs]:
            n = add(o)
            print(f"{n['id']} added: {n['mode']} {n['kind']} {n.get('cluster') or n.get('page') or ''}")
    elif cmd == "list":
        print(summary(("open", "taken", "done", "failed", "cancelled") if "--all" in a else ("open", "taken")))
    elif cmd == "show":
        print(json.dumps(get(a[1]), indent=1, ensure_ascii=False))
    elif cmd == "cancel":
        update(a[1], status="cancelled", result={"reason": a[a.index("--why") + 1] if "--why" in a else "cancelled"})
        print(a[1], "cancelled")
    elif cmd == "progress":
        for r in progress():
            print(r)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
