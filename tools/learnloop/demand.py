#!/usr/bin/env python3.12
"""Demand read and rival read (learning loop, Barry 2026-12-20): the two inputs that show what we do NOT have.

    python3.12 tools/learnloop/demand.py demand [--days 7] [--out <folder>]   # -> reviews/<folder>/demand.md
    python3.12 tools/learnloop/demand.py rivals [--deep N] [--out <folder>]   # -> reviews/<folder>/rivals.md

Traffic and sales only reweight what the site already has. These two digests give the review something new to see.
Both only read: they run no ChatGPT chats of their own (the page flow's chats and the canary are reused).

demand: questions and products shoppers and assistants wanted that we did not serve, from
  - the searches ChatGPT itself wrote in the page flow's plain chats of the last days where none of our pages was in
    its results (the words its index is queried with; growth/evals/runs/*-harvest/scan.jsonl);
  - calls to the Dealectric connector (D1 mcp_calls): what agents searched and asked for, and which calls returned nothing;
  - notes left on /feedback (missing products): counts in the report, the text in a git-ignored file beside it;
  - products that sold but sit in no cluster, so the page flow cannot build for them (from leads.json).
  Search Console queries are not read yet: no reader exists (tools/gscindex.py only requests indexing).

rivals: for the citation canary's prompts where our page was not linked, which sites the answer linked instead, counted
  across prompts. `--deep N` adds, for the N prompts that used to link us and no longer have us in the results, one
  worker research job each (tools/workerjobs, research tier): it reads our page and the pages cited instead and says what
  they have that ours lacks. Findings are leads for hypotheses and rework orders, never facts to copy.
"""
from __future__ import annotations

import collections
import json
import re
import sys

import data as D

FEEDBACK_NOTES = "feedback-notes.md"   # git-ignored (.gitignore): what people sent to /feedback is never published

sys.path.insert(0, str(D.ROOT / "tools/pageflow"))
RUNS = D.ROOT / "growth/evals/runs"


def _arg(name: str, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def cluster_of(slug: str, clusters: list[str]) -> str:
    s = slug.removeprefix("pf-")
    return next((c for c in sorted(clusters, key=len, reverse=True) if s.startswith(c + "-") or s == c), "")


def chat_searches(days: int) -> dict:
    """ChatGPT's own search queries in the page flow's chats, split by whether a page of ours was in the results."""
    import common as C
    clusters = list(C.clusters())
    since = D.day_add(D.pt_today(), -days)
    out = collections.defaultdict(lambda: {"absent": collections.Counter(), "present": 0, "chats": 0})
    for f in sorted(RUNS.glob("20*-pf-*-harvest/scan.jsonl")):
        if f.parent.name[:10] < since:
            continue
        for line in f.read_text().splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("downgraded"):
                continue
            x = out[cluster_of(r.get("slug", ""), clusters) or "(unknown)"]
            x["chats"] += 1
            if r.get("our_rank") is None and r.get("tier", 1) < 2:
                for q in r.get("queries") or []:
                    x["absent"][re.sub(r"\s+", " ", str(q)).strip().lower()[:160]] += 1
            else:
                x["present"] += 1
    return out


def demand(days: int, folder: str) -> str:
    errors: list = []
    since = D.day_add(D.pt_today(), -28) + "T08:00:00Z"
    ag = D.agents(since, errors)
    L = [f"# Demand read {D.pt_today()}", "", "What shoppers and assistants asked for that we did not serve. Leads for explore orders "
         "(a new shape, a new cluster, wider coverage) and for lines the maps lack; the page flow's gates still decide what is built.", ""]
    cs = chat_searches(days)
    L += [f"## ChatGPT's own searches where none of our pages was in its results (page flow chats, last {days} days)",
          "| cluster | chats | with us in results | searches without us (most repeated first) |", "|---|---|---|---|"]
    for cl, x in sorted(cs.items(), key=lambda kv: -sum(kv[1]["absent"].values())):
        if x["absent"]:
            L.append(f"| {cl} | {x['chats']} | {x['present']} | " + " · ".join(f"{q}" + (f" (x{n})" if n > 1 else "") for q, n in x["absent"].most_common(6)) + " |")
    if not any(x["absent"] for x in cs.values()):
        L.append("| (no page flow chats in the window) | | | |")
    calls = ag.get("mcp") or []
    L += ["", f"## Connector calls, 28 days: {len(calls)} (calls that returned nothing are unserved demand)",
          "| tool | arguments | calls | returned nothing |", "|---|---|---|---|"]
    by = collections.defaultdict(lambda: [0, 0])
    for c in calls:
        k = (c["tool"], re.sub(r"\s+", " ", str(c.get("args") or ""))[:140])
        by[k][0] += 1
        by[k][1] += 1 if not c.get("results") else 0
    L += [f"| {t} | `{a}` | {n} | {z or ''} |" for (t, a), (n, z) in sorted(by.items(), key=lambda kv: (-kv[1][1], -kv[1][0]))[:40]]
    fb = ag.get("feedback") or []
    # The privacy page promises that what is sent to /feedback is never published and this report is in the public repo
    # (DLC-514): the report carries counts by kind, the text goes to a git-ignored file beside it for the review to read.
    kinds = collections.Counter(f.get("kind") or "other" for f in fb)
    L += ["", f"## Notes left on /feedback, 28 days: {len(fb)}",
          "- by kind: " + (", ".join(f"{k} {n}" for k, n in kinds.most_common()) or "none"),
          f"- their text is in `{FEEDBACK_NOTES}` beside this file on the Mac that ran the review; it is kept out of git. "
          "Never quote it in a committed file."]
    notes = [f"- {f['ts'][:10]} {f.get('kind')}: {str(f.get('message'))[:200]} (on {f.get('page')})" for f in fb]
    lj = D.LEARN / "reviews" / folder / "leads.json"
    if lj.exists():
        nocl = [r for r in json.loads(lj.read_text())["products"] if not r["cluster"]]
        L += ["", f"## Products that sold and sit in no cluster: {len(nocl)}"] + [f"- {r['product']} ({r['brand']}): weight {r['weight']}, {r['orders']:g} orders" for r in nocl]
    L += ["", "## Not read", "- Search Console queries: no reader exists yet (tools/gscindex.py only requests indexing).",
          *[f"- data error: {e}" for e in errors]]
    out = D.LEARN / "reviews" / folder / "demand.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n")
    (out.parent / FEEDBACK_NOTES).write_text("\n".join(["# Notes left on /feedback, 28 days (private: never commit or quote in a committed file)", "", *notes]) + "\n")
    return str(out.relative_to(D.ROOT))


def deep_prompt(p: dict, r: dict) -> str:
    import abpage as A
    ours = "; ".join(p.get("linked_then") or []) or "(not recorded)"
    return "\n\n".join([
        A.COMMON_RULES.replace("TOOLS", str(D.ROOT / "tools")),
        f"""## Your job: why does an assistant's web search no longer bring up one page
A shopper asks an AI assistant: "{p['prompt']}"
A week ago the assistant's answer linked this page: {ours}
Today its search results do not include that page, and its answer links these instead: {'; '.join(r.get('answer_links') or r.get('answer_domains') or ['(none recorded)'])}
Read the page that used to be linked and each page linked now (fetch them; skip one that refuses). Compare them on what a
search engine and a shopper would both notice: whether the title and first paragraph use the shopper's own words, how
directly the question is answered at the top, how current the prices and dates are, what evidence each cites (tests,
measurements, maker documents), and anything one side has that the other lacks. Do not guess at ranking algorithms.
Report only what you read on the pages.""",
        """## Output JSON (your whole final message)
{"ours": "<url>", "ours_summary": "<what our page opens with and answers, 2 sentences>",
 "rivals": [{"url": "", "has_that_ours_lacks": ["<specific thing, with where on the page>"], "ours_has_that_it_lacks": ["..."]}],
 "likely_reasons": ["<at most three, each tied to something you read; say 'cannot tell' when the pages do not show a reason>"],
 "could_not_read": ["<url: why>"]}"""])


def rivals(deep: int, folder: str) -> str:
    import citecanary as K
    days = sorted(p for p in K.HOME.glob("20*.json"))
    L = [f"# Rival read {D.pt_today()}", ""]
    if not days:
        L.append("No canary reading yet.")
    else:
        reading = json.loads(days[-1].read_text())
        cfg = K.cfg()
        cli = reading["cli"].get("prompts") or {}
        doms, lost = collections.Counter(), []
        for p in cfg["prompts"]:
            r = cli.get(p["id"]) or {}
            if not r.get("answered") or r.get("cited"):
                continue
            doms.update(r.get("answer_domains") or [])
            lost.append((p, r))
        L += [f"From the canary reading of {reading['day']} (Codex CLI): {len(lost)} of {len(cli)} prompts did not link us "
              f"({sum(1 for _, r in lost if not r.get('present'))} without any page of ours in the results).", "",
              "## Sites linked in those answers (prompts each appears in)", "| site | prompts |", "|---|---|"]
        L += [f"| {d} | {n} |" for d, n in doms.most_common(25)]
        L += ["", "## By prompt", "| prompt | our page then | in results now | linked instead |", "|---|---|---|---|"]
        L += [f"| {p['prompt'][:110]} | {(p.get('linked_then') or [''])[0].replace('https://dealectric.com', '')} | {'yes' if r.get('present') else 'no'} | "
              f"{', '.join((r.get('answer_domains') or [])[:6])} |" for p, r in lost]
        todo = [(p, r) for p, r in lost if not r.get("present") and (r.get("answer_links") or r.get("answer_domains"))][:max(0, deep)]
        if todo:
            import abpage as A
            L += ["", f"## Page against page: {len(todo)} prompts (worker research jobs; leads, not facts)"]
            for p, r in todo:
                res = A.claude(deep_prompt(p, r), timeout=1800, tier="research", label=f"rivals-{p['id']}"[:60])
                res.pop("_meta", None)
                (K.HOME / "rivals").mkdir(exist_ok=True)
                (K.HOME / "rivals" / f"{reading['day']}-{p['id']}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
                L += ["", f"### {p['prompt']}", f"Ours: {res.get('ours_summary', '')}",
                      *[f"- likely reason: {x}" for x in res.get("likely_reasons") or [str(res.get("reason") or "no result")[:300]]],
                      *[f"- {rv.get('url')}: has " + "; ".join((rv.get("has_that_ours_lacks") or [])[:4]) for rv in res.get("rivals") or []]]
    out = D.LEARN / "reviews" / folder / "rivals.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n")
    return str(out.relative_to(D.ROOT))


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    folder = _arg("--out", D.pt_today())
    if cmd == "demand":
        print(demand(int(_arg("--days", 7)), folder))
    elif cmd == "rivals":
        print(rivals(int(_arg("--deep", 0)), folder))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
