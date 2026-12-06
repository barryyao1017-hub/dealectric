"""Test harness for the shopper-view store read (12-05): compares three reads of the same 40 products, the Sonnet
shopper-view worker (worker.jsonl), today's script reader (baseline.jsonl) and two blind Fable auditors
(audit/aK-results.md), field by field, and writes the disputes a blind Fable adjudicator settles.

    python3.12 tools/storecheck/shoppertest.py disputes <dir>   # -> adjudicate/items.json (labels shuffled, sources hidden)
    python3.12 tools/storecheck/shoppertest.py score    <dir>   # after adjudicate/results.md -> score.md
"""
from __future__ import annotations

import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "upkeep"))

FIELDS = ["identity", "price", "list_price", "availability", "buy_now", "sold_by_amazon", "others_from"]
AMZ_ONLY = {"sold_by_amazon", "others_from"}


def money(x):
    if x is None:
        return None
    if isinstance(x, (int, float)):
        return round(float(x), 2)
    m = re.search(r"([\d,]+(?:\.\d+)?)", str(x))
    return round(float(m.group(1).replace(",", "")), 2) if m else None


def buy_now(av):
    return {"in_stock": "now", "ships_later": "later", "preorder": "later", "sold_out": "no", "unavailable": "no"}.get(av, "unclear")


def norm(r: dict, amazon: bool) -> dict:
    out = {"identity": r.get("identity"), "price": money(r.get("price")), "list_price": money(r.get("list_price")),
           "availability": r.get("availability"), "buy_now": buy_now(r.get("availability")),
           "ships_by": r.get("ships_by"), "ship_words": r.get("ship_words")}
    if amazon:
        out["sold_by_amazon"] = r.get("sold_by_amazon")
        out["others_from"] = money(r.get("others_from"))
    return out


def baseline_norm(b: dict, item: dict) -> dict:
    import classify as K
    st = b.get("status") or {}
    s = st.get("status")
    av = {"now": "in_stock", "pre": "preorder", "sold": "sold_out"}.get(s, "unclear")
    if s == "pre" and st.get("ships_text") and "pre-order" not in (st.get("evidence") or "").lower():
        av = "ships_later"
    amazon = item["amazon"]
    out = {"identity": "match", "price": money(st.get("price") or b.get("v_price") or (b.get("amazon") or {}).get("price")),
           "list_price": money(b.get("v_compare")), "availability": av, "buy_now": buy_now(av),
           "ships_by": st.get("ships_text"), "ship_words": [st.get("evidence")] if st.get("evidence") else []}
    if amazon:
        a = b.get("amazon") or {}
        r = {"amazon": a, "asked_asin": item["url"].rsplit("/", 1)[-1], "model": item["name"]}
        if K.amazon_identity(r):
            out["identity"] = "different_product"
        merch = (a.get("merchant") or "")
        out["sold_by_amazon"] = bool(re.search(r"(sold by|seller)\s*:?\s*amazon(\.com)?\b", merch, re.I)) if merch else (False if a.get("nofeatured") else None)
        out["others_from"] = K.others_from(a)
        out["list_price"] = None
    elif (b.get("variant_how") or "").startswith("named variant missing"):
        out["identity"] = "different_variant"
    return out


AGENTS = [("a", "auditor"), ("s", "sonnet_agent"), ("f", "fable_agent"), ("h", "haiku_agent")]
BOT = re.compile(r"bot check|captcha|robot check", re.I)


def agent_rows(d: Path, prefix: str) -> list[dict]:
    rows = []
    for f in sorted((d / "audit").glob(f"{prefix}[0-9]*-results.md")):
        t = f.read_text()
        rows += json.loads(re.findall(r"```json\s*(\{.*\})\s*```", t, re.S)[-1])["items"]
    return rows


NO_AMAZON = "--no-amazon" in sys.argv   # 12-05 b: Amazon's bot check blocked nearly every reader and adjudicator


def load(d: Path):
    """Every read of the folder by source name, plus (slug, field) pairs an Amazon bot check kept a reader from."""
    items = {x["slug"]: x for x in json.loads((d / "items.json").read_text()) if not (NO_AMAZON and x["amazon"])}
    srcs, botcheck = {}, set()
    for fn, name in (("worker.jsonl", "worker"), ("worker-v2.jsonl", "worker_v2")):
        if not (d / fn).exists():
            continue
        w = srcs.setdefault(name, {})
        for l in (d / fn).open():
            r = json.loads(l)
            if r["slug"] not in items:
                continue
            w[r["slug"]] = norm(r["read"], items[r["slug"]]["amazon"]) if "identity" in r["read"] else None
    if (d / "baseline.jsonl").exists():
        b = srcs.setdefault("baseline", {})
        for l in (d / "baseline.jsonl").open():
            r = json.loads(l)
            if r["slug"] not in items:
                continue
            b[r["slug"]] = baseline_norm(r, items[r["slug"]])
    for prefix, name in AGENTS:
        rows = agent_rows(d, prefix)
        if not rows:
            continue
        a = srcs.setdefault(name, {})
        for r in rows:
            if r["slug"] not in items:   # a reader that lengthened the slug (12-05 b: "...-single-apex-300")
                r["slug"] = next((k for k in items if r["slug"].startswith(k)), None) or \
                    (__import__("difflib").get_close_matches(r["slug"], list(items), 1, 0.93) or [r["slug"]])[0]
            if r["slug"] not in items:
                continue
            n = norm(r, items[r["slug"]]["amazon"])
            a[r["slug"]] = n | {"evidence": r.get("evidence")}
            if items[r["slug"]]["amazon"] and BOT.search(json.dumps(r.get("evidence"))):
                botcheck |= {(r["slug"], f) for f in FIELDS if n.get(f) is None}
    return items, srcs, botcheck


def same(f, a, b):
    if f in ("price", "list_price", "others_from"):
        return (a is None and b is None) or (a is not None and b is not None and abs(a - b) < 0.015)
    return a == b


def cmd_disputes(d: Path) -> int:
    items, srcs_all, botcheck = load(d)
    rng = random.Random(7)
    out = []
    for slug, it in items.items():
        srcs = {k: v.get(slug) for k, v in srcs_all.items() if slug in v}
        for f in FIELDS:
            if f in AMZ_ONLY and not it["amazon"]:
                continue
            if f == "buy_now":
                continue   # derived from availability
            vals = {k: (v or {}).get(f) if v else "NO READ" for k, v in srcs.items()}
            distinct = []
            for v in vals.values():
                if not any(same(f, v, x) for x in distinct):
                    distinct.append(v)
            if len(distinct) > 1:
                labels = list("ABCDE")[:len(distinct)]
                rng.shuffle(distinct)
                out.append({"slug": slug, "product": it["name"], "url": it["url"], "field": f,
                            "answers": dict(zip(labels, distinct))})
    a = d / "adjudicate"
    a.mkdir(exist_ok=True)
    (a / "items.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(out)} disputed fields on {len({x['slug'] for x in out})} products -> {a / 'items.json'}")
    return 0


def cmd_score(d: Path) -> int:
    items, srcs, botcheck = load(d)
    a = d / "adjudicate"
    disputes = json.loads((a / "items.json").read_text())
    res = {}
    for rf in sorted(a.glob("j*-results.md")):
        t = rf.read_text()
        res |= {(r["slug"], r["field"]): r for r in json.loads(re.findall(r"```json\s*(\{.*\})\s*```", t, re.S)[-1])["items"]}
    score = {k: {"right": 0, "wrong": 0, "unsettled": 0, "noread": 0} for k in srcs}
    per_field = {k: {} for k in srcs}
    wrong_rows = []
    for slug, it in items.items():
        for f in FIELDS:
            if (f in AMZ_ONLY and not it["amazon"]) or f == "buy_now":
                continue
            disp = next((x for x in disputes if x["slug"] == slug and x["field"] == f), None)
            for k, src in srcs.items():
                if slug not in src:   # this reader did not read the item (not a failed read)
                    continue
                r = src.get(slug)
                pf = per_field[k].setdefault(f, [0, 0])
                if not r:
                    score[k]["noread"] += 1
                    score[k]["wrong"] += 1
                    pf[1] += 1
                    continue
                v = r.get(f)
                if (slug, f) in botcheck:   # an Amazon bot check stopped a reader: unsettled for every reader
                    score[k]["unsettled"] += 1
                    continue
                if not disp:
                    score[k]["right"] += 1
                    pf[0] += 1
                    continue
                verdict = res.get((slug, f))
                if not verdict or verdict.get("correct") in (None, [], "unsettled"):
                    score[k]["unsettled"] += 1
                    continue
                lab = next((L for L, x in disp["answers"].items() if same(f, v, x)), None)
                ok = lab in (verdict["correct"] if isinstance(verdict["correct"], list) else [verdict["correct"]])
                score[k]["right" if ok else "wrong"] += 1
                pf[0 if ok else 1] += 1
                if not ok:
                    wrong_rows.append((k, slug, f, v, verdict.get("value"), verdict.get("why", "")[:160]))
    L = [f"# Shopper-view read test: score ({d.name})", "",
         "| Source | Fields right | Wrong | Unsettled | Accuracy |", "|---|---|---|---|---|"]
    for k, s in score.items():
        n = s["right"] + s["wrong"]
        L.append(f"| {k} | {s['right']} | {s['wrong']} | {s['unsettled']} | {100 * s['right'] / n:.1f}% |" if n else f"| {k} | 0 | 0 | 0 | n/a |")
    L += ["", "## By field (right / wrong)", "", "| Field | " + " | ".join(srcs) + " |", "|---|" + "---|" * len(srcs)]
    for f in FIELDS:
        if f == "buy_now":
            continue
        L.append(f"| {f} | " + " | ".join(f"{per_field[k].get(f, [0, 0])[0]} / {per_field[k].get(f, [0, 0])[1]}" for k in srcs) + " |")
    if botcheck:
        L += ["", f"Unsettled for every reader by an Amazon bot check: {', '.join(f'{s}.{f}' for s, f in sorted(botcheck))}"]
    L += ["", "## Wrong answers", ""]
    for k, slug, f, v, truth, why in sorted(wrong_rows):
        L.append(f"- {k} · {slug} · {f}: said {v!r}, right {truth!r}. {why}")
    (d / "score.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    cmd, d = sys.argv[1], Path(sys.argv[2])   # [--no-amazon]
    sys.exit({"disputes": cmd_disputes, "score": cmd_score}[cmd](d))
