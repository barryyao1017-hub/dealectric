#!/usr/bin/env python3.12
"""Writes the small public file that keeps the app up to date between deployments: https://dealectric.com/app-data.json, read by fresh.js.
It holds only what goes stale within a day: the codes we may show, ship dates, which code our link puts in the cart, and what is sold out or withdrawn.
No rule is written twice: this runs build.py itself on the checkout's files, in a folder of its own, and keeps the parts that move.

  app_data.py --repo CHECKOUT --out FILE   write the file (the site's build does this; the checkout is only read)
  app_data.py --repo CHECKOUT --check      write nothing, and show where codes and ship dates differ from data.json

When something looks broken it writes nothing new, puts the file published last in its place, says why, and ends with 1."""
import argparse, ast, datetime, json, os, re, shutil, subprocess, sys, tempfile, unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent; US = "America/New_York"  # a code ends with the shopper's day, wherever this runs
CODE = ("code", "ours", "type", "value", "min", "terms", "ends", "only", "not", "sample", "cost", "last", "on", "tied")  # what may be public about a code; anything else build.py adds stays out until it is named here
PRIVATE = re.compile(r"[<>@]|https?:|www\.|[\w-]\.[a-z]{2,}/\w|commission|\bour account\b|\bissued by\b|\bpublisher\b|\bpays\b|\b(?:awin|cj|rakuten|barry|yao|whatsapp|wechat|telegram)\b|(?-i:\b(?:[Aa]sk|[Cc]ontact|[Ee]-?mail) [A-Z])", re.I)
MONTH = r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"; DATE = re.compile(MONTH + r"\.?(?: \d{1,2}(?!\d)(?: ?[-–] ?\d{1,2}(?!\d))?)?(?:,? 20\d\d)?|\b20\d\d-\d\d-\d\d\b", re.I); LONG = re.compile(r"\d(?:[ .–-]{0,2}\d){6,}")  # seven digits or more in a row, once the dates are out: a phone or account number
hidden = lambda s: any(unicodedata.category(c)[0] == "C" or c in "\u2028\u2029" for c in s); private = lambda s: bool(PRIVATE.search(s) or LONG.search(DATE.sub("~", s)) or hidden(s))  # whatever fresh.js refuses is caught here first: one such word and it takes nothing from the file
FORM = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.%+-]{0,59}"); DAY = re.compile(r"\d{4}-\d\d-\d\d")
flat = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower()); J = lambda p: json.loads(Path(p).read_text())
class Broken(Exception): pass

def rebuild(app, files, zone=US):
    """data.json as build.py makes it from these files today. The versions at the stores come from the app's own data, so the daily store reads (10 MB) are not needed."""
    with tempfile.TemporaryDirectory(prefix="app-data-") as t:
        t = Path(t); (t / "live").mkdir(); shutil.copy(HERE / "build.py", t / "live/build.py")  # build.py writes beside itself: a copy, so data.json here stays as it is
        for n in ("server", "facts.json"): (t / n).symlink_to(HERE.parent / n)
        (t / "reads.jsonl").write_text("\n".join(json.dumps(dict(slug=p["id"], variant=p["vid"], kind="shopify", read_at=app["built"])) for p in app["products"] + app["linked"] if p.get("vid")))
        r = subprocess.run([sys.executable, t / "live/build.py", "--offers", files["offers"], "--coupons", files["coupons"], "--links", files["links"], "--stock", files["stock"], "--reads", t / "reads.jsonl", "--ends", HERE / "endpoints.json", "--ids", HERE / "rivals-ids.json"], capture_output=True, text=True, env={**os.environ, "TZ": zone} if zone else None)
        if r.returncode: raise Broken("build.py stopped: " + (r.stderr.strip().split("\n") or ["no reason given"])[-1][:200])
        return J(t / "live/data.json")

def moving(app, new, coupons, stock, today, say):
    """The parts that go stale, for the products and stores the app knows."""
    old = {p["id"]: p for p in app["products"] + app["linked"]}; now = {p["id"]: p for p in new["products"] + new["linked"]}; home = {s["api"]: h for h, s in app["stores"].items()}
    may = {(flat(c["brand"]), c["code"]) for c in coupons if c.get("publish") is True and c.get("result") == "works" and not (c.get("expires") and c["expires"] < today)}
    fits = lambda c: FORM.fullmatch(c["code"]) and c["value"] > 0 and (c["type"] == "fixed" or c["value"] <= 100) and all(DAY.fullmatch(d) for d in [*(c[k] for k in ("ends", "last") if c.get(k)), *(c.get("on") or {}).values()])
    stores, skipped, extra = {}, [], set()
    for h, s in new["stores"].items():
        if not s["codes"]: continue
        if s["api"] not in home: skipped.append(h); continue
        L = stores[home[s["api"]]] = []
        for c in s["codes"]:
            if not any((flat(b), c["code"]) in may for b in s["brands"]): raise Broken(f"{c['code']} at {h} is not a code we may publish")  # looked up again in coupons.json, apart from build.py: this file is public
            extra |= set(c) - set(CODE); c = {k: c[k] for k in CODE if k in c}
            if not fits(c): say(f"{ascii(c['code'])} at {h} left out: not a code, a value or a day as fresh.js knows them"); continue
            if not (c.get("terms") or "").strip() or private(c["terms"]): say(f"terms of {c['code']} at {h} left out: they are empty or hold more than a discount"); c["terms"] = f"{c['value']:g}% off" if c["type"] == "percent" else f"${c['value']:g} off"
            L.append(c)
    if skipped: say(f"{len(skipped)} stores with codes are new to the app (rebuild data.json to add them): {', '.join(skipped[:8])}")
    if extra: say(f"build.py now writes {', '.join(sorted(extra))} for a code: name it in CODE here if it may be public")
    note = lambda n: {k: v for k, v in dict(n, note="not shipping yet, no date given" if private(n["note"]) else n["note"]).items() if v is not None}
    slug = lambda go: (re.search(r"/go/([^/?#]+)", go or "") or [None, None])[1]; seen = lambda i: next((f for f in (stock.get(i), stock.get(slug(old[i].get("go")))) if f and not f.get("amazon")), None)
    here = [i for i in old if i in now]; listed = lambda i, k: k.upper() in {c["code"].upper() for c in stores.get(old[i]["host"], [])}  # a link can still carry a code that has ended or is held back: only one listed above is named
    return dict(stores=stores, pre={i: note(now[i]["pre"]) for i in here if now[i].get("pre")}, kin_pre={i: note(now[i]["kin_pre"]) for i in here if now[i].get("kin_pre") and now[i]["kin_pre"].get("name") and not private(now[i]["kin_pre"]["name"])},
        adds={i: now[i]["adds"] for i in here if old[i].get("go") and now[i].get("adds") and listed(i, now[i]["adds"])},  # the code our own link puts in the cart
        sold_out=[i for i in here if (seen(i) or {}).get("in_stock") is False], gone=[i for i in old if i not in now],  # gone: the site no longer lists it, so a rebuild leaves it out too
        unlinked=[i for i in here if old[i].get("go") and not now[i].get("go")])

def from_build(name, **has):
    """One function out of build.py, which cannot be imported: it runs as a whole."""
    exec(compile(ast.Module([n for n in ast.parse((HERE / "build.py").read_text()).body if isinstance(n, ast.FunctionDef) and n.name == name], []), "build.py", "exec"), has); return has[name]

def dated(offers, coupons, today):
    """An old checkout would give old codes under today's date. offers.json says when the site was built; the codes are as old as the last test in a cart ("checked" alone can stand still for days)."""
    for what, d in (("offers.json was made", offers.get("generated")), ("the codes were last tested", max([coupons.get("checked") or "", *(t.get("date") or "" for c in coupons["codes"] for t in c.get("tests") or [])]))):
        if not d: return f"no date says when {what}"
        if (n := (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(d[:10])).days) > 3: return f"{what} on {d[:10]}, {n} days ago: is this checkout up to date?"

def broken(app, F, stock, today):
    """The same limits as fresh.js, seen here first, and one for the stock file."""
    live = lambda L: [c for c in L or [] if not c.get("ends") or c["ends"] >= today]; P = app["products"] + app["linked"]; few = lambda had, has: has * 3 < had * 2; shipping = from_build("shipping", re=re, datetime=datetime, TODAY=today)
    had, has = sum(len(live(s["codes"])) for s in app["stores"].values()), sum(len(live(L)) for L in F["stores"].values())
    if few(had, has): return f"only {has} codes, where data.json has {had}"
    if len(F["gone"]) * 3 > len(P): return f"{len(F['gone'])} of {len(P)} products are missing from offers.json"
    if sum(p["id"] in stock for p in P) * 2 < len(P): return "facts.json knows fewer than half of the products"
    links = [p for p in P if p.get("go")]; has = sum(p["id"] not in {*F["unlinked"], *F["gone"]} for p in links)
    if few(len(links), has): return f"only {has} links, where data.json has {len(links)}"
    coded = [p for p in links if p.get("adds") and p["adds"].upper() in {c["code"].upper() for c in live(F["stores"].get(p["host"]))}]; has = sum(p["id"] in F["adds"] for p in coded)
    if few(len(coded), has): return f"only {has} links with a code, where data.json has {len(coded)}"
    due = sum(bool(p.get("pre") and re.search(MONTH, p["pre"]["note"]) and shipping(p["pre"]["note"], p["pre"].get("read"))) for p in P)
    if due >= 10 and few(due, len(F["pre"])): return f"only {len(F['pre'])} ship dates, where data.json has {due} still to come"

def text(F, made):
    """One line for each store and product, so that a change reads well in git."""
    row = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    part = lambda v: "{" + ",".join(f"\n{row(k)}:{row(x)}" for k, x in v.items()) + "}" if isinstance(v, dict) else "[" + ",".join(f"\n{row(x)}" for x in v) + "]"
    return "{" + f'"v":1,"made":{row(made)}' + "".join(f',\n{row(k)}:{part(v)}' for k, v in F.items()) + "}\n"

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--repo", type=Path, default=Path.home() / "Desktop/dealectric", help="a checkout of the live project, only read"); ap.add_argument("--offers", type=Path, help="offers.json, when not the one in REPO/docs")
    ap.add_argument("--out", type=Path); ap.add_argument("--check", action="store_true"); ap.add_argument("--app", type=Path, default=HERE / "data.json", help="the data the app was built with"); a = ap.parse_args()
    if bool(a.out) == a.check: ap.error("give --out FILE, or --check")
    say = lambda s: print(f"app-data: {s}", file=sys.stderr); last = a.repo / "docs/app-data.json"; files = dict(offers=a.offers or a.repo / "docs/offers.json", coupons=a.repo / "src/coupons.json", links=a.repo / "worker/src/links-map.json", stock=a.repo / "growth/stock/facts.json")
    utc = datetime.datetime.now(datetime.timezone.utc); made = utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        from zoneinfo import ZoneInfo
        today = datetime.date.today().isoformat() if a.check else utc.astimezone(ZoneInfo(US)).date().isoformat()  # refresh.sh makes data.json on this machine's day: compared on the same one
        app, stock = J(a.app), J(files["stock"]); coupons = J(files["coupons"]); F = moving(app, rebuild(app, files, None if a.check else US), coupons["codes"], stock, today, say); no = dated(J(files["offers"]), coupons, today) or broken(app, F, stock, today)
        if no and not a.check: raise Broken(no)
    except (Broken, OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        say(f"NOT WRITTEN, {e if isinstance(e, Broken) else f'{type(e).__name__}: {e}'}")
        if a.out and last.exists() and last.resolve() != a.out.resolve(): shutil.copyfile(last, a.out); say("the file published last stays")
        return 1
    n = f"{sum(map(len, F['stores'].values()))} codes at {len(F['stores'])} stores, {len(F['pre'])} preorders, {len(F['sold_out'])} sold out, {len(F['gone'])} withdrawn"
    if a.check:
        P = {p["id"]: p for p in app["products"] + app["linked"]}; name = lambda L: {c["code"]: c for c in L}; diff = [f"no longer listed: {i}" for i in F["gone"]] + [f"link gone: {i}" for i in F["unlinked"]]
        for h, s in app["stores"].items():
            x, y = name(s["codes"]), name(F["stores"].get(h, [])); diff += [f"{h} {c}: " + ("new" if c not in x else "gone" if c not in y else "changed: " + ", ".join(f"{k} {x[c].get(k)} -> {y[c].get(k)}" for k in CODE if x[c].get(k) != y[c].get(k))[:300]) for c in {**x, **y} if x.get(c) != y.get(c)]
            if s["codes"] != F["stores"].get(h, []) and all(x.get(c) == y.get(c) for c in {**x, **y}): diff.append(f"{h}: other order")
        for k in ("pre", "kin_pre", "adds"): diff += [f"{k} {i}: {P[i].get(k)} -> {F[k].get(i)}" for i in P if i not in F["gone"] and (P[i].get("go") or k != "adds") and P[i].get(k) != F[k].get(i)]
        print("\n".join([n, f"{len(diff)} differences from data.json" if diff else "Same codes, ship dates and link codes as data.json", *diff, *([f"would not be written: {no}"] if no else [])])); return 1 if diff else 0
    out = text(F, made)
    if last.exists():  # nothing moved since the last build today: the same bytes, so a rebuild of the same commit leaves docs/ as it was
        was = last.read_text(); m = re.match(r'\{"v":1,"made":"(\d{4}-\d\d-\d\d)T[\d:]+Z"', was)
        if m and m[1] == made[:10] and was.split("\n", 1)[1:] == out.split("\n", 1)[1:]: out = was
    a.out.parent.mkdir(parents=True, exist_ok=True); part = a.out.with_name(a.out.name + ".part"); part.write_text(out); os.replace(part, a.out); print(f"app-data: {n}, {len(out.encode()) // 1024} KB -> {a.out}"); return 0

if __name__ == "__main__": raise SystemExit(main())
