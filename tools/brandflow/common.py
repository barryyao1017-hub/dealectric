"""Shared paths and helpers for the brand flow (tools/brandflow, growth/brandflow/README.md)."""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "growth" / "brandflow"
SUPPLY = DATA / "supply"
RUNS = DATA / "runs"
for _p in (ROOT / "tools", ROOT / "src", ROOT / "growth" / "evals", ROOT / "tools" / "pageflow"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

NETWORKS = ("cj", "rakuten", "awin", "impact")   # the networks supply.py knows how to name; READERS says which it can read
CJ_PUB, RAKUTEN_SITE = "8096118", "613226"

# Barry 2026-12-19: anything electronics is in scope. These are the lines we do not open a cluster for.
EXCLUDED = ("vape", "e-cigarette", "weapon", "stun gun", "taser", "adult", "gambling")

# Pace and gate (proposed to Barry 12-19, to be tuned on results; see README "Gate").
MIN_BRANDS = 3            # brands we could link (joined, pending or open on standard terms) for a cluster to be worth applying
MIN_APPROVED = 3          # approved brands before the cluster is created
MIN_COMMISSION = 5.0      # typical price x typical rate, in dollars
MAX_NEW_CLUSTERS_7D = 2
APPLY_CAP = 40            # applications per network per run
REAPPLY_DAYS = 60
NUDGE_DAYS = 14


def today() -> str:
    return dt.date.today().isoformat()


def jload(p: Path, default=None):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return default


def jsave(p: Path, obj) -> None:
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")


def jappend(p: Path, row: dict) -> None:
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def jlines(p: Path) -> list[dict]:
    try:
        return [json.loads(x) for x in Path(p).read_text().splitlines() if x.strip()]
    except OSError:
        return []


def host(u: str | None) -> str:
    u = (u or "").strip()
    if u and "//" not in u:
        u = "https://" + u
    return urllib.parse.urlsplit(u).netloc.lower().removeprefix("www.")


def norm(name: str) -> str:
    """A brand name reduced for matching: 'BLUETTI US' and 'Bluetti' meet."""
    n = re.sub(r"\(.*?\)", " ", (name or "").lower())
    n = re.sub(r"\b(us|usa|uk|eu|ca|global|official|store|inc|llc|ltd|limited|co|corp|corporation|technology|technologies|tech|"
               r"affiliate|program|north america|international)\b", " ", n)
    return re.sub(r"[^a-z0-9]+", "", n)


def key(row: dict) -> str:
    return f"{row['net']}:{row['id']}"


def supply_rows(nets=None) -> list[dict]:
    rows = []
    for net in nets or NETWORKS:
        d = jload(SUPPLY / f"{net}.json") or {}
        rows += d.get("rows", [])
    return rows


def clusters() -> dict:
    return (jload(ROOT / "growth" / "pageflow" / "clusters.json") or {"clusters": {}})["clusters"]


def links() -> dict:
    return jload(ROOT / "src" / "links.json") or {}


def linked_programs() -> list[dict]:
    """Every approved program in src/links.json: {net, key, name, home, clusters}."""
    out = []
    for net, entries in links().items():
        if not isinstance(entries, dict) or net.startswith("_"):
            continue
        for k, v in entries.items():
            if isinstance(v, dict) and (v.get("home") or v.get("name")):
                out.append({"net": net, "key": k, "name": v.get("name") or k, "home": v.get("home"), "clusters": v.get("clusters") or [],
                            "mid": str(v.get("mid") or v.get("cid") or v.get("id") or "")})
    return out


def rec(kind: str, row, name=None) -> None:
    """Flywheel recording (tools/rec.py, DLC-517): save what this run saw. A no-op without the .dlx-record marker."""
    try:
        t = str(ROOT / "tools")
        if t not in sys.path:
            sys.path.append(t)
        import rec as _r
        _r.rec(kind, row, name)
    except Exception:  # noqa: BLE001
        pass


def rec_copy(path, kind: str) -> None:
    """Flywheel recording: a copy of a file as it stands now, numbered so the next save cannot overwrite it."""
    try:
        t = str(ROOT / "tools")
        if t not in sys.path:
            sys.path.append(t)
        import rec as _r
        _r.copy(path, kind)
    except Exception:  # noqa: BLE001
        pass
