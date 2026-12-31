---
name: rose-runtime-operate
description: >-
  Operate rose, the project's local model runner (an Ollama-lineage
  Go fork), from its /opt install: the real subcommand surface
  (serve/create/show/run/stop/pull/push/list/ps/cp/rm/cert/
  registry-key/identity-key/fit/tune/ops/launch — the old
  ask/route/chat/init commands are gone and `version` is a flag,
  not a command), the deployed rose-serve unit (which now runs
  the /opt binary), and the posture of record (loopback-only
  bind, unauthenticated HTTP API, ROSE_* env only, idle-off).
  Use when a lane needs rose's installed surface, its version
  state, or the truth about which build is deployed.
  Trigger keywords: rose, rose-serve, /opt/rose, model runner,
  loopback, ROSE_HOST, ROSE_MODELS.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Rose — local model runner (install of record)

Rose is the user's own product: Qompass AI's fork of Ollama
(upstream v0.40.1 per the mirror tree's `docs/rose.md`), a local
model runner — **not** an agent runtime, **not** an MCP server,
and it exposes no A2A endpoint. The agent card at
`/opt/rose/specs/agent-card.json` is a capability manifest for
its CLI surface. Rose configuration uses `ROSE_*` variables
only; `OLLAMA_*` variables are not aliases. The Neovim-side
client surface is a different skill
(`dev-lua-rose-nvim-develop`); this skill is the server's
install record. Live evidence for every fact below:
`references/live-surface-20261219.md`.

## Install of record (/opt) — verified 2026-12-19

- Binary: primo `/opt/rose/bin/rose` (sha256
  `8b1815d2c08f1549b1860197185998cc2df3342ee01e94452d29aaed16f07dec`,
  dated 2026-12-15). Older builds sit beside it as backups
  (`rose.bak-20261214-prerefresh`, `rose.bak-20261215-xdg`,
  `rose.pre-b12977`) — none of them is the install.
- **Version gap:** the binary reports **0.0.0** via
  `-v` / `--version` — the build carries no version stamp.
  There is no `version` subcommand: `rose version` errors
  "unknown command". The agent card likewise stamps 0.0.0.
- Subcommands (from `rose --help`, 2026-12-19): `serve`,
  `create`, `show`, `run`, `stop`, `pull`, `push`, `list`,
  `ps`, `cp`, `rm`, `cert`, `registry-key`, `identity-key`,
  `fit`, `tune`, `ops`, `launch`, `help`.
- **Gone:** `ask`, `route`, `chat`, `init` — the pre-refresh
  agent-runtime surface no longer exists. Do not invoke or
  document them.
- There is no `server.json`; `/opt/rose/specs/` carries only
  `agent-card.json` (plus its `.bak-20261212-a2a`).
  `/opt/rose/config/` and `/opt/rose/tools/` stand empty;
  `/opt/rose/lib/rose/` holds the llama/ggml libraries.
- Model store: `$XDG_DATA_HOME/rose/models`, or
  `~/.local/share/rose/models` when `XDG_DATA_HOME` is unset;
  `ROSE_MODELS` always wins when set. Keys provisioned by
  `registry-key` / `identity-key` live in the XDG config home
  (`registry_ed25519`, `id_ed25519`) per the binary's own help;
  `cert` provisions the hybrid-TLS transport certificates.
- Mirror tree: primo `~/.GH/Qompass/rose` @ `1139e408`
  (2026-12-19, PLE merge). The tree is the source of record;
  the /opt binary is the install of record.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/rose-runtime-operate/SKILL.md (~1383 est. tokens)
