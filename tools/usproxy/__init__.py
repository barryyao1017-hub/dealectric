"""US exit for store reads while the Mac is abroad (since 2026-12-12; the Mac has been in Tokyo since 12-10).

One switch: Agent Chrome's launch flags in ~/.config/agent-vault/config.toml. When `chrome_args`
holds `--proxy-server=http://127.0.0.1:8899`, the relay (tools/usproxy/relay.py, launchd job
com.jiayiyao.dealectric.usproxy) carries Agent Chrome out through the IPRoyal US proxy, and
`apply()` points this process's own urllib calls (the plain-HTTP cart checks in codecheck.py and
shopperread.py) at the same relay. Switch with `python3.12 tools/usproxy/ctl.py on|off|status`.
"""
import os
from pathlib import Path

RELAY = "http://127.0.0.1:8899"
CONFIG = Path.home() / ".config" / "agent-vault" / "config.toml"
FLAG = f"--proxy-server={RELAY}"
# 12-19: the env set here reaches every child, so the store check's Claude and Codex agents sent their model traffic
# through the IPRoyal proxy too (api.anthropic.com, the Codex backend on chatgpt.com, api.openai.com: thousands of
# long-lived tunnels a day), and IPRoyal warned the order was nearing its usage thresholds. Model calls need no US
# address, so they go direct. Agent Chrome is not affected: it uses --proxy-server, not this env, so ChatGPT and Claude
# in the browser still exit in the US.
MODEL_HOSTS = (".anthropic.com", "anthropic.com", ".claude.ai", "claude.ai", ".claudeusercontent.com",
               ".openai.com", "openai.com", ".chatgpt.com", "chatgpt.com")


def is_on() -> bool:
    try:
        return FLAG in CONFIG.read_text()
    except OSError:
        return False


def apply() -> bool:
    """Route this process's (and its children's) http(s) calls through the relay when the US exit is on.

    Fails closed: when the switch is on and the relay is down, calls fail instead of reading the
    stores from the Mac's own non-US address. localhost (the CDP port) always goes direct.
    """
    if not is_on() or os.environ.get("DEALECTRIC_NO_US_EXIT"):
        return False
    for k in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
        os.environ[k] = RELAY
    for k in ("NO_PROXY", "no_proxy"):
        os.environ[k] = "localhost,127.0.0.1,::1," + ",".join(MODEL_HOSTS)
    return True
