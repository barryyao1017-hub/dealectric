# The worker (Codex on ChatGPT Pro, with Claude as fallback)

Barry, 2026-12-12: the store check and the page flow ran out of Claude usage (Fable hit its weekly limit on 12-12;
the Haiku reads alone took 591M tokens that day). The ChatGPT Pro plan on barrryyao@gmail.com is the **worker**; the
Claude scheduled tasks are the **master**.

- **Worker:** runs one model job and returns its answer: a store read, a judge read, a code audit, alternatives
  research, a page reread, page-flow research. It has no memory and no project context. It writes only to its job
  folder, and it never commits, builds or publishes.
- **Master:** the scheduled task and its scripts. It decides, edits records and pages, builds, commits and publishes.
  It also runs its own checks of the worker on Claude: the reader audit, the blind page audit and a 20-page sample of
  the page rereads. Research verify moved to the worker on 2027-01-02 (Barry).

## Tiers

Barry 2027-01-02: every job is one model level below the 12-12 set-up, because usage ran out. Store reads are the
exception: they stay on Terra until Luna passes a side-by-side on one day's reads. The fact-check sits one level above the
writer. The latest version of each family is used. (12-12 to 01-02: gather Terra/Haiku, research Sol/Opus, judge
Astra/Fable, research verify on Claude Fable.)

Codex prices per 1M tokens (OpenAI rate card, read 2027-01-02): Astra 200 in / 1,000 out, Sol 50 / 250, Terra 25 / 125,
Luna 2.5 / 12.5. Luna against Terra on 2027-01-02, compared with the run's saved verdicts: openness 85 and 88 of 90 the
same, pick check 14 and 13 of 16 right.

| Tier | First | Fallback | Jobs |
|---|---|---|---|
| check | Codex GPT-*-Luna | Claude Haiku | openness check; pick check; harvest labels; brand classification |
| gather | Codex GPT-*-Terra | Claude Haiku | store reads |
| research | Codex GPT-*-Terra | Claude Sonnet | alternatives; page rereads; product records; shopper choices; decision maps; research angles and compose |
| judge | Codex GPT-*-Sol | Claude Opus | research verify (the page fact-check); probe questions; fixes after a failed validation; disagreement judge; code audit; brand-flow terms judge |
| master's checks | Claude Opus | none | reader audit; 9c blind audit |

## How a job runs

`worker.run(cmd, tier=...)` takes the `claude -p` command a script already builds:

1. **Codex:** `codex exec` with the ChatGPT sign-in in `~/.codex`. It does not load Barry's `config.toml`, MCP servers,
   memories, plugins or rules (`--ignore-user-config --ignore-rules --ephemeral`).
   - The sandbox lets it write only in `~/.config/dealectric-worker/jobs/<day>/<job>/`.
   - The network is on, for the Agent Chrome on localhost:9222, the stores and web search.
   - The repo is read-only (checked 12-12: a write to the repo was refused).
2. **Claude:** if Codex answers with a usage limit, the same job package (preamble, prompt and output path) runs on
   Claude.
   - It uses evallib's isolation: no CLAUDE.md, memory, settings, MCP servers or saved session.
   - Its working folder is the job folder.
   - Claude has no write sandbox here: its Bash can write where the user can, as before.
3. **Answers come back:** files the job writes are copied back by the script. The script receives the same JSON shape
   `claude -p` prints, plus `_engine` and `_model`.

## Switches

- **Worker on:** set `DLX_WORKER=1`, or put a `.dlx-worker` file (git-ignored) at the checkout's root. The worker
  routines create that file in their worktree. Without either, every call is the old `claude -p`.
- **Claude first, for one run (Barry 12-30):** a `.dlx-claude-first` file (git-ignored) at the checkout's root makes jobs
  try Claude first and Codex when Claude is out or held back. Off by default; it goes away with the worktree.
- **Codex cutoff and capacity retry (Barry 12-13):** a Codex job is cut at 45 minutes. After OpenAI's "Selected model
  is at capacity" or a 429, it is retried once on Codex 2 minutes later. Only a real Codex limit reply is called a usage
  limit; any other failure says "error or timeout", so the page flow fails that one job and keeps going. (12-12: 7 of 91
  Sol jobs hung on capacity errors until the old 1-hour cutoff, and their mislabel stopped the run.)
- **Codex out of usage:** after a usage-limit reply from Codex, `~/.config/dealectric-worker/codex-out.json` makes jobs
  skip Codex for 1 hour. Delete the file to retry sooner.
- **Claude held back:**
  - The master runs `worker.py hold-claude` when its weekly usage is at 95% or more (Barry 12-23; was 75%). Claude then takes no worker jobs,
    so the master keeps its reserve.
  - `release-claude` undoes it.
- **Codex reserve (Barry 2027-01-01):** the page flow starts no new line once Codex has 20% of its week left
  (`DLX_CODEX_RESERVE`); what is in research finishes and publishes. `worker.py codex-used` prints the percent used.
- **Publish hold:** while `~/.config/dealectric-worker/hold-publish` exists, the page flow's pipeline drafts but does not
  publish; deleting the file publishes what is waiting. For reading drafts after a model change.
- **Job log:** every job is a line in `~/.config/dealectric-worker/jobs.jsonl`.
  - `python3.12 tools/workerjobs/worker.py summary [DAY]` gives the per-day line for the reports.
  - `python3.12 tools/workerjobs/worker.py status` shows the models per tier and the switches.

## Routines

- **`dealectric-daily-store-check-w`** (05:00) and **`dealectric-page-flow-w`** (23:00). Their `SKILL.md` files follow
  the paused routines step by step and list only the changes:
  - the `.dlx-worker` switch;
  - the Claude reserve;
  - one background wait instead of 9-minute polling;
  - no page-reread cap;
  - rival row links weekly (Mondays);
  - the 20-page sample;
  - Opus for the checks (no Fable).
- **Trial:** from 2026-12-12 for a few days, then Barry compares. Going back means resuming the paused tasks
  (`dealectric-daily-store-check`, `dealectric-page-flow`) and pausing these two. Without `.dlx-worker` the scripts
  behave as before.
