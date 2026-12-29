#!/usr/bin/env python3.12
"""Local relay that gives Agent Chrome and the store check a US exit while the Mac is abroad.

Listens on 127.0.0.1:8899 as a plain HTTP proxy (CONNECT for https). Every request goes out
through the IPRoyal US ISP proxy (keychain item `iproyal-isp-proxy`, "host:port:user:pass"),
Google, YouTube and Claude included (Barry wants Agent Chrome to be fully US); only loopback is direct.

Fails closed: if the upstream proxy is down or the order has expired, a request fails rather
than leaking out from the Mac's own (non-US) address. Turn the whole thing off with
`python3.12 tools/usproxy/ctl.py off` (see growth/storecheck/README.md, "US exit").
"""
import asyncio
import base64
import logging
import resource
import subprocess
import sys

LISTEN = ("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8899)  # a second port only for testing a change
# Barry 12-12: "the full US experience" - every site, Google included, goes out through the US proxy.
DIRECT = ("localhost", "127.0.0.1")

# 12-19: IPRoyal warned that order #91379995 was "nearing the usage thresholds" (proxy speed reduction alert, 12-18).
# The relay's logs showed a large share of the tunnels going to hosts no read needs: ad and analytics pixels, review and
# Instagram-feed widgets, store telemetry, and Chrome's own background beacons. Those are refused here with a 403 before
# any tunnel opens (suffix match). Never list a network's tracking (awin, dwin1, cj, sjv.io, impact, linksynergy), a
# store's own domain, cdn.shopify.com, or a popup tool that can show a discount (klaviyo, ecomsend, privy, justuno).
BLOCK_DELAY_S = 5   # seconds before a blocked host gets its 403 (12-21 port storm)
BLOCK = (
    # ads and analytics
    "doubleclick.net", "googletagmanager.com", "google-analytics.com", "analytics.google.com", "googleadservices.com",
    "googlesyndication.com", "adservice.google.com", "clarity.ms", "bat.bing.com", "analytics.tiktok.com",
    "applovin.com", "connect.facebook.net", "ct.pinterest.com", "a6.pinterest.com", "s.pinimg.com", "hotjar.com",
    "hotjar.io", "cdn.segment.com", "api.segment.io", "criteo.com", "criteo.net", "taboola.com", "outbrain.com",
    "tr.snapchat.com", "sc-static.net", "alb.reddit.com", "pixel-config.reddit.com", "quantserve.com",
    "scorecardresearch.com", "adnxs.com", "amazon-adsystem.com", "unagi.amazon.com", "recovermycart.com",
    # widgets a price, stock or code read never needs
    "instafeed.nfcube.com", "loox.io",
    # store telemetry (Shopify's analytics endpoints, not the storefront or cart)
    "monorail-edge.shopifysvc.com", "otlp-http-production.shopifysvc.com",
    "error-analytics-sessions-production.shopifysvc.com",
    # Chrome's own background traffic
    "gvt2.com", "optimizationguide-pa.googleapis.com", "content-autofill.googleapis.com",
)

log = logging.getLogger("usproxy")
STATS_EVERY = 900  # seconds between "stats" lines: upstream tunnels and blocked requests per host since the last one
_up: dict[str, int] = {}
_blocked: dict[str, int] = {}
_bytes: dict[str, int] = {}  # bytes through IPRoyal per host, both ways (IPRoyal's usage alert counts traffic, not tunnels)


def upstream():
    raw = subprocess.run(["security", "find-generic-password", "-a", "dealectric", "-s", "iproyal-isp-proxy", "-w"],
                         capture_output=True, text=True, check=True).stdout.strip()
    host, port, user, pw = raw.split(":", 3)
    return host, int(port), "Basic " + base64.b64encode(f"{user}:{pw}".encode()).decode()


UP_HOST, UP_PORT, UP_AUTH = upstream()


def is_blocked(host: str) -> bool:
    host = host.lower().rstrip(".")
    return any(host == d or host.endswith("." + d) for d in BLOCK)


def _count(table: dict, host: str) -> None:
    table[host] = table.get(host, 0) + 1


async def stats():
    while True:
        await asyncio.sleep(STATS_EVERY)
        up, bl = sum(_up.values()), sum(_blocked.values())
        mb = sum(_bytes.values()) / 1e6
        top = ", ".join(f"{h} {n}" for h, n in sorted(_up.items(), key=lambda x: -x[1])[:12])
        topmb = ", ".join(f"{h} {n / 1e6:.1f}" for h, n in sorted(_bytes.items(), key=lambda x: -x[1])[:12])
        topb = ", ".join(f"{h} {n}" for h, n in sorted(_blocked.items(), key=lambda x: -x[1])[:8])
        log.info("stats %ds: %d upstream tunnels, %.1f MB, %d blocked | MB: %s | up: %s | blocked: %s",
                 STATS_EVERY, up, mb, bl, topmb, top, topb)
        _up.clear()
        _blocked.clear()
        _bytes.clear()


def is_direct(host: str) -> bool:
    host = host.lower().rstrip(".")
    return any(host == d or host.endswith("." + d) for d in DIRECT)


# 12-12: with ten agent browser contexts, the row-link pass and the cart tabs at once, the relay held 250+ tunnels to
# IPRoyal (pixels, websockets and keep-alive sockets of background tabs among them) and IPRoyal stopped answering new
# ones ("upstream ... failed" by the thousand, ERR_CONNECTION_RESET in Agent Chrome). So a tunnel with no traffic either
# way for IDLE seconds is closed (Chrome reopens it when needed), and at most MAX_UP upstream tunnels are open at once;
# a request over the cap waits up to SLOT_WAIT seconds for a slot instead of piling onto the proxy.
# Tuned the same afternoon: at 90 s / 150 the cap stayed full of Chrome's idle keep-alive sockets and requests timed
# out waiting for a slot while IPRoyal answered direct requests in 1.5 s; 30 s / 220 frees slots as fast as they idle.
IDLE = 30
MAX_UP = 220
SLOT_WAIT = 60
_slots: asyncio.Semaphore | None = None


async def pipe(r, w, last, host=None):
    loop = asyncio.get_running_loop()
    try:
        while True:
            try:
                data = await asyncio.wait_for(r.read(65536), 15)
            except asyncio.TimeoutError:
                if loop.time() - last[0] > IDLE:
                    break
                continue
            if not data:
                break
            last[0] = loop.time()
            if host:
                _bytes[host] = _bytes.get(host, 0) + len(data)
            w.write(data)
            await w.drain()
    except (ConnectionError, asyncio.CancelledError):
        pass
    finally:
        try:
            w.close()
        except Exception:
            pass


async def read_head(reader):
    head = await reader.readuntil(b"\r\n\r\n")
    return head


async def handle(cr, cw):
    try:
        head = await asyncio.wait_for(read_head(cr), 30)
    except Exception:
        cw.close()
        return
    lines = head.decode("latin-1").split("\r\n")
    method, target, version = (lines[0].split(" ", 2) + ["", ""])[:3]
    if method == "CONNECT":
        host, _, port = target.rpartition(":")
        host, port = host.strip("[]"), int(port or 443)
    else:
        rest = target.split("://", 1)[-1]
        hostport = rest.split("/", 1)[0]
        host, _, port = hostport.partition(":")
        port = int(port or 80)
    direct = is_direct(host)
    held = False
    if not direct and is_blocked(host):
        _count(_blocked, host)
        # 12-21: answer a blocked host after a pause. A store widget (instafeed.nfcube.com on uperfect.com) retried its
        # blocked call ~530 times a second; every refused connection left a socket in TIME_WAIT until the Mac ran out of
        # local ports and nothing could reach the Agent Chrome or the stores. The pause caps such a loop.
        await asyncio.sleep(BLOCK_DELAY_S)
        try:
            cw.write(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
            await cw.drain()
        except Exception:
            pass
        cw.close()
        return
    if method != "CONNECT":
        # Plain http: one request per connection, so a reused client connection never carries
        # a request for another host down the wrong route.
        lines = [lines[0]] + [h for h in lines[1:] if h and not h.lower().startswith(("connection:", "proxy-connection:", "keep-alive:"))] + ["Connection: close"]
    try:
        if direct:
            ur, uw = await asyncio.wait_for(asyncio.open_connection(host, port), 20)
            if method == "CONNECT":
                cw.write(b"HTTP/1.1 200 Connection established\r\n\r\n")
            else:
                path = "/" + target.split("://", 1)[-1].split("/", 1)[1] if "/" in target.split("://", 1)[-1] else "/"
                hdrs = [h for h in lines[1:] if h and not h.lower().startswith(("proxy-connection:", "proxy-authorization:"))]
                uw.write(("\r\n".join([f"{method} {path} {version}"] + hdrs) + "\r\n\r\n").encode("latin-1"))
        else:
            await asyncio.wait_for(_slots.acquire(), SLOT_WAIT)
            held = True
            _count(_up, host)
            ur, uw = await asyncio.wait_for(asyncio.open_connection(UP_HOST, UP_PORT), 20)
            hdrs = [h for h in lines[1:] if h and not h.lower().startswith("proxy-authorization:")]
            uw.write(("\r\n".join([lines[0]] + hdrs + [f"Proxy-Authorization: {UP_AUTH}"]) + "\r\n\r\n").encode("latin-1"))
            if method == "CONNECT":
                resp = await asyncio.wait_for(ur.readuntil(b"\r\n\r\n"), 20)
                status = resp.split(b" ", 2)[1] if b" " in resp else b"?"
                cw.write(resp)
                if status != b"200":
                    log.warning("upstream refused CONNECT %s:%s: %s", host, port, resp.split(b"\r\n", 1)[0].decode("latin-1"))
                    await cw.drain()
                    cw.close()
                    uw.close()
                    _slots.release()
                    return
        await cw.drain()
        await uw.drain()
    except Exception as e:
        log.warning("%s %s:%s failed: %s", "direct" if direct else "upstream", host, port, e)
        try:
            cw.write(b"HTTP/1.1 502 Bad Gateway\r\nContent-Length: 0\r\n\r\n")
            await cw.drain()
        except Exception:
            pass
        cw.close()
        if held:
            _slots.release()
        return
    last = [asyncio.get_running_loop().time()]
    try:
        tag = None if direct else host
        await asyncio.gather(pipe(cr, uw, last, tag), pipe(ur, cw, last, tag))
    finally:
        if held:
            _slots.release()


async def main():
    global _slots
    _slots = asyncio.Semaphore(MAX_UP)
    server = await asyncio.start_server(handle, *LISTEN, limit=1 << 20)
    log.info("listening on %s:%d, upstream %s:%d, %d hosts blocked", *LISTEN, UP_HOST, UP_PORT, len(BLOCK))
    asyncio.create_task(stats())
    async with server:
        await server.serve_forever()


def raise_fd_limit(want: int = 16384) -> None:
    """launchd starts jobs with a soft limit of 256 open files. Each tunnel holds two (Chrome's side and the
    upstream's), and ten browser contexts' keep-alive pools filled that on 12-12 ("Too many open files"), after
    which every request was refused (ERR_CONNECTION_RESET in Agent Chrome) until the relay restarted."""
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    target = want if hard == resource.RLIM_INFINITY else min(want, hard)
    if soft < target:
        resource.setrlimit(resource.RLIMIT_NOFILE, (target, hard))


if __name__ == "__main__":
    raise_fd_limit()
    logging.basicConfig(level=logging.INFO, stream=sys.stderr, format="%(asctime)s %(levelname)s %(message)s")
    asyncio.run(main())
