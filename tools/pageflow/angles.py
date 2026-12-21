#!/usr/bin/env python3.12
"""Angle-first pages (Barry 2026-12-13): a queued line is a seed topic. Its six angles are researched first; an Astra
agent then lists the shopper questions those findings answer; one plain ChatGPT chat probes each; the questions whose
ChatGPT results are weakest (no dedicated cited pages, no catalog cards, no prices) and whose searches differ become one
page each, at most one per lead angle. growth/pageflow/README.md, "Angle-first pages".

Called through tools/pageflow/driver.py (angles | probes | pick <run>); run.py's pipeline calls those steps.
Switch off with DLX_PF_ANGLE_FIRST=0 (then the old one-question, one-page flow runs).
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import os
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import common as C  # noqa: E402

N_PROBES = int(os.environ.get("DLX_PF_PROBES") or 8)
PAGES_PER_SEED = int(os.environ.get("DLX_PF_PAGES_PER_SEED") or 6)
LEAD_ANGLES = "ABCDE"   # F (whole category, priced) feeds every page's table; it never leads (abpage's compose rule)


def on() -> bool:
    return os.environ.get("DLX_PF_ANGLE_FIRST", "1") != "0"


def is_af(run: str) -> bool:
    """A run is angle-first once its probes were written (runs started before 12-13 stay one-question runs)."""
    return (C.RUNS / run / "probes.json").exists()


def seeds(qs: list[dict]) -> list[dict]:
    return [q for q in qs if not q.get("parent") and q["ptype"] != "product"]


def child_folder(seed: str, i: int, run: str = "") -> str:
    """Unique per run (a later run's probe list differs, so it must never find an earlier run's draft in its folder)."""
    tag = re.sub(r"^\d{4}-(\d\d)-(\d\d)-pf-(\d+)$", r"\1\2p\3", run) if run else ""
    return f"{seed[:44].rstrip('-')}-{tag + '-' if tag else ''}q{i:02d}"


# ---------------------------------------------------------------- 2. six angles on the seed

def angles(run: str, D, A) -> list[dict]:
    """The six angle agents for each seed of the run (no compose: the questions are picked after the probes)."""
    out = []
    for q in seeds(D.questions(run)):
        slug = q["slug"]
        d = A.pdir(slug)
        h = C.jload(d / "harvest.json")
        if not h or not h.get("chats"):
            out.append({"folder": slug, "status": "no harvest"})
            continue
        query = A.query_for(slug, h)
        todo = [x for x in A.ANGLES if not (d / f"angle-{x}.json").exists() or (C.jload(d / f"angle-{x}.json") or {}).get("status") == "error"]
        with cf.ThreadPoolExecutor(max_workers=max(1, len(todo))) as ex:
            for x, res in zip(todo, ex.map(lambda x: A.claude(A.angle_prompt(slug, x, h, query), label=f"angle-{x}-{slug}"[:60]), todo)):
                C.jsave(d / f"angle-{x}.json", res)
        got = {x: C.jload(d / f"angle-{x}.json") or {} for x in A.ANGLES}
        ok = [x for x, a in got.items() if a.get("findings")]
        out.append({"folder": slug, "status": "ok" if len(ok) >= 3 else "error", "angles": ok,
                    "errors": {x: str(a.get("reason"))[:200] for x, a in got.items() if a.get("status") == "error"}})
    return out


# ---------------------------------------------------------------- 3. the probe list (Astra)

def _our_pages(cid: str) -> list[str]:
    sys.path.insert(0, str(ROOT / "src"))
    import gaps
    rows = []
    for g in gaps.GAP_PAGES:
        if (g.get("flow") or {}).get("cluster") == cid or cid.replace("-", " ") in (g.get("title") or "").lower():
            rows.append(f"/{g['slug']} | {g.get('title', '')}")
    return rows[:200]


def probe_prompt(q: dict, h: dict, reports: dict, A) -> str:
    c = C.clusters()[q["cid"]]
    slim = {x: {k: r.get(k) for k in ("gap", "standout", "standout_why", "decides", "candidates", "findings", "unsourced")}
            for x, r in reports.items() if r.get("findings")}
    return "\n\n".join([
        f"""## Your job: list the shopper questions this research can win
Dealectric (dealectric.com) writes shopping pages that ChatGPT's search finds and cites. Six research agents each
researched one angle of the seed topic below ({c['name']}). Until now one page was written per topic and five angles
were thrown away. From now on each strong finding becomes its own page, answering its own shopper question.

List {N_PROBES} questions a real shopper would type into ChatGPT, each answered by one angle's sourced finding. Each
question will be asked in a plain ChatGPT chat to see what ChatGPT searches for and how weak its results are, and the
weakest become pages. So:
- Write each question the way a shopper types it: plain words, a specific need, a number or feature where the finding
  has one ("Which 48 amp EV chargers keep full speed in summer heat?"). No brand-insider jargon unless shoppers use it.
- Each question is decided by a finding with standout 2 or 3 in the reports (name its angle letter A-E as "lead"; F,
  the priced category, never leads but supplies rows). A finding that is only in the "unsourced" list cannot lead.
- Every question must be a DIFFERENT search: two questions that ChatGPT would search with mostly the same words, or that
  one page would answer, are one question; keep the stronger. Spread the questions over as many lead angles as the
  findings allow.
- None may be a question one of our existing pages (listed below) already answers.
- Each needs a product we link (the products list below) that honestly wins it or a clear segment of it; a question
  whose honest pick we cannot link is useless to us.
- Include the seed question itself only if one angle's finding truly decides it.""",
        f"## The seed topic (the queued line)\n{q['prompt']}\nWhy it was queued: {q.get('why', '')}"
        + (f"\n{q['order_brief']}\nKeep every question inside what this order asks for (its products, its brand or its page shape)." if q.get("order_brief") else ""),
        "## What ChatGPT did with the seed question (saved app chat)\n" + A._harvest_text(h)[:20000],
        "## The six angle reports\n" + json.dumps(slim, ensure_ascii=False)[:70000],
        "## Our existing pages in this cluster (/slug | title)\n" + ("\n".join(_our_pages(q["cid"])) or "none"),
        f"## {c['name'].capitalize()} we link (slug | name | program | store price | link price | specs)\n" + C.ours_table(q["cid"]),
        """## Output JSON (your whole final message, nothing else)
{"probes": [{"question": "<as a shopper types it>", "lead": "<A-E>", "support": ["<other angle letters it uses>"],
  "finding": "<the deciding finding in one sentence, with its figure>", "pick": "<the product that honestly wins it>",
  "pick_is_ours": true, "expected_search": "<the words you expect ChatGPT to search>",
  "distinct_because": "<how it differs from the other questions and from our pages>"}]}""",
    ])


def probes(run: str, D, A) -> list[dict]:
    """One Astra call per seed: the probe questions, added to the run's questions.json as child folders."""
    qf = D.rdir(run) / "questions.json"
    data = C.jload(qf) or {"questions": []}
    have = {q.get("parent") for q in data["questions"] if q.get("parent")}
    pj = C.jload(D.rdir(run) / "probes.json") or {"seeds": {}}
    out = []
    for q in seeds(data["questions"]):
        seed = q["slug"]
        if seed in have:
            out.append({"seed": seed, "status": "already listed"})
            continue
        if q.get("fixed"):   # a search order (orders.py): the loop's harvest chose the question; the page is built on it alone
            pj["seeds"][seed] = {"probes": [], "fixed": True}
            out.append({"seed": seed, "status": "fixed by a search order: no probe list"})
            continue
        d = A.pdir(seed)
        h = C.jload(d / "harvest.json")
        reports = {x: {k: v for k, v in (C.jload(d / f"angle-{x}.json") or {}).items() if k != "_meta"} for x in A.ANGLES}
        if not h or sum(1 for r in reports.values() if r.get("findings")) < 3:
            out.append({"seed": seed, "status": "error", "reason": "no harvest or fewer than 3 angle reports"})
            continue
        res = A.claude(probe_prompt(q, h, reports, A), tools=False, timeout=2400, tier="judge", label=f"probes-{seed}"[:60])
        raw = [p for p in (res.get("probes") or []) if isinstance(p, dict) and p.get("question") and str(p.get("lead", "")).upper()[:1] in LEAD_ANGLES]
        if not raw:
            out.append({"seed": seed, "status": "error", "reason": "probe agent returned no usable question: " + str(res.get("reason") or res)[:300]})
            continue
        kids = []
        for i, p in enumerate(raw[:N_PROBES], 1):
            f = child_folder(seed, i, run)
            kids.append(f)
            data["questions"].append({**{k: v for k, v in q.items() if k not in ("qid", "slug", "prompt")},
                                      "qid": f"{f}--plain", "slug": f, "prompt": p["question"].strip(), "parent": seed, "role": "probe",
                                      "lead": p["lead"].upper()[:1], "support": [s.upper()[:1] for s in p.get("support") or []],
                                      "finding": p.get("finding", ""), "probe_pick": p.get("pick", ""),
                                      "expected_search": p.get("expected_search", "")})
        pj["seeds"][seed] = {"probes": kids, "model": (res.get("_meta") or {}).get("model")}
        out.append({"seed": seed, "status": "ok", "probes": [p["question"] for p in raw[:N_PROBES]]})
    data["note"] = (data.get("note") or "") + " Angle-first: probe questions added after the six angles (angles.py)."
    C.jsave(qf, data)
    C.jsave(D.rdir(run) / "probes.json", pj)
    return out


# ---------------------------------------------------------------- 5. pick the weakest, distinct searches

def _words(s: str) -> set:
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) > 2 and w not in {"the", "and", "for", "with", "best", "2026", "2025", "review", "reviews"}}


def _jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


def signals(folder: str, keep: dict, A) -> dict:
    h = C.jload(A.pdir(folder) / "harvest.json") or {}
    chats = h.get("chats") or []
    k = keep.get(folder) or {}
    cov = float(k.get("coverage") or 0)
    cards = len(h.get("carousel") or [])
    priced = any(re.search(r"\$\s?\d", ch.get("answer") or "") for ch in chats)
    cited = sum(1 for ch in chats for r in ch.get("results") or [] if r.get("cited") and not r.get("ours"))
    ours = bool(k.get("ours")) or any(r.get("ours") for ch in chats for r in ch.get("results") or [])
    weak = round(0.5 * (1 - cov) + 0.25 * (cards == 0) + 0.25 * (not priced), 3)
    return {"folder": folder, "chatted": bool(chats), "coverage": cov, "cards": cards, "priced": priced, "cited_rivals": cited,
            "ours": ours, "searched": h.get("searched_as") or [], "weakness": weak,
            "open": bool(chats) and not ours and cov < 0.6 and k != {}}


def pick(run: str, D, A) -> dict:
    qs = D.questions(run)
    keep = (C.jload(D.rdir(run) / "keep.json") or {"folders": {}})["folders"]
    pj = C.jload(D.rdir(run) / "probes.json") or {"seeds": {}}
    for seed, s in pj["seeds"].items():
        kids = [q for q in qs if q.get("parent") == seed]
        sig = {q["slug"]: {**signals(q["slug"], keep, A), "question": q["prompt"], "lead": q.get("lead")} for q in kids}
        cands = sorted((v for v in sig.values() if v["open"]), key=lambda v: -v["weakness"])
        chosen, used_leads = [], set()
        sq = next((q for q in qs if q["slug"] == seed), None)
        if sq:   # the queued line's own question stays a candidate: it passed the demand gate; compose picks its angle as before
            ss = {**signals(seed, keep, A), "question": sq["prompt"], "lead": None}
            s["seed_signal"] = ss
            if ss["open"]:
                chosen.append(seed)
        for v in cands:
            if len([c for c in chosen if c != seed]) >= PAGES_PER_SEED:
                v["dropped"] = "page cap per seed"
                continue
            if v["lead"] in used_leads:
                v["dropped"] = f"angle {v['lead']} already leads a page from this seed"
                continue
            w = _words(" ".join(v["searched"][:2]) or v["question"])
            allsig = {**sig, seed: s.get("seed_signal") or {"searched": [], "question": ""}}
            twin = next((c for c in chosen if _jaccard(w, _words(" ".join(allsig[c]["searched"][:2]) or allsig[c]["question"])) >= 0.5), None)
            if twin:
                v["dropped"] = f"same search as {twin}"
                continue
            chosen.append(v["folder"])
            used_leads.add(v["lead"])
        for v in sig.values():
            if not v["open"] and "dropped" not in v:
                v["dropped"] = ("no chat" if not v["chatted"] else "our page is in its results" if v["ours"]
                                else "not judged" if v["folder"] not in keep else f"answered already (coverage {v['coverage']:.2f})")
        s.update(picked=chosen, signals=sig)
        for f in [c for c in chosen if c != seed]:   # a picked probe's folder gets the seed's angle reports (compose + verify only)
            d = A.pdir(f)
            d.mkdir(parents=True, exist_ok=True)
            for x in A.ANGLES:
                src = A.pdir(seed) / f"angle-{x}.json"
                if src.exists() and not (d / src.name).exists():
                    shutil.copy(src, d / src.name)
    C.jsave(D.rdir(run) / "probes.json", pj)
    return pj


def picked(run: str) -> list[str]:
    pj = C.jload(C.RUNS / run / "probes.json") or {"seeds": {}}
    return [f for s in pj["seeds"].values() for f in s.get("picked") or []]


def family_rules(q: dict, qs: list[dict], run: str) -> str:
    """Added to a picked page's compose prompt: its fixed angle, ChatGPT's own search words, its siblings."""
    if not q.get("parent"):   # the seed's own page: steer it off the angles its sibling pages already lead with
        pj = C.jload(C.RUNS / run / "probes.json") or {"seeds": {}}
        kids = [x for x in qs if x.get("parent") == q["slug"] and x["slug"] in ((pj["seeds"].get(q["slug"]) or {}).get("picked") or [])]
        if not kids:
            return ""
        return ("## This page is one of a family (angle-first, Barry 2026-12-13)\nOther pages are being built from the same research, "
                "each led by one angle; pick a DIFFERENT angle for this page and keep their deciding figures out of this page's "
                "answer paragraph:\n" + "\n".join(f"  - angle {x.get('lead')}: {x['prompt']}" for x in kids))
    sib = [x["prompt"] for x in qs if x.get("parent") == q["parent"] and x["slug"] != q["slug"] and x["slug"] in picked(run)]
    return (f"""## This page is one of a family (angle-first, Barry 2026-12-13)
- The angle is fixed: lead with angle {q.get('lead')} and its finding: {q.get('finding', '')}. Other angles may supply
  rows, figures and supporting sections, but the page is about this question and this finding. Set "angle" to {q.get('lead')}.
- The chat above shows what ChatGPT searched for this question ("ChatGPT searched"). Those words are what its index is
  queried with: the title, the H1 and the answer's first sentence use them as far as they read naturally.
- Other pages are being built from the same research""" + (" for these questions; do not make this page about them, and "
            "keep their deciding figures out of this page's answer paragraph:\n" + "\n".join(f"  - {s}" for s in sib) if sib else ".")
            + "\n- The table's columns carry this page's deciding figure first.")
