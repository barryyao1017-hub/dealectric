#!/usr/bin/env python3.12
"""The review's input (DLC-454): exact tables from growth/learnings/trend.jsonl and the page ledger, and what every
routine and session changed since the last review. Code computes the numbers so the reviewing model never counts by
eye; the model reads this, then the sources it lists, then anything else it wants.

    python3.12 tools/learnloop/pack.py [--since YYYY-MM-DD]   # -> growth/learnings/reviews/<today>/pack.md

Windows: W = the last 7 complete Pacific days, P = the 7 before, M = the last 28.
"""
from __future__ import annotations

import argparse
import collections
import json
import subprocess
import sys

import daily as Y
import data as D
import record as R

sys.path.insert(0, str(D.ROOT / "tools/pageflow"))


def git(*a) -> str:
    return subprocess.run(["git", *a], cwd=D.ROOT, capture_output=True, text=True).stdout


def rev_before(day: str) -> str:
    return git("log", "-1", f"--before={day}T00:00:00", "--format=%H").strip()


def json_at(rev: str, path: str):
    try:
        return json.loads(git("show", f"{rev}:{path}")) if rev else None
    except ValueError:
        return None


def table(rows: list[list], head: list[str]) -> list[str]:
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out


def dim_table(trend: dict, y: str, dim: str, top: int, sort_key: str = "score") -> list[str]:
    W, P, M = Y.agg(Y.window(trend, y, 7), dim), Y.agg(Y.window(trend, D.day_add(y, -7), 7), dim), Y.agg(Y.window(trend, y, 28), dim)
    keys = set(W) | set(M)
    score = lambda k: M[k].get("visitors", 0) + 3 * M[k].get("clicks", 0) + 30 * M[k].get("sales", 0)  # noqa: E731
    rows = []
    for k in sorted(keys, key=lambda k: -score(k))[:top]:
        f = lambda C, m: C.get(k, {}).get(m, 0)  # noqa: E731
        rows.append([k, f(W, "visitors"), f(P, "visitors"), f(M, "visitors"), f(W, "clicks"), f(P, "clicks"), f(M, "clicks"),
                     f(W, "sales"), f(P, "sales"), f(M, "sales"), Y.money(f(M, "commission_c"))])
    return table(rows, [dim, "vis W", "vis P", "vis M", "clk W", "clk P", "clk M", "sales W", "sales P", "sales M", "comm M"])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="what changed since (default: the last review, else 7 days)")
    ap.add_argument("--out", help="the review's folder name under reviews/ (default: the Pacific day)")
    a = ap.parse_args()
    today = D.pt_today()
    y = D.day_add(today, -1)
    st = Y.state()
    since = a.since or st["last_review"] or D.day_add(today, -7)
    trend = R.load_trend()
    L = [f"# Review pack {today}", "", f"Data through {y} (Pacific). W = {D.day_add(y, -6)}..{y}, P = the 7 days before, "
         f"M = {D.day_add(y, -27)}..{y}. Changes since {since}.", ""]

    # --- totals
    W, P, M = Y.window(trend, y, 7), Y.window(trend, D.day_add(y, -7), 7), Y.window(trend, y, 28)
    rows = [[m, Y.tot(W, m), Y.tot(P, m), Y.tot(M, m)] for m in ("visitors", "views", "clicks", "sales", "mcp_calls", "chatgpt_reads")]
    rows.append(["commission", Y.money(Y.tot(W, "commission_c")), Y.money(Y.tot(P, "commission_c")), Y.money(Y.tot(M, "commission_c"))])
    amzW = sum((d.get("amazon") or {}).get("ordered_items") or 0 for d in W)
    amzM = sum((d.get("amazon") or {}).get("ordered_items") or 0 for d in M)
    rows.append(["Amazon items ordered", amzW, "", amzM])
    L += ["## Totals"] + table(rows, ["", "W", "P", "M"]) + [""]
    days = [[d["day"], d["totals"].get("visitors", 0), d["totals"].get("clicks", 0), d["totals"].get("sales", 0),
             Y.money(d["totals"].get("commission_c", 0))] for d in reversed(Y.window(trend, y, 28))]
    L += ["### By day (28 days)"] + table(days, ["day", "visitors", "clicks", "sales", "commission"]) + [""]

    for dim, top in (("platform", 15), ("cluster", 30), ("brand", 40), ("product", 50), ("page", 60)):
        L += [f"## By {dim} (top {top} by visitors + 3x clicks + 30x sales over M)"] + dim_table(trend, y, dim, top) + [""]

    # --- every sale in M, how it was matched
    L += ["## Sales, 28 days (product match: subid > price > price~ > price+click > price? > brand)"]
    srows = []
    for d in reversed(M):
        for s in d["sales"]:
            srows.append([d["day"], s["advertiser"], f"${s['sale']:,.2f}", f"${s['commission']:,.2f}", s["product"] or "",
                          s["method"], ", ".join((s.get("candidates") or [])[1:4]), s.get("page") or "", s.get("platform") or "",
                          s.get("cluster") or "", s.get("voucher") or ""])
    L += table(srows, ["day", "brand", "sale", "comm", "product", "method", "other candidates", "page", "platform", "cluster", "code"]) + [""]

    # --- pages: new ones and the ledger's cells
    try:
        import ledger as LG
        led = LG.build()
        cells = LG.scores(led)
        new = sorted(((s, p) for s, p in led["pages"].items() if (p.get("published") or "") >= D.day_add(y, -27)),
                     key=lambda sp: sp[1]["published"], reverse=True)
        L += [f"## Pages published in the last 28 days: {len(new)}, by cluster and type (pages, visited, visits, clicks, sales)"]
        nc = collections.defaultdict(collections.Counter)
        for s, p in new:
            c = nc[(p.get("cluster") or "-", p.get("ptype") or "-")]
            c.update(pages=1, visited=int(p.get("visits", 0) > 0), visits=p.get("visits", 0), clicks=p.get("clicks", 0), sales=p.get("sales", 0))
        L += table([[cl, pt, c["pages"], c["visited"], c["visits"], c["clicks"], c["sales"]]
                    for (cl, pt), c in sorted(nc.items(), key=lambda kv: -kv[1]["pages"])], ["cluster", "type", "pages", "visited", "visits", "clicks", "sales"])
        hit = [sp for sp in new if sp[1].get("visits") or sp[1].get("clicks") or sp[1].get("sales")]
        L += ["", f"### The {min(len(hit), 60)} new pages that drew anyone (of {len(new)})"]
        L += table([[f"[{s}](https://dealectric.com/{s})", p["published"], p.get("cluster", ""), p.get("ptype", ""), p.get("visits", 0),
                     p.get("clicks", 0), p.get("sales", 0)] for s, p in sorted(hit, key=lambda sp: -(sp[1].get("visits", 0) + 3 * sp[1].get("clicks", 0)))[:60]],
                   ["page", "published", "cluster", "type", "visits", "clicks", "sales"])
        L += ["", "## Ledger: every page 7+ days old by cluster and page type (pages, visited, visits, per page, clicks, sales)"]
        crow = []
        for cl, by in sorted(cells.items()):
            if cl.startswith("_"):
                continue
            for pt, c in sorted(by.items()):
                crow.append([cl, pt, c["pages"], c["visited"], c["visits"], c["per_page"], c["clicks"], c["sales"]])
        L += table(crow, ["cluster", "type", "pages", "visited", "visits", "per page", "clicks", "sales"]) + [""]
    except Exception as e:  # noqa: BLE001
        L += [f"## Ledger: not built ({e})", ""]

    # --- what changed
    rev = rev_before(since)
    L += [f"## What changed since {since}"]
    log = git("log", f"--since={since}T00:00:00", "--format=%cs %s").splitlines()
    groups = collections.defaultdict(list)
    for line in log:
        subj = line[11:]
        head = subj.split(":")[0] if ":" in subj[:32] else " ".join(subj.split()[:2])
        key = head.lower().replace("storecheck", "store check").split(" 20")[0]
        groups[key].append(line[:200])
    L.append(f"- {len(log)} commits: " + ", ".join(f"{k} {len(v)}" for k, v in sorted(groups.items(), key=lambda kv: -len(kv[1]))))
    routine = ("pageflow", "store check", "inbox", "gap page", "product record", "merge main", "docs")
    for k, v in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        if k in ("gap page", "product record"):
            L.append(f"  - {k}: " + ", ".join(sorted({next((t.strip("/") for t in x.split() if t.startswith("/")), x.split()[-1]) for x in v}))[:3000])
        elif k not in routine:
            L += [f"  - {x}" for x in v[:15]]
    old_links, new_links = json_at(rev, "src/links.json") or {}, json.loads((D.ROOT / "src/links.json").read_text())
    for net in new_links:
        if net.startswith("_") or not isinstance(new_links[net], dict):
            continue
        added = set(new_links[net]) - set((old_links.get(net) or {}))
        gone = set((old_links.get(net) or {})) - set(new_links[net])
        if added or gone:
            L.append(f"- programs on {net}: added {sorted(added) or '-'}; removed {sorted(gone) or '-'}")
    oc = {(c.get("brand"), c.get("code")) for c in (json_at(rev, "src/coupons.json") or []) if isinstance(c, dict)}
    nc = {(c.get("brand"), c.get("code")) for c in D.coupons()}
    L.append(f"- codes added: {sorted(nc - oc) or '-'}; removed: {sorted(oc - nc) or '-'}")
    ocl = set(((json_at(rev, "growth/pageflow/clusters.json") or {}).get("clusters") or {}))
    ncl = set(json.loads((D.ROOT / "growth/pageflow/clusters.json").read_text())["clusters"])
    L.append(f"- clusters: {len(ncl)} now; added {sorted(ncl - ocl) or '-'}; removed {sorted(ocl - ncl) or '-'}")
    L.append("- routine reports to read: " + ", ".join(
        sorted(str(p.relative_to(D.ROOT)) for p in (D.ROOT / "growth/inbox").glob("20??-??-??.md") if p.stem >= since)   # any year (DLC-510: "2026-*" broke on 01-01)
        + sorted(str(p.relative_to(D.ROOT)) for p in (D.ROOT / "growth/storecheck").glob("*/REPORT.md") if p.parent.name >= since)))
    pf = [json.loads(x) for x in (D.ROOT / "growth/pageflow/log.jsonl").read_text().splitlines() if x.strip()]
    pf = [r for r in pf if str(r.get("date", "")) >= since]
    L.append(f"- page flow runs: " + "; ".join(f"{r.get('date')}: {sum(len(b.get('built') or []) for b in r.get('batches') or [])} built"
                                              + (f", stopped {r['stopped']}" if r.get("stopped") else "") for r in pf))
    L.append("")

    # --- explore and exploit (Barry 12-20): the orders given to the page flow, the canary, and where the new inputs are
    try:
        import orders as OR
        L += ["## Orders given to the page flow (tools/pageflow/orders.py; open, taken, and the last 28 days' finished ones)",
              "id | status | mode kind | cluster | what | result", OR.summary(("open", "taken")), "",
              "Finished or refused:", "\n".join(x for x in OR.summary(("done", "failed", "cancelled")).splitlines()[-40:]), ""]
    except Exception as e:  # noqa: BLE001
        L += [f"## Orders: not read ({e})", ""]
    try:
        import citecanary as K
        rows = K.load_trend()[-28:]
        L += ["## Citation canary (Codex CLI, fixed prompts: a page of ours in OpenAI's search results; app = the calibration chats)"]
        L += table([[r["day"], r.get("n", ""), r.get("present", ""), r.get("cited", ""), (r.get("app") or {}).get("n", ""),
                     (r.get("app") or {}).get("present", ""), (r.get("app") or {}).get("linked", ""),
                     f"{(r.get('app') or {}).get('agree_present', '')}/{(r.get('app') or {}).get('pairs', '')}" if r.get("app") else "",
                     r.get("skipped") or r.get("app_note") or ""] for r in rows],
                   ["day", "prompts", "in results", "linked", "app prompts", "app in results", "app linked", "agree", "note"]) + [""]
    except Exception as e:  # noqa: BLE001
        L += [f"## Citation canary: not read ({e})", ""]
    L += ["## Inputs to this review's orders (run after this pack, same --out folder)",
          "- `python3.12 tools/learnloop/leads.py` -> leads.md (every sale and every drawing page as a lead), orders-draft.json",
          "- `python3.12 tools/learnloop/demand.py demand` -> demand.md (what was asked for that we do not serve)",
          "- `python3.12 tools/learnloop/demand.py rivals --deep 3` -> rivals.md (who is linked where we no longer are)", ""]

    # --- the loop's own state
    acts = [json.loads(x) for x in (D.LEARN / "actions.jsonl").read_text().splitlines() if x.strip()]
    due = [x for x in acts if not x.get("result") and str(x.get("check_on", "9999")) <= today]
    L += [f"## Actions due for judging ({len(due)} of {len(acts)} logged)"] + [f"- {x['day']}: {x['action']} — expected: {x.get('expect')}" for x in due] + [""]
    w = json.loads((D.LEARN / "watch.json").read_text())
    L += [f"## Open hypotheses ({sum(1 for h in w['hypotheses'] if h.get('status', 'open') == 'open')})"]
    for h in w["hypotheses"]:
        if h.get("status", "open") == "open":
            ev = h.get("evidence") or []
            sums = collections.Counter()
            for e in ev[-28:]:
                sums.update(e["values"])
            exp = ""
            if h.get("kind") == "experiment":   # Barry 12-20: an experiment names its orders, its budget, when it is killed and what graduates it
                due = " DUE: judge it now" if str(h.get("kill_on", "9999")) <= today else ""
                exp = (f" [EXPERIMENT{due}; orders {', '.join(h.get('orders') or []) or '-'}; budget: {h.get('budget', '?')}; "
                       f"kill on {h.get('kill_on', '?')} unless: {h.get('graduate_if', '?')}]")
            L.append(f"- {h['id']} (opened {h.get('opened')}): {h['claim']}{exp} — last {min(len(ev), 28)} days: "
                     + ", ".join(f"{k} {v:g}" for k, v in sums.items()))
    L.append("")
    out = D.LEARN / "reviews" / (a.out or today) / "pack.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n")
    print(f"{out.relative_to(D.ROOT)}: {len(L)} lines, ~{len(out.read_text()) // 4} tokens")
    return 0


if __name__ == "__main__":
    sys.exit(main())
