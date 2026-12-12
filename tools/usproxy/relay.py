#!/usr/bin/env python3.12
"""Local relay that gives Agent Chrome and the store check a US exit while the Mac is abroad.

Listens on 127.0.0.1:8899 as a plain HTTP proxy (CONNECT for https). Every request goes out
through the IPRoyal US ISP proxy (keychain item `iproyal-isp-proxy`, "host:port:user:pass"),
except the hosts in DIRECT, which go straight out (Google sign-in, Gmail and YouTube stay on the
Mac's real location so Barry's Google account never flips country).

Fails closed: if the upstream proxy is down or the order has expired, a request fails rather
than leaking out from the Mac's own (non-US) address. Turn the whole thing off with
`python3.12 tools/usproxy/ctl.py off` (see growth/storecheck/README.md, "US exit").
"""
import asyncio
import base64
import logging
import subprocess
import sys

LISTEN = ("127.0.0.1", 8899)
DIRECT = (
    "google.com", "gstatic.com", "googleapis.com", "googleusercontent.com", "gmail.com",
    "youtube.com", "ytimg.com", "youtube-nocookie.com", "ggpht.com",
    "claude.ai", "claude.com", "anthropic.com",
    "localhost", "127.0.0.1",
)

log = logging.getLogger("usproxy")


def upstream():
    raw = subprocess.run(["security", "find-generic-password", "-a", "dealectric", "-s", "iproyal-isp-proxy", "-w"],
                         capture_output=True, text=True, check=True).stdout.strip()
    host, port, user, pw = raw.split(":", 3)
    return host, int(port), "Basic " + base64.b64encode(f"{user}:{pw}".encode()).decode()


UP_HOST, UP_PORT, UP_AUTH = upstream()


def is_direct(host: str) -> bool:
    host = host.lower().rstrip(".")
    return any(host == d or host.endswith("." + d) for d in DIRECT)


async def pipe(r, w):
    try:
        while data := await r.read(65536):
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
        return
    await asyncio.gather(pipe(cr, uw), pipe(ur, cw))


async def main():
    server = await asyncio.start_server(handle, *LISTEN, limit=1 << 20)
    log.info("listening on %s:%d, upstream %s:%d", *LISTEN, UP_HOST, UP_PORT)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stderr, format="%(asctime)s %(levelname)s %(message)s")
    asyncio.run(main())
