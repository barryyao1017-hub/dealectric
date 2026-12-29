#!/usr/bin/env python3.12
"""The live app's own data: our research (facts, one strength, one drawback), each product's id at its store, and the codes we may show.
No price, stock or photo is kept: those are read at the store when a shopper asks. The one exception is a preorder's ship date from our dated store reads, because the stores' route does not say it.

  build.py --offers offers.json --coupons coupons.json --reads reads.jsonl --ends endpoints.json --stock facts.json --links links-map.json [--ids rivals.json]"""
import argparse, collections, datetime, glob, json, math, re
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote
M = Path(__file__).resolve().parent.parent; ap = argparse.ArgumentParser()
for k in ("offers", "coupons", "reads", "ends", "ids", "links", "stock"): ap.add_argument(f"--{k}")
ap.add_argument("--todo", help="write the products that still need an id at a store, and stop"); a = ap.parse_args(); J = lambda p: json.loads(Path(p).read_text())
TODAY = datetime.date.today().isoformat(); flat = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())
# Anker runs its sites on its own system: the route its stores publish gave $999.99 "in stock" for a station anker sells at $749.99 with 7 to 13 weeks to wait (12-27). At the 116 stores we could compare, the route and the page agree.
NOT_ITS_SITE = re.compile(r"(^|\.)(anker|ankersolix|soundcore|eufy|shopsolarkits|shop3duniverse|batteryjunction)\.")  # the last three are retailers: "the brand's own store" would be untrue
OFF = {p["id"]: p for p in J(a.offers)["products"]}; ENDS = {h: v for h, v in J(a.ends).items() if not NOT_ITS_SITE.search(h) and v.get("api") and v.get("catalog") and v.get("cart")}; IDS = J(a.ids) if a.ids and Path(a.ids).exists() else {}
ADDS = {}  # our own link opens some stores with a code already in the cart: the card has to say so
if a.links:
    for slug, v in J(a.links).items():
        m = re.search(r"(?:/discount/|[?&]discount=)([A-Za-z0-9_-]+)", unquote(unquote(v.get("url") or "")))
        if m: ADDS[slug] = m[1]
slug_of = lambda go: (re.search(r"/go/([^/?#]+)", go or "") or [None, None])[1]
VAR = {}
for l in Path(a.reads).read_text().split("\n"):
    if not l.strip(): continue
    r = json.loads(l)
    if r.get("variant") and r.get("kind") == "shopify": VAR[r["slug"]] = (str(r["variant"]), r["read_at"][:10])
# The store to ask for a rival we only had an Amazon link for.
HOME = {"Anker SOLIX": "www.ankersolix.com", "Anker": "www.anker.com", "Jackery": "www.jackery.com", "EcoFlow": "us.ecoflow.com", "Dabbsson": "www.dabbsson.com", "Goal Zero": "goalzero.com", "DJI": "us.store.dji.com", "OUPES": "oupes.com", "70mai": "70mai.store", "BLUETTI": "www.bluettipower.com", "ALLPOWERS": "iallpowers.com", "Flashforge": "www.flashforge.com", "UGREEN": "us.ugreen.com", "Baseus": "www.baseus.com", "Revopoint": "www.revopoint3d.com", "Growatt": "us.growattstore.com", "VTOMAN": "www.vtoman.com", "Anycubic": "us.anycubic3d.com", "Elegoo": "us.elegoo.com", "mophie": "www.mophie.com", "OSCAL": "store.oscal.hk"}
SKIP_CAT = {"gps-tracker"}  # hidden trackers and subscriptions: guidelines 5.1 and 5.2
SHOP = {}  # several addresses of one shop (vantrue.com, www.vantrue.com) are one store: the one most of our records use
_n = collections.Counter(urlparse(p["offer"].get("merchant_url") or "").netloc for p in OFF.values())
for h in sorted(ENDS, key=lambda h: (-_n[h], not h.startswith("www."), h)): SHOP.setdefault(ENDS[h]["api"], h)
def host_of(u): h = urlparse(u or "").netloc; return SHOP[ENDS[h]["api"]] if h in ENDS else h
BARE = {"anycubic-photon-mono-4-ultra": "52971854692671", "anycubic-photon-mono-m7-max": "52971853545791", "anycubic-photon-mono-m7-pro": "52971862982975", "anycubic-photon-p1": "52971867308351", "redtiger-f7np": "47862779576555"}  # the product alone, where our daily read has it with resin or a card (12-27)
DROP = {"oupes-ups-1200",  # a computer UPS, not a station to carry
        "ddpai-n2-front", "70mai-4k-t800-3ch-128gb", "redodo-12v-200ah-plus-lifepo4"}  # their ids at the store open another version: two cameras, front only, a two-pack (tests/versions.mjs finds these)
def shipping(note, read):
    """A preorder's note, unless its date has passed or it is about something else."""
    if not note or re.search(r"sold out", note, re.I): return None
    note = "; ".join(x for x in re.split(r"\s*;\s*", note) if not re.search(r"amazon", x, re.I))  # what Amazon does says nothing about the store: that clause goes, not the note
    if not note: return None
    last = None  # the latest date in it counts: "station ships by Jan 1, panels by Jan 26"
    for m in re.finditer(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (\d{1,2})(?!\d)(?: ?[-–] ?(\d{1,2})(?!\d))?(?:,? (\d{4}))?", note):
        y = int(m[4]) if m[4] else int((read or TODAY)[:4])
        try: d = datetime.datetime.strptime(f"{m[1]} {m[3] or m[2]} {y}", "%b %d %Y").date()
        except ValueError: continue
        if re.search(r"\b(?:orders?|placed|ordered|bought)\b[^;,.]{0,20}\b(?:from|after|since|on|before|by)\s+$", note[:m.start()], re.I): continue  # "orders from Dec 22 ship in mid-January": the day of the order, not of the shipping
        if not m[4] and d < datetime.date.fromisoformat(read or TODAY) - datetime.timedelta(days=90): d = d.replace(year=y + 1)
        last = max(last or d, d)
    for m in re.finditer(r"\b(early|mid|late)[- ](?:to[- ](mid|late)[- ])?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?:,? (\d{4}))?", note, re.I):
        y = int(m[4]) if m[4] else int((read or TODAY)[:4]); d = datetime.datetime.strptime(f"{m[3].title()} {dict(early=10, mid=20, late=28)[(m[2] or m[1]).lower()]} {y}", "%b %d %Y").date()
        if (m[2] or m[1]).lower() == "late": d = (d.replace(day=1) + datetime.timedelta(days=32)).replace(day=1) - datetime.timedelta(days=1)  # "late December" is not over on the 29th
        if not m[4] and d < datetime.date.fromisoformat(read or TODAY) - datetime.timedelta(days=90): d = d.replace(year=y + 1)
        last = max(last or d, d)
    if last and last < datetime.date.today(): return None
    return note
STOCK = J(a.stock) if a.stock else {}  # the live site's own reading of each store: in stock, sold out, or the date a preorder ships
def ship_date(i, read=None):
    """What the last daily store check found: a preorder's note, False when it ships now, None when that check does not know the product."""
    s, o = STOCK.get(i), OFF.get(i)
    if not s or s.get("amazon") or not s.get("in_stock"): return None
    if not o:  # a model only this app follows: the check's preorder counts all the same
        d = s.get("preorder"); note = "not shipping yet, no date given" if d == "no date given" else shipping(f"ships {d}", read) if d else None
        return dict(note=note, read=read) if note else None
    d = s.get("preorder"); part = re.search(r"\(([^)]*)\)", d or ""); said = f"{o.get('summary') or ''} {' '.join(o.get('ship_notes') or [])} {' '.join(o.get('caveats') or [])}"
    if part and re.search(rf"\b(?:free|gift)\b[^.]{{0,20}}{re.escape(part[1])}|{re.escape(part[1])}[^.]{{0,12}}\bgift\b", said, re.I): d = None  # a free gift that ships later does not hold up the product
    note = "not shipping yet, no date given" if d == "no date given" else shipping(f"ships {d}", o["offer"].get("verified")) if d else None
    return dict(note=note, read=o["offer"].get("verified")) if note else False
handle_of = lambda u: (re.search(r"/products/([^/?#]+)", urlparse(u or "").path) or [None, None])[1]
products, todo, no_route = [], [], collections.Counter()
for f in sorted(glob.glob(str(M / "server/data/*.json"))):
    if "photos" in f: continue
    cat = Path(f).stem
    for p in J(f)["products"]:
        o = OFF.get(p["id"]); url = o["offer"]["merchant_url"] if o else p.get("link"); h = host_of(url); amazon = "amazon." in h
        if amazon: h = HOME.get(p["brand"]); h = SHOP[ENDS[h]["api"]] if h in ENDS else h
        if h not in ENDS: no_route[p["brand"]] += 1; continue
        if p.get("used") or p["id"] in DROP: continue
        vid = BARE.get(p["id"]) or None if amazon or p["id"] in BARE else (VAR.get(p["id"]) or (None,))[0] or parse_qs(urlparse(url).query).get("variant", [None])[0]; handle = None if amazon else handle_of(url); g = IDS.get(p["id"]) or {}
        if not vid and g.get("v"): vid, handle = g["v"], g.get("h") or handle
        if not vid: todo.append(dict(id=p["id"], cat=cat, brand=p["brand"], name=p["name"], host=h, handle=handle, price=p["price"].get("amount"))); continue
        st = p.get("stock") or {}; amt = p["price"].get("amount")
        products.append({k: v for k, v in dict(id=p["id"], cat=cat, brand=p["brand"], name=p["name"], host=h, handle=handle, vid=vid, facts=p["facts"], good=(p.get("good") or [None])[0], but=(p.get("drawbacks") or [None])[0],
            go=p["link"] if "/go/" in p["link"] else None, adds=ADDS.get(slug_of(p["link"])), band=round(math.log2(amt) * 2) / 2 if amt else None,  # a coarse size of price (steps of 40%), only to choose which products to ask the stores about; never shown
            pre=dict(note=shipping(st["note"], p["price"].get("date")), read=p["price"].get("date")) if st.get("state") == "preorder" and shipping(st.get("note"), p["price"].get("date")) else None).items() if v is not None})
if a.todo: Path(a.todo).write_text(json.dumps(todo)); print(len(products), "ready;", len(todo), "need an id;", "no route:", no_route.most_common(12)); raise SystemExit
READ = {r["id"]: r["price"].get("date") for f in glob.glob(str(M / "server/data/*.json")) if "photos" not in f for r in J(f)["products"]}
for p in products:
    s = ship_date(p["id"], READ.get(p["id"]))
    if s: p["pre"] = s
    elif s is False: p.pop("pre", None)
# Corrections found by the audits, until the live record says the same.
LT01 = ("vantrue-nexus-2x", "vantrue-nexus-4s", "vantrue-nexus-5s", "vantrue-nexus-4-pro-s", "vantrue-s1-pro-max", "vantrue-e360", "vantrue-element-1-pro")  # Vantrue's own LTE module fits them (retailers' lists, 12-28)
FIX = {"bluetti-elite-100-v2": dict(facts_ac_outlets=4, but="No solar or car cable in the box"), "bluetti-elite-100-v2-charger-2-bundle": dict(facts_ac_outlets=4), "bluetti-elite-100-v2-charger-1-bundle": dict(facts_ac_outlets=4),  # four on the US model; two is the 230 V one
       "ugreen-nexode-pro-160w-retractable-cable-charger": dict(facts_ports=4), "revopoint-pop-3-plus": dict(but="A HafenCity University study rated its accuracy low"), "jackery-explorer-1000-v2": dict(facts_ups_ms=20), "jackery-solar-generator-1000-v2-200w": dict(facts_ups_ms=20), "qidi-max4": dict(but="88 lb, so it takes two people to lift"), "oupes-guardian-6000-v2": dict(pre=dict(note="ships Feb 20, 2027", read="2026-12-27"))}
for p in products:
    for k, v in FIX.get(p["id"], {}).items():
        if k.startswith("facts_"): p["facts"][k[6:]] = v  # Jackery's FAQ: within 20 ms; the 10 ms figure is the HomePower 1000 v2's
        else: p[k] = v
for p in products:
    if p["id"].startswith(LT01) and "lte" in p["facts"]: p["facts"]["lte"] = "module"  # sold apart: not LTE at the camera's own price
# A kit with the same model that has a ship date: worth a word, because the store's route can call a preorder "available".
base = lambda n: re.sub(r"\b(portable power station|power station|solar generator|kit)\b.*$", "", re.sub(r"[^a-z0-9]+", " ", n.lower())).strip()
for p in products:
    b = base(p["name"]); k = next((q for q in products if q.get("pre") and q["host"] == p["host"] and q is not p and len(b.split()) > 2 and re.search(r"\d", b) and re.match(re.escape(b) + r" (?!pro|plus|max|ultra|mini|combo|s |x )", re.sub(r"[^a-z0-9]+", " ", q["name"].lower()))), None) if not p.get("pre") else None
    if k and re.search(r"\((?![^)]*(?:station|generator|\bV\d|Elite|P\d{3}))[^)]*(?:panel|SP-?\d|battery pack|cooler)", k["pre"]["note"] or "", re.I): k = None  # only the kit's panels are late, not the station in it
    if k: p["kin_pre"] = dict(name=k["name"], **k["pre"])
# Every other product of ours at a store with the route: enough to link it and apply its codes when a shopper names it.
have = {p["id"] for p in products}; linked = []
for p in OFF.values():
    h = host_of(p["offer"]["merchant_url"]); v = (VAR.get(p["id"]) or (None,))[0]
    if p["id"] in have or h not in ENDS or p["category"] in SKIP_CAT or "/go/" not in p["offer"]["link"] or not (v or handle_of(p["offer"]["merchant_url"])): continue
    linked.append(dict(id=p["id"], brand=p["brand"], name=p["name"], host=h, handle=handle_of(p["offer"]["merchant_url"]), **({"vid": v} if v else {}), go=p["offer"]["link"] + ("&" if "?" in p["offer"]["link"] else "?") + "via=app", **({"adds": ADDS[slug_of(p["offer"]["link"])]} if slug_of(p["offer"]["link"]) in ADDS else {})))
# One product under two records (our research found it at Amazon, the site lists it at the brand's store): the ship date, the link and the codes of the store's own record count for both.
bare = lambda n: flat(re.sub(r"\b(portable power station|power station|3d scanner|standalone|dash cam)\b.*$", "", re.sub(r"[,(|].*$", "", n.lower())))
twin_ids = {}
for q in linked:
    for p in products:
        if p["host"] != q["host"] or p["vid"] != q.get("vid") or not (bare(p["name"]).startswith(bare(q["name"])) or bare(q["name"]).startswith(bare(p["name"]))): continue
        twin_ids.setdefault(q["id"], []).append(p["id"]); s = ship_date(q["id"])
        if s and not p.get("pre"): p["pre"] = s
        if q.get("go") and not p.get("go"): p["go"] = q["go"]; p.update({"adds": q["adds"]} if q.get("adds") else {})
for q in linked:
    s = ship_date(q["id"])
    if s: q["pre"] = s
allp = {p["id"]: p for p in products + linked}
issued = lambda c: bool(c.get("exclusive") or c.get("exclusive_to_dealectric") or re.search(r"for Dealectric", c.get("source") or ""))
stores = {}; brands = collections.defaultdict(collections.Counter)
for p in products + linked: brands[p["brand"]][p["host"]] += 1
for b, h in HOME.items():
    if h in ENDS: brands[b][SHOP[ENDS[h]["api"]]] += 0
for b, H in brands.items():
    h = H.most_common(1)[0][0]; s = stores.setdefault(h, dict(api=ENDS[h]["api"], brands=[], codes=[])); s["brands"].append(b)
name2host = {flat(b): H.most_common(1)[0][0] for b, H in brands.items()}
def floor(t):
    """The order a code needs, from its own terms; a clause about the store's own offer ("replaces the store's automatic 6% off orders of $799 or more") is not about the code."""
    for part in re.split(r"[;()]", t or ""):
        m = None if re.search(r"automatic|store's own|replaces|instead of|in place of", part, re.I) else re.search(r"orders? (?:over|of|above) \$([\d,]+)", part)
        if m: return float(m[1].replace(",", ""))
    return None
def whole(t, n=170): return t if len(t) <= n else re.sub(r"\s*[,;(][^,;(]*$", "", t[:n]) if re.search(r"[,;(]", t[:n]) else t[:n].rsplit(" ", 1)[0]  # cut at a clause, never inside a word
def short(t):
    """A code's terms as a shopper needs them: what it takes off, where, and what it cannot be used with. Our own notes stay out."""
    t = re.sub(r"\s*\((?!not |charger only|no fan)[^()]*\)", "", t or ""); t = re.sub(r"\s*\((?!not |charger only|no fan)[^()]*$", "", t)
    first, *rest = [x.strip() for x in t.split(";")]; keep = [x for x in rest if re.match(r"(not (combinable|valid|on)|cannot be|excludes|combines|except|replaces the store)", x)]
    t = "; ".join([re.sub(r", (no end date|listed .*|no minimum purchase|to [A-Z][a-z]+ \d.*|[A-Z][a-z]+ \d+-\d+, \d{4})$", "", first)] + keep[:1]); return whole(t.strip())

MODEL = re.compile(r"(?<![\w.-])[A-Z][A-Za-z]*\d+(?![\w.])")  # a model name: letters, then a number ("Q2", "Smart5"; not "Q2C", "100W" or "2-in-1")
for c in J(a.coupons)["codes"]:
    h = name2host.get(flat(c["brand"]))
    if not h or not c.get("publish") or c["result"] != "works" or (c.get("expires") and c["expires"] < TODAY) or c["type"] not in ("percent", "fixed") or not c["value"]: continue
    ok = sorted([t for t in c.get("tests") or [] if t.get("discount")], key=lambda t: t["date"]); only = [i for i in c.get("slugs") or [] if i in allp]; wide = not c.get("slugs") or bool(re.search(r"\b(sitewide|store-?wide|entire order|everything|all \w+ products|any order|at checkout on|off at)\b", c.get("terms") or "", re.I))
    off = {}
    for t in sorted(c.get("tests") or [], key=lambda t: t["date"]): off[t.get("product")] = t.get("discount")
    nots = [re.sub(r"[^a-z0-9 ]", "", x.lower()).strip() for x in re.findall(r"\bnot the ([A-Z][\w ]{2,30}?)(?:[),;.]|$)", c.get("terms") or "")]
    no = sorted({i for i, d in off.items() if i in allp and not d} | {i for i, p in allp.items() if p["host"] == h and any(n in re.sub(r"[^a-z0-9 ]", "", p["name"].lower()) for n in nots)})  # refused at our last test, or excluded by its own terms
    if only: only = sorted({*only, *(y for x in only for y in twin_ids.get(x, []))})
    if len(only) > 1 and not re.search(r"\bonly\b", c.get("terms") or "", re.I):  # "5% off the Q2, Plus5, Max4 and Smart5" covers every researched listing of a model it names (not its spare parts), also one our list has not caught up with (QIDI Smart5, 12-29)
        named = set(MODEL.findall(c.get("terms") or "")) - {"Qi2", "V1", "V2", "V3"}
        only = sorted({*only, *(i for i, p in allp.items() if p["host"] == h and p.get("cat") and i not in no and named & set(MODEL.findall(p["name"])))})
    passed = {}
    for t in ok: passed[t["product"]] = t["date"]
    passed = {y: d for i, d in passed.items() if i in allp and i not in no and off.get(i) for y in [i, *twin_ids.get(i, [])]}
    tied = bool(only) and bool(re.search(r"took nothing off (?:other|any other)", f"{c.get('terms') or ''} {c.get('note') or ''}", re.I))
    low = c.get("min_order") or floor(c.get("terms")) or 0; cost = lambda i: (OFF[i]["offer"].get("price") or 0) if i in OFF else 0
    ok = [t for t in ok if cost(t.get("product")) >= low] or ok if low else ok
    sample = next((allp[t["product"]].get("vid") for t in reversed(ok) if t.get("product") in allp and allp[t["product"]].get("vid") and allp[t["product"]]["host"] == h), None)
    stores[h]["codes"].append({k: v for k, v in dict(code=c["code"], ours=issued(c), type=c["type"], value=c["value"], min=c.get("min_order") or floor(c.get("terms")), terms=short(c.get("terms")), ends=c.get("expires"), only=None if wide else only, **{"not": no or None}, sample=sample, cost=(lambda t: cost(t["product"]) if t else None)(next((t for t in reversed(ok) if t.get("product") in allp and allp[t["product"]].get("vid") == sample), None)) if sample else None, last=ok[-1]["date"] if ok else None, on=passed or None, tied=tied or None).items() if v not in (None, [])})
for s in stores.values(): s["codes"].sort(key=lambda c: (-c["ours"], -c["value"]))
for p in products:
    if p["cat"] == "dash-cam" and p["facts"].get("cabin") and re.search(r"side|turn", str(p["facts"].get("views")), re.I) and not re.search(r"(?<!to the )\bcabin\b(?! view)", re.sub(r"\([^)]*\)", "", str(p["facts"].get("views"))), re.I): p["facts"]["cabin"] = False  # side cameras that can turn inward are not a cabin camera
ALONE = re.compile(r"standalone|all-in-one|miraco|toucan", re.I)  # screen and computer inside; the others marked "no computer" run from a phone, often without their laser
for p in products:
    if p["cat"] == "3d-scanner" and p["facts"].get("standalone") and not ALONE.search(p["name"]): p["facts"]["standalone"] = "phone"
    if p["cat"] == "3d-scanner" and re.fullmatch(r"(up to )?[\d.,]+( to [\d.,]+)?", str(p["facts"].get("object_range") or "")): p["facts"]["object_range"] += " mm"
    if p["cat"] == "dash-cam" and p["facts"].get("cabin") and not re.search(r"cabin|interior|inside|driver|360", re.sub(r"\([^)]*\)", "", str(p["facts"].get("views"))), re.I): p["facts"]["cabin"] = False  # a cabin view that only a note in brackets mentions is not one to promise
    if p["id"] == "allpowers-p1800-1024wh": p["facts"].pop("ups_ms", None)  # 10 ms on its US page, 20 ms elsewhere
    if p["id"].startswith("vantrue-ondash-n4") and "25 fps" in (p.get("but") or ""): p["but"] = "Front video is 1440p, not 4K, with all three cameras on"
    if p["id"] == "3dmakerpro-seal-3d-scanner": p["good"], p["but"] = "Geometry of small parts down to 10 mm, at a price under $500", "Rated 0.01 mm, but 3D Printing Industry measured up to 0.16 mm off on one axis; shiny and black parts need matte spray"
    if p["id"] in ("revopoint-pop-4-3d-scanner", "revopoint-inspire-3-3d-scanner"): p["but"] = "Laser mode does not run on phones; it needs a strong computer (on a Mac, Revopoint asks for an M1 Pro or better with 16 GB)"
    if p["id"] in ("einstar-2", "einstar-rockit"): p["but"] = "Needs an RTX 3060-class laptop or a recent Apple Silicon Mac; the phone app wants a high-end Android 15 phone"
F = {k: dict(name=v["name"], one=v["one"], card=v["card"], facts={n: x[:5] for n, x in v["facts"].items() if n != "volume_in3"}) for k, v in J(M / "facts.json").items() if k[0] != "_"}; R = J(M / "server/src/rank.json")
F["dash-cam"]["facts"]["lte"][2:] = ["LTE, built in or through its own 4G box"] + F["dash-cam"]["facts"]["lte"][3:4]; F["3d-scanner"]["facts"]["accuracy_mm"][2] = "Accuracy claimed by the maker"
F["usb-c-charger"]["card"] = ["total_w", "usb_c_ports", "weight_oz"]; F["dash-cam"]["card"] = ["channels", "front_px", "views"]
F["power-bank"]["facts"]["thick_in"] = ["num", "in", "Thickness", -1]  # "slim" is a thickness, not a weight: the shortest side of the size we hold
for p in products:
    n = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", p["facts"].get("size_in") or "")] if p["cat"] == "power-bank" else []
    if len(n) == 3: p["facts"]["thick_in"] = min(n)
for k in F: F[k]["care"] = R[k]["default"]; F[k]["known"] = R[k]["known"]; F[k]["size"] = R[k].get("size") or []; F[k]["assume"] = [dict(m) for m in R[k].get("assume") or []]
# The length every buyer gets; a longer one that has to be registered for is said with its condition. "Buy it at the brand's own store" is what our buttons do.
for f in sorted(glob.glob(str(M / "server/data/*.json"))):
    if "photos" in f: continue
    for r in J(f)["products"]:
        p, how = allp.get(r["id"]), re.sub(r"\s*\([^)]*\)?", "", r.get("warranty_how") or "").strip()
        stated = re.search(r"(?:alone|without[^)]*?) (?:gives|is) (\d+(?:\.\d+)?) years?|(\d+(?:\.\d+)?) years? without", r.get("warranty_how") or "")
        if p and p.get("facts") and how and not how.startswith("buy") and "warranty_base" in r and r["warranty_base"] is None and p["facts"].get("warranty_years"):
            if stated and float(stated[1] or stated[2]) < p["facts"]["warranty_years"]: p["longer"] = [p["facts"]["warranty_years"], how]; v = float(stated[1] or stated[2]); p["facts"]["warranty_years"] = int(v) if v == int(v) else v
            elif not stated: p["facts"].pop("warranty_years")  # what everybody gets is not on record, and the longer one has a condition
        if p and p.get("facts") and r.get("warranty_base") is not None and how and not how.startswith("buy") and (p["facts"].get("warranty_years") or 0) > r["warranty_base"]: p["longer"] = [p["facts"]["warranty_years"], how]; p["facts"]["warranty_years"] = r["warranty_base"]
# The other drawbacks on record: the one that touches what a shopper asked is the one to show. And "no screen" is a figure we hold.
for f in sorted(glob.glob(str(M / "server/data/*.json"))):
    if "photos" in f: continue
    for r in J(f)["products"]:
        p = allp.get(r["id"])
        if not p or not p.get("facts"): continue
        L = [x for x in (r.get("drawbacks") or [])[1:5] if x and x != p.get("but") and len(x) < 220]
        if L: p["cons"] = L
        if Path(f).stem == "dash-cam" and str((r.get("features") or {}).get("no_screen") or "").lower().startswith("yes") and p["facts"].get("screen_in") is None: p["facts"]["screen_in"] = 0
for p in products:
    if p["id"].startswith("bluetti-pioneer-na"): p["cons"] = [*p.get("cons", []), *([] if any("14" in x for x in p.get("cons", [])) else ["Below 14 °F it charges slowly and only to 60%"])]
# A battery box without AC outlets answers "a big USB-C power bank", never "a power station": it goes there, for needs no pocket bank can meet.
for p in products:
    x = p["facts"]
    if p["cat"] != "power-station" or x.get("watts") != 0 or not x.get("usb_c_w"): continue
    p["cat"], p["box"] = "power-bank", True; p["facts"] = {k: v for k, v in dict(wh=x["capacity_wh"], watts=x["usb_c_w"], weight_oz=round(x["weight_lb"] * 16) if x.get("weight_lb") else None, ac_outlet=False, warranty_years=x.get("warranty_years"), size_in=x.get("size_in")).items() if v is not None}
# In a US car's 12 V socket the AOHi gives 100 + 36 W (ChargerLAB); 170 W is its rating at 24 V.
for p in products:
    if p["id"] == "aohi-the-future-ai-170w-3-port-car-charger": p["facts"]["total_w"] = 136; p["but"] = "136 W in all on a car's 12 V; the 170 W needs a 24 V socket. No cable in the box"
unread = {c: sorted({b for b in F[c]["known"] if not any(p["cat"] == c and p["brand"] == b for p in products)}) for c in F}
svc = (M / "server/src/service-data.js").read_text(); rec = json.JSONDecoder().raw_decode(svc[svc.index('"recalls":') + 10:].lstrip())[0]
recalls = [dict(brand=r["brand"], models=r["models"], what=r["what"], sold=r.get("sold"), hazard=r["hazard"], tell=r.get("tell"), url=r["url"]) for r in rec]
gone = [{k: v for k, v in dict(cat=Path(f).stem, name=g["name"], aka=g.get("aka"), brand=g["brand"], status=g["status"], url=g.get("status_url"), now=g.get("now"), differs=g.get("differs")).items() if v} for f in sorted(glob.glob(str(M / "server/data/*.json"))) if "photos" not in f for g in J(f).get("gone") or []]
out = dict(built=TODAY, cats=F, unread=unread, brands=name2host, stores=stores, products=products, linked=linked, gone=gone, recalls=recalls)
(M / "live/data.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
print(f"{len(products)} researched products, {len(linked)} more linked, {len(stores)} stores, {sum(len(s['codes']) for s in stores.values())} codes ({sum(c['ours'] for s in stores.values() for c in s['codes'])} ours), {(M / "live/data.json").stat().st_size // 1024} KB"); print("brands per type:", {c: len({p['brand'] for p in products if p['cat'] == c}) for c in F}); print("not readable:", unread)
