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
  domain: infrastructure
  content_label: cryptography, privileged-ops
compatibility: Requires primo — the /opt rose install of record, the systemd user unit, the local model store under the XDG data home, and an NVIDIA GPU pin for serving; rose state is read and changed only on primo, and no other host's rose is this skill's subject.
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

## Deployment truth (the unit now runs /opt)

The deployed `rose-serve` systemd user unit's `ExecStart` is
`/opt/rose/bin/rose serve` — the switchover formerly tracked
as readiness row 22 has landed in the unit file, and the unit
now runs the /opt binary (its `WorkingDirectory` is still the
mirror tree). The unit is **inactive and disabled**: rose is
idle-off by doctrine and starts on demand only — do not start
or enable it without the user's direction. Unit environment:
`ROSE_HOST=127.0.0.1:11434`,
`ROSE_MODELS=/home/phaedrus/.local/share/rose/models`, and a
`CUDA_VISIBLE_DEVICES` pin to the A6000.

Two stale records to distrust: the agent card (2026-12-12)
still says the unit runs the mirror-tree build, and says the
keys live under `~/.rose`. On both points the live unit file
and the binary's `--help` win — the card predates the
switchover and the XDG move (tree commit `e4664811` retired
`~/.rose` on the serve path).

## Posture of record

- Loopback-only bind (`127.0.0.1:11434` in the unit). The
  HTTP API is unauthenticated, as upstream's is — there is no
  API token in the posture, and the bind is the mitigation of
  record. Rebinding beyond loopback or inventing a token is a
  posture change that needs the user's explicit ruling.
- Rose-only serving: 11434 is the censor port and 11435 the
  games port in project doctrine; no other server stands in
  for rose.
- Default registry caveat: unqualified model names resolve
  against `harbor.qompass.ai`, which is unresolved — fresh
  bare-name pulls are a known-broken first-run path until
  that anchor is built. Do not present a bare-name pull as a
  working route; this failure mode is record-attested, not
  live-proven (the server is idle-off).

## Authority for rose state (charter with twilight)

**Charter (user ruling, M-11 Pair 1 Option A,
2026-12-20):** rose is the source of truth for its own
health and loaded models. Twilight's census of rose is
read-through (engine API) by design, and twilight's
independent detect/health probes are a liveness check
only: where a probe and rose's self-report disagree,
**rose's report governs** and the disagreement is
surfaced as a twilight finding, never silently resolved
in twilight's favour. Twilight's job execution
(finetune / abliteration) is twilight's own gated
surface, outside the rose boundary entirely — rose
serves; it does not run twilight's tracks.

## Guardrails

- Preconditions: the live unit file and the binary's own help are read before any statement about rose state — stale records, the agent card included, never outrank them.
- Forbidden: enabling, restarting, or reconfiguring the rose unit without the user's direction; treating twilight's disagreement with rose's self-report as a rose defect; moving keys or models off the XDG homes the binary defines.
- Stop conditions: the unit, the /opt install, and the mirror tree disagree about which build is live — state work stops and the disagreement is the report.
- user-escalation: serving changes, model swaps, and anything touching the censor/games ports' posture are the user's rulings, taken on the live evidence.

## Outputs

- Artefacts: rose state changes and readings — unit state, serving posture, model-store contents — each stated against the live unit file and binary help that prove them.
- Homes: changes land on primo (the /opt install, the systemd user unit, the XDG config/data homes); readings land in the commissioning task's record.
- Formats: the binary's and unit's own state forms are the contract; prose reports quote them, never paraphrase them into a different claim.
- Verification: a post-change probe of the live surface (the port answers, the unit is in the claimed state) in the same session as the change.
- Failure output: the disagreement or failed probe named with its evidence — never a change reported as applied on the command's say-so alone.
