#!/usr/bin/env python3.12
"""Rival products on Amazon (Barry, 2026-12-07): a rival row links the exact same item on Amazon US through our
Associates tag when Amazon sells it. This checks candidate listings and writes the record's "asin".

    python3.12 tools/rivalamazon.py read  CANDIDATES.json OUT.json   # open each candidate listing, one background tab at
                                                                    # Amazon's pace (amzprice.py): title, options, price
    python3.12 tools/rivalamazon.py judge OUT.json [--model M]       # a model compares each listing with the record:
                                                                    # same item (model, size, pack, kit contents) or not
    python3.12 tools/rivalamazon.py apply OUT.json                   # "asin" on every record judged the same item

CANDIDATES.json: [{"slug", "asin"}] (from a search, never trusted alone). apply writes the asin of every listing judged
the same item; it says only that Amazon sells it. Which store the row links is decided at every build from both prices
(src/rivalrule.py, Barry 12-08: the cheapest wins, Amazon within a small margin). A brand we have a program with is
never a rival and gets no asin here. Writes src/products.py: run apply under the repo lock. Stops on Amazon's bot check
and never clicks it.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "growth" / "evals"))
import amzprice as AP  # noqa: E402
import codesweep as C  # noqa: E402
import rivalcheck as RC  # noqa: E402

JS_MORE = r"""(()=>{
  const t = document.querySelector('#productTitle');
  const opts = [...document.querySelectorAll('#twister .selection, [id^="variation_"] .selection, #inline-twister-expanded-dimension-text-size_name, .inline-twister-dim-title-value')]
      .map(e => e.innerText.trim()).filter(Boolean).slice(0, 6);
  const by = document.querySelector('#bylineInfo');
  const bullets = [...document.querySelectorAll('#feature-bullets li')].slice(0, 4).map(e => e.innerText.trim().slice(0, 160));
  return {title: t ? t.innerText.trim().slice(0, 300) : null, options: opts, byline: by ? by.innerText.trim().slice(0, 80) : null, bullets};
})()"""


def cmd_read(argv) -> int:
    cands, out = json.loads(Path(argv[0]).read_text()), Path(argv[1])
    done = json.loads(out.read_text()) if out.exists() else {}
    tab = C.Tab("about:blank")
    try:
        for i, c in enumerate(cands):
            key = f"{c['slug']}|{c['asin']}"
            if key in done:
                continue
            r = AP.read_one(tab, c["asin"])
            if r.get("captcha"):
                print(f"bot check at {c['asin']}; stopping (never clicked). {len(done)} read.", flush=True)
                break
            try:
                r.update(tab.eval(JS_MORE) or {})
            except Exception:  # noqa: BLE001
                pass
            done[key] = {**c, **{k: r.get(k) for k in ("price", "avail", "title", "options", "byline", "bullets", "landed")}}
            out.write_text(json.dumps(done, indent=1, ensure_ascii=False) + "\n")
            if i % 25 == 0:
                print(f"{len(done)} read", flush=True)
            time.sleep(AP.PAUSE_S)
    finally:
        tab.close()
    print(f"read {len(done)} listings -> {out}", flush=True)
    return 0


JUDGE = """For each pair below, decide whether the Amazon US listing sells exactly the same item as our record: same
maker, same model number, same capacity / size / wattage / storage / memory, same pack count, same kit contents (a
station alone is not the station + panel kit; a 2-pack is not one unit; a different generation or model year is not the
same). A different colour of the same model counts as the same item. A listing that "landed" on another ASIN than the
one asked for is judged on what it shows. Be strict: when the title does not let you tell, answer "unsure".

Return ONLY a JSON object: {{"items": [{{"key": <copied>, "same": "yes" | "no" | "unsure", "why": "<one short line>"}}]}}

{pairs}"""


def cmd_judge(argv) -> int:
    f = Path(argv[0])
    model = argv[argv.index("--model") + 1] if "--model" in argv else "claude-sonnet-5-5"
    data = json.loads(f.read_text())
    rv = RC.rivals()
    todo = [(k, v) for k, v in data.items() if "same" not in v and v.get("title")]
    import evallib as E
    for i in range(0, len(todo), 40):
        chunk = todo[i:i + 40]
        pairs = "\n".join(json.dumps({"key": k, "record": {"name": rv.get(v["slug"], {}).get("name"), "model": rv.get(v["slug"], {}).get("model"),
                                                           "brand": rv.get(v["slug"], {}).get("brand"), "seller_price": rv.get(v["slug"], {}).get("price")},
                                      "amazon": {k2: v.get(k2) for k2 in ("title", "options", "byline", "bullets", "price", "landed")}}, ensure_ascii=False)
                          for k, v in chunk)
        schema = {"type": "object", "properties": {"items": {"type": "array", "items": {"type": "object", "properties": {
            "key": {"type": "string"}, "same": {"type": "string", "enum": ["yes", "no", "unsure"]}, "why": {"type": "string"}},
            "required": ["key", "same", "why"]}}}, "required": ["items"]}
        try:
            items = (E.claude_cli_json("You check product listings against records, strictly.", JUDGE.format(pairs=pairs), model,
                                       schema, timeout=1800) or {}).get("items") or []
        except RuntimeError as e:
            print(f"judge call failed: {e}", flush=True)
            items = []
        for it in items:
            if it.get("key") in data:
                data[it["key"]].update(same=it.get("same"), same_why=str(it.get("why") or "")[:200])
        f.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
        print(f"judged {min(i + 40, len(todo))}/{len(todo)}", flush=True)
    from collections import Counter
    print(Counter(v.get("same") for v in data.values()), flush=True)
    return 0


def _money(x):
    m = re.search(r"\d[\d,]*(?:\.\d+)?", str(x or ""))
    return float(m.group(0).replace(",", "")) if m else None


def cmd_apply(argv) -> int:
    data = json.loads(Path(argv[0]).read_text())
    rv = RC.rivals()
    sys.path.insert(0, str(ROOT / "src"))
    import products as P
    import rivalrule as RR
    progb = RR.program_brands(P.ALL_PRODUCTS)
    best: dict[str, dict] = {}
    skipped, dearer = [], []
    for v in data.values():
        r = rv.get(v["slug"])
        if v.get("same") != "yes" or not r or r.get("no_store"):
            continue
        if RR.norm_brand(r.get("brand")) in progb and not r.get("program_uncredited"):
            skipped.append(f"{v['slug']}: {r.get('brand')} is a brand we have a program with (our record and /go/ link)")
            continue
        asin = v.get("landed") or v["asin"]
        if v["slug"] not in best or (v.get("price") and not best[v["slug"]].get("price")):
            best[v["slug"]] = {**v, "asin": asin}
    for s, v in sorted(best.items()):
        RC.write(s, asin=v["asin"])
        amz, own = _money(v.get("price")), rv[s].get("price")
        if not RR.amazon_wins(amz, own):
            dearer.append(f"{s}: Amazon {v.get('price') or 'no price'} vs seller {own}")
    print(f"asin written on {len(best)} rival records; {len(dearer)} of them link the seller while Amazon is dearer "
          f"(the build re-decides daily); {len(skipped)} not written", flush=True)
    for x in skipped + dearer:
        print("  " + x)
    return 0


if __name__ == "__main__":
    cmds = {"read": cmd_read, "judge": cmd_judge, "apply": cmd_apply}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(2)
    sys.exit(cmds[sys.argv[1]](sys.argv[2:]))
