"""Public copy of the page-flow decision maps (growth/pageflow/maps/*.json), published as /decision-maps.json.

The MCP server (worker/src/mcp.js, DLC-422) reads it for its what_matters and recommend tools, the same way it reads
/offers.json, so the nightly page flow keeps the app's buying guidance current with no Worker deploy.

Only the shopper-facing research is copied: what buyers decide on (axes, breakpoints and why, with sources), the
traps (rules), recent market changes (news), the products compared with their figures, and the researched answers to
real questions (lines with their top three). Internal fields stay out: notes to the page writer, which of the picks
are ours and where they rank, pages to fix, unsourced reads and run costs.
"""
import glob
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPS = os.path.join(REPO, "growth", "pageflow", "maps")
CLUSTERS = os.path.join(REPO, "growth", "pageflow", "clusters.json")
SITE = "https://dealectric.com"

# "($125.10 with our code; pre-order, ships Dec 15)" -> "(pre-order, ships Dec 15)": the app gives codes from the
# daily cart test (offers.json), not from the map's day-of-research note.
OUR_BITS = re.compile(r"[^;()]*\bour (?:code|link)\b[^;()]*;?\s*", re.I)


def _clean(s):
    s = OUR_BITS.sub("", str(s or "")).replace("()", "").strip()
    s = re.sub(r"\(\s*\)", "", re.sub(r"\(\s*;?\s*", "(", s))
    return re.sub(r"\s+([;,])", r"\1", s).strip()


def _price(s):
    m = re.search(r"\$\s*([\d,]+(?:\.\d+)?)", str(s or ""))
    return float(m.group(1).replace(",", "")) if m else None


def slim_maps():
    clusters = json.load(open(CLUSTERS))
    out = {}
    for f in sorted(glob.glob(os.path.join(MAPS, "*.json"))):
        m = json.load(open(f))
        cid = m.get("cluster") or os.path.basename(f)[:-5]
        c = clusters.get(cid, {})
        out[cid] = {
            "name": m.get("name") or c.get("name"),
            "noun": c.get("noun"),
            "categories": c.get("categories", [cid]),
            "built": m.get("built"),
            "summary": m.get("summary", ""),
            "axes": [{
                "id": a["id"], "label": a["label"], "kind": a["kind"], "unit": a.get("unit", ""), "rank": a.get("rank"),
                "why": a.get("why", ""), "sources": a.get("sources", [])[:3],
                "breakpoints": [{"value": b.get("value"), "why": b.get("why", ""), "source": b.get("source", "")}
                                for b in a.get("breakpoints", [])],
            } for a in sorted(m.get("axes", []), key=lambda a: a.get("rank") or 99)],
            "rules": m.get("rules", ""),
            "news": [{"date": n.get("date"), "what": n.get("what", ""), "source": n.get("source", "")}
                     for n in m.get("news", [])],
            "field": [{
                "product": x["product"], "brand": x.get("brand", ""), "id": x.get("ours") or None,
                "link_kind": x.get("link"), "url": x.get("url", ""),
                "price": _price(x.get("price")), "price_note": _clean(x.get("price")), "price_read": x.get("price_read"),
                "figures": x.get("figures", {}),
            } for x in m.get("field", [])],
            "questions": [{
                "id": l["id"], "question": l["question"], "axes": l.get("axes", {}), "why": l.get("why", ""),
                "top3": [{"product": t.get("product", ""), "why": _clean(t.get("why"))} for t in l.get("top3", [])],
                "page": f"{SITE}/{l['page']}" if l.get("status") == "built" and l.get("page") else None,
            } for l in m.get("lines", []) if l.get("top3")],
        }
    return {"site": SITE, "about": "Buying research per product category: what buyers decide on and where the real "
            "breakpoints are, common traps, recent market changes, the products compared with their figures, and the "
            "picks for real shopper questions. Prices here are as read on the date given; current store prices, stock "
            "and tested codes are in /offers.json.", "clusters": out}


if __name__ == "__main__":
    d = slim_maps()
    for k, v in d["clusters"].items():
        print(k, v["built"], len(v["axes"]), "axes", len(v["field"]), "products", len(v["questions"]), "questions")
