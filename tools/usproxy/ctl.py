#!/usr/bin/env python3.12
"""Switch the US exit on or off: python3.12 tools/usproxy/ctl.py on|off|status

on:  installs and starts the relay's launchd job, and adds --proxy-server to Agent Chrome's
     launch flags (agent-vault config.toml). Agent Chrome picks it up at its next launch:
     quit it between routines, then `uv --directory ~/Desktop/agent-vault run agent-vault browser`.
off: removes the flag and stops the relay. Same restart rule.
status: switch state, relay state, the exit IP through the relay, and whether the running
     Agent Chrome was launched with the flag.
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import usproxy as U  # noqa: E402

LABEL = "com.jiayiyao.dealectric.usproxy"
PLIST = Path.home() / "Library" / "LaunchAgents" / f"{LABEL}.plist"
PY = "/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12"
LOG = Path.home() / "Library" / "Logs" / "claude-automations" / "dealectric-usproxy.log"


def plist() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>{LABEL}</string>
  <key>ProgramArguments</key><array><string>{PY}</string><string>{HERE / 'relay.py'}</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardErrorPath</key><string>{LOG}</string>
  <key>StandardOutPath</key><string>{LOG}</string>
</dict></plist>
"""


def set_flag(on: bool):
    text = U.CONFIG.read_text()
    m = re.search(r"chrome_args\s*=\s*\[(.*?)\]", text, re.S)
    if not m:
        sys.exit(f"no chrome_args list in {U.CONFIG}")
    body = m.group(1)
    has = U.FLAG in body
    if on and not has:
        body = body.rstrip() + f'\n  "{U.FLAG}",   # US exit, tools/usproxy (dealectric)\n'
    elif not on and has:
        body = re.sub(r'\n?\s*"' + re.escape(U.FLAG) + r'",?[^\n]*', "", body) + "\n"
    else:
        return False
    U.CONFIG.write_text(text[: m.start(1)] + body + text[m.end(1):])
    return True


def launchctl(*args):
    return subprocess.run(["launchctl", *args], capture_output=True, text=True)


def chrome_has_flag() -> bool | None:
    ps = subprocess.run(["ps", "-axo", "args"], capture_output=True, text=True).stdout
    mains = [l for l in ps.splitlines() if "--remote-debugging-port=9222" in l and "--type=" not in l]
    if not mains:
        return None
    return any(U.FLAG in l for l in mains)


def status():
    print("switch:", "on" if U.is_on() else "off")
    r = launchctl("list", LABEL)
    print("relay job:", "loaded" if r.returncode == 0 else "not loaded")
    ip = subprocess.run(["curl", "-s", "-m", "15", "-x", U.RELAY, "https://ipinfo.io/json"], capture_output=True, text=True).stdout
    m = re.search(r'"country":\s*"(\w+)"', ip)
    print("exit through relay:", m.group(1) if m else "no answer")
    c = chrome_has_flag()
    print("Agent Chrome:", "not running" if c is None else ("launched with the flag" if c else "launched WITHOUT the flag (restart it between routines)"))


BUSY = ("tools/storecheck/run.py", "tools/pageflow/run.py", "tools/codesweep.py", "visibility_scan.py", "fastloop.py")


def busy() -> list[str]:
    ps = subprocess.run(["ps", "-axo", "args"], capture_output=True, text=True).stdout
    return [b for b in BUSY if b in ps]


def restart(force: bool = False):
    """Quit Agent Chrome gracefully and relaunch it so it picks up the flag. Refuses while a routine runs, unless forced."""
    import json, time, urllib.request
    import websocket
    b = busy()
    if b and not force:
        sys.exit(f"not restarting: running now: {', '.join(b)} (pass --force to restart anyway)")
    try:
        v = json.load(urllib.request.urlopen("http://localhost:9222/json/version", timeout=5))
        ws = websocket.create_connection(v["webSocketDebuggerUrl"], timeout=10, suppress_origin=True)
        ws.send(json.dumps({"id": 1, "method": "Browser.close"}))
        ws.close()
    except Exception as e:
        print("Agent Chrome was not answering:", e)
    for _ in range(30):
        if chrome_has_flag() is None:
            break
        time.sleep(1)
    subprocess.run(["uv", "--directory", str(Path.home() / "Desktop" / "agent-vault"), "run", "agent-vault", "browser"], check=True)
    time.sleep(5)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "restart":
        restart(force="--force" in sys.argv)
        status()
        return
    if cmd == "uninstall":
        # Back in the US: switch off, remove the relay job and the proxy login, relaunch Agent Chrome direct.
        print("flag removed" if set_flag(False) else "flag already absent")
        if PLIST.exists():
            launchctl("unload", "-w", str(PLIST))
            PLIST.unlink()
            print("relay job removed")
        r = subprocess.run(["security", "delete-generic-password", "-a", "dealectric", "-s", "iproyal-isp-proxy"], capture_output=True)
        print("keychain item removed" if r.returncode == 0 else "keychain item already absent")
        restart(force="--force" in sys.argv)
        status()
        print("\nNext: delete tools/usproxy/, the two `usproxy` lines in tools/codesweep.py and the 'US exit' "
              "section of growth/storecheck/README.md; commit. Memory: delete us-exit-proxy.md and mac-in-japan.md "
              "(and their MEMORY.md lines). Close DLC-447.")
        return
    if cmd == "on":
        LOG.parent.mkdir(parents=True, exist_ok=True)
        PLIST.write_text(plist())
        launchctl("unload", str(PLIST))
        launchctl("load", "-w", str(PLIST))
        print("flag added" if set_flag(True) else "flag already set")
    elif cmd == "off":
        print("flag removed" if set_flag(False) else "flag already absent")
        if PLIST.exists():
            launchctl("unload", "-w", str(PLIST))
    elif cmd != "status":
        sys.exit(__doc__)
    status()


if __name__ == "__main__":
    main()
