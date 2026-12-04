"""Daily blind audit of the store check (Barry, 2026-12-04).

The store check fixes what it finds; this measures how well it does that, in both directions:
  * flagged: pages the run touched today (pages the page step edited, the pages of every changed product, pages the
    lint flagged). Errors here are wrong fixes (precision).
  * fine: every other page, drawn by last-30-day shopper visits (most of the draw) and uniformly (the rest). Errors here
    are what the check missed (recall).
Auditors get one mixed list each and never learn which page came from which stratum. They read only the live pages and
the live stores, and end their results file with a JSON block that `record` reads.

    python3.12 tools/storecheck/audit.py sample  [--day D] [--auditors 2] [--pages 7] [--seed N]
        writes growth/storecheck/<D>/audit/: BRIEF.md (the auditor brief), a1.txt, a2.txt (one slug per line),
        strata.json (which page came from where; not for the auditors)
    python3.12 tools/storecheck/audit.py record  [--day D]
        reads aK-results.md, writes audit/findings.json: one entry per finding with "cause": null
    (the agent re-reads each finding at the store and sets "cause" to miss / bad_fix / drift / repeat:<pattern no.> /
     auditor_error, and "fixed": true/false)
    python3.12 tools/storecheck/audit.py close   [--day D]
        refuses while a finding has no cause; appends the day's pages and findings to growth/storecheck/audit-log.jsonl
    python3.12 tools/storecheck/audit.py summary [--days 7]
        the rolling line for the daily update: wrong and inconsistent share per stratum, findings by cause, repeats

Rounds 4 to 7 of the 12-03/12-04 fact check settled at about 1-2% wrong claims and did not go lower, because each round
fixed only the instances it was shown. The targets: 1% or less wrong overall, zero repeats of a known pattern.
"""
from __future__ import annotations

import datetime as dt
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "growth" / "storecheck"
LOG = OUT / "audit-log.jsonl"
TEMPLATE = OUT / "audit-brief.md"
SKIP = {"index", "about", "agents", "disclosure", "privacy", "terms", "products", "feedback", "contact", "404", "codes",
        "how-we-test", "methodology"}
CAUSES = {"miss", "bad_fix", "drift", "auditor_error"}


def opt(argv, name, default=None):
    return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else default


def day_dir(argv) -> Path:
    d = opt(argv, "--day")
    if not d:
        days = sorted(p.parent.name for p in OUT.glob("2*/state.json"))
        d = days[-1] if days else dt.date.today().isoformat()
    return OUT / d


def all_pages() -> list[str]:
    sm = (ROOT / "docs" / "sitemap.xml").read_text()
    out = []
    for u in re.findall(r"<loc>https://dealectric\.com/([^<]*)</loc>", sm):
        u = u.strip("/")
        if u and "/" not in u and u not in SKIP and (ROOT / "docs" / f"{u}.html").exists():
            out.append(u)
    return sorted(set(out))


def visits() -> dict[str, int]:
    sys.path.insert(0, str(ROOT / "growth" / "evals"))
    try:
        import evallib as E
        rows, err = E.d1_query("SELECT page, COUNT(*) n FROM dash_hv WHERE bot_like=0 AND day >= date('now','-30 days') GROUP BY page")
        if err:
            print(f"visits: {err}; drawing uniformly", file=sys.stderr)
            return {}
        return {str(r["page"]).strip("/"): int(r["n"]) for r in rows}
    except Exception as e:   # the draw still works without traffic
        print(f"visits: {e}; drawing uniformly", file=sys.stderr)
        return {}


def flagged_pages(state: dict) -> set[str]:
    out = {x["page"].strip("/") for x in (state.get("pages") or {}).get("pages", [])}
    out |= {r["page"] for r in (state.get("lint") or {}).get("findings", [])}
    idx_f = ROOT / "growth" / "stock" / "page-index.json"
    if idx_f.exists():
        index = json.loads(idx_f.read_text())
        for slug in state.get("changed") or {}:
            out |= {x["page"].strip("/") for x in index.get("products", {}).get(slug, [])}
    return out


def weighted(pool: list[str], k: int, w: dict[str, int], rng: random.Random) -> list[str]:
    pool, out = list(pool), []
    while pool and len(out) < k:
        weights = [w.get(p, 0) + 1 for p in pool]
        p = rng.choices(pool, weights=weights)[0]
        out.append(p)
        pool.remove(p)
    return out


def cmd_sample(argv) -> int:
    d = day_dir(argv)
    st_f = d / "state.json"
    state = json.loads(st_f.read_text()) if st_f.exists() else {}
    n_aud, per = int(opt(argv, "--auditors", 2)), int(opt(argv, "--pages", 7))
    rng = random.Random(int(opt(argv, "--seed", int(d.name.replace("-", "")))))
    pages = all_pages()
    w = visits()
    flagged = sorted(flagged_pages(state) & set(pages))
    fine = [p for p in pages if p not in set(flagged)]
    total = n_aud * per
    k_flag = min(len(flagged), total // 2)
    pick_flag = weighted(flagged, k_flag, w, rng)
    k_fine = total - k_flag
    k_uniform = max(1, k_fine // 5)   # one in five drawn uniformly, so pages without visits are measured too
    pick_fine = weighted(fine, k_fine - k_uniform, w, rng)
    rest = [p for p in fine if p not in pick_fine]
    pick_fine += rng.sample(rest, min(k_uniform, len(rest)))
    strata = {p: "flagged" for p in pick_flag} | {p: "fine" for p in pick_fine}
    order = list(strata)
    rng.shuffle(order)
    a = d / "audit"
    a.mkdir(parents=True, exist_ok=True)
    for i in range(n_aud):
        (a / f"a{i + 1}.txt").write_text("\n".join(order[i::n_aud]) + "\n")
    (a / "strata.json").write_text(json.dumps({"day": d.name, "flagged_pool": len(flagged), "fine_pool": len(fine),
                                               "visits_read": bool(w), "strata": strata}, indent=1) + "\n")
    (a / "BRIEF.md").write_text(TEMPLATE.read_text().replace("{AUDIT_DIR}", str(a)))
    print(f"audit sample {d.name}: {len(pick_flag)} flagged of {len(flagged)}, {len(pick_fine)} fine of {len(fine)}, "
          f"{n_aud} auditors -> {a}")
    return 0


def parse_results(f: Path) -> dict:
    t = f.read_text()
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", t, re.S)
    if not blocks:
        raise SystemExit(f"{f}: no ```json block at the end (the brief's Output section asks for one)")
    return json.loads(blocks[-1])


def cmd_record(argv) -> int:
    d = day_dir(argv)
    a = d / "audit"
    strata = json.loads((a / "strata.json").read_text())["strata"]
    pages, findings = [], []
    for f in sorted(a.glob("a*-results.md")):
        j = parse_results(f)
        for p in j.get("pages", []):
            p["stratum"] = strata.get(p.get("page", "").strip("/"), "unknown")
            p["auditor"] = f.stem.split("-")[0]
            pages.append(p)
        for x in j.get("findings", []):
            if x.get("verdict") in ("wrong", "inconsistent"):
                x["stratum"] = strata.get(x.get("page", "").strip("/"), "unknown")
                x["auditor"] = f.stem.split("-")[0]
                x.setdefault("cause", None)
                x.setdefault("fixed", None)
                findings.append(x)
    old = json.loads((a / "findings.json").read_text()) if (a / "findings.json").exists() else {}
    keep = {(x["page"], x.get("quote", "")[:80]): x for x in old.get("findings", [])}
    for x in findings:   # keep causes already written on a rerun
        o = keep.get((x["page"], x.get("quote", "")[:80]))
        if o:
            x["cause"], x["fixed"] = o.get("cause"), o.get("fixed")
    (a / "findings.json").write_text(json.dumps({"day": d.name, "pages": pages, "findings": findings}, indent=1, ensure_ascii=False) + "\n")
    chk = sum(int(p.get("checked", 0)) for p in pages)
    print(f"audit {d.name}: {len(pages)} pages, {chk} claims, {len(findings)} wrong or inconsistent -> {a / 'findings.json'}")
    for i, x in enumerate(findings):
        print(f"  [{i}] {x['stratum']:7} {x['verdict']:12} {x['page']}: {x.get('quote', '')[:140]}")
    return 0


def cmd_close(argv) -> int:
    d = day_dir(argv)
    j = json.loads((d / "audit" / "findings.json").read_text())
    bad = [x for x in j["findings"] if not (x.get("cause") in CAUSES or re.fullmatch(r"repeat:\d+", str(x.get("cause"))))]
    if bad:
        raise SystemExit(f"{len(bad)} findings have no cause yet (miss / bad_fix / drift / repeat:<n> / auditor_error): "
                         + "; ".join(x["page"] for x in bad))
    lines = [l for l in (LOG.read_text().splitlines() if LOG.exists() else []) if json.loads(l).get("day") != d.name]
    for p in j["pages"]:
        lines.append(json.dumps({"day": d.name, "kind": "page", **p}, ensure_ascii=False))
    for x in j["findings"]:
        lines.append(json.dumps({"day": d.name, "kind": "finding", **x}, ensure_ascii=False))
    LOG.write_text("\n".join(lines) + "\n")
    print(f"audit {d.name} closed: {len(j['pages'])} pages, {len(j['findings'])} findings -> {LOG.relative_to(ROOT)}")
    print(summary(7))
    return 0


def summary(days: int = 7) -> str:
    if not LOG.exists():
        return "audit: no runs logged yet"
    rows = [json.loads(l) for l in LOG.read_text().splitlines() if l.strip()]
    last = sorted({r["day"] for r in rows})[-days:]
    rows = [r for r in rows if r["day"] in last]
    out = []
    tot_c = tot_w = 0
    for s in ("flagged", "fine"):
        ps = [r for r in rows if r["kind"] == "page" and r.get("stratum") == s]
        c = sum(int(p.get("checked", 0)) for p in ps)
        w = sum(int(p.get("wrong", 0)) for p in ps)
        i = sum(int(p.get("inconsistent", 0)) for p in ps)
        tot_c, tot_w = tot_c + c, tot_w + w
        out.append(f"{s} {w}/{c} wrong ({100 * w / c:.1f}%), {i} inconsistent" if c else f"{s} none")
    causes: dict[str, int] = {}
    for f in (r for r in rows if r["kind"] == "finding"):
        k = "repeat" if str(f.get("cause", "")).startswith("repeat") else str(f.get("cause"))
        causes[k] = causes.get(k, 0) + 1
    rate = f"{100 * tot_w / tot_c:.1f}%" if tot_c else "n/a"
    return (f"audit {len(last)}d ({last[0]}..{last[-1]}): {rate} wrong overall; " + "; ".join(out)
            + "; findings by cause: " + (", ".join(f"{k} {v}" for k, v in sorted(causes.items())) or "none")
            + f"; repeats of known patterns: {causes.get('repeat', 0)} (target 0)")


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("sample", "record", "close", "summary"):
        print(__doc__)
        return 2
    if argv[0] == "summary":
        print(summary(int(opt(argv, "--days", 7))))
        return 0
    return {"sample": cmd_sample, "record": cmd_record, "close": cmd_close}[argv[0]](argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
